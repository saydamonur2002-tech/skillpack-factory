# edge-banding-length 0.1.0 sözleşmesi

Görev: her satırda parça boyu ve eni (mm), adet, bantlanacak boy ve en kenarı sayıları ve isteğe bağlı kenar başına ek paydan kenar bandı metrajını metre olarak hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: tanım gereği dikdörtgen parçanın iki kenarı boy, iki kenarı en uzunluğundadır; bantlanan uzunluk bantlanan kenarların uzunlukları toplamıdır; birim eşdeğerliği 1 m = 1000 mm (NIST SP 811, ABD federal yayını, kamu malı). Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "length_column": ad, "width_column": ad, "quantity": {"column": ad} | {"constant": ondalık metin}, "length_edges": {"column": ad} | {"constant": ondalık metin}, "width_edges": {"column": ad} | {"constant": ondalık metin}, "allowance_mm": {"column": ad} | {"constant": ondalık metin}, "output_column": ad, "decimals": 0–8 tam sayı}`; `allowance_mm` isteğe bağlıdır (yoksa ek pay 0), diğer bütün alanlar zorunludur; başka alan yok; `quantity`, `length_edges`, `width_edges`, `allowance_mm` nesnelerinde tam olarak bir alan. Sütun olarak verilen bütün adlar (`length_column`, `width_column` ve `column` biçimindekiler) birbirinden farklıdır.

Kapsam: yalnız bant metrajı. Parça dikdörtgendir; kenar kodu dizgisi (ör. `"1L2W"`) desteklenmez, kenarlar yalnız iki sayıyla verilir. Bant eni/kalınlığı, renk ya da malzemeye göre toplama (table-group-sum), rulo sayısı ve bant firesi oranı kapsam dışıdır; ek pay yalnız aşağıdaki kenar başına mm payıdır.

## Girdi değerleri ve birimler

- Boy (`length_column`) ve en (`width_column`): ondalık metin, > 0, milimetre. Boy ile en arasında sıra koşulu yoktur; "boy kenarı" uzunluğu boy değeri olan kenar, "en kenarı" uzunluğu en değeri olan kenardır.
- Adet (`quantity`): tam sayı değerli (`2.0` = 2, `2.5` geçersiz) ve ≥ 1. `-0` geçersizdir.
- Boy kenarı sayısı (`length_edges`) ve en kenarı sayısı (`width_edges`): tam sayı değerli ve 0, 1 ya da 2 (`2.0` = 2, `-0` = 0 geçerli; `3`, `-1`, `1.5` geçersiz). İkisi de 0 olan satır geçerlidir ve sonucu 0'dır.
- Ek pay (`allowance_mm`): ondalık metin, ≥ 0, milimetre; bantlanan her kenarın uzunluğuna bir kez eklenir (baş/son taşma payı). `-0` sıfırdır ve geçerlidir. Verilmemişse 0'dır.
- `decimals`: JSON tam sayısı 0–8 (`2.0`, `"2"`, `true` geçersiz); satır olmasa da doğrulanır.
- Sabit (`constant`) değerler JSON metni olmalıdır (`{"constant": 2}` geçersiz) ve satır olmasa da desene ve değer kurallarına uyar.

## Hesap

- Parça başına bant (mm) = boy kenarı sayısı × (boy + ek pay) + en kenarı sayısı × (en + ek pay).
- Metraj (m) = adet × parça başına bant / 1000.
- Bütün adımlar kesin kesirdir (Fraction ya da eşdeğer kesin ondalık); kayan nokta ve ara yuvarlama yoktur.
- Sonuç kesin değerden bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `1.005`, `decimals` 2 → `1.01`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `3.68`, `decimals` 3 → `3.680`). Sonuç sıfırsa `0`, `0.0`, `0.00` vb. yazılır; `-0` yazılmaz.
- Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`720.0` yine `720.0`), ardından `output_column` adlı tek sütun. Satır sayısı ve sırası değişmez.
- `output_column` boş olmayan metindir ve girdi tablosunda zaten varsa girdi geçersizdir.
- Satırlar bağımsızdır: aynı parça kodu ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; birleştirme ya da toplama yoktur.
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır. Adı geçen sütunların tabloda bulunması, sabitler, `output_column` ve `decimals` yine denetlenir.

## Ortak kurallar ve geçersizlik

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 720"`), `+5`, `.5`, `5.`, `5,5`, `1e2` desene uymaz ve geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Boy` ile `boy` farklı adlardır); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Adı geçen sütunlar tabloda vardır.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (kenar sayıları sabit, ek pay yok, adet sütundan, `decimals` 2):

Girdi: `{"table":{"columns":["parca","boy","en","adet"],"rows":[["Yan","720","560","2"],["Raf","764","540","3"],["Kapak","1005","300","1"]]},"length_column":"boy","width_column":"en","quantity":{"column":"adet"},"length_edges":{"constant":"1"},"width_edges":{"constant":"0"},"output_column":"bant_m","decimals":2}`

Hesap: Yan: 1 × 720 + 0 × 560 = 720 mm; × 2 = 1440 mm = 1.44 m → `1.44`. Raf: 764 × 3 = 2292 mm → `2.29` (2.292). Kapak: 1005 × 1 = 1005 mm = 1.005 m → `1.01` (tam yarı, sıfırdan uzağa).

Çıktı: `{"ok":true,"result":{"table":{"columns":["parca","boy","en","adet","bant_m"],"rows":[["Yan","720","560","2","1.44"],["Raf","764","540","3","2.29"],["Kapak","1005","300","1","1.01"]]}}}`

Örnek 2 (kenar sayıları sütundan, ek pay sabit 20 mm, `decimals` 1):

Girdi: `{"table":{"columns":["kod","L","W","n","eL","eW"],"rows":[["K1","600","400","4","2","1"],["K2","1030","300","1","1.0","0"],["K3","500","500","2","0","0"]]},"length_column":"L","width_column":"W","quantity":{"column":"n"},"length_edges":{"column":"eL"},"width_edges":{"column":"eW"},"allowance_mm":{"constant":"20"},"output_column":"bant","decimals":1}`

Hesap: K1: 2 × (600 + 20) + 1 × (400 + 20) = 1240 + 420 = 1660 mm; × 4 = 6640 mm = 6.64 m → `6.6`. K2: 1 × (1030 + 20) = 1050 mm = 1.05 m → `1.1` (tam yarı; `1.0` kenar sayısı 1 sayılır, hücre aynen taşınır). K3: kenar yok → 0 → `0.0`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","L","W","n","eL","eW","bant"],"rows":[["K1","600","400","4","2","1","6.6"],["K2","1030","300","1","1.0","0","1.1"],["K3","500","500","2","0","0","0.0"]]}}}`

Örnek 3 (geçersiz): Örnek 2'de K1'in `eL` hücresi `"3"` ya da `"1.5"` ise; ya da K3'ün `n` hücresi `"0"` ya da `""` ise; ya da `"allowance_mm":{"constant":"-1"}` ise; ya da `"decimals":"1"` ise çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
