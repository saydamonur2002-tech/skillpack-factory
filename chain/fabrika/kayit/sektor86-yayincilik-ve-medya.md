# Sektör 86: Yayıncılık ve medya

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| isbn-check | 39 | Her satıra sabit adlı dört sütun: isbn_status (istekteki geçerli/geçersiz etiketi), isbn_format ("10", "13" ya da boş), isbn13, isbn10. Kip yok; doğrulama ve çeviri her zaman birlikte. Yalnız tire ve boşluk atılır; X yalnız ISBN-10 son hanede, çıktıda büyük. Bozuk ya da kontrol hanesi tutmayan ISBN satır etiketiyle bildirilir, girdiyi geçersiz yapmaz. 979 önekli için isbn10 boş; normalize biçimler tiresiz (tire konumu kapsam dışı). Kaynak: ISO 2108, ISBN kullanıcı el kitabı (atıf bellekten, doğrulanmadı). |
| print-sheet-requirement | 40 | Tiraj, forma (yarım forma kabul), tabaka başı forma ve fire oranı satırdan okunur. net = ⌈tiraj×forma/tabaka başı⌉, toplam = ⌈net×(1+fire)⌉ (ek fire), fire tabakası = toplam − net. Kesin kesir. Kaynak: genel matbaacılık tanımları (dış tablo yok). |
| readability-index | 40 | Yalnız Türkçe Ateşman: 198.825 − 40.175×(hece/kelime) − 2.610×(kelime/cümle), kesin kesir, half_up. Hece = sesli harf (â î û dahil). Kesme işaretli ve tireli kelime tek; kısaltma ve ondalık nokta cümle sınırı sayılır; birleşik işaret (U+0300–U+036F) girdiyi geçersiz yapar; kelimesiz metinde puan boş. Flesch kapsam dışı (İngilizce hece sayımı sözlüksüz belirlenimli değil). Kaynak: Ateşman 1997, Dil Dergisi (atıf bellekten, doğrulanmadı). |

Katalog metni isbn-check için "doğrular ve çevirir", readability-index için "Ateşman veya Flesch" diyor; §3 nedeniyle kip alanı konmadı.

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 086-01 Kademeli telif | oku → group-sum [kitap] → tiered-rate-apply (%8/%10/%12) → xlsx | ESIT |
| 086-02 ISBN kontrol hanesi | oku → isbn-check → xlsx | ESIT |
| 086-03 Baskı maliyeti | oku → print-sheet-requirement → multiply (×tabaka fiyatı) → group-sum [matbaa] → xlsx | ESIT |
| 086-04 İade oranı | oku ×2 → join → divide → xlsx | ESIT |
| 086-05 Okunabilirlik indeksi | oku → readability-index → xlsx | ESIT |
| 086-06 Abone kohort | oku → cohort-retention → xlsx | ESIT |
| 086-07 Abonelik yönetimi | oku → date-diff-days (sabit bugün) → filter (lt 30) → xlsx | ESIT |
| 086-08 Yayın takvimi | oku → date-add-days → sort (metin) → xlsx | ESIT |
| 086-09 Bölüm sayacı | oku → group-count [yazi] → xlsx | ESIT |
| 086-10 İçerik takvimi | oku → date-add-days (eksi gün dahil) → sort (kanal, tarih) → xlsx | ESIT |

Sapma ve veri notları:
- 086-02: ISBN'ler uydurma; 978-1, 978-3, 979-8 önekleri; kapı desenleriyle tarandı.
- 086-04: iadesi olmayan ve satışı olmayan kitap join'de düşüyor.
- 086-05: "Dr." kısaltması cümle sınırı sayıldı (sözleşme gereği). Kelimesiz metin konmadı (boş puan sayı hücresine yazılamaz).
- 086-06: katalog "kayıp oranı" diyor; cohort-retention elde tutma oranı veriyor, kayıp = 1 − elde tutma açıklamada.
- 086-09: katalog "kelime sayacı" diyor; group-count satır sayar, uygulama "yazı başına bölüm sayısı" olarak kuruldu.
- 086-10: kod noktası sırasında küçük harfli "blog" "Video"dan sonra geliyor.
- Veriler uydurma; çıktılar resmî ISBN tahsisi, matbaa teklifi, telif sözleşmesi, eğitim düzeyi belgesi, fatura ya da ticari karar değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 086-03 | KT-31 fire 0.03 → 1.2 | tabaka (print-sheet-requirement) |
| 086-05 | M1 metnine birleşik işaret U+0301 | olc (readability-index) |
| 086-02 | IS-12 kontrol hanesi X → 7 | durmadı (tasarım gereği): koşu tamamlandı, satır "gecersiz", isbn13 ve isbn10 boş |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- Üç yeni becerinin kaynakları bellekten, doğrulanmadı.
- isbn-check: hücre içeriği hiçbir zaman girdiyi geçersiz yapmıyor (bozuk veri zinciri durdurmuyor); 979-0 (ISMN aralığı) için özel kural yok; tire konumu üretilmiyor.
- readability-index: yalnız Türkçe; kısaltma ve ondalık nokta cümle sınırı; yorum bandı yok; kelimesiz metinde boş puan sayı sütunu olarak xlsx'e yazılamıyor.
- print-sheet-requirement: tabaka başı forma için üst sınır yok; fire tanımı ek fire (net/(1−f) değil).
- cohort-retention kayıp oranı vermiyor (086-06); group-count kelime saymıyor (086-09).
- join sessiz düşürme (086-04); sort-rows Türkçe harf ve tarih türü yok.
