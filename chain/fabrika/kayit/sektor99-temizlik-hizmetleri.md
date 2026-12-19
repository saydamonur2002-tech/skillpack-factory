# Sektör 99: Temizlik hizmetleri

- Tarih: 2026-12-19
- Dal: katalog-100-sektor
- Roller: zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı. Yeni beceri yok; Tasarım, KUDÜS, BABİL ve hakem bu sektörde çalışmadı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler

Yok. Bütün zincirler katalogdaki becerilerle kuruldu.

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 099-01 m² bazlı adam-saat planı | oku → divide (alan / verim, 2 basamak) → group-sum [bina] → xlsx | ESIT |
| 099-02 Personel rota planı | oku → route-nearest-neighbor (başlangıç DP-1, dönüşlü, 2 basamak) → xlsx | ESIT |
| 099-03 Kalite denetim formu | oku → column-stats [alan] (2 basamak) → threshold (ortalama, alt 80) → xlsx | ESIT |
| 099-04 Temizlik maliyet teklifi | oku → multiply (m² × birim fiyat, 2 basamak) → group-sum [is] → xlsx | ESIT |
| 099-05 Denetim puanı | oku → group-sum [alan] → divide (4 basamak) → threshold (alt 0.8) → xlsx | ESIT |
| 099-06 Malzeme stok takibi | oku → group-sum [malzeme] (çıkışlar eksi) → threshold (alt 20) → xlsx | ESIT |
| 099-07 Ev temizliği rezervasyon | oku → schedule-conflict-check [ekip] → xlsx | ESIT |
| 099-08 Müşteri şikâyet oranı | oku ×2 → (group-count ∥ group-count) → join [sube] → divide (2 basamak) → xlsx | ESIT |
| 099-09 Ekipman bakım takvimi | oku → date-add-days → filter (date, le 2026-12-18) → sort (text) → xlsx | ESIT |
| 099-10 Periyodik iş takvimi | oku → date-add-days → sort (text) → xlsx | ESIT |

Sapma ve veri notları:
- 099-08: iş ve şikâyet ayrı CSV; iki okuma, iki group-count ve join eklendi. Hiç şikâyeti olmayan şube (SB-3) iç birleşimde düşüyor, 0 oran görünmüyor.
- 099-03: tek denetimli alanın stdev hücresi boş, xlsx'te metin sütunu.
- 099-06: kritik seviye bütün malzemeler için tek uydurma sabit.
- 099-09 ve 099-10: table-sort-rows'ta tarih türü yok, ISO tarih metin olarak sıralandı; table-filter-rows'un kendi tarih türü kullanıldı. Uydurma bugün 2026-12-18.
- Veriler uydurma. Çıktılar resmî fiyat teklifi, iş sözleşmesi, hijyen sertifikası, iş güvenliği değerlendirmesi ya da müşteri taahhüdü değildir.

## Bozuk veri durdurma

Bozuk dosyalar `--input ad=@dosya` ile verildi.

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 099-02 | NK-3 y 8 → x8 | rota (route-nearest-neighbor) |
| 099-06 | MS-22 miktar 30.0 → 30..0 | topla (table-group-sum) |
| 099-09 | EK-13 aralık 7 → yedi | tarih (date-add-days) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- Join sessiz düşürme 099-08'de en iyi değeri (0 şikâyet) gizliyor; dış birleşim yok.
- table-threshold-flag yuvarlanmış metinle karşılaştırıyor; kesin değer eşiğin altında olup yuvarlanınca eşiğe çıkan durum tanımsız.
- table-sort-rows'ta tarih türü yok; table-filter-rows'ta var. İki beceri arasında tür kümesi tutarsız.
- table-xlsx-write sayı hücresinde sondaki sıfırlar tanımsız; tek değerli grupta boş stdev sayı sütunuyla uyuşmuyor.
