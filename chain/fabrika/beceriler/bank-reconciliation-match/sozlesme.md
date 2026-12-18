# bank-reconciliation-match 0.1.0 sözleşmesi

Görev: banka hareketlerini defter kayıtlarıyla tutar eşitliği ve en çok verilen gün farkı kuralıyla birebir eşleştirir ve eşleşen çiftlerle iki taraftaki açık kalemleri tek tabloda listeler. Kaynak: genel muhasebe uygulamasındaki banka mutabakatı tanımı (banka ekstresindeki hareketlerle işletme defterindeki nakit kayıtlarının karşılaştırılması ve karşılığı bulunmayan kalemlerin ayrılması); kamu malı eşdeğeri ABD Hazinesi *Treasury Financial Manual* (ABD hükümeti belgesi) mutabakat bölümleri. Eşleştirme kuralı bu sözleşmenin kendi belirlenimli tanımıdır; muhasebe yazılımı ya da standart metni kullanılmaz.

Girdi: `{"bank": ortak tablo, "book": ortak tablo, "bank_id_column": ad, "bank_date_column": ad, "bank_amount_column": ad, "book_id_column": ad, "book_date_column": ad, "book_amount_column": ad, "max_day_gap": 0–31 tam sayı, "out_status_column": ad, "out_bank_id_column": ad, "out_book_id_column": ad, "out_bank_date_column": ad, "out_book_date_column": ad, "out_amount_column": ad, "out_day_gap_column": ad}`; başka alan yok, eksik alan yok. `bank` ve `book` her biri `{"columns":[...],"rows":[...]}` ortak tablosudur.

- `bank_*_column` adları `bank` tablosunda, `book_*_column` adları `book` tablosunda vardır; her tablonun üç adı kendi içinde birbirinden farklıdır (iki tablo arasında aynı ad kullanılabilir). Sütun adı eşleşmesi birebir dizgi eşitliğidir (harf duyarlı, kırpma yok).
- Yedi `out_*_column` adı boş değildir, yalnız boşluktan oluşmaz ve birbirinden farklıdır. Çıkış yeni tablodur: girdi tablolarındaki adlarla aynı olmaları sorun değildir. "Yalnız boşluk": boş olmayan ve Python `str.isspace()` sonucu doğru olan dizge.
- Kimlik hücresi boş (`""`) olamaz, yalnız boşluktan oluşamaz ve kendi tablosunda benzersizdir (birebir dizgi eşitliği, harf duyarlı: `B1` ile `b1` farklıdır). Bir banka kimliğinin bir defter kimliğiyle aynı olması anlam taşımaz ve sorun değildir.
- Tarih hücresi `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` biçiminde, 0001–9999 yılları arasında geçerli bir Gregoryen takvim günüdür (artık yıl: 4'e bölünen, 100'e bölünüyorsa ayrıca 400'e bölünen yıl; `2023-02-29` geçersiz). Başka tarih biçimi kabul edilmez.
- Tutar hücresi ondalık metindir, işaretlidir ve iki tabloda aynı yönle yazılır: işletmenin hesabına giriş artı, çıkış eksi. İşaret çevrilmez; `100` yalnız `100` ile eşleşir, `-100` ile eşleşmez. Sıfır tutar geçerlidir. Tutar eşitliği sayısal değerle ve kesindir (`100` = `100.00`, `-0` = `0`); tolerans yoktur.
- `max_day_gap` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0 ≤ `max_day_gap` ≤ 31. Bütün istek alanları satır olmasa da doğrulanır.
- Gün farkı = defter tarihi − banka tarihi, gün olarak (işaretli tam sayı; takvim günü, iş günü değil).
- Eşleştirme (açgözlü, belirlenimli): banka satırları girdi sırasıyla bir kez işlenir. Her banka satırı için adaylar, henüz eşleşmemiş, tutarı bu satırla kesin eşit ve |gün farkı| ≤ `max_day_gap` olan defter satırlarıdır. Aday varsa |gün farkı| en küçük olan seçilir; eşitlikte (ör. −1 ile +1) defter tablosunda önce gelen seçilir. Seçilen çift eşleşmiş sayılır; her satır en çok bir kez eşleşir. Sonraki banka satırları için daha iyi bir toplam eşleşme olsa da önceki seçim geri alınmaz (bkz. Örnek 1, B3).
- Açıklama metni kullanılmaz; bulanık ya da metin eşleştirmesi yoktur (görev tanımındaki "açıklama" bu sürümde kapsam dışıdır). Kimlik, tarih ve tutar dışındaki sütunlar denetlenmez ve çıktıya taşınmaz (yalnız ortak tablo kuralı: her hücre JSON dizgisidir).
- Çıkış sütunları bu sırayla: `out_status_column`, `out_bank_id_column`, `out_book_id_column`, `out_bank_date_column`, `out_book_date_column`, `out_amount_column`, `out_day_gap_column`.
- Çıkış satırları: önce banka satırları banka sırasıyla — eşleşen satır `["eslesti", banka kimliği, defter kimliği, banka tarihi, defter tarihi, tutar, gün farkı]`, eşleşmeyen satır `["bankada_acik", banka kimliği, "", banka tarihi, "", tutar, ""]`; sonra eşleşmemiş defter satırları defter sırasıyla `["defterde_acik", "", defter kimliği, "", defter tarihi, tutar, ""]`.
- Durum değerleri sabit küçük harfli ASCII dizgilerdir: `eslesti`, `bankada_acik`, `defterde_acik`. Kimlik ve tarih hücreleri girdideki gibi aynen yazılır.
- Tutar en kısa biçimde yazılır: sondaki kesir sıfırları ve boş kalan nokta atılır, negatif sıfır yazılmaz (`1500.00`→`1500`, `-12.50`→`-12.5`, `-0`→`0`). Eşleşen satırda tutar iki tarafta sayısal olarak aynıdır.
- Gün farkı ondalıksız tam sayı metnidir, başında sıfır yoktur, negatifte `-` vardır, sıfır `0` yazılır.
- Satırsız tablolar: iki tablo da satırsızsa yedi sütunlu satırsız sonuç; yalnız biri satırsızsa öbürünün bütün satırları açık kalem olarak yazılır.
- Kapsam dışı: kısmi ödeme, bir-çok ya da çok-çok eşleştirme, toplu hareket bölme, kur farkı, banka masrafı ve faiz ayrıştırması, açıklama ile eşleştirme, mutabakat tutarı (düzeltilmiş bakiye) hesabı. Beceri denetim görüşü, hile tespiti, vergi ya da hukuki görüş vermez.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Her satır kendi tablosunun başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış)

