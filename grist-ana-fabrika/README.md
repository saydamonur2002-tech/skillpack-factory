# grist-ana-fabrika: Grist SUM, ana daldaki fabrikayla

Fabrika: `chain/fabrika/uret.py` (üretici 0.2.0) ve `chain/fabrika/hat.py`, ana dal commit `51de297084385f06539ac3acdff49ad9db761a39`.
Fabrika `beceriler/`, `kayit/` ve `catalog/` yollarını kendi konumundan çözdüğü için, dosyaları bu klasöre bayt bayt aynı
kopyalandı (`chain/` altı); kodu değiştirilmedi. Elle doldurulan yalnız `chain/fabrika/beceriler/grist-sum/` içindeki
üç tanım dosyasıdır (`sozlesme.md`, `tanim.py`, `perform.py`).

| Yol | İçerik |
| --- | --- |
| `chain/fabrika/beceriler/grist-sum/` | Tanım dosyaları. `perform.py` içindeki Grist tanımları kaynak dosyalardan satır satır kopyadır. |
| `chain/fabrika/kayit/grist-sum/` | Fabrikanın kilit ve hüküm kayıtları. |
| `chain/catalog/grist-sum-2.0.0.zip` | Fabrikanın ürettiği paket. |
| `bagimlilik/` | Fabrikanın künyeye yazdığı yedi çalışma zamanı bağımlılığının arşivleri, `SHA256SUMS`, ağsız kurulum betiği. |
| `kanit/` | Ham fabrika ve Runner çıktıları. |

Fabrikanın bu iş için değiştirilmeden yapamadıkları (ham ayrıntı raporda):

1. `NOTICE` "Pakette üçüncü taraf malzeme yok" yazıyor; pakette Apache-2.0 lisanslı Grist dosyaları var (`uret.py` satır 48-50, `NOTICE` sabiti).
2. `license.components` içinde Grist için kayıt yok (`uret.py` yalnız `EK_BAGIMLILIK` için bileşen ekliyor, satır 191-203).
3. `SOURCE.md` her kaynaklı beceriye "aynı commit'ten dağıtılan wheel çalışma zamanı bağımlılığı olarak kurulur" ve
   "(pypdf kurulu ortamda)" yazıyor (`uret.py` satır 240 ve 244); Grist için ikisi de yanlış.
4. Sonuç yazılamıyorsa (sonlu değil ya da 2^53−1'den büyük tamsayı) sarmalayıcı hata izi yazıp çıkıyor
   (`sarmalayici/ana.py` `respond`, yakalanmıyor).
