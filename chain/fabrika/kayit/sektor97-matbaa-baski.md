# Sektör 97: Matbaa ve baskı

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| imposition-layout | 38 | Tutucu payı ayrı, öbür üç kenar tek margin; kesim payı her parçanın dört kenarına, boşluk iki parça arasına. Eksen başına adet ⌊(U + G)/(P + G)⌋, U < P ise 0, tam eşitlik sığar. Düz ve 90° denenir, eşitlikte düz. Sığmayan iş geçersiz değil: 0, 0, 0, düz, kullanım 0. Karışık yön ve tabakayı döndürme kapsam dışı. Beş çıkış sütunu sabit sırayla eklenir. Kaynak: temel geometri tanımı (standart kaynak yok). |
| ink-consumption | 40 | Tüketim (g) = alan_m² × kaplama × tiraj × katsayı × (1 + fire); area_unit m2 ya da cm2, fire isteğe bağlı (yoksa 0). Renkler toplanmaz, her renk ayrı satır. Katsayı kullanıcıdan, uydurma. Kaynak: alan ağırlıklı kütle tanımı (standart kaynak yok). |
| paper-weight-calc | 40 | Ağırlık (kg) = en × boy × gramaj × tabaka / 10⁹; birim kg sabit, birim alanı yok. Tabaka tam sayı değerli ondalık metin olabilir ("12000.0"). Kaynak: gramaj tanımı; kamu malı eşdeğer olarak ABD GPO kâğıt şartnamesi gösterildi (açılıp doğrulanmadı). |
| cmyk-convert | 40 | Tek dönüşüm görevi; source ve target (rgb, cmyk, hex) bu görevin parametresi, aynı biçim geçersiz. Renk yönetimsiz basit formül, ICC yok. RGB 0–255 tam sayı, CMYK yüzde 0–100 kesirli olabilir, HEX #RRGGBB (girdi harf duyarsız, çıktı büyük harf, kısa yazım geçersiz). decimals yalnız hedef cmyk iken var ve zorunlu; bu kural şemada oneOf ile yazılamadığı için beceri uygular. Gidiş-dönüş kaybı örnekle gösterildi (100,150,200 → 99,149,199). Kaynak: yaygın yayımlanmış formül (doğrulanmadı). |

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 097-01 Kâğıt ihtiyacı | oku → print-sheet-requirement → xlsx | ESIT |
| 097-02 Mürekkep tüketimi | oku → ink-consumption (m2, katsayı 1.4, fire 0.03) → xlsx | ESIT |
| 097-03 Tabaka yerleşimi | oku → imposition-layout (bleed 2, gutter 4, gripper 10, margin 6) → xlsx | ESIT |
| 097-04 Kâğıt ağırlık hesabı | oku → paper-weight-calc (3 basamak) → xlsx | ESIT |
| 097-05 Baskı maliyet teklifi | oku ×2 → join [kalem] → multiply (2 basamak) → group-sum [is] → xlsx | ESIT |
| 097-06 Makine kullanım oranı | oku → group-sum [makine] → divide (3 basamak) → xlsx | ESIT |
| 097-07 Sipariş teslim takvimi | oku → date-add-days (takvim günü) → sort (teslim tarihi, text) → xlsx | ESIT |
| 097-08 Barkod üretici | oku → gs1-check-digit (compute, GTIN-8) → xlsx | ESIT |
| 097-09 Renk dönüşümü | oku → cmyk-convert (rgb → cmyk, 1 basamak) → xlsx | ESIT |
| 097-10 Barkod kontrol hanesi | oku → gs1-check-digit (verify, GTIN-8) → xlsx | ESIT |

Sapma ve veri notları:
- 097-05: iki girdi olduğu için iki okuma adımı; fiyat tablosunda olmayan kalem (LK-9) iç birleşimde düşüyor ve toplama girmiyor.
- 097-08 ve 097-10: yalnız GTIN-8 kullanıldı; GTIN-12/13/14 kapının uzun sayı desenine takılıyor.
- 097-06: oran 1'in üstüne çıkabiliyor (MK-4 1.125); bir satırın paydası 0 ama grup paydası değil.
- 097-07: date-add-days takvim günü ekler, iş günü ya da tatil yok; ISO tarihler metin olarak sıralandı.
- Veriler uydurma. Çıktılar resmî fiyat teklifi, renk yönetimi (ICC) sonucu, prova onayı, sipariş taahhüdü ya da tedarikçi belgesi değildir.

## Bozuk veri durdurma

Bozuk dosyalar `--input ad=@dosya` ile verildi.

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 097-03 | IS-32 iş eni 60 → 0 | yerlestir (imposition-layout) |
| 097-04 | IS-42 tabaka 1 → 1.2 (tam sayı değil) | hesapla (paper-weight-calc) |
| 097-09 | RK-2 R 255 → 256 | cevir (cmyk-convert) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok (erken kapı ve son kapı).

## Açık noktalar (usta kararı)

- imposition-layout: 32 basamak sınırı yalnız yazılan sayılara uygulanıyor; yazılmayan yönün ara sayısı 10^33 olabilir (vektörle sınandı, PASS). Bu ayrım bilinçli mi, usta karar vermeli.
- cmyk-convert: decimals'ın yalnız cmyk hedefinde bulunması şemada ifade edilemedi; yalnız beceri denetliyor.
- Fire üst sınırı becerilerde tutarsız: ink-consumption ≤ 1, print-sheet-requirement < 1.
- table-xlsx-write sayı hücresinde "1500.0", "0.0000" gibi değerlerin kanonikleştirilip kanonikleştirilmediği tanımsız (önceki sektörlerle aynı açık).
- gs1-check-digit önek ya da tür anlamını denetlemiyor; yalnız uzunluk ve mod-10.
- Yuvarlanınca sıfıra inen pozitif sonuç (paper-weight-calc, ink-consumption) geçerli sayılıyor; sözleşme sessiz.
