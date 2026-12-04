# Claude Eklenti Atlası · Claude Plugin Atlas

**https://ai.codesla.com** — Claude Code için eklentiler, skill paketleri, MCP sunucuları ve yardımcı araçlar; GitHub yıldızları ve resmî kurulum sayılarıyla sıralanır, her gün güncellenir. Ziyaretçi istediklerini seçer, **Claude'a ver** ile hazır kurulum talimatını kendi Claude'una yapıştırır. Türkçe ve İngilizce.

## Nasıl çalışır

| Parça | Görevi |
|---|---|
| `site/` | Statik site: `index.html` (arayüz, iki dil) ve `veri.json` (üretilen veri). GitHub Pages ile yayınlanır. |
| `toplayici/topla.py` | Herkese açık kaynaklardan veriyi toplar, küratörlükle birleştirir, `site/veri.json`'ı yazar. Yalnızca Python standart kütüphanesi. |
| `toplayici/kurasyon.json` | Elle yazılan veri: Türkçe açıklamalar, "ne zaman işe yarar" ve uyarı notları (TR/EN), öne çıkanlar sırası, dizin dışı projeler. |
| `.github/workflows/guncelle.yml` | Her gün 03:17 UTC'de veriyi toplar, değiştiyse depoya kaydeder ve siteyi yayınlar. Elle de çalıştırılabilir. |

Veri kaynakları: Anthropic'in herkese açık eklenti dizini (Claude Code'un kullandığı API), Claude Code resmî pazar kurulum istatistikleri, GitHub GraphQL API. Bir kaynak alınamazsa betik hata verir ve yayındaki eski veri yerinde kalır.

## Yerelde çalıştırma

```bash
GITHUB_TOKEN=$(gh auth token) python3 toplayici/topla.py
python3 -m http.server 8790 --directory site
```

## Küratörlük

- Bir eklentiye Türkçe açıklama eklemek: `kurasyon.json` → `dizin` altında, eklentinin dizin kimliğiyle (`plugin_…`) `tr`, `c` (kategori) ve isteğe bağlı `ne`/`ne_en`, `uyari`/`uyari_en`.
- Öne çıkanlara almak: aynı kayda `o` (sıra numarası) ekleyin.
- Dizin dışı proje eklemek: `harici` listesine `repo`, `n`, `t`, `c`, `cmd` (ve isteğe bağlı `pre`, `req`, `tr`, `ne`…).

Bu site Anthropic ile bağlantılı değildir. Claude, Anthropic PBC'nin ticari markasıdır. Hazırlayan: [Codesla](https://codesla.com/).
