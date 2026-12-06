# Claude Eklenti Atlası · Claude Plugin Atlas

**https://ai.codesla.com** — Claude Code için eklentiler, skill paketleri, MCP sunucuları ve yardımcı araçlar; GitHub yıldızları ve resmî kurulum sayılarıyla sıralanır, düzenli olarak güncellenir. Ziyaretçi istediklerini seçer, **Claude'a ver** ile hazır kurulum talimatını kendi Claude'una yapıştırır. Türkçe ve İngilizce.

## Nasıl çalışır

| Parça | Görevi |
|---|---|
| `site/` | Statik site: `index.html` (arayüz, iki dil, sol menü + yüzeyli filtreler), `veri.json` (üretilen veri), `detay/NN.json` (ayrıntı panelinin tembel yüklenen bileşen listeleri), `fonts/` (Archivo, SIL OFL). GitHub Pages ile yayınlanır. |
| `toplayici/topla.py` | Herkese açık kaynaklardan veriyi toplar, küratörlükle birleştirir, `site/veri.json`'ı yazar. Yalnızca Python standart kütüphanesi. |
| `toplayici/kurasyon.json` | Elle yazılan veri: Türkçe açıklamalar, "ne zaman işe yarar" ve uyarı notları (TR/EN), öne çıkanlar sırası, dizin dışı projeler. |
| `guncelle.sh` | Veriyi yeniden toplar, depoya kaydeder ve siteyi yayınlar (`gh-pages` dalı). `--yalnizca-yayinla` ile veri toplamadan yalnızca yayınlar. |

Veri kaynakları: Anthropic'in herkese açık eklenti dizini (Claude Code'un kullandığı API; her eklentinin ayrıntı uç noktasından bileşenler, veri erişimi, uyumluluk, sınıflandırma ve lisans), Claude Code resmî pazar kurulum istatistikleri, GitHub GraphQL API. Ayrıntılar `toplayici/.onbellek/` altında önbelleklenir; sonraki çalıştırmada yalnızca değişen eklentiler yeniden çekilir. Bir kaynak alınamazsa betik hata verir ve yayındaki eski veri yerinde kalır.

## Güncelleme ve yayınlama

Güncelleme elle başlatılır:

```bash
./guncelle.sh
```

Betik `gh auth token` ile GitHub yıldızlarını alır, `site/veri.json`'ı yeniler, değişikliği `main` dalına kaydeder ve `site/` klasörünü `gh-pages` dalına yayınlar. GitHub Pages siteyi oradan `ai.codesla.com` adresinde sunar.

Arayüzün işlevsel tarifi: [`docs/arayuz-talimati.md`](docs/arayuz-talimati.md).

Yerelde önizleme:

```bash
python3 -m http.server 8790 --directory site
```

## Küratörlük

- Bir eklentiye Türkçe açıklama eklemek: `kurasyon.json` → `dizin` altında, eklentinin dizin kimliğiyle (`plugin_…`) `tr`, `c` (kategori) ve isteğe bağlı `ne`/`ne_en`, `uyari`/`uyari_en`.
- Öne çıkanlara almak: aynı kayda `o` (sıra numarası) ekleyin.
- Dizin dışı proje eklemek: `harici` listesine `repo`, `n`, `t`, `c`, `cmd` (ve isteğe bağlı `pre`, `req`, `tr`, `ne`…).

Bu site Anthropic ile bağlantılı değildir. Claude, Anthropic PBC'nin ticari markasıdır. Hazırlayan: [Codesla](https://codesla.com/).
