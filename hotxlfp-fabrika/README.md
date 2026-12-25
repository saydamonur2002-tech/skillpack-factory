# hotxlfp-fabrika: hotxlfp işlevleri, değiştirilmemiş dağıtımdan

Durum (25 Aralık 2026): yalnız `hotxlfp-abs` 1.0.0 üretildi ve sınandı. Öteki işlevlere geçilmedi; neden aşağıda.

Kaynak: https://github.com/aidhound/hotxlfp commit `02e56ff60a852ea0a3e984255b8a8b139478a1cd` (etiket 1.1.5), MIT.
Hesap kodu yayımlanmış `hotxlfp-1.1.5-py3-none-any.whl` dağıtımından çalışır; içindeki `hotxlfp/` dizini commit ağacıyla
bayt bayt aynıdır. Paketlerde hesap kodu kopyası yoktur, kaynak satırı çıkarılmadı ya da eklenmedi.

Fabrika ana daldandır (commit `51de297084385f06539ac3acdff49ad9db761a39`): `chain/fabrika/{uret.py,hat.py,tablo.py,sema.py,ROLLER.md}`,
`chain/skillchain/{__init__.py,sozlesme.py}`, `chain/sarmalayici/ana.py`, `chain/catalog/sales-csv-read-0.1.1.zip` bu klasöre
bayt bayt aynı kopyalandı (fabrika yollarını kendi konumundan çözer). Runner ana daldaki `chain/skillchain/runner.py`.

| Yol | İçerik |
| --- | --- |
| `bagimlilik/` | Çalışma zamanı bağımlılıklarının tek yeri: `hotxlfp` 1.1.5, `ply` 3.11, `python-dateutil` 2.9.0.post0, `six` 1.17.0 (sürüm ve özetler kaynağın `uv.lock` dosyasındakilerle aynı) ve sarmalayıcının yedi eski arşivi; `SHA256SUMS`, `requirements.txt`, ağsız kurulum betiği `ortam.sh`. |
| `kaynak/hotxlfp/` | Sabit commit'ten kaynak kanıtı baytları. |
| `chain/fabrika/beceriler/hotxlfp-abs/` | Tanım dosyaları (`tanim.py`, `perform.py`, `sozlesme.md`). |
| `chain/fabrika/lisanslar/` | Dört dağıtımın lisans metinleri, her biri kendi dağıtım dosyasından (ply'da ayrı lisans dosyası yok: kaynak arşivinin `README.md` dosyası). |
| `chain/fabrika/kayit/hotxlfp-abs/` | Kilit ve hüküm. |
| `chain/catalog/hotxlfp-abs-1.0.0.zip` | Üretilen arşiv, 135 127 bayt, SHA-256 `298b59bdeca171eb0a7169c1d4d68b875d5414ea4dba525ece3fdd6b5b08a8ea`. |
| `kosu.py` | Runner sürücüsü (eski `grist/kosu.py`, katalog varsayılanı değişti). |
| `kanit/` | Ham kaynak kıyası, hakem ve Runner çıktıları. |

## Sonuç

- Kaynak kıyası (ayrı süreç, commit çıkarımı): `ABS(1)` → 1, `ABS(-1)` → 1; kaynak testi `tests/test_mathtrig.py::test_abs` ile aynı.
- Hakem PASS 5/5, pytest 5 geçti. Runner iki koşu 6/6, çıkış kodları beklenenle ve yanıtlar doğrudan çağrıyla aynı, iki koşu bayt bayt aynı.
- `uret.py --denetle`: arşiv yeniden kuruldu, aynı.
- Boyut: dört yeni bağımlılık 337 082 bayt; `bagimlilik/` toplamı 966 535 bayt.

## Standarda uymayanlar (ABS'de durma nedeni)

1. `SOURCE.md` içinde "Yeniden çalıştırma: … (pypdf kurulu ortamda)" yazıyor (`uret.py` sabiti); §7.1'in istediği yeniden
   çalıştırma komutu için yanlış ortam. Doğrusu aynı dosyanın son paragrafında.
2. Künyede `implementation.kind` `upstream_adapted` (`uret.py` sabiti); çalışan kod değiştirilmemiş dağıtım olduğu için §3'e göre `upstream_direct` olmalıydı.
3. `python-dateutil` için `declared_expression` `BSD-3-Clause` yazıldı; dağıtımın bildirimi çift lisanstır (fabrika iki alan için tek değer alır). Seçilen dal ve gerekçe `SOURCE.md` içinde.
4. Künye Python `3.12.14` der (`sales-csv-read` künyesinden); koşular bu ortamdaki 3.12.3 ile yapıldı.
5. Kaynak kanıtı yalnız `mathtrig.py` ve test dosyasıdır; `ABS`'nin çağırdığı `utils.py`, `error.py` ve yardımcılar kanıt olarak kopyalanmadı (dağıtımın içindeler).
6. Fabrikanın hakemi §8.1 dış denetim raporunu ve Agent Skills referans doğrulamasını üretmez; imza ve usta onayı yok (`usta_onayi` `pending`).

## Yeniden çalıştırma

```sh
uv venv --python python3.12 /home/py312hx && sh bagimlilik/ortam.sh /home/py312hx/bin/python   # işçi ortamı, ağsız
cd chain && python fabrika/hat.py hakem hotxlfp-abs      # hakem ortamı: işçi ortamı + künyedeki pytest ve bağımlılıkları
python kosu.py hotxlfp-abs 1.0.0 --isci /home/py312hx/bin/python                               # Runner, kök kullanıcıyla
```
