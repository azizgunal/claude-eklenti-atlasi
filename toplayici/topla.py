#!/usr/bin/env python3
"""Claude Eklenti Atlası — veri toplayıcı.

Herkese açık kaynaklardan güncel veriyi toplar, elle yazılmış küratörlük verisiyle
(toplayici/kurasyon.json) birleştirir ve site/veri.json dosyasını yazar.

Kaynaklar:
  * Anthropic eklenti dizini (Claude Code'un kendi kullandığı herkese açık API); her eklentinin
    ayrıntı uç noktasından bileşenler ve veri erişimi (toplayici/.onbellek/ altında önbelleklenir)
  * Claude Code resmî pazar kurulum istatistikleri
  * GitHub GraphQL API (yıldız, son güncelleme, arşiv durumu) — GITHUB_TOKEN gerekir
  * Resmî pazar eklentilerinin .mcp.json / plugin.json dosyaları (ön koşul tespiti)

Kullanım:
  GITHUB_TOKEN=... python3 toplayici/topla.py            # site/veri.json yazar
  python3 toplayici/topla.py --cikti /tmp/veri.json

Bir kaynak alınamazsa önceki veri.json'daki değerler korunur; dizin ya da istatistik
gibi ana kaynaklar alınamazsa betik hata verir ve eski veri yerinde kalır.
"""
import argparse
import collections
import concurrent.futures as cf
import datetime as dt
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIZIN_API = 'https://api.anthropic.com/api/directory/plugins'
ISTATISTIK = ('https://storage.googleapis.com/claude-code-dist-86c565f3-f756-42ad-8dfa-d59b1c096819'
              '/plugin-stats/plugin-details.json')
DIZIN_PAZAR = 'anthropic-plugin-directory'
RESMI_PAZAR = 'claude-plugins-official'
UA = {'User-Agent': 'claude-eklenti-atlasi (+https://ai.codesla.com)'}
ONBELLEK = os.path.join(KOK, 'toplayici', '.onbellek', 'ayrinti.json')
DETAY_PARCA = 32  # site/detay/NN.json — ayrıntı paneli için tembel yüklenen bileşen listeleri
BILESEN = {'skill': 'skill', 'mcp_server': 'mcp', 'command': 'cmd', 'agent': 'agent', 'hook': 'hook',
           'hook_mod': 'hook', 'language_server': 'lsp', 'cli': 'cli'}
ERISIM = {'stays_inside_claude': 'ic', 'sends_data_to': 'dis', 'runs_on_your_computer': 'yerel'}
YUZEY = ('claude_code', 'cowork', 'claude_ai', 'claude_desktop')
UYUM = {'works': 'w', 'partly': 'p', 'does_not_work': 'x'}


def log(*a):
    print(*a, file=sys.stderr, flush=True)


def al(url, basliklar=None, govde=None, deneme=5, zaman=90):
    """URL'yi getirir; geçici hatalarda bekleyip yeniden dener."""
    for i in range(deneme):
        try:
            istek = urllib.request.Request(url, data=govde, headers={**UA, **(basliklar or {})})
            with urllib.request.urlopen(istek, timeout=zaman) as y:
                return y.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code in (403, 429, 500, 502, 503, 504) and i < deneme - 1:
                time.sleep(min(60, 5 * 2 ** i))
                continue
            raise
        except (urllib.error.URLError, TimeoutError):
            if i < deneme - 1:
                time.sleep(5 * 2 ** i)
                continue
            raise


def al_json(url, **kw):
    b = al(url, **kw)
    return None if b is None else json.loads(b)


# ---------------------------------------------------------------- dizin

def dizin_al():
    """Claude Code'un dizin listesini çektiği parametrelerle tüm sayfaları gezer."""
    out, sayfa = [], None
    for _ in range(100):
        q = {'limit': 500, 'visibility': 'public', 'include': 'description'}
        if sayfa:
            q['page'] = sayfa
        j = al_json(DIZIN_API + '?' + urllib.parse.urlencode(q))
        out += j.get('data') or []
        sayfa = j.get('next_page')
        if not sayfa:
            break
    return [x for x in out if (x.get('source') or {}).get('repository', {}).get('url')]


