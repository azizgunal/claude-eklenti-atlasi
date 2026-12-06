# Claude Eklenti Atlası — İşlevsel arayüz talimatı (v2)

Bu belge ai.codesla.com'un yeniden tasarımını tarif eder: ne yapılacağını, her bölümün ne işe yaradığını ve hangi davranışın korunacağını. Uygulama bu belgeye göre yapılır; değişiklik gerekirse önce belge güncellenir.

## 1. Amaç ve ilkeler

Ziyaretçi bir işi yapmak için gelir: "Claude'un şunu yapmasını istiyorum; bunun için güvenilir ve sevilen araçları göster, birkaçını seçeyim, kurulum talimatını vereyim."

1. **Önce güven.** Bir öğeyi kim inceledi, hangi veriye dokunuyor, ne gerektiriyor: kurulumdan önce görünür olmalı.
2. **Tek yüzey, iki derinlik.** Yeni başlayan, açıklamalar ve güvenli varsayılanlarla ilerler. Geliştirici her filtreye ve kurulum ayrıntısına bir tıkla ulaşır.
3. **Bağlantı değil talimat.** Son ürün, ziyaretçinin Claude'a yapıştırdığı metindir ("Claude'a ver").
4. **İki dil eşit.** Görünen her metin Türkçe ve İngilizce yazılır.
5. **Dürüst güncellik.** Veri tarihi ve kaynakları görünür. "Düzenli olarak güncellenir" yazılır, "her gün" yazılmaz.

## 2. Veri (toplayıcıya eklenecek alanlar)

Anthropic dizininin liste uç noktası bileşenleri vermiyor; her eklentinin ayrıntı uç noktası (`/api/directory/plugins/{id}`) veriyor. Toplayıcı bu uç noktayı 16 paralel istekle çağırır (≈75 sn) ve sonucu `toplayici/.onbellek/` altında `güncelleme zamanı` ile saklar; sonraki çalıştırmada yalnızca değişenleri yeniden çeker. Önbellek git'e girmez.

`site/veri.json`'daki her öğeye eklenecek kısa alanlar:

| Alan | Anlam | Kaynak |
|---|---|---|
| `comp` | Bileşen sayıları: `skill`, `mcp`, `cmd`, `agent`, `hook`, `lsp`, `cli` | ayrıntı uç noktası; resmî pazar istatistiği |
| `ac` | Veri erişimi: `ic` (Claude içinde kalır), `dis` (dışarı veri gönderir), `yerel` (bilgisayarında çalışır) | bileşenlerin `access.type` alanı |
| `sv` | Verinin gittiği hizmetler (ör. `mcp.asana.com`), en çok 6 | `access.service` |
| `uy` | Uyumluluk, 4 karakter: Claude Code, Cowork, Claude.ai, Masaüstü; `w` çalışır, `p` kısmen, `x` çalışmaz, `?` bilinmiyor | `compatibility` |
| `dep` | Ekip/departman (engineering, marketing…) | `taxonomy.work_department` |
| `ob` | Üzerinde çalıştığı şeyler (code, files-documents…) | `taxonomy.object_acted_on` |
| `ind`, `la` | Sektör, yaşam alanı | `taxonomy.industry`, `taxonomy.life_area` |
| `lic` | Lisans | `license` |
| `ik` | Simge (256 px PNG karması) | `media.icons` |
| `v` | Sürüm | `release.version` |
| `vt` | Yayıncı doğrulaması: `anthropic`, `partner` | `verified_tier` |
| `pub` | Yayıncı adı | `publisher.name` |
| `hp`, `pp` | Ana sayfa, gizlilik politikası (GitHub deposundan farklıysa) | `links` |
| `yeni` | Dizinde "yeni" etiketi | `tags` |
| `ek` | Dizine eklenme tarihi | `added_time` |

