# tax-id-check 0.1.0 sözleşmesi

Görev: her satırda Türkiye vergi kimlik numarası (VKN) hücresinin 10 haneli biçimini ve kontrol hanesini doğrular ve sonucu iki yeni sütun olarak en sona ekler. Kaynak: kamuya açık, yaygın olarak yayımlanmış VKN kontrol hanesi yöntemi (ilk dokuz haneden konum ağırlıklı mod 10 / mod 9 hesabıyla onuncu haneyi bulma); yapı için kamuya açık karşılığı OECD'nin otomatik bilgi değişimi portalındaki Türkiye vergi kimlik numarası (TIN) bilgi notu (tüzel kişi ve kurumlar için 10 haneli VKN). Yöntem aşağıda kendi sözlerimizle yazılmıştır; hiçbir kütüphane ya da GİB kodu veya metni alınmamıştır.

Girdi: `{"table": ortak tablo, "number_column": ad, "digits_column": ad, "valid_column": ad}`; bütün alanlar zorunludur; başka alan yok.

Kapsam ve sınır:

- Beceri yalnız biçim ve kontrol hanesi aritmetiğini denetler. Numaranın GİB kayıtlarında bulunup bulunmadığı, etkin olup olmadığı, mükellef adı/unvanı ile eşleşmesi ve T.C. kimlik numarası (11 hane) doğrulaması kapsam dışıdır. Kontrol hanesi tutan bir numara gerçek bir mükellefe ait olmayabilir. Vergi ya da hukuki görüş vermez.
- Geçersiz numara satır hatası değildir (veri doğrulamasıdır): satır `valid` = `"false"` ile yazılır. INVALID_INPUT yalnız isteğin ya da tablonun bu sözleşmeye uymamasıdır.

Sütun kuralları:

- Bir satır = bir mükellef kaydı. Satır sayısı ve sırası değişmez; girdi sütunları ve hücreleri aynen korunur; `digits_column` sonra `valid_column` bu sırayla en sona eklenir.
- Ortak tablo kuralı: sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre JSON metnidir (sayı, `null`, mantıksal değer, dizi ya da nesne hücre geçersizdir; bu tür kuralı bütün sütunlara uygulanır; numara JSON sayısı olarak verilemez, metin olmalıdır).
- İstekteki üç sütun adı alanı JSON metnidir; boş ya da yalnız boşluk karakterlerinden (Python `str.isspace()` anlamında) oluşan ad geçersizdir. Adlar birebir, harf duyarlı karşılaştırılır, kırpılmaz.
- `number_column` tabloda vardır. `digits_column` ve `valid_column` tabloda yoktur ve birbirinden farklıdır.
- `number_column` dışındaki sütunlar denetlenmez. Aynı numaranın birden çok satırda bulunması serbesttir; her satır ayrı değerlendirilir.
- Satırsız tablo: iki sütun adı eklenir, `rows` boş kalır.

Hücre biçimi:

- Hücre `^[0-9]{10}$` desenine tam uymalıdır: tam 10 ASCII rakam (`0`–`9`); başka hiçbir karakter yok. Boş hücre, 9 ya da 11 ve daha çok hane, ara ayıraç (boşluk, nokta, tire), baştaki/sondaki boşluk ya da satır sonu (sondaki tek `\n` dahil), harf, ASCII dışı rakam (ör. Arap-Hint ya da tam genişlikli rakamlar) biçim bozukluğudur. Kırpma ya da ayıraç atma yapılmaz.
- Biçim bozuksa: `digits_column` = `""`, `valid_column` = `"false"`.
- Baştaki sıfır geçerlidir (`0` ile başlayan 10 hane biçimce doğrudur); numara sayıya çevrilmez.

Kontrol yöntemi (biçim doğruysa):