def _ae(e):
    return re.sub(r'[^a-z0-9._-]+', '-', (e or '').lower()).strip('-._')


def _ad(e):
    n = re.sub(r'[-._]+$', '', _ae(e)[:64])
    return n if n and re.match(r'^[A-Za-z0-9][-A-Za-z0-9._]*$', n) else None


def _parcalar(url):
    return [p for p in re.sub(r'\.git$', '', url).split('/') if p]


def kurulum_adlari(listeler):
    """Claude Code'un (2.1.x) dizin eklentilerine verdiği kurulum adlarını hesaplar.

    Taze bir istemcinin vereceği adlardır; ad çakışmasında sırasıyla depo sahibi,
    kimlik sonu ve özet eki eklenir. Uzun süredir kullanılan istemcilerde daha önce
    alınmış adlar korunduğu için nadiren farklı olabilir.
    """
    a = []
    for x in listeler:
        rep = x['source']['repository']
        seg = [p for p in (rep.get('path') or '').split('/') if p]
        a.append({'id': x['id'], 'url': rep['url'],
                  'base': _ad(x.get('name')) or (_ad(seg[-1]) if seg else None)
                          or _ad(_parcalar(rep['url'])[-1]) or 'plugin'})
    g = [w['base'] for w in a]
    y = [0] * len(a)

    def cakisanlar():
        c = collections.Counter(v.lower() for v in g)
        return [i for i in range(len(a)) if c[g[i].lower()] > 1]

    for w in range(3):
        for b in cakisanlar():
            d, e = a[b], max(w, y[b])
            sahip = (_parcalar(d['url'])[-2:-1] or [''])[0]
            ek = re.sub(r'[-._]+$', '', _ae(sahip)[:32]) if e == 0 else ''
            r = 1 if (e == 0 and ek == '') else e
            o = ek if r == 0 else (_ae(d['id'])[-8:] or 'x') if r == 1 else \
                hashlib.sha256(d['id'].encode()).hexdigest()[:12]
            g[b] = f'{g[b]}-{o}'
            y[b] = r + 1
    alinan = {v.lower() for v in g}
    for i in sorted(cakisanlar(), key=lambda i: f"{a[i]['id']}\n{a[i]['url']}"):
        n = 2
        while f'{g[i]}-{n}'.lower() in alinan:
            n += 1
        g[i] = f'{g[i]}-{n}'
        alinan.add(g[i].lower())
    return {a[i]['id']: g[i] for i in range(len(a))}


def ayrintilar(L):
    """Her dizin eklentisinin ayrıntısını (bileşenler + veri erişimi) çeker.

    Sonuçlar güncelleme zamanıyla önbelleğe yazılır; değişmeyen eklentiler yeniden istenmez.
    Bir istek başarısız olursa önbellekteki eski kayıt kullanılır.
    """
    try:
        onb = json.load(open(ONBELLEK, encoding='utf-8'))
    except (OSError, ValueError):
        onb = {}
    gerek = [x for x in L if (onb.get(x['id']) or {}).get('u') != x.get('updated_time')]
    log(f'ayrıntı: {len(L) - len(gerek)} önbellekten, {len(gerek)} çekilecek')

    def is_(x):
        try:
            j = al_json(f"{DIZIN_API}/{x['id']}", deneme=4, zaman=60)
        except Exception:  # noqa: BLE001
            return x['id'], None
        if not j:
            return x['id'], None
        bil = []
        for c in j.get('components') or []:
            a = c.get('access') or {}
            bil.append([BILESEN.get(c.get('type'), c.get('type') or ''), c.get('name') or '',
                        ERISIM.get(a.get('type'), ''), (a.get('service') or '').strip(),
                        re.sub(r'\s+', ' ', c.get('description') or '').strip()[:160]])
        return x['id'], {'u': x.get('updated_time'), 'b': bil}

    hata = 0
    with cf.ThreadPoolExecutor(16) as ex:
        for k, v in ex.map(is_, gerek):
            if v is None:
                hata += 1
            else:
                onb[k] = v
    if hata:
        log(f'UYARI: {hata} eklentinin ayrıntısı alınamadı (varsa önbellek kullanıldı)')
    canli = {x['id'] for x in L}
    onb = {k: v for k, v in onb.items() if k in canli}
    os.makedirs(os.path.dirname(ONBELLEK), exist_ok=True)
    with open(ONBELLEK + '.yeni', 'w', encoding='utf-8') as f:
        json.dump(onb, f, ensure_ascii=False, separators=(',', ':'))
    os.replace(ONBELLEK + '.yeni', ONBELLEK)
    return {k: v['b'] for k, v in onb.items()}


