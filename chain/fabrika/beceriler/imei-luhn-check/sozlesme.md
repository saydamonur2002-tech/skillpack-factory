# imei-luhn-check 0.1.0 sözleşmesi

Görev: her satırda IMEI dizgisini normalize edip 15 haneli yapısını ve Luhn kontrol hanesini denetler ve sonucu geçerli/geçersiz etiketi olarak yeni sütunda en sona ekler. Kaynak: 3GPP TS 23.003 (IMEI yapısı: 8 haneli TAC, 6 haneli seri, 1 kontrol hanesi) ve ISO/IEC 7812-1 Ek B Luhn formülü (ikisi de atıf bellekten, doğrulanmadı); Luhn algoritması H. P. Luhn, ABD patenti 2,950,048 (1960; süresi dolmuş, kamu malı; numara atıf bellekten). Kod kopyalanmaz; yalnız aşağıdaki tanım kullanılır.

Girdi: `{"table": ortak tablo, "imei_column": ad, "valid_label": metin, "invalid_label": metin, "output_column": ad, "normalized_column": ad, "tac_column": ad}`; `normalized_column` ve `tac_column` isteğe bağlıdır, diğerleri zorunludur; başka alan yok.

- Zincir: önceki adım `csv-table-read`, sonraki `table-xlsx-write`. Beceri yalnız kontrol hanesi denetimini yapar.
- Çıktı cihaz kayıt (IMEI) sorgusu değildir: cihazın kayıtlı, çalıntı ya da kara listede olup olmadığına bakılmaz; TAC'ın gerçek bir üreticiye ya da modele ait olup olmadığı denetlenmez (gömülü TAC listesi yoktur). Yalnız biçim ve kontrol hanesi denetlenir.
- Denetleyici davranışı: bozuk biçimli ya da kontrol hanesi tutmayan IMEI satırda `invalid_label` ile bildirilir, girdiyi geçersiz yapmaz. INVALID_INPUT yalnız istek ve tablo kuralı ihlalinde verilir.
- Normalizasyon: hücreden yalnız U+002D (tire, `-`) ve U+0020 (boşluk) karakterleri, nerede ve kaç tane olursa olsun, silinir. Başka hiçbir karakter (sekme, satır sonu, bölünmez boşluk, nokta, eğik çizgi, başka tire türleri) silinmez ve yok sayılmaz. Harf dönüşümü yapılmaz.
- Geçerlilik: normalize dizgi tam 15 karakterdir, her karakter ASCII rakamdır (`0`–`9`; tam genişlikli ya da başka yazı sistemi rakamları rakam sayılmaz) ve Luhn koşulu tutar. Aksi halde geçersizdir. Boş hücre ve yalnız tire/boşluktan oluşan hücre geçersizdir.
- 14 haneli girdi (kontrol hanesiz IMEI) ve 16 haneli girdi (IMEISV) geçersiz etiketi alır; ayrı biçim, kip ya da kontrol hanesi tamamlama yoktur (standart §3: kip alanıyla görev seçilmez).
- Luhn koşulu: rakamlar soldan d1…d15 olsun. Çift sıradaki d2, d4, …, d14 ikiyle çarpılır; çarpım 9'dan büyükse 9 çıkarılır. Bu değerlerle tek sıradaki d1, d3, …, d13 toplanır: S. Geçerlilik d15 = (10 − S mod 10) mod 10 ise vardır (eşdeğer: d15 dahil toplam 10'a tam bölünür).
- `valid_label` ve `invalid_label` boş olmayan, en az bir boşluk dışı karakter içeren ve birbirinden farklı (birebir) dizgilerdir; hücreye birebir yazılır. Satır olmasa da doğrulanır.
- İstekteki her sütun adı boş olmayan ve en az bir boşluk dışı karakter içeren dizgidir (bütün karakterleri Python `str.isspace()` anlamında boşluk olan ad geçersizdir). Adlar kırpılmaz; karşılaştırma birebir ve harf duyarlıdır. `output_column`, ve verilmişse `normalized_column` ile `tac_column`, birbirinden farklıdır ve tabloda yoktur.
- Çıkış: girdi tablosunun bütün sütunları ve satırları aynı sırayla, değişmeden; en sona sırasıyla `output_column`, (verilmişse) `normalized_column`, (verilmişse) `tac_column` eklenir. Geçerli satırda `normalized_column` 15 haneli normalize dizgi, `tac_column` onun ilk 8 hanesidir; geçersiz satırda ikisi de boş dizgidir (`""`).
- Satırlar birbirinden bağımsızdır; aynı IMEI'nin birden çok satırda geçmesi denetlenmez, birleştirilmez, her satır ayrı etiketlenir. Sayısal sonuç olmadığından 32 tam basamak sınırı uygulanmaz.
- Adı geçmeyen sütunların hücreleri denetlenmez ve aynen kopyalanır. IMEI hücresi dahil her hücre JSON dizgisidir (sayı, `null` ya da başka tür INVALID_INPUT).
- Satırsız tablo: yalnız yeni sütun adları eklenir, `rows` boş kalır.
- Her satır başlık genişliğindedir; sütun adları boş değil ve benzersizdir; `imei_column` tabloda vardır.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Yinelenen JSON anahtarı standart gereği `INVALID_JSON` olur.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0. Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Örnek IMEI'ler uydurmadır (TAC önekleri `01` ve `99`); kart, TC kimlik ve telefon desenlerine karşı taranmıştır.