Bileşen adları ve açıklamaları ana dosyayı büyütmemek için ayrı, tembel yüklenen parçalara yazılır: `site/detay/NN.json` (32 parça, öğe kimliğinin karakter kodları toplamının 32'ye bölümünden kalan). Ayrıntı paneli açılınca yalnızca ilgili parça indirilir.

**Kategori iyileştirmesi:** isim/açıklama kuralları önce çalışır; hiçbiri tutmazsa Anthropic'in departman ve "üzerinde çalıştığı şey" sınıflandırması kategoriye eşlenir (marketing/sales → Pazarlama, finance → Finans, legal → Hukuk, design → Tasarım, data → Veri, it-security → Güvenlik, hr/operations/product/customer-support → Ürün & iş, engineering → Geliştirme). Hedef: "Diğer" kategorisini belirgin biçimde küçültmek.

## 3. Sayfa yapısı (masaüstü, 1440 × 900)

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ ÜST ÇUBUK (koyu yeşil): logo · Claude Eklenti Atlası │ [ / Ara……………… ] │ Veri: 5 Ara · TR|EN · ◐ · Seçimim (3) │
├───────────────┬──────────────────────────────────────────────────────────────┤
│ SOL MENÜ      │ Tüm dizin · GitHub ★          3.844 sonuç                    │
│ Görünüm       │ açıklama satırı                                              │
│  ● Öne çıkan  │ [Test ×] [MCP ×] [Veri dışarı çıkmasın ×]  Tümünü temizle    │
│  ○ Resmî      │                         Sırala [GitHub ★ ▾]  [▦ Kart|☰ Liste]│
│  ○ Tüm dizin  │ ┌─────────┐ ┌─────────┐ ┌─────────┐                          │
│  ○ Dizin dışı │ │ kart    │ │ kart    │ │ kart    │                          │
│  ○ Seçtiklerim│ │ şerit   │ │ şerit   │ │ şerit   │                          │
│ Hızlı seçim   │ └─────────┘ └─────────┘ └─────────┘                          │
│ Konu    (23)  │                                                              │
│ Bileşen  (7)  │                                                              │
│ Veri     (3)  │                                                              │
│ Güven    (4)  │                                                              │
│ Kurulum  (7)  │                                                              │
│ ▸ Gelişmiş    │                                                              │
└───────────────┴──────────────────────────────────────────────────────────────┘
                        [ 3 seçildi · Temizle · Claude'a ver → ]   (alt panel)
```

### 3.1 Üst çubuk (56 px, sabit)
- Solda logo işareti, "Claude Eklenti Atlası" ve küçük "Codesla" bağlantısı.
- Ortada geniş arama kutusu. `/` tuşu odaklar, `Esc` temizler. İsim, açıklama (iki dil), depo, bileşen türü, kategori, hizmet adı içinde arar.
- Sağda: veri tarihi rozeti (üzerine gelince kaynaklar), TR/EN, tema düğmesi (Sistem → Açık → Koyu; tercih saklanır, varsayılan sistemi izler), **Seçimim (n)** düğmesi ("Claude'a ver" sayfasını açar).

### 3.2 Sol menü (264 px, yapışkan, kendi içinde kayar)
**Görünüm** (gezinme listesi, sayılarla): Öne çıkanlar · Resmî pazar · Tüm dizin · Dizin dışı · Seçtiklerim. Her görünümün varsayılan sıralaması korunur (öne çıkan sırası, kurulum, yıldız, yıldız, seçim sırası).

**Hızlı seçim** (yeni başlayanlar için tek tıkla açılıp kapanan düğmeler):
- Ek kurulum gerektirmeyen
- İncelenmiş (Anthropic, partner ya da resmî pazar)
- Verim dışarı çıkmasın (yalnız "Claude içinde kalır")
- Türkçe açıklamalı (yalnız TR dilinde)

**Temel filtreler** (açık gelir, her seçenekte canlı sayı):
1. **Konu** — sitenin kategorileri (Geliştirme, Test, Tasarım, Pazarlama…). 8 tanesi görünür, "+ n tane daha".
2. **Bileşen türü** — Skill, MCP sunucusu, Komut, Alt ajan, Hook, Dil sunucusu (LSP), CLI aracı; dizin dışı projelerin türleri de buraya eşlenir.
3. **Veri erişimi** — Claude içinde kalır · Dışarı veri gönderir · Bilgisayarında çalışır · Bilinmiyor. Her seçeneğin altında bir satırlık açıklama.
4. **Güven** — Anthropic incelemesi · Partner incelemesi · Resmî pazar · İncelenmemiş · Dizin dışı.
5. **Kurulum gereksinimi** — Ek kurulum yok · Node.js · uv (Python) · Docker · API anahtarı · Uzak sunucu (giriş) · Başka program.

**Gelişmiş filtreler** (tek düğmeyle açılır; açık/kapalı durumu saklanır):
6. **Uyumluluk** — Claude Code · Cowork · Claude.ai · Masaüstü (çalışır ya da kısmen).
7. **Ekip** — Mühendislik, Pazarlama, Satış, Operasyon, Ürün, Finans, Veri, Tasarım, Hukuk, BT güvenliği, İK, Müşteri desteği.
8. **Üzerinde çalıştığı şey** — kod, dosya/belge, tasarım/medya, görev, işlem hattı, not/bellek, API… (içinde arama kutusu).
9. **Sektör** ve **Yaşam alanı** — Anthropic sınıflandırmasından.
10. **Lisans** — MIT, Apache-2.0, diğer açık kaynak, tescilli, belirtilmemiş.
11. **Güncellik** — son 30 gün · 90 gün · 1 yıl · daha eski (tek seçim).
12. **Popülerlik** — ★ 100+ · 1.000+ · 10.000+ (tek seçim).
13. **Diğer** — Yeni eklenenler · Arşivlenmiş depoları gizle (varsayılan açık).

**Filtre mantığı:** bir grubun içinde "veya", gruplar arasında "ve". Her seçeneğin sayısı, o grup dışındaki tüm filtreler uygulanmış hâlde hesaplanır (klasik yüzeyli arama). Sayısı 0 olan seçenek soluk görünür; seçiliyse yine gösterilir. Her grubun başlığında seçili sayısı ve "temizle" bağlantısı vardır.

### 3.3 Sonuç alanı
- **Başlık satırı:** görünüm adı, bir satırlık açıklama, sonuç sayısı (ekran okuyucuya canlı duyurulur).
- **Etkin filtre çipleri:** her biri × ile kaldırılır; "Tümünü temizle".
- **Araç satırı:** Sırala (Görünümün varsayılanı, GitHub ★, Kurulum, En son güncellenen, Yeni eklenen, En az bağlam maliyeti, İsim) ve görünüm düğmesi (Kart / Liste).
- **Yeni misiniz? şeridi:** ilk ziyarette görünür, kapatılabilir. "Skill, MCP, hook nedir?" rehberini açar (mevcut rehber içeriği bir pencerede).
- **Kart ızgarası:** 1440 px'de 3 sütun. 48 kart, sonra "Daha fazla göster (n kaldı)".
- **Boş durum:** "Bu filtrelerle sonuç yok" + etkin filtrelerden kaldırılabilecekler önerisi + "Tümünü temizle".

### 3.4 Kart
1. Seçim kutusu · simge (dizin simgesi varsa, yoksa kategori renginde baş harf karosu) · ad · depo (eşaralıklı, küçük) · sıra numarası (sıralı görünümde).
2. Rozetler: güven rozeti, tür, konu; gerekirse Öne çıkan, Yeni, Arşivlenmiş.
3. Açıklama (seçili dilde, 3 satırda kesilir; yoksa öbür dilde, dil etiketiyle).
4. "Ne zaman işe yarar" satırı (varsa).
5. **Kurulum şeridi** (imza öğe, bkz. §4).
6. Alt satır: ★ yıldız, ⤓ kurulum, ↻ güncelleme (tablo rakamları) · **Ayrıntı** · **Kopyala** (ilk kurulum komutu).
- Karta tıklamak seçer/bırakır (bugünkü davranış). Ad ve "Ayrıntı" ayrıntı panelini açar.

### 3.5 Liste görünümü (geliştiriciler için)
Sıkı tablo, ekran başına ~25 satır: Seç · Ad + depo · Güven · İçerik · Veri · Gereksinim · Yıldız · Kurulan · Güncelleme. ★, Kurulum, Güncelleme ve Ad başlıkları tıklanınca sıralar (`aria-sort`). Satıra tıklamak seçer, ada tıklamak ayrıntıyı açar.

### 3.6 Ayrıntı paneli (sağdan açılır, 560 px; mobilde tam ekran)
- Başlık: simge, ad, yayıncı/depo, rozetler, **Seçime ekle / Seçimden çıkar** düğmesi.
- Açıklama (Türkçe ve İngilizce ayrı ayrı), "Ne zaman işe yarar", uyarı.
- **Kurulum koşulları:** şeridin büyük hâli ve açıklaması; veri gönderdiği hizmetler; 4 yüzeyli uyumluluk tablosu.
- **Kurulum:** ön koşul, ana ve alternatif komutlar (her biri kopyalanabilir) ve Claude Code içi `/plugin` karşılığı.
- **Bileşenler:** türüne göre gruplu liste (ad, kısa açıklama, veri erişimi); tembel yüklenir, yüklenirken iskelet görünür.
- **Bilgiler:** lisans, sürüm, dizine eklenme, son güncelleme, yıldız (paylaşılan depo notuyla), kurulum sayısı, bağlam maliyeti, ekip, sektör.
- **Bağlantılar:** GitHub, ana sayfa, gizlilik politikası, sarmaladığı asıl proje.
- **Kaynak satırı:** her sayının nereden geldiği (Anthropic dizini, resmî kurulum istatistiği, GitHub).
- URL `#d=<kimlik>` olur; bağlantı paylaşılabilir. `Esc` kapatır, odak paneli açan öğeye döner.

### 3.7 Seçim ve "Claude'a ver" (korunur)
- Seçim tarayıcıda (`atlas-secim`) saklanır; alt panel seçili sayıyı ve adları gösterir.
- "Claude'a ver" penceresi: seçilenler listesi, toplam bağlam maliyeti, dört çıktı sekmesi (Claude'a yapıştır, Terminal komutları, Claude Code içinde, Paylaş), Kopyala, İndir.
- Paylaşım bağlantısı `#s=<kimlikler>` biçimi değişmez; eski bağlantılar çalışmaya devam eder.

## 4. İmza öğe: Kurulum şeridi

Tohum paketlerinin arkasındaki "yetiştirme koşulları" şeridinden alınmıştır: her kartta aynı sırada, 2 × 2 düzende dört hücre. Göz bir kez öğrenir, binlerce kartta aynı yere bakar.

| Hücre | Gösterdiği | Örnek |
|---|---|---|
| **İçerik** | bileşen sayıları | `12 skill · 1 MCP` |
| **Veri** | veri erişimi | `Claude içinde` (yeşil) · `Dışarı: asana.com` (mavi) · `Bilgisayarında` (mor) · `Bilinmiyor` (gri) |
| **Kurulum** | ek gereksinim | `Ek kurulum yok` (yeşil) · `Node.js` (hardal) · `API anahtarı` |
| **Çalışır** | 4 bölmeli yüzey çubuğu | Claude Code · Cowork · Claude.ai · Masaüstü; dolu = çalışır, yarım = kısmen, boş = çalışmaz, kesikli = bilinmiyor |

Renkler yalnızca anlam taşır; ikon her zaman yazıyla birliktedir (renk körlüğü). Ayrıntı panelinde aynı şerit açıklamalı büyük hâliyle yer alır.

## 5. Görsel dil

- **Kabuk:** koyu yaprak yeşili üst çubuk; açık, hafif adaçayı tonlu zemin; beyaz kartlar. Koyu temada yeşil-siyah zemin.
- **Eylem rengi:** domates kırmızısı yalnızca birincil eylemde ("Claude'a ver", seçim işaretleri). Seçili kart hardal sarısı çerçeve alır.
- **Durum renkleri:** yeşil (güvenli/çalışır), hardal (ek kurulum), mavi (dışarı veri), mor (yerel çalışır), kırmızı (arşiv/çalışmaz).
- **Yazı:** tek değişken aile (Archivo): başlık ve etiketlerde dar genişlik, metinde normal genişlik; rakamlar tablo hizalı. Yazı tipi siteyle birlikte barındırılır (Türkçe karakterler dahil), dış istek yok.
- **Düz renk:** gölge ve gradyan yok; ayrım 1 px çizgi ve zemin tonuyla yapılır.
- **Kart içinde tek gövde boyutu:** sıralama ağırlık, büyük harf ve çizgiyle kurulur; başlık tek istisna.
- **Hareket:** yalnızca panel/çekmece açılışı ve seçim geri bildirimi (150–200 ms); "hareketi azalt" tercihinde kapalı.

## 6. Mobil (< 900 px)
- Üst çubuk iki satır: logo + seçim düğmesi, altında arama.
- Sol menü gizlenir; sonuç başlığında **Filtreler (n)** düğmesi soldan tam yükseklik çekmece açar; altında "**n sonucu göster**" düğmesi.
- Kartlar tek sütun; liste görünümü kartlara döner. Ayrıntı paneli tam ekran.
- Alt seçim paneli ekran genişliğinde.

## 7. Durum ve adres çubuğu
- Görünüm, arama, filtreler, sıralama ve kart/liste tercihi adres çubuğuna yazılır (`?v=dizin&q=figma&tur=mcp&veri=ic&sirala=stars&gor=liste`); bağlantı paylaşılınca aynı ekran açılır. Geri/ileri tuşları çalışır.
- `?lang=` ve `#s=` (paylaşılan seçim) bugünkü gibi çalışır; `#d=` ayrıntı panelini açar.
- Dil, tema, gelişmiş filtre ve kart/liste tercihi tarayıcıda saklanır.

## 8. Erişilebilirlik
- Tüm filtreler, kartlar, panel ve pencereler klavyeyle kullanılır; odak halkası görünür.
- Pencere ve panellerde odak hapsi; kapanınca odak geri döner.
- Filtre grupları `<details>`/`<fieldset>` ile, seçenekler etiketli onay kutularıyla; sonuç sayısı `aria-live` ile duyurulur.
- AA kontrast her iki temada; dokunma hedefleri en az 40 px.

## 9. Kabul ölçütleri
- [ ] "Diğer" kategorisi bugünkü 337'den belirgin biçimde azaldı.
- [ ] Dizin eklentilerinin büyük çoğunluğunda bileşen ve veri erişimi bilgisi var.
- [ ] Her filtre grubunun sayıları diğer filtrelerle tutarlı; 0 sonuçta boş durum görünüyor.
- [ ] Seçim, paylaşım bağlantısı, "Claude'a ver" ve dört çıktı sekmesi eskisi gibi çalışıyor; eski `#s=` bağlantıları açılıyor.
- [ ] Adres çubuğundaki filtre bağlantısı yeni sekmede aynı sonucu veriyor.
- [ ] TR/EN, açık/koyu, masaüstü/mobil ekranlarda taşma, kırık metin veya konsol hatası yok.
- [ ] `veri.json` sıkıştırılmış aktarımda ≤ 750 KB (ham ≈ 2,8 MB), ayrıntı parçaları tembel yükleniyor.