def dizin_ek_alanlar(x, bil):
    """Dizin kaydından ve bileşen listesinden filtre alanlarını üretir."""
    tx = x.get('taxonomy') or {}
    uy = {c.get('surface'): UYUM.get(c.get('state'), '?') for c in x.get('compatibility') or []}
    comp = collections.Counter(b[0] for b in bil if b[0])
    ac = sorted({b[2] for b in bil if b[2]}, key=['ic', 'dis', 'yerel'].index)
    sv = []
    for b in bil:
        if b[2] == 'dis' and b[3] and b[3] not in sv:
            sv.append(b[3])
    ik = next((re.search(r'/plugin-icons/([0-9a-f]{16,64})/', i.get('url') or '') for i in
               (x.get('media') or {}).get('icons') or []), None)
    links = x.get('links') or {}
    repo = (x['source']['repository'].get('url') or '').lower().removesuffix('.git').rstrip('/')

    def baglanti(u):
        u = (u or '').strip()
        if not u.startswith('https://') or u.lower().removesuffix('.git').rstrip('/') == repo:
            return None
        return u

    return {
        'comp': dict(comp), 'ac': ac, 'sv': sv[:6],
        'uy': ''.join(uy.get(y, '?') for y in YUZEY),
        'dep': tx.get('work_department'), 'ob': tx.get('object_acted_on') or [],
        'ind': tx.get('industry'), 'la': tx.get('life_area'),
        'lic': x.get('license'), 'ik': ik.group(1) if ik else None,
        'v': (x.get('release') or {}).get('version'),
        'vt': x.get('verified_tier') if x.get('verified_tier') in ('anthropic', 'partner') else None,
        'pub': (x.get('publisher') or {}).get('name'),
        'hp': baglanti(links.get('homepage')), 'pp': baglanti(links.get('privacy_policy')),
        'yeni': any((t or {}).get('type') == 'new' for t in x.get('tags') or []),
        'ek': (x.get('added_time') or '')[:10],
    }


def kurulabilir(x):
    s = x.get('surfaces') or []
    rc = x['source']['repository'].get('reviewed_commit') or ''
    return (not s or 'claude_code' in s) and bool(re.match(r'^[0-9a-f]{40}$', rc))


# ---------------------------------------------------------------- yardımcılar

def depo(url):
    if not url or 'github.com/' not in url:
        return None
    return url.split('github.com/')[1].removesuffix('.git').strip('/')


def anahtar(r, yol=''):
    return f"{(r or '').lower().removesuffix('.git').strip('/')}#{(yol or '').strip('/').lstrip('./').lower()}"


def gereksinimler(metin):
    """.mcp.json / plugin.json metninden ek program ve hesap ihtiyaçlarını çıkarır."""
    req = set()
    for komut in re.findall(r'"command"\s*:\s*"([^"]+)"', metin):
        b = komut.split('/')[-1]
        if b in ('npx', 'node', 'npm', 'pnpm', 'bunx', 'bun'):
            req.add('node')
        elif b in ('uvx', 'uv'):
            req.add('uv')
        elif b == 'docker':
            req.add('docker')
        elif b in ('python', 'python3'):
            req.add('bin:python3')
        elif b in ('sh', 'bash', '\\', 'hook') or b.startswith('$'):
            pass
        else:
            req.add('bin:' + b)
    if re.search(r'"type"\s*:\s*"(http|sse)"', metin) or re.search(r'"url"\s*:\s*"https?://', metin):
        req.add('remote')
    if re.search(r'\$\{[A-Z0-9_]*(TOKEN|KEY|SECRET|PAT|PASSWORD)[A-Z0-9_]*\}', metin):
        req.add('key')
    return sorted(req)