Örnek 1 (isteğe bağlı sütunlarla):

Girdi:
`{"table":{"columns":["device","imei"],"rows":[["AB-12","012345678901237"],["BZ-14","012345678901238"],["HT-21","99-887766-554433-9"],["KM-30","01312400713926"],["CD-31","013124007139A67"],["MN-40","01312400 7139267"]]},"imei_column":"imei","valid_label":"geçerli","invalid_label":"geçersiz","output_column":"check","normalized_column":"imei_norm","tac_column":"tac"}`

Elle hesap:
- AB-12 (geçerli): d1…d14 = 0 1 2 3 4 5 6 7 8 9 0 1 2 3. Çift sıradakiler 1 3 5 7 9 1 3 → ×2 → 2 6 10 14 18 2 6 → 9 çıkarılınca 2 6 1 5 9 2 6, toplam 31. Tek sıradakiler 0 2 4 6 8 0 2, toplam 22. S = 53 → (10 − 3) mod 10 = 7 = d15 → geçerli; TAC `01234567`.
- BZ-14 (kontrol hanesi yanlış): aynı ilk 14 hane, beklenen 7, yazılan 8 → geçersiz.
- HT-21 (tireli yazım): tireler silinir → `998877665544339`. Çift sıradakiler 9 8 7 6 5 4 3 → 18 16 14 12 10 8 6 → 9 7 5 3 1 8 6, toplam 39; tek sıradakiler 9 8 7 6 5 4 3, toplam 42; S = 81 → 9 = d15 → geçerli; TAC `99887766`.
- KM-30 (14 hane): uzunluk 14 → geçersiz (kontrol hanesi tamamlanmaz).
- CD-31 (harf içeren): `A` rakam değil → geçersiz.
- MN-40 (boşluklu yazım): U+0020 silinir → `013124007139267`. Çift sıradakiler 1 1 4 0 1 9 6 → 2 2 8 0 2 18 12 → 2 2 8 0 2 9 3, toplam 26; tek sıradakiler 0 3 2 0 7 3 2, toplam 17; S = 43 → 7 = d15 → geçerli; TAC `01312400`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["device","imei","check","imei_norm","tac"],"rows":[["AB-12","012345678901237","geçerli","012345678901237","01234567"],["BZ-14","012345678901238","geçersiz","",""],["HT-21","99-887766-554433-9","geçerli","998877665544339","99887766"],["KM-30","01312400713926","geçersiz","",""],["CD-31","013124007139A67","geçersiz","",""],["MN-40","01312400 7139267","geçerli","013124007139267","01312400"]]}}}`

Örnek 2 (isteğe bağlı sütunlar olmadan):

Girdi:
`{"table":{"columns":["device","imei"],"rows":[["AB-12","012345678901237"],["KM-30","01312400713926"]]},"imei_column":"imei","valid_label":"ok","invalid_label":"hata","output_column":"check"}`

Çıktı:
`{"ok":true,"result":{"table":{"columns":["device","imei","check"],"rows":[["AB-12","012345678901237","ok"],["KM-30","01312400713926","hata"]]}}}`

Örnek 3 (geçersiz istek): Örnek 2'de `valid_label` ve `invalid_label` ikisi de `"ok"` ise, ya da `output_column` `"imei"` ise (tabloda var) → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
