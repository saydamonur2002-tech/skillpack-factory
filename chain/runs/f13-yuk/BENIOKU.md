# F13 yük, kapasite ve maliyet ölçümü (PAT-63, 15 Aralık 2026)

Makine: Linux x86_64, 4 vCPU (Intel Xeon 2.30 GHz), 16 GB bellek, takas yok, cgroup v1, kök kullanıcı.
Kod: main `a82948f`. İşçi Python 3.12.3, `requirements-runtime.txt`'teki 8 sabit sürüm (`--require-hashes`), doktor 9/9 TAMAM.
Kod değiştirilmedi. Her sayı bu dizindeki koşu kayıtlarından okunur.

## 1. Örnek iş başına kaynak (`sirali/`, `sirali-is-basi.json`)

`demo/demo.py calistir --hepsi` arka arkaya 20 kez koşuldu. Ağ isteyen `github-satis` her turda ATLANDI (ağ ve anahtar verilmedi).
Sonuç: 60/60 koşu beklenenle eşleşti, her senaryoda tek XLSX özeti.

| Ölçü (20 koşu, orta değer; en az–en çok) | aylik-satis | erp-disa-aktarim | virgullu-ondalik (beklenen durma) |
| --- | --- | --- | --- |
| Eşleşen | 20/20 | 20/20 | 20/20 |
| İşçi (beceri çağrısı) | 3 | 4 | 2 |
| Duvar süresi | 1 107 ms (977–1 172) | 1 398 ms (1 301–1 458) | 719 ms (648–775) |
| İşçi CPU (hepsi toplam) | 505 ms (449–531) | 630 ms (587–662) | 260 ms (232–280) |
| İşçi en yüksek bellek | 36,7 MB | 36,7 MB | 20,5 MB |
| Yürütücü CPU | 168 ms (153–189) | 187 ms (175–204) | 157 ms (144–169) |
| Yürütücü en yüksek bellek | 27,4 MB | 27,6 MB | 27,6 MB |
| Çıktı (XLSX + toplamlar) | 5 761 B | 5 659 B | 0 B |
| Koşu dizini diskte (kayıt ve raporlarla) | 18 672 B | 21 149 B | 11 876 B |
| Dış çağrı | 0 | 0 | 0 |
| XLSX özeti | `bc9bdcf2…` | `9fbba4fc…` | yazılmadı |

API ya da model tokenı: 0. Sistemde model yok (modelsiz değişken). Dış servis maliyeti: 0; ücretli çağrı yok.

## 2. Sunucu 30 dakika sürekli yük altında (`sunucu-30dk/`)

`skillchain.sunucu calistir` varsayılan ayarlarla (2 işçi, kuyruk 8, kişi başı 4) yalnız geri döngü adresinde çalıştı.
`araclar/yuk.py` tek anahtarla her an 4 koşuyu açık tuttu (kişi başı sınır), `satis-aylik-xlsx` işini 1 802 saniye boyunca istedi
ve her dakika sunucu sürecinin belleğini ve veri dizininin boyutunu yazdı.

| Ölçü | Değer |
| --- | --- |
| Biten koşu | 3 738, hepsi `tamamlandi`; başarısız ve iptal 0 |
| Reddedilen istek (429 vb.) | 0 |
| Çıktı özeti | 3 738 koşunun hepsinde tek: XLSX `bc9bdcf2…`, toplamlar `66e924a7…` |
| Hız | 124,5 koşu/dk (2 işçiyle; 4 çekirdek) |
| İstekten bitişe süre | orta 1 860 ms (978–2 217); kuyrukta bekleme dahil |
| Sunucu belleği (RSS) | 28,9 MB → 135,2 MB; doğrusal, her biten koşu başına ~28,5 KB |
| Veri dizini | 0 → 54 125 231 B, 11 214 dosya; koşu başına ~14,5 KB, 3 dosya |

Belleğin neden büyüdüğü: `Sunucu.kosular` sözlüğü biten koşuları ve koşu kayıtlarını hiç silmiyor (`skillchain/sunucu.py`).
Veri dizinini temizleyen ya da eskiten bir adım da yok.

## 3. İş başı ve aylık varsayım tablosu (bu makine, ölçümden)

Aylık = 30 gün. "Tam yük" 30 dakikada ölçülen hızın kesintisiz sürmesi demektir; 24 saat ölçülmedi, aşağıdaki gün ve ay sayıları
30 dakikalık doğrusal eğilimin uzatılmasıdır.

| Yük | Koşu/gün | Disk/gün | Sunucu bellek artışı/gün | 16 GB belleğin dolması |
| --- | --- | --- | --- | --- |
| Tam yük (124,5/dk) | ~179 000 | ~2,6 GB | ~4,9 GB | ~3 gün |
| 10 000 koşu/gün | 10 000 | ~145 MB | ~285 MB | ~56 gün |
| 1 000 koşu/gün | 1 000 | ~14,5 MB | ~28,5 MB | ~1,5 yıl |

Para maliyeti: ücretli API yok; tek gider makinenin kendisi. Makinenin saat ücreti bilinmediği için para yazılmadı.
Tam yükte bir koşu, bu makinenin bir saatinin yaklaşık 1/7 470'idir.

## 4. 24/7 varsayımı (kabul kapısı)

Ölçüm şunu gösterdi: doğruluk ve hız 30 dakika boyunca sabit kaldı (3 738/3 738, tek özet, 0 ret). Ama sunucu bu haliyle
gözetimsiz 24/7 çalışamaz:

1. Bellek her koşuyla büyüyor ve hiç geri verilmiyor; tam yükte bu makine ~3 günde dolar.
2. Veri dizini sınırsız büyüyor; saklama süresi ve silme adımı yok.
3. Sunucu yeniden başlarsa eski koşular API'de 404 döner; dosyaları diskte kalır (`../f13-isletim/yedek-geri-yukleme.txt`).

Ölçülmeyenler: 24 saatlik ya da daha uzun koşu, 2'den farklı işçi sayısı (CLI'de ayarı yok), cgroup v2, macOS ve Windows,
modelli değişken (sistemde model yok), `github-satis` (ağ ve anahtar verilmedi).

## Yeniden üretme

```
cd chain; PY=/home/py312/bin/python
for i in $(seq -w 1 20); do $PY demo/demo.py calistir --hepsi --cikti runs/f13-yuk/sirali/tur-$i; done
python3 -I runs/f13-yuk/araclar/topla.py runs/f13-yuk/sirali > runs/f13-yuk/sirali-is-basi.json
# sunucu ve yük: araclar/yuk.py'nin başındaki kullanım satırı; anahtar dosyası depo dışında tutulur
```
