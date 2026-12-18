# Sektör 84: Etkinlik ve organizasyon

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| seating-capacity | 40 | Satır başına alan (m²) ve düzen tipi; isteğe bağlı kullanılamayan alan (boş hücre 0). Kişi başı norm istekte eşleme olarak verilir, gömülü yönetmelik tablosu yok. Kapasite = ⌊net alan / norm⌋, kesin kesirle; net alan normdan küçükse 0, net alan ≤ 0 ise girdi geçersiz. Düzen tipi birebir, harf duyarlı eşleşir; eşlemede olmayan tip geçersiz. Çıkış: net alan, uygulanan norm, kapasite. Kaynak: kullanım yükü (occupant load) tanımı, UFC 3-600-01 (atıf bellekten, doğrulanmadı). |

Çıktı resmî yangın, güvenlik ya da kapasite onayı değildir; yasal kapasiteyi yetkili makam belirler.

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 084-01 Bilet satış raporu | oku → [group-count, group-sum] → join → xlsx | ESIT |
| 084-02 Etkinlik yönetimi | oku → group-sum → filter (gt 12000) → xlsx | ESIT |
| 084-03 Bütçe sapması | oku ×2 → join → subtract → divide → xlsx | ESIT |
| 084-04 Oturma planı | oku → seating-capacity (uydurma normlar) → xlsx | ESIT |
| 084-05 Katılım oranı | oku → group-count → divide (/24 sabit) → xlsx | ESIT |
| 084-06 Tedarikçi çakışması | oku → schedule-conflict-check → xlsx | ESIT |
| 084-07 Kapı giriş yoğunluğu | oku → timestamp-to-shift → group-count → xlsx | ESIT |
| 084-08 Acil çıkış genişliği | oku → egress-width-calc (uydurma 6.4 mm/kişi, en az 800) → xlsx | ESIT |
| 084-09 Sponsor gelir dağılımı | oku → group-sum → divide (/80000 sabit) → xlsx | ESIT |
| 084-10 Yaka kartı listesi | oku ×2 → join → sort (ad, kod; metin) → xlsx | ESIT |

Sapma ve veri notları:
- 084-01: group-count yalnız anahtar ve sayı sütununu bıraktığı için arkasına group-sum bağlanamıyor; iki dal ve join eklendi.
- 084-03: gerçekleşeni olmayan ve bütçesi olmayan kalem join'de düşüyor. Tam yarıda eksi değer sıfırdan uzağa yuvarlanıyor (−0.12345 → −0.1235).
- 084-05: payda sabit 24; aynı kişinin iki girişi iki kez sayılıyor (tekilleştirme yok).
- 084-07: tam 00:00 önceki günün gece vardiyasına yazıldı (vardiya günü = başladığı gün).
- 084-09: tam yarı yukarı yuvarlamadan payların toplamı 1.0001.
- 084-10: sıralama Unicode kod noktası sırasında; Ç, Ö, İ, Ş ile başlayan adlar ASCII adlardan sonra geliyor. Katılımcısı olmayan ve tip tablosunda olmayan satırlar join'de düşüyor.
- Normlar ve çıkış katsayıları uydurma ya da ders kitabı yaklaşığıdır; yönetmelik değeri değildir. Veriler uydurma; çıktılar resmî onay, fatura ya da ticari karar değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 084-04 | SL-13 düzen "sınıf" → "Sınıf" (eşlemede yok) | kapasite (seating-capacity) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- seating-capacity kaynağı bellekten, doğrulanmadı; normlar her istekte verilmeli; çıkış kapasitesiyle üst sınır kapsam dışı. "Sınıf"/"sınıf" farklı sayılıyor (kırpma ve harf katlaması yok).
- KUDÜS baştaki sıfırları da "en kısa ondalık biçim" kapsamında okudu (01.40 → 1.4); usta onaylamazsa o vektör çıkarılmalı.
- group-count → group-sum bağlanamıyor (084-01); join sessiz düşürme (084-03, 084-10); group-count tekilleştirmiyor.
- timestamp-to-shift'te tam 00:00 anının hangi güne yazılacağı sözleşmede açık değil.
- sort-rows Türkçe harf sırası yok (kod noktası sırası); tarih ve saat türü yok; table-xlsx-write sayı hücresi normalizasyonu tanımsız.
- İki aşamalı yuvarlama ve payların toplamının 1'den sapması (084-09).