def resmi_yapilandirma(istatistik):
    """MCP/LSP içeren resmî pazar eklentilerinin yapılandırmasını okuyup ön koşulları bulur."""
    sha = istatistik.get('marketplace_sha') or 'HEAD'

    def taban(v):
        s = v['marketplace_entry']['source']
        if isinstance(s, str):
            return f"https://raw.githubusercontent.com/anthropics/claude-plugins-official/{sha}/{s.lstrip('./')}"
        url = s.get('url') or ('https://github.com/' + s['repo'] if s.get('repo') else None)
        r = depo(url)
        if not r:
            return None
        b = f"https://raw.githubusercontent.com/{r}/{s.get('sha') or s.get('ref') or 'HEAD'}"
        return b + ('/' + s['path'].strip('/') if s.get('path') else '')

    def metin(u):
        try:
            b = al(u, deneme=2, zaman=30)
            return b.decode('utf-8', 'replace') if b else ''
        except Exception:  # noqa: BLE001
            return ''

    def is_(kv):
        k, v = kv
        c = v.get('components') or {}
        if not (c.get('mcpServers') or c.get('lspServers')):
            return k, []
        me = v['marketplace_entry']
        parca = [json.dumps(me.get('lspServers') or ''), json.dumps(me.get('mcpServers') or '')]
        b = taban(v)
        if b:
            parca += [metin(b + '/.mcp.json'), metin(b + '/.claude-plugin/plugin.json')]
        return k, gereksinimler('\n'.join(parca))

    with cf.ThreadPoolExecutor(12) as ex:
        return dict(ex.map(is_, istatistik['plugins'].items()))


def yildizlar(depolar, jeton):
    """GitHub GraphQL ile depoların yıldız, açıklama, güncelleme ve arşiv bilgisini toplar."""
    out = {}
    if not jeton:
        log('UYARI: GITHUB_TOKEN yok; yıldızlar önceki veriden alınacak.')
        return out
    depolar = sorted({d for d in depolar if d and re.match(r'^[\w.-]+/[\w.-]+$', d)}, key=str.lower)
    for i in range(0, len(depolar), 60):
        parca = depolar[i:i + 60]
        alanlar = []
        for j, d in enumerate(parca):
            sahip, ad = d.split('/', 1)
            alanlar.append(f'r{j}: repository(owner: {json.dumps(sahip)}, name: {json.dumps(ad)}) '
                           '{ nameWithOwner stargazerCount pushedAt isArchived description }')
        sorgu = json.dumps({'query': '{ ' + ' '.join(alanlar) + ' }'}).encode()
        j = al_json('https://api.github.com/graphql', govde=sorgu,
                    basliklar={'Authorization': f'bearer {jeton}', 'Content-Type': 'application/json'})
        for v in ((j or {}).get('data') or {}).values():
            if v:
                out[v['nameWithOwner'].lower()] = {
                    'full_name': v['nameWithOwner'], 'stars': v['stargazerCount'],
                    'pushed': v['pushedAt'], 'archived': v['isArchived'], 'desc': v['description']}
        # Taşınan depolar yeni adla döner; eski adla da erişilebilsin
        for jx, d in enumerate(parca):
            v = ((j or {}).get('data') or {}).get(f'r{jx}')
            if v and d.lower() not in out:
                out[d.lower()] = out[v['nameWithOwner'].lower()]
    log(f'yıldız: {len(out)}/{len(depolar)} depo')
    return out


# ---------------------------------------------------------------- kategori

