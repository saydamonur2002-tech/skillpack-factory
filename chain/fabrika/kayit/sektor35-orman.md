# Sektör 35: Ormancılık

Tarih: 2026-12-15. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, paket kurulumu başarılı, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| tree-volume-huber | 40 | V = π/4 × (d/100)² × L; decimal prec 50, π 50 basamaklı literal; volume_m3 |
| tree-volume-table | 40 | V = a × d^b × h^c, exp(ln a + b ln d + c ln h); a, b, c metin parametre, gömülü katsayı yok; volume_m3 |
| basal-area | 39 | g = π/40000 × d², ağaç başına hektara katkı g/A; A sütun; basal_area_m2_ha |
| tree-height-calc | 39 | H = D × (tan α_top − tan α_base); sin/cos Maclaurin serisi, terim < 1E-60'ta durur; açılar −80…80; height_m |
| forest-carbon-stock | 40 | C = V × D × BEF × (1 + R) × CF, kesin Fraction; beş girdi de sütun; carbon_t |
| fire-weather-index | 40 | Van Wagner (1987) FWI sistemi: FFMC, DMC, DC, ISI, BUI, FWI; gün sırası satır sırası; Le ve Lf sütun (tablo gömülmez); başlangıç kodları parametre; kesin değer ertesi güne taşınır |

Katalogda bu sektöre yeni beceri olarak yazılan seedling-count hiçbir app'te kullanılmadığı için üretilmedi.

Not: KUDÜS'ün ilk koşusu kullanıcı isteğiyle durduruldu (araya sahte dönüt testi girdi); testler yeniden yazıldı, kilit ondan sonra atıldı. Sahte dönüt testi deponun kopyasında yapıldı, bu dala girmedi.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

035-01 tomruk hacmi, 035-02 hacim denklemiyle ağaç hacmi, 035-03 orman envanteri, 035-04 odun kömürü verimi, 035-05 ağaç boyu,
035-06 odun hacim dönüşümü, 035-07 karbon stoku, 035-08 yangın hava indeksi, 035-09 çap dağılımı, 035-10 yangın tespiti.

Taramadan sapma:
- 035-06: unit-convert'te gömülü birim listesi yok; birim tablosu istekte dm³ tabanıyla (m3, dm3, L, cm3) verildi. ft³ çarpanı 8 kesir basamağına sığmadığı için kullanılmadı.

## Bozuk veri durdurma

- 035-05 tepe açısı 90 → `boy`.
- 035-07 karbon oranı 1.5 → `karbon`.
- 035-08 nem %120 → `indeks`.

Kalite kapısı GECTI: 035-05, 035-07, 035-08.

## Açık noktalar (usta kararı)

- fire-weather-index ağsız ortamda Van Wagner (1987) ile karşılaştırılamadı; DMC yağış adımında 1987 biçimi bağlandı (sonraki programlardaki yaklaşıkla son basamakta fark olabilir). Gerçek istasyon verisiyle yayımlanmış bir örnek koşuya karşı sınama önerilir.
- tree-height-calc ve huber/basal-area'da π ya da tan yüzünden tam yarı oluşmuyor; half_up ile half_even bu becerilerin testleriyle ayırt edilemiyor (tree-volume-table ve karbon stoku ayırıyor).
- 035-03: zincir her ağacın yuvarlanmış katkısını topluyor; bu veride fark yok, çok ağaçlı alanlarda yuvarlama birikebilir.
- 035-06: ft³ ve benzeri kesin çarpanı uzun birimler 8 kesir basamağı sınırına takılıyor.
- Kullanılmayan katalog becerisi (seedling-count) gerekirse ileride.
- Bütün ağaç, tomruk, katsayı, yoğunluk, BEF, karbon oranı, gün uzunluğu ve hava verileri uydurma örnektir; IPCC, ulusal hacim ya da FWI tablosu kullanılmadı. Kaynaklar ağsız ortamda doğrulanamadı.
