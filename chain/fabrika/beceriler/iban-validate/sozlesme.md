# iban-validate 0.1.0 sözleşmesi

Görev: her satırdaki hesap numarasını IBAN biçimi, istekte verilen ülke uzunluğu ve mod 97 kontrol hanesiyle doğrular; boşluksuz (elektronik) biçimi, ülke kodunu, geçerlik sonucunu ve red gerekçesini dört yeni sütun olarak en sona ekler. Kaynak: IBAN'ın kamuya açık genel yapı ve doğrulama tanımı (iki harfli ülke kodu, iki haneli kontrol numarası, ülkeye özgü hesap kısmı; ilk dört karakter sona alınır, harfler A = 10 … Z = 35 sayılarına çevrilir, ortaya çıkan tam sayının 97'ye bölümünden kalan 1 olmalıdır). ISO 13616 ve ISO/IEC 7064 metinleri ile IBAN kayıt tablosu kopyalanmamıştır; ülke uzunlukları kodda yoktur, istekte verilir. Tanımlar bu sözleşmenin kendi sözleriyledir.

Girdi: `{"table": ortak tablo, "number_column": ad, "country_lengths": [{"country": metin, "length": tam sayı}, ...], "electronic_column": ad, "country_column": ad, "valid_column": ad, "reason_column": ad}`; bütün alanlar zorunludur, başka alan yok.

## Kapsam

- Yalnız biçim, ülke kodunun istekteki tabloda bulunması, toplam uzunluk ve mod 97 sınaması yapılır.
- Kapsam dışı: ülke içi hesap kısmının (BBAN) yapısı (banka kodu, şube kodu, hesap numarası alanları, harf/rakam konumları, ulusal kontrol haneleri), bankanın ya da hesabın gerçekten var olup olmadığı, BIC/SWIFT kodu, kontrol hanelerinin 02–98 aralığında olması (ör. `00`, `01`, `99` mod 97 tutarsa geçerli sayılır), küçük harfi büyüğe çevirme ya da başka biçim onarımı. Geçerli sonuç yalnız bu dört sınamanın tuttuğunu söyler.
- Beceri kredi, yatırım, faiz mevzuatı ya da hukuki görüş vermez; ödeme yapılabilirliği hakkında görüş bildirmez.

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}`. Sütun adları boş olmayan, birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler (adı geçmeyen sütunlarda da) JSON metnidir. Metin olmayan hücre girdiyi geçersiz yapar.
- Adlar birebir dizgidir: kırpma yok, harf duyarlı; yalnız `""` boş sayılır, yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve birebir eşleşir.
- `number_column` tabloda vardır. Dört yeni sütun (`electronic_column`, `country_column`, `valid_column`, `reason_column`) tabloda yoktur ve birbirinden farklıdır.
- `country_lengths`: 1–100 öğeli dizi; her öğe tam olarak `country` ve `length` alanlı nesnedir (başka alan yok). `country` `^[A-Z]{2}$` metnidir (büyük ASCII harf; `"qz"`, `"Q1"`, `" QZ"` geçersiz). `length` JSON tam sayısıdır, 15–34 (`15.0`, `"16"`, `true` geçersiz). Ülkeler birbirinden farklıdır (yinelenen ülke geçersiz). Satır olmasa da doğrulanır.
- Numara hücresinin içeriği girdi hatası değildir: her metin değer (boş `""` dahil) satır sonucu olarak değerlendirilir. Geçersiz numara veri doğrulama sonucudur, INVALID_INPUT değildir.
- Yinelenen numaralar ayrı ayrı denetlenir; tekillik denetimi yoktur.
- Adı geçmeyen sütunların içeriği denetlenmez ve olduğu gibi kopyalanır.

## Hesap (satır başına, bu sırayla; ilk tutmayan sınamada durulur)

1. Biçim. Hücre şu iki desenden birine tam uymalıdır:
   - boşluksuz: `^[A-Z0-9]+$`
   - gruplu: `^[A-Z0-9]{4}( [A-Z0-9]{4})* [A-Z0-9]{1,4}$` (dörtlü gruplar tek boşlukla ayrılır, son grup 1–4 karakter)

   Ayrıca boşluksuz biçimin 1. ve 2. karakteri büyük ASCII harf (`A`–`Z`), 3. ve 4. karakteri rakam (`0`–`9`) olmalıdır (4 karakterden kısa değer bu yüzden tutmaz). Küçük harf, tire, nokta, sekme, Türkçe ya da ASCII dışı harf, baştaki ya da sondaki boşluk, çift boşluk, dörtlü olmayan ara grup ve boş hücre biçim bozukluğudur. Tutmazsa reason `format`.
2. Ülke. Boşluksuz biçimin ilk iki harfi `country_lengths` içinde yoksa reason `country`.
3. Uzunluk. Boşluksuz biçimin karakter sayısı o ülkenin `length` değerine eşit değilse reason `length`.
4. Mod 97. Boşluksuz biçimin ilk dört karakteri sona taşınır; her harf A = 10, B = 11, …, Z = 35 iki haneli sayısıyla, her rakam kendisiyle değiştirilip yan yana yazılır; ortaya çıkan ondalık tam sayının 97'ye bölümünden kalan 1 değilse reason `checksum`. Hesap kesin tam sayı aritmetiğiyle (ya da parça parça kalan alınarak) yapılır.
5. Hepsi tutarsa geçerlidir.

Yazılacak değerler:

- `electronic_column`: boşlukları atılmış numara; biçim bozuksa `""`.
- `country_column`: boşluksuz biçimin ilk iki harfi; biçim bozuksa `""` (ülke tabloda yoksa da yazılır).
- `valid_column`: geçerliyse `"true"`, değilse `"false"`.
- `reason_column`: geçerliyse `""`; değilse `"format"`, `"country"`, `"length"` ya da `"checksum"`.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `electronic_column`, `country_column`, `valid_column`, `reason_column`. Satır sırası ve girdi hücreleri değişmez.
- Satırsız tablo: yalnız dört sütun adı eklenir, satırsız sonuç döner.
- Girdi kurallarına (tablo, adlar, `country_lengths`) uymayan girdi bütünüyle INVALID_INPUT'tur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Bozuk JSON ve yinelenen JSON anahtarı protokol gereği `INVALID_JSON`'dur.

## Örnekler (elle hesaplı)

Örnek değerlerdeki `QZ`, `ZY`, `XQ` kodları ve hesap kısımları elle kurulmuştur; gerçek ülkelere ya da hesaplara ait değildir.

Elle mod 97 hesabı:

- `QZ45WXYZ12345678`: dört karakter sona → `WXYZ12345678QZ45`; W = 32, X = 33, Y = 34, Z = 35, Q = 26 → `32333435 12345678 263545` (okunurluk için boşluklu yazıldı; sayı boşluksuzdur). Parça parça: `323334351` mod 97 = 80; `80` + `2345678` = `802345678` mod 97 = 90; `90` + `263545` = `90263545` mod 97 = 1 → geçerli.
- `ZY46AB01C234567890`: → `AB01C234567890ZY46` → A = 10, B = 11, C = 12, Z = 35, Y = 34 → `10110112 23456789 0353446` (boşluksuz tek sayı); mod 97 = 1 → geçerli.
- `QZ45WXYZ12345679` (son hane değişmiş): `32333435 12345679 263545` (boşluksuz tek sayı) mod 97 = 28 → `checksum`.

Örnek 1:

Girdi:

```json
{"table":{"columns":["hesap","musteri"],"rows":[["QZ45 WXYZ 1234 5678","m1"],["ZY46AB01C234567890","m2"],["QZ45 WXYZ 1234 5679","m3"]]},"number_column":"hesap","country_lengths":[{"country":"QZ","length":16},{"country":"ZY","length":18}],"electronic_column":"elektronik","country_column":"ulke","valid_column":"gecerli","reason_column":"neden"}
```

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["hesap","musteri","elektronik","ulke","gecerli","neden"],"rows":[["QZ45 WXYZ 1234 5678","m1","QZ45WXYZ12345678","QZ","true",""],["ZY46AB01C234567890","m2","ZY46AB01C234567890","ZY","true",""],["QZ45 WXYZ 1234 5679","m3","QZ45WXYZ12345679","QZ","false","checksum"]]}}}
```

