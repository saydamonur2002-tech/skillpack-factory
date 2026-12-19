# Sektör 16: Elektrik dağıtımı

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| tiered-rate-apply | 40 | Kademe tablosu istekte (birikimli üst sınır, son kademe sınırsız); alt sınır hariç, üst dahil; kesin kesir, tek half_up |
| reliability-saidi-saifi | 36 | SAIDI = Σ(Ni·ri)/NT, SAIFI = ΣNi/NT, CAIDI kesin S/C'den; satırsız tabloda CAIDI boş; Ni > NT geçersiz |
| voltage-drop-calc | 40 | ΔU = k·I·L·cosφ/(κ·S), k = 2 ya da √3; reaktans yok sayılır; yüzde 50 basamaklı ΔU'dan |
| table-column-stats | 35 | count, min, max, mean, örneklem stdev; isteğe bağlı grup; n = 1 iken stdev boş |
| cable-ampacity-select | 40 | Taşıma tablosu istekte (gömülü IEC/NEC yok); Iz = It·Πk ≥ Ib olan en küçük kesit; yetmezse boş hücre |
| short-circuit-current | 35 | Sonsuz şebeke: In = S·1000/(√3·U), Ik = In·100/uk adım sırasıyla; kA, Ik/1000'den ayrı yuvarlanır |

Hakemde FAIL yok. Testteki `decimals: 2.0` vektörü (JCS'de 2 olur) bu sektörde baştan yazılmadı; yalnız not olarak duruyor.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

016-01 kademeli tarife, 016-02 kayıp-kaçak, 016-03 SAIDI/SAIFI, 016-04 trafo yüklenme, 016-05 gerilim düşümü,
016-06 sayaç tutarlılığı, 016-07 akıllı sayaç, 016-08 kablo kesiti, 016-09 kısa devre, 016-10 trafo izleme.

Taramadan sapma: 016-04 ve 016-06'da iki girdi için ikinci csv-table-read. 016-01'deki table-column-round aynı basamakla kaldı (değer değiştirmez).

## Bozuk veri durdurma

- 016-03 etkilenen abone toplam aboneden büyük → `gosterge`.
- 016-05 güç faktörü 1.2 → `dusum`.
- 016-09 uk = 0 → `hesapla`.

Kalite kapısı GECTI: 016-03, 016-08, 016-09.

## Açık noktalar

- Kademe fiyatları (016-01), kablo taşıma tablosu (016-08), eşikler (016-05 %3, 016-10 85 °C, 016-06 0.98–1.02) örnek değerdir; gerçek tarife ve tablolar kullanıcıdan gelmeli.
- voltage-drop-calc ve short-circuit-current basitleştirmedir (reaktans, şebeke ve kablo empedansı, c ve KT yok); IEC 60909 / 60364 hesabının yerini tutmaz.
- table-column-stats ve cable-ampacity-select min/max ve kesitte baştaki sıfırları atıyor (`007.50` → `7.5`); sözleşme yalnız sondaki sıfırları anıyordu, iki taraf aynı yorumu yaptı. Sözleşmeye açık cümle eklenmeli.
- short-circuit-current son yuvarlamayı 100 basamaklı bağlamda yapıyor; sözleşmedeki `quantize` bağlamı belirtilmemişti.
- EIA, EIA-861 ve NIST bölüm kaynakları ağsız doğrulanamadı.
- 016-08'deki boş hücrelerin xlsx'te metin olarak yazılması table-xlsx-write sözleşmesinde açık değil.