- Rakamlar soldan d1 … d10 (konum i = 1 … 10).
- i = 1 … 9 için: t = (di + 10 − i) mod 10. t = 9 ise katkı = 9; değilse katkı = (t × 2^(10 − i)) mod 9. Ağırlıklar i = 1 … 9 için sırayla 512, 256, 128, 64, 32, 16, 8, 4, 2'dir.
- t ≠ 9 iken katkı yalnız t = 0 olduğunda 0 çıkar (2'nin kuvvetleri 3'e bölünmediğinden t × 2^k ancak t 9'un katıysa 9'a bölünür; t ≤ 8 için bu yalnız t = 0'dır). t = 9 dalında katkı 0 değil 9'dur.
- S = dokuz katkının toplamı. Kontrol hanesi k = (10 − (S mod 10)) mod 10 (S mod 10 = 0 ise k = 0).
- k = d10 ise `valid_column` = `"true"`, değilse `"false"` (küçük harf). Her iki durumda `digits_column` hücrenin kendisidir (10 rakam).
- Hesap yalnız tam sayı aritmetiğidir; kayan nokta yoktur. Sonuç her işletim sisteminde bayt bayt aynıdır.

Çıkış: `{"ok":true,"result":{"table":{"columns":[girdi sütunları..., digits_column, valid_column],"rows":[...]}}}`; satırlar girdi sırasıyla.

Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek numaralar elle, kalıplı rakamlarla kurulmuştur; gerçek kişi ya da şirket numarası olarak seçilmemiştir.

Konum ara değerleri (çarpım sütunu t = 9 dalında kullanılmaz, `—`):

`1000000000` (1. konumda t = 0 → katkı 0; kontrol hanesi 0):

| i | di | t | 2^(10−i) | t × 2^(10−i) | katkı |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 512 | 0 | 0 |
| 2 | 0 | 8 | 256 | 2048 | 5 |
| 3 | 0 | 7 | 128 | 896 | 5 |
| 4 | 0 | 6 | 64 | 384 | 6 |
| 5 | 0 | 5 | 32 | 160 | 7 |
| 6 | 0 | 4 | 16 | 64 | 1 |
| 7 | 0 | 3 | 8 | 24 | 6 |
| 8 | 0 | 2 | 4 | 8 | 8 |
| 9 | 0 | 1 | 2 | 2 | 2 |

S = 40; k = (10 − 0) mod 10 = 0; d10 = 0 → `true`.

`0100000007` (1. ve 2. konumda t = 9 dalı):

| i | di | t | 2^(10−i) | t × 2^(10−i) | katkı |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 9 | 512 | — | 9 |
| 2 | 1 | 9 | 256 | — | 9 |
| 3 | 0 | 7 | 128 | 896 | 5 |
| 4 | 0 | 6 | 64 | 384 | 6 |
| 5 | 0 | 5 | 32 | 160 | 7 |
| 6 | 0 | 4 | 16 | 64 | 1 |
| 7 | 0 | 3 | 8 | 24 | 6 |
| 8 | 0 | 2 | 4 | 8 | 8 |
| 9 | 0 | 1 | 2 | 2 | 2 |

S = 53; k = (10 − 3) mod 10 = 7; d10 = 7 → `true`.

`2020202025` (3. konumda t = 9 dalı, diğerleri karışık):

| i | di | t | 2^(10−i) | t × 2^(10−i) | katkı |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | 1 | 512 | 512 | 8 |
| 2 | 0 | 8 | 256 | 2048 | 5 |
| 3 | 2 | 9 | 128 | — | 9 |
| 4 | 0 | 6 | 64 | 384 | 6 |
| 5 | 2 | 7 | 32 | 224 | 8 |
| 6 | 0 | 4 | 16 | 64 | 1 |
| 7 | 2 | 5 | 8 | 40 | 4 |
| 8 | 0 | 2 | 4 | 8 | 8 |
| 9 | 2 | 3 | 2 | 6 | 6 |

S = 55; k = (10 − 5) mod 10 = 5; d10 = 5 → `true`. Aynı ilk dokuz haneyle `2020202020`: k = 5 ≠ 0 → `false`.

Örnek 1 (geçerli ve kontrol hanesi tutmayan numaralar):

Girdi: `{"table":{"columns":["kayit","vkn"],"rows":[["a","1000000000"],["b","0100000007"],["c","2020202025"],["d","2020202020"]]},"number_column":"vkn","digits_column":"rakamlar","valid_column":"gecerli"}`

Çıktı: `{"ok":true,"result":{"table":{"columns":["kayit","vkn","rakamlar","gecerli"],"rows":[["a","1000000000","1000000000","true"],["b","0100000007","0100000007","true"],["c","2020202025","2020202025","true"],["d","2020202020","2020202020","false"]]}}}`

Örnek 2 (biçim bozuklukları; satır hatası değildir):

Girdi: `{"table":{"columns":["kayit","vkn"],"rows":[["e","202020202"],["f"," 1000000000"],["g","1000000000 "],["h","100000000A"],["i","1000 000 000"],["j",""]]},"number_column":"vkn","digits_column":"rakamlar","valid_column":"gecerli"}`

- `202020202` 9 hane; ` 1000000000` baştaki boşluk; `1000000000 ` sondaki boşluk; `100000000A` harf; `1000 000 000` ara boşluk; `""` boş → hepsi biçim bozuk.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kayit","vkn","rakamlar","gecerli"],"rows":[["e","202020202","","false"],["f"," 1000000000","","false"],["g","1000000000 ","","false"],["h","100000000A","","false"],["i","1000 000 000","","false"],["j","","","false"]]}}}`

Örnek 3 (satırsız tablo):

Girdi: `{"table":{"columns":["kayit","vkn"],"rows":[]},"number_column":"vkn","digits_column":"rakamlar","valid_column":"gecerli"}`

Çıktı: `{"ok":true,"result":{"table":{"columns":["kayit","vkn","rakamlar","gecerli"],"rows":[]}}}`

Geçersiz örnekler (hepsi INVALID_INPUT, çıkış 2): `number_column` tabloda yok (ör. `"VKN"`, tabloda `vkn` varken); `digits_column` tabloda zaten var; `digits_column` ile `valid_column` aynı; sütun adı alanı `""` ya da `" "`; alan eksik (ör. `valid_column` yok); fazladan alan (ör. `"strict"`); numara hücresi JSON sayısı `1000000000` (metin değil); satır başlık genişliğinde değil.
