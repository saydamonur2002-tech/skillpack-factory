# grist: Grist hesap işlevleri için Skillpack üretimi (Standart v3.0.0)

Kaynak: https://github.com/gristlabs/grist-core commit `feea36f89ac0a73d72fe7e2e952f8122e7408fc6`, `sandbox/grist/functions/`.
Bir işlev = bir paket. Hesap kodu kaynak dosyalardan değiştirilmeden alınır; paketlerde başka hesap kodu yoktur.

| Yol | İçerik |
| --- | --- |
| `kaynak.json`, `kaynak.py`, `kaynak/` | Sabit kaynak baytları ve bunları GitHub ile PyPI'dan yeniden alıp karşılaştıran betik. |
| `bagimlilik/` | Çalışma zamanı bağımlılıklarının tek yeri: fastjsonschema 2.22.3 ve rfc8785 0.1.4 arşivleri, lisansları, `SHA256SUMS`, ağsız kurulum betiği. Paketlerde kopyası yoktur (künyede `path: null`). |
| `paketler/grist-sum/` | Elle yazılan paket girdileri; vektör girdileri `ornekler.json`, beklenenler `oracle.py` ile. |
| `hepsi.py`, `sablon/` | Öteki işlevlerin paket girdilerini üretir: statik çözümleme, kaynak örnekleri, gerçek sembol çağrısı. |
| `dokum.jsonl` | Her işlevin durumu: paket, örneksiz ya da paketlenemez (nedeniyle). |
| `uret.py` | Deterministik ZIP üreticisi (§9.1). |
| `kosu.py`, `ozet.py` | Paketi depodaki Runner'dan (değiştirilmeden) çağırır; ham çıktıyı özetler. |
| `denetle.py` | SP01–SP08 öz denetimi. Bağımsız doğrulayıcı değildir. |
| `catalog/` | Üretilen arşivler. `chain/catalog` değiştirilmedi. |
| `kanit/` | Ham koşu çıktıları: `runner-1.txt`, `runner-2.txt`, `pytest.txt`, `denetim.txt`, `boyut.txt`. |

## Bilinen noktalar

1. **Gerçek modül içe aktarılmıyor.** `functions.math` içe aktarıldığında 30 Grist modülü ve yedi kitaplık yüklenir;
   `chardet` 5.1.0 LGPL'dir (§4.4 listesinde yok). `tool/main.py` değişmemiş dosyalardan yalnız adı verilen üst düzey
   tanımları yürütür. Standart bu yükleme biçimini tanımlamıyor; künyede `upstream_direct` yazıldı.
2. **Şemalar örneklerden türetildi.** Üretilen paketlerde kabul edilen türler, kaynak örneklerinde görülen türlerdir.
3. **`gecersiz-*` ve `sinir-*` vektörleri kaynaktan gelmez**; §5.2 ve §7.2 gereği sözleşmeden türetildi (köken alanında yazılı).
4. **İşçi ortamı** `bagimlilik/ortam.sh` ile yalnız bu klasörden, ağsız ve özet denetimli kurulur.

## Yeniden çalıştırma

```sh
python3 kaynak.py                                                      # kaynak baytları = GitHub ve PyPI
python3 hepsi.py --grist <sandbox/grist> --python <kaynak ortamı> --karsilastir
python3 oracle.py grist-sum --grist <sandbox/grist> --python <kaynak ortamı> --karsilastir
python3 uret.py <ad>
sh bagimlilik/ortam.sh <işçi python>
python kosu.py <ad> <sürüm> --isci <işçi python>
python denetle.py <ad> <sürüm> --isci <işçi python> --test <pytest'li python> --agentskills <komut> --grist <sandbox/grist> --kaynak-python <kaynak ortamı> --onbellek <dizin>
```