Örnek 2 (red gerekçeleri):

Girdi:

```json
{"table":{"columns":["no"],"rows":[["qz45 wxyz 1234 5678"],["QZ45  WXYZ 1234 5678"],["QZAB WXYZ 1234 5678"],[""],["XQ12 3456"],["QZ45 WXYZ 1234 567"],["ZY46 AB01 C234 5678 90"]]},"number_column":"no","country_lengths":[{"country":"QZ","length":16},{"country":"ZY","length":18}],"electronic_column":"e","country_column":"c","valid_column":"v","reason_column":"r"}
```

Elle değerlendirme: küçük harf → `format`; çift boşluk → `format`; 3–4. karakter `AB` rakam değil → `format`; boş hücre → `format`; `XQ` tabloda yok → `country` (elektronik ve ülke yazılır); `QZ45WXYZ1234567` 15 karakter, QZ için 16 beklenir → `length`; `ZY46 AB01 C234 5678 90` gruplu biçime uyar (son grup 2 karakter), 18 karakter, mod 97 = 1 → geçerli.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["no","e","c","v","r"],"rows":[["qz45 wxyz 1234 5678","","","false","format"],["QZ45  WXYZ 1234 5678","","","false","format"],["QZAB WXYZ 1234 5678","","","false","format"],["","","","false","format"],["XQ12 3456","XQ123456","XQ","false","country"],["QZ45 WXYZ 1234 567","QZ45WXYZ1234567","QZ","false","length"],["ZY46 AB01 C234 5678 90","ZY46AB01C234567890","ZY","true",""]]}}}
```

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): `country_lengths` boş dizi; aynı ülke iki kez; `"length":14` ya da `35`; `"country":"qz"`; `number_column` tabloda yok; `valid_column` tabloda zaten var; iki yeni sütun adı aynı; numara hücresi JSON sayısı (`12345`).