KAT_KURAL = [
    ('dil', r'\blsp\b|language server'),
    ('hukuk', r'\blegal\b|\blaw\b|contract review|jurisprud|lawyer|attorney|litigation'),
    ('finans', r'financ|accounting|invoice|\btax\b|bookkeep|quickbooks|trading|stock market|invest|banking|payroll'),
    ('bilim', r'scien|academic|bioinf|genom|chemi|clinical|life sciences|biolog|research paper'),
    ('guvenlik', r'secur|vulnerab|pentest|owasp|threat|\bcve\b|malware|compliance'),
    ('threejs', r'three\.?js|react[ -]three[ -]fiber|\br3f\b|threlte|\bwebgpu\b|\bwebxr\b|playcanvas|babylon\.?js|cesiumjs|gaussian.?splat'),
    ('test', r'\btest|playwright|\be2e\b|\bqa\b|browser automation|selenium|cypress'),
    ('inceleme', r'code review|\breview|refactor|\blint|code quality|simplif'),
    ('tasarim', r'design|\bui\b|\bux\b|figma|\bcss\b|tailwind|frontend|landing page|animation'),
    ('devops', r'deploy|kubernetes|\bk8s\b|docker|terraform|\baws\b|azure|\bgcp\b|cloud|ci/cd|infra|vercel|netlify|cloudflare'),
    ('veri', r'database|\bsql\b|postgres|mysql|mongo|supabase|data engineer|analytics|bigquery|snowflake|\betl\b|\bdbt\b|spreadsheet'),
    ('izleme', r'monitor|observab|sentry|datadog|incident|logging|alerting'),
    ('pazarlama', r'marketing|\bseo\b|\bads\b|advertis|\bsales\b|\bcrm\b|growth|campaign|copywrit|social media|\bleads?\b'),
    ('entegrasyon', r'slack|jira|notion|linear|asana|gmail|e-?mail|calendar|discord|telegram|ms teams|confluence|hubspot|salesforce|zendesk|trello'),
    ('video', r'\bvideos?\b.{0,30}\b(generat|edit|maker|editor|creat|render|clip|caption|subtitl|production|ads?\b)|\b(generat|edit|make|creat|render|turn|craft|record|cut)\w*\b.{0,40}\b(videos?|shorts|reels)\b|remotion|hyperframes|\bffmpeg\b|\bmanim\b|motion graphics|text-to-video|image-to-video|lip-?sync'),
    ('icerik', r'video|image|writing|content|blog|presentation|slides|podcast|audio|music|story|\bbook'),
    ('bellek', r'memory|context window|\btokens?\b|compress'),
    ('ajan', r'orchestr|multi-agent|swarm|workflow automation|autonomous|subagent'),
    ('mobil', r'mobile|\bios\b|android|swiftui|kotlin|flutter|react native|\bexpo\b|unity|unreal|\bgame|godot|\b3d\b|blender'),
    ('dokuman', r'documentation|\bdocs\b|knowledge|search|wiki|obsidian|\bnotes\b'),
    ('egitim', r'\blearn|teach|tutor|education|course|explain'),
    ('is', r'product manag|startup|business|strategy|\bhr\b|recruit|project manag'),
    ('gelistirme', r'develop|\bcode|coding|engineer|\bgit\b|\bapi\b|\bsdk\b|typescript|python|rust|golang|java|react|next\.js|laravel'),
]
RESMI_KAT = {'development': 'gelistirme', 'productivity': 'gelistirme', 'testing': 'test', 'deployment': 'devops',
             'design': 'tasarim', 'database': 'veri', 'security': 'guvenlik', 'monitoring': 'izleme',
             'learning': 'egitim', 'automation': 'ajan'}


# Kurallar tutmadığında Anthropic'in sınıflandırması (departman → sektör → üzerinde çalıştığı şey)
DEP_KAT = {'engineering': 'gelistirme', 'marketing': 'pazarlama', 'sales': 'pazarlama', 'finance': 'finans',
           'legal': 'hukuk', 'design': 'tasarim', 'data': 'veri', 'it-security': 'guvenlik', 'hr': 'is',
           'operations': 'is', 'product': 'is', 'customer-support': 'is'}
IND_KAT = {'legal': 'hukuk', 'financial-services': 'finans', 'health-life-sciences': 'bilim',
           'research-academia': 'bilim', 'education': 'egitim', 'software-saas': 'gelistirme',
           'retail-ecommerce': 'pazarlama', 'media-entertainment': 'icerik', 'real-estate': 'is', 'insurance': 'finans'}
