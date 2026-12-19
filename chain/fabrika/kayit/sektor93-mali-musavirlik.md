# Sektör 93: Mali müşavirlik

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Katalog düzeltmesi

Katalog 093-09 "Fatura numara boşluğu" uygulamasına transfer-detect becerisini bağlamış. transfer-detect toplu taşımada aynı karttaki binişleri aktarma olarak işaretler; fatura sıra boşluğunu bulamaz. Bu yanlış eşleşme. 093-09'da onun yerine yeni sequence-gap-detect becerisi tasarlanıp üretildi. transfer-detect üretilmedi (Sektör 55'te de kullanılmamıştı). Katalog dosyası (beceri-tarama/sektorler/093.json) değiştirilmedi; düzeltme bu kayıtta.

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| sequence-gap-detect | 40 | İstek alanları table, series_column, number_column, beş çıkış sütun adı, gap_label, duplicate_label (onu zorunlu). Numara baştaki sıfırsız pozitif tamsayı metni, en çok 18 hane; tek bozuk hücre bütün girdiyi geçersiz yapar. Çıktı yeni tablo (girdi satırları kopyalanmaz): seri bazında ardışık iki numara arasındaki eksikler tek boşluk satırında (ilk a+1, son b−1, adet), fazladan geçişler mükerrer satırında (ilk = son = numara, adet = geçiş − 1). Serinin en küçüğünden önceki ve en büyüğünden sonraki eksikler raporlanmaz. Sıra: seri kod noktası, sonra ilk numara sayıca. "Yalnız boşluk" yalnız U+0009–U+000D ve U+0020. Kaynak: tamsayı ardışıklığı (kamu malı); sıra numarası denetimi kavramı için GAO FISCAM (GAO-09-232G) (atıf bellekten, doğrulanmadı). |

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 093-01 KDV oran grubu özeti | oku → group-sum [oran_grubu, kdv_orani] → multiply (sütundaki oran, 4 basamak) → round (2 basamak) → xlsx | ESIT |
| 093-02 VKN kontrolü | oku → tax-id-check → xlsx | ESIT |
| 093-03 Mizan kontrolü | oku → trial-balance-check (tolerans 0.00) → xlsx; iki ayrı koşu (dengeli, dengesiz) | ESIT, ESIT |
| 093-04 Amortisman tablosu | oku → depreciation-schedule (SL ve DB, db_factor 2) → xlsx | ESIT |
| 093-05 Bordro | oku → payroll-gross-to-net (uydurma oranlar ve dilimler istekte) → xlsx | ESIT |
| 093-06 Beyanname takvimi | oku → date-add-days (takvim günü) → sort (text) → xlsx | ESIT |
| 093-07 Banka mutabakatı | oku ×2 → bank-reconciliation-match (max_day_gap 3) → xlsx | ESIT |
| 093-08 Gelir vergisi dilimleri | oku → tiered-rate-apply (4 uydurma dilim) → xlsx | ESIT |
| 093-09 Fatura numara boşluğu | oku → sort [seri, fatura_no] → sequence-gap-detect → xlsx | ESIT |
| 093-10 Benford ilk hane | oku → benford-first-digit (1 basamak) → xlsx | ESIT |

Sapma ve veri notları:
- 093-01: group-sum toplam dışı sütunları düşürdüğü için oran sütunu grup anahtarına alındı. Tek yuvarlama round adımında; multiply 4 basamakta kesin bırakıldı.
- 093-02: baştaki sıfırlı VKN metin kalsın diye xlsx'te sayı sütunu yok. Geçerli VKN zorunlu olarak 10 hane; numaralar uydurma.
- 093-03: trial-balance-check tabloya tek özet satırı yazıyor; dengeli ve dengesiz mizan aynı plana iki ayrı koşu. Dengesiz koşuda fark 0.004; yuvarlanmış toplamlar eşit görünse de sonuç "dengesiz" (kesin karşılaştırma). İkinci koşunun beklenen dosyası fixture/093-03-dengesiz-beklenen.json; eşitlik ayrıca denetlendi.
- 093-04: kıst amortisman sözleşmede yok.
- 093-06: tarih türü yok; YYYY-MM-DD metni kod noktasıyla doğru sıralanıyor.
- 093-07: açık kalemlerde gun_farki boş; xlsx'te yalnız tutar sayı sütunu.
- 093-09: sıralama adımı sonucu değiştirmiyor (beceri kendi sıralıyor); katalog zincirini korumak için bırakıldı.
- 093-10: Benford oranlarının 2–8 basamakta yazımı "0" ardından "5" dizisi doğurup kapı desenine takıldığı için 1 basamak seçildi.
- Veriler uydurma; KDV oranı, vergi dilimi, bordro oranları ve son günler gerçek ya da resmî değer değil. Çıktılar vergi danışmanlığı, beyanname, resmî defter kaydı, e-fatura denetimi, bordro, mali müşavir raporu ya da vergi idaresine bildirim değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 093-09 | FA 12 → 012 (baştaki sıfır; sort decimal geçti) | bosluk (sequence-gap-detect) |
| 093-04 | DM-01 yöntem SL → XX | amortisman (depreciation-schedule) |
| 093-08 | MK-14 matrah 30000 → 30.000.00 | vergi (tiered-rate-apply) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- Katalog 093-09 düzeltmesi (transfer-detect yerine sequence-gap-detect) usta onayı ister; katalog dosyası güncellenmedi.
- sequence-gap-detect kaynağı bellekten, doğrulanmadı; seri başı ve sonu eksikleri için başlangıç numarası alanı yok.
- "Yalnız boşluk" kuralı becerilere göre değişiyor: S87 dört karakter, S88–S91 isspace, S93 altı karakter. Tek kurala bağlanmalı.
- Benford oranları kapının "0…5" deseni yüzünden ince basamakla yazılamıyor (058-10 ve 093-10).
- trial-balance-check birden çok mizanı tek tabloda gruplayamıyor.
- Uygulama kimliği "093-05" kendisi yasak "05" dizisini içeriyor (her sektörün -05 uygulaması).
