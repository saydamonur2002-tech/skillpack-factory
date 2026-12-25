# grist: Grist hesap işlevleri için Skillpack üretimi (Standart v3.0.0)

Kaynak: https://github.com/gristlabs/grist-core commit `feea36f89ac0a73d72fe7e2e952f8122e7408fc6`, `sandbox/grist/functions/`.
Durum: yalnız `grist-sum` 1.0.0 üretildi. Aşağıdaki iki açık nokta nedeniyle öteki işlevlere geçilmedi.

| Yol | İçerik |
| --- | --- |
| `kaynak.json`, `kaynak.py`, `kaynak/` | Sabit kaynak baytları (Grist dosyaları, iki PyPI arşivi) ve bunları bağımsız yerden alıp karşılaştıran betik. |
| `paketler/grist-sum/` | Paketin elle yazılan dosyaları, künye taslağı, vektör girdileri (`ornekler.json`). |
| `oracle.py` | Beklenen değerleri commit'teki gerçek `functions.math.SUM` çağrısından alır (§7.1). |
| `uret.py` | Deterministik ZIP üreticisi (§9.1). |
| `kosu.py` | Paketi depodaki Runner'dan (değiştirilmeden) çağırır. |
| `denetle.py` | SP01–SP08 öz denetimi. Bağımsız doğrulayıcı değildir. |
| `catalog/` | Üretilen arşiv. `chain/catalog` değiştirilmedi. |
| `kanit/` | Ham koşu çıktıları. |

## Açık noktalar

1. **Runner, paketin içindeki bağımlılık arşivini saymıyor.** Runner `runtime` kapsamındaki her bağımlılığın işçi ortamında
   kurulu olmasını ister (`Environment.check`). `fastjsonschema` kurulu olmayan ortamda yanıt `RUNNER_UNAVAILABLE`, işçi
   açılmaz (`kanit/grist-sum.runner-ortam-kurulumsuz-*.txt`). İki arşiv paketin `vendor/` dizininden ağsız kurulunca bütün
   çağrılar geçer (`kanit/grist-sum.runner-vendor-kurulu-*.txt`). Paket doğrudan çağrıda kurulum istemez.
2. **Gerçek modül içe aktarılamıyor.** `functions.math` içe aktarıldığında 30 Grist modülü ve yedi kitaplık yüklenir;
   bunlardan `chardet` 5.1.0 LGPL'dir (§4.4 listesinde yok). `tool/main.py` bu yüzden değişmemiş dosyalardan yalnız adı
   verilen beş işlev tanımını yürütür. Standart bu yükleme biçimini tanımlamıyor; künyede `upstream_direct` yazıldı.

## Yeniden çalıştırma

```sh
python3 kaynak.py                                  # kaynak baytlarını GitHub ve PyPI ile karşılaştırır
python3 oracle.py grist-sum --grist <sandbox/grist> --python <kaynak ortamı> --karsilastir
python3 uret.py grist-sum
python kosu.py grist-sum 1.0.0 --isci <işçi python>
python denetle.py grist-sum 1.0.0 --isci <işçi python> --test <pytest'li python> --agentskills <komut> --grist <sandbox/grist> --kaynak-python <kaynak ortamı>
```