OB_KAT = {'code': 'gelistirme', 'apis': 'gelistirme', 'dependencies-packages': 'gelistirme',
          'pull-requests': 'inceleme', 'files-documents': 'dokuman', 'reference-docs': 'dokuman',
          'designs-media': 'icerik', 'music-podcasts': 'icerik', 'books': 'icerik', 'tickets-tasks': 'is',
          'pipelines-jobs': 'devops', 'servers-cloud': 'devops', 'notes-memory': 'bellek',
          'claude-history': 'bellek', 'ai-models-agents': 'ajan', 'websites': 'tasarim',
          'contacts-leads': 'pazarlama', 'databases': 'veri', 'finances': 'finans', 'logs-errors': 'izleme',
          'email-messages': 'entegrasyon', 'events-tickets': 'entegrasyon', 'claude-settings': 'arac',
          'papers-articles': 'bilim', 'courses-lessons': 'egitim', 'problems-puzzles': 'egitim'}
LA_KAT = {'learning': 'egitim', 'research': 'bilim', 'money': 'finans', 'writing': 'icerik',
          'social-media': 'pazarlama', 'music': 'icerik', 'photos-videos': 'icerik', 'work-career': 'is'}


def kategori(it, resmi_kat=None):
    t = ' '.join([it.get('n') or '', it.get('en') or '', it.get('_gdesc') or '']).lower()
    for kod, rx in KAT_KURAL:
        if re.search(rx, t):
            return kod
    if resmi_kat in RESMI_KAT:
        return RESMI_KAT[resmi_kat]
    if it.get('dep') in DEP_KAT:
        return DEP_KAT[it['dep']]
    if it.get('ind') in IND_KAT:
        return IND_KAT[it['ind']]
    for o in it.get('ob') or []:
        if o in OB_KAT:
            return OB_KAT[o]
    return LA_KAT.get(it.get('la') or '', 'diger')


# ---------------------------------------------------------------- birleştirme

