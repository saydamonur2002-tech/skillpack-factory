# Sektör 36: Su ürünleri

Tarih: 2026-12-15. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15: "imzasız üret, ben halledecem").

## Yeni beceriler (0.1.0, hakem PASS, paket kurulumu başarılı, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| do-saturation | 40 | Benson ve Krause (1984), USGS biçimi: C0, tuzluluk ve basınç düzeltmesi; decimal prec 50, 16 adımlık sabit sıra; t 0–40, S 0–40, P 0.5–1.1 atm; do_saturation_mgl, saturation_pct |
| fish-feeding-table | 40 | Biyokütle = N × W / 1000, yem = biyokütle × oran / 100, kesin Fraction; oran tablosu ikinci girdi (feeding_table), yarı açık bantlar, eşleşmeyen ya da çakışan bant geçersiz; gömülü tablo yok |
| specific-growth-rate | 39 | SGR = 100 × (ln Wf − ln Wi) / t, decimal prec 50; eksi SGR geçerli; sgr |

Katalogda bu sektöre yeni beceri olarak yazılan days-to-target-weight ve unionized-ammonia hiçbir app'te kullanılmadığı için üretilmedi.

Kilitten önce düzeltilen sözleşme çelişkisi: specific-growth-rate Örnek 2'de Wf "2.718281828" 9 kesir basamaklıydı, sözleşmenin kendi deseni en çok 8'e izin veriyor. BABİL bildirdi, Tasarım rolü "2.71828182" yaptı ve ara değerleri yeniden hesapladı (çıktı yine 100.00), KUDÜS vektörü güncelledi. Kilit ondan sonra atıldı.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

036-01 biyokütle ve günlük yem, 036-02 su kalitesi izleme, 036-03 balık çiftliği yönetimi, 036-04 çözünmüş oksijen doygunluğu, 036-05 akuaponik hesaplayıcı,
036-06 akvaryum stoklama, 036-07 balık ölüm analizi, 036-08 kafes balıkçılığı izleme, 036-09 kilogram maliyeti, 036-10 balık büyüme modeli.

Taramadan sapma: beceri sırası aynı. 036-07 ve 036-09'da table-join olmadığı için başlangıç adedi ve hasat kg'ı her satırda yazılıp gruplama anahtarına konuldu (aynı havuzda aynı yazım şartı plan açıklamasında).

## Bozuk veri durdurma

- 036-01 ortalama ağırlık 0 → `yem`.
- 036-04 basınç 2.0 atm → `doygunluk`.
- 036-10 gün 0 → `sgr`.

Kalite kapısı GECTI (runs/036-kapi).

## Açık noktalar (usta kararı)

- do-saturation ve specific-growth-rate'te ln/exp yüzünden tam yarı kurulamıyor; half_up ile half_even bu testlerle ayırt edilemiyor (fish-feeding-table ayırıyor).
- Benson–Krause katsayıları ve USGS biçimi ağsız ortamda belgelerle yeniden karşılaştırılamadı; kaba denetim 20 °C'de 9.09, 0 °C'de 14.62 mg/L.
- table-column-stats tek ölçümlü grupta stdev'i boş bırakıyor; table-xlsx-write number_columns'ta boş hücre sayılamıyor (036-02'de stdev metin sütunu bırakıldı).
- table-group-sum anahtarı metin olarak karşılaştırıyor: 6000 ile 6000.0 ayrı grup olur (036-07, 036-09).
- table-threshold-flag yuvarlanmış metne bakar (036-06'da 1.0021 → 1.00 → ok).
- Kullanılmayan katalog becerileri (days-to-target-weight, unionized-ammonia) gerekirse ileride.
- Bütün havuz, balık, su kalitesi, bant ve maliyet verileri uydurma örnektir; yem kataloğu ya da tür kılavuzu tablosu kullanılmadı.