Örnek 1 (eşleşme, en küçük gün farkı, açgözlü seçim). Girdi:

```json
{"bank":{"columns":["ref","tarih","tutar","aciklama"],"rows":[["B1","2026-03-02","1500.00","EFT"],["B2","2026-03-03","-250","POS"],["B3","2026-03-05","-250","POS"],["B4","2026-03-10","-12.50","masraf"]]},"book":{"columns":["fis","tarih","tutar"],"rows":[["F1","2026-03-01","-250.00"],["F2","2026-03-01","1500"],["F3","2026-03-04","-250"],["F4","2026-03-20","980"]]},"bank_id_column":"ref","bank_date_column":"tarih","bank_amount_column":"tutar","book_id_column":"fis","book_date_column":"tarih","book_amount_column":"tutar","max_day_gap":3,"out_status_column":"durum","out_bank_id_column":"banka_ref","out_book_id_column":"defter_fis","out_bank_date_column":"banka_tarih","out_book_date_column":"defter_tarih","out_amount_column":"tutar","out_day_gap_column":"gun_farki"}
```

Hesap: B1 (1500): aday F2, fark 03-01 − 03-02 = −1 → eşleşir. B2 (−250): adaylar F1 (fark −2) ve F3 (fark +1); |1| < |2| → F3. B3 (−250): kalan F1'in farkı 03-01 − 03-05 = −4, |4| > 3 → aday yok, `bankada_acik`. B4 (−12.5): eşit tutarlı defter satırı yok → `bankada_acik`. Defterde açık: F1, F4. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["durum","banka_ref","defter_fis","banka_tarih","defter_tarih","tutar","gun_farki"],"rows":[["eslesti","B1","F2","2026-03-02","2026-03-01","1500","-1"],["eslesti","B2","F3","2026-03-03","2026-03-04","-250","1"],["bankada_acik","B3","","2026-03-05","","-250",""],["bankada_acik","B4","","2026-03-10","","-12.5",""],["defterde_acik","","F1","","2026-03-01","-250",""],["defterde_acik","","F4","","2026-03-20","980",""]]}}}
```

Örnek 2 (eşit gün farkında defter sırası, artık gün, işaret). Girdi:

```json
{"bank":{"columns":["no","gun","miktar"],"rows":[["K1","2024-03-01","100"]]},"book":{"columns":["no","gun","miktar"],"rows":[["D1","2024-02-29","100.0"],["D2","2024-03-02","100"],["D3","2024-03-01","-100"]]},"bank_id_column":"no","bank_date_column":"gun","bank_amount_column":"miktar","book_id_column":"no","book_date_column":"gun","book_amount_column":"miktar","max_day_gap":2,"out_status_column":"durum","out_bank_id_column":"banka","out_book_id_column":"defter","out_bank_date_column":"banka_gun","out_book_date_column":"defter_gun","out_amount_column":"tutar","out_day_gap_column":"fark"}
```

Hesap: K1 (100) için adaylar D1 (2024-02-29 − 2024-03-01 = −1) ve D2 (+1); D3 işaret farklı olduğu için aday değil. |−1| = |+1| → defterde önce gelen D1. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["durum","banka","defter","banka_gun","defter_gun","tutar","fark"],"rows":[["eslesti","K1","D1","2024-03-01","2024-02-29","100","-1"],["defterde_acik","","D2","","2024-03-02","100",""],["defterde_acik","","D3","","2024-03-01","-100",""]]}}}
```

Örnek 3 (geçersiz). Örnek 2'nin girdisinde `book` satırlarından birinin kimliği `D1` yerine yine `D2` yazılırsa (defterde yinelenen kimlik) ya da `"max_day_gap":32` verilirse → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