def topla(onceki):
    kur = json.load(open(os.path.join(KOK, 'toplayici', 'kurasyon.json'), encoding='utf-8'))
    jeton = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')

    log('dizin alınıyor…')
    L = dizin_al()
    if len(L) < 1000:
        raise SystemExit(f'dizin beklenenden küçük ({len(L)}); veri yazılmadı')
    adlar = kurulum_adlari(L)
    L = [x for x in L if kurulabilir(x)]
    log(f'dizin: {len(L)} kurulabilir eklenti')
    log('dizin ayrıntıları (bileşenler, veri erişimi) alınıyor…')
    AY = ayrintilar(L)

    log('resmî istatistik alınıyor…')
    ST = al_json(ISTATISTIK)
    if not ST or len(ST.get('plugins') or {}) < 50:
        raise SystemExit('resmî istatistik alınamadı; veri yazılmadı')
    log('resmî yapılandırmalar okunuyor…')
    REQ = resmi_yapilandirma(ST)

    depo_sayisi = collections.Counter()
    for x in L:
        r = depo(x['source']['repository']['url'])
        if r:
            depo_sayisi[r.lower()] += 1

    istenen = {depo(x['source']['repository']['url']) for x in L}
    for v in ST['plugins'].values():
        s = v['marketplace_entry']['source']
        istenen.add('anthropics/claude-plugins-official' if isinstance(s, str)
                    else depo(s.get('url') or ('https://github.com/' + s['repo'] if s.get('repo') else '')))
    istenen |= {h['repo'] for h in kur['harici']} | set(kur['upstream'].values())
    log('GitHub yıldızları alınıyor…')
    G = yildizlar(istenen, jeton)
    eski = {it['id']: it for it in (onceki or {}).get('items', [])}

    def gh(r):
        return G.get((r or '').lower(), {})

    items = {}
    # --- dizin
    for x in L:
        rep = x['source']['repository']
        r, yol = depo(rep['url']), rep.get('path') or ''
        ad = adlar[x['id']]
        g = gh(r)
        k = anahtar(r or ad, yol)
        pid = f'{ad}@{DIZIN_PAZAR}'
        items[k] = {
            'id': pid, 'lid': x['id'], 'pid': pid, 'nm': ad, 'n': x['name'] if x['name'].lower() != ad else ad,
            't': 'plugin', 'src': ['dizin'], 'r': g.get('full_name') or r, 'rp': yol,
            's': g.get('stars', (eski.get(pid) or {}).get('s')), 'sh': depo_sayisi.get((r or '').lower(), 1),
            'u': (x.get('updated_time') or '')[:10],
            'rv': ((x.get('checks') or {}).get('review') or {}).get('by', {}).get('type') or '',
            'en': x.get('summary') or x.get('description'), 'cmd': [f'claude plugin install {pid}'],
            'arsiv': bool(g.get('archived')), '_gdesc': g.get('desc'), '_det': AY.get(x['id']) or [],
            **dizin_ek_alanlar(x, AY.get(x['id']) or [])}

    # --- resmî pazar
    for pk, v in ST['plugins'].items():
        me = v['marketplace_entry']
        s = me['source']
        if isinstance(s, str):
            r, yol = 'anthropics/claude-plugins-official', s.lstrip('./')
        else:
            r = depo(s.get('url') or ('https://github.com/' + s['repo'] if s.get('repo') else ''))
            yol = s.get('path', '')
        k = anahtar(r or me['name'], yol)
        c = v.get('components') or {}
        ek = {'ins': v.get('unique_installs'),
              'comp': {'skill': len(c.get('skills') or []), 'agent': len(c.get('agents') or []),
                       'cmd': len(c.get('commands') or []), 'hook': len(c.get('hooks') or []),
                       'mcp': len(c.get('mcpServers') or []), 'lsp': len(c.get('lspServers') or [])},
              'tok': ((v.get('tokens') or {}).get('claude-opus-4-7') or {}).get('always_on'),
              'req': REQ.get(pk) or [], '_ocat': me.get('category'), 'on': me['name']}
        resmi_cmd = f"claude plugin install {me['name']}@{RESMI_PAZAR}"
        hedef = items.get(k)
        if hedef is None:  # aynı adlı dizin eklentisiyle eşleştir (ör. farklı depo yolu)
            hedef = next((it for it in items.values() if it['nm'] == me['name'] and 'resmi' not in it['src']), None)
        if hedef is not None:
            if 'resmi' in hedef['src']:
                if (ek['ins'] or 0) > (hedef.get('ins') or 0):
                    hedef.update(ek)
                continue
            hedef['src'].append('resmi')
            if not any(ek['comp'].values()) and hedef.get('comp'):
                ek['comp'] = hedef['comp']
            hedef.update(ek)
            hedef['alt'] = [resmi_cmd]
            continue
        g = gh(r)
        pid = f"{me['name']}@{RESMI_PAZAR}"
        items[k] = {'id': pid, 'pid': pid, 'nm': me['name'], 'n': me['name'], 't': 'plugin', 'src': ['resmi'],
                    'r': g.get('full_name') or r, 'rp': yol, 's': g.get('stars', (eski.get(pid) or {}).get('s')),
                    'sh': depo_sayisi.get((r or '').lower(), 0) or 1, 'u': (v.get('last_updated') or '')[:10],
                    'rv': '', 'en': me.get('description'), 'cmd': [resmi_cmd],
                    'pre': ['claude plugin marketplace add anthropics/claude-plugins-official'],
                    'arsiv': bool(g.get('archived')),
                    '_gdesc': g.get('desc'), **ek}

    # --- küratörlük + kategori
    out = []
    lid_kur, resmi_kur = kur['dizin'], kur['resmi']
    for it in items.values():
        ek = lid_kur.get(it.get('lid')) or (resmi_kur.get(it['nm']) if it['src'] == ['resmi'] else None) or {}
        for f in ('tr', 'ne', 'ne_en', 'uyari', 'uyari_en', 'o'):
            if f in ek:
                it[f] = ek[f]
        it['c'] = ek.get('c') or kategori(it, it.get('_ocat'))
        up = kur['upstream'].get(it.get('on') or it['nm'])
        if up and gh(up):
            it['us'], it['uss'] = gh(up)['full_name'], gh(up)['stars']
        out.append(it)

    # --- dizin dışı projeler
    for h in kur['harici']:
        g = gh(h['repo'])
        hid = 'gh:' + h['repo']
        pe = eski.get(hid) or {}
        out.append({'id': hid, 'pid': h.get('pid'), 'n': h['n'], 't': h['t'], 'src': ['harici'],
                    'r': g.get('full_name') or h['repo'], 's': g.get('stars', pe.get('s')), 'sh': 1,
                    'u': (g.get('pushed') or '')[:10] or pe.get('u'), 'c': h['c'],
                    'en': g.get('desc') or h.get('en') or pe.get('en'), 'pre': h.get('pre', []), 'cmd': h.get('cmd', []),
                    'req': h.get('req', []), 'arsiv': bool(g.get('archived')), 'rv': '',
                    **{f: h[f] for f in ('tr', 'ne', 'ne_en', 'uyari', 'uyari_en', 'o') if f in h}})

    # --- sadeleştir
    TUT = ['id', 'pid', 'n', 't', 'src', 'r', 'rp', 's', 'sh', 'ins', 'u', 'rv', 'c', 'tr', 'en', 'ne', 'ne_en',
           'uyari', 'uyari_en', 'comp', 'req', 'tok', 'cmd', 'alt', 'pre', 'o', 'arsiv', 'us', 'uss',
           'ac', 'sv', 'uy', 'dep', 'ob', 'ind', 'la', 'lic', 'ik', 'v', 'vt', 'pub', 'hp', 'pp', 'yeni', 'ek']
    son, detay = [], {}
    for it in out:
        if it.get('_det'):
            detay[it['id']] = it['_det']
        if it.get('en') and len(it['en']) > 320:
            it['en'] = it['en'][:317].rstrip() + '…'
        if it.get('comp'):
            it['comp'] = {k: v for k, v in it['comp'].items() if v}
        d = {k: it[k] for k in TUT if not (it.get(k) is None or it.get(k) is False
                                           or (isinstance(it.get(k), (str, list, dict)) and len(it[k]) == 0))}
        d.setdefault('src', it['src'])
        d.setdefault('c', 'diger')
        son.append(d)

    sayi = {
        'dizin': sum('dizin' in x['src'] for x in son),
        'resmi': sum('resmi' in x['src'] for x in son),
        'harici': sum(x['src'] == ['harici'] for x in son),
        'yildiz': sum(x.get('s') is not None for x in son),
        'tr': sum(bool(x.get('tr')) for x in son),
    }
    meta = {'guncellendi': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
            'istatistik_tarihi': (ST.get('installs_generated_at') or ST.get('generated_at') or '')[:10] or None,
            'sayi': sayi}
    log('öğe:', len(son), sayi)
    return {'meta': meta, 'items': son}, detay


