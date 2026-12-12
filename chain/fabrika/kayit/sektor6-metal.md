# Sektör 6: Metal işleme (CNC)

Tarih: 2026-12-12. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı toplu, en sonda.

## Yeni beceriler (hepsi 0.1.0, ilk hakem koşusunda PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| cnc-cutting-time | 40 | t = L/(f·n) ya da L/vf, kesin kesir |
| taylor-tool-life | 39 | V·T^n = C; Decimal prec 50, ln/exp yolu sözleşmede bağlayıcı |
| thread-dimensions | 37 | ISO 68-1 temel profil; √3 katsayıları 30 basamak sabit |
| iso286-fit-limits | 33 | H, h, g, f, k; IT5–IT11; 3 < N ≤ 500 mm; formülden hesaplanan sabit tablo |
| stock-weight-calc | 40 | round_bar, square_bar, rect_bar, round_tube, plate; π 20 basamak |
| bend-allowance | 40 | BA = A·π/180·(R + K·T); flanşlar teğetten kenara düz boy |
| weld-metal-consumption | 39 | fillet (S = a²) ya da area; tel = yığılan·100/η |

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

006-01 kesme süresi, 006-02 teklif, 006-03 ham ağırlık, 006-04 diş ölçüleri, 006-05 ISO 286 uygunluk,
006-06 takım ömrü, 006-07 sac açınım, 006-08 makine saat ücreti, 006-09 CMM sapma, 006-10 kaynak teli.

Taramadan sapma: 006-05 ve 006-09'da table-threshold-flag yalnız sabit eşik aldığı için table-column-subtract ile fark sütunu çıkarılıp 0 eşikle iki yönlü işaretlendi. Tek birleşik durum sütunu yok.

## Bozuk veri durdurma

- 006-07 açı 190 → `acinim` adımında durdu.
- 006-10 verim 0 → `sarfiyat` adımında durdu.
- 006-05 sınıf h12 (kapsam dışı) → `tolerans` adımında durdu.

Kalite kapısı GECTI: 006-05, 006-09, 006-06.

## Açık noktalar (usta kararı gerekir)

- **iso286-fit-limits doğrulanmadı.** Tablo yayımlanmış formüllerden düz half_up ile hesaplandı. Tasarım ajanının bellekteki ISO 286 değerleriyle (doğrulanmamış) karşılaştırmasında 120 hücrenin 35'i farklı, en çok 11 µm (örn. 10–18 mm IT7: 17 / 18). Resmi tablo başka bir yuvarlama kuralı kullanıyor. Lisanslı ISO 286-2 ile karşılaştırılmadan gerçek uygunluk kararında kullanılmamalı.
- Kaynak atıfları (TC 9-524, FAA-H-8083-31, TM 9-237, FED-STD-H28/21, Taylor 1907) ağsız ortamda bellekten yazıldı; sayfa yerleri doğrulanmadı.
- table-threshold-flag için sütundan eşik alan sürüm ya da iki işareti birleştiren beceri ihtiyacı.
- taylor-tool-life: tam yarı durumunda yuvarlama 50 basamaklı ara değere bağlı; bir vektörün kehaneti "sozlesme" olarak işaretli.
- Boş sozlesme.md: csv-table-read, table-group-sum, table-column-multiply, table-xlsx-write (zincir ajanları tanim.py GOVDE'den okudu).