def parca_no(kimlik):
    """Sitedeki JavaScript ile aynı: karakter kodları toplamı mod DETAY_PARCA."""
    return sum(ord(c) for c in kimlik) % DETAY_PARCA


def detay_yaz(detay, klasor):
    parcalar = [{} for _ in range(DETAY_PARCA)]
    for k, v in detay.items():
        parcalar[parca_no(k)][k] = v
    os.makedirs(klasor, exist_ok=True)
    for i, p in enumerate(parcalar):
        yol = os.path.join(klasor, f'{i:02d}.json')
        with open(yol + '.yeni', 'w', encoding='utf-8') as f:
            json.dump(p, f, ensure_ascii=False, separators=(',', ':'))
        os.replace(yol + '.yeni', yol)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--cikti', default=os.path.join(KOK, 'site', 'veri.json'))
    a = p.parse_args()
    onceki = None
    if os.path.exists(a.cikti):
        try:
            onceki = json.load(open(a.cikti, encoding='utf-8'))
        except ValueError:
            onceki = None
    veri, detay = topla(onceki)
    if onceki and len(veri['items']) < 0.8 * len(onceki.get('items', [])):
        raise SystemExit(f"öğe sayısı çok düştü ({len(onceki['items'])} → {len(veri['items'])}); veri yazılmadı")
    gecici = a.cikti + '.yeni'
    with open(gecici, 'w', encoding='utf-8') as f:
        json.dump(veri, f, ensure_ascii=False, separators=(',', ':'))
    os.replace(gecici, a.cikti)
    log('yazıldı:', a.cikti, os.path.getsize(a.cikti), 'bayt')
    detay_yaz(detay, os.path.join(os.path.dirname(a.cikti), 'detay'))
    log('ayrıntı parçaları yazıldı:', len(detay), 'öğe')


if __name__ == '__main__':
    main()
