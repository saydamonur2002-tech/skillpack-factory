# seeding-rate 0.1.0 sözleşmesi

Görev: her satırda hedef bitki sayısı, bin dane ağırlığı, çimlenme, saflık ve tarla çıkışından kullanım değerini (saf canlı tohum yüzdesi) ve dekara tohum miktarını hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: ABD Tarım Bakanlığı NRCS yayınlarındaki (ABD hükümeti belgesi, kamu malı) saf canlı tohum tanımı PLS = saflık × çimlenme / 100 ve tohum miktarının hedef bitki sayısı ile bin dane ağırlığından genel türetimi; formül adımları aşağıda bu sözleşmenin kendi sözleriyle yazılmıştır. Tür ekim normu ve bin dane ağırlığı tabloları beceriye gömülmez; değerler girdi sütunlarından gelir.

Girdi: `{"table": ortak tablo, "target_column": ad, "tkw_column": ad, "germination_column": ad, "purity_column": ad, "emergence_column": ad, "decimals": 0–8 tam sayı}`; yedi alanın hepsi zorunlu, başka alan yok; beş sütun adı birbirinden farklıdır.

- Sütunların anlamı ve birimi (satır başına): `target_column` hedef bitki sayısı N (bitki/m², > 0); `tkw_column` bin dane ağırlığı TKW (g/1000 tohum, > 0); `germination_column` çimlenme G (%, 0 < G ≤ 100); `purity_column` saflık P (%, 0 < P ≤ 100); `emergence_column` tarla çıkışı E (%, 0 < E ≤ 100). Beşi de her satırda zorunlu sütun hücresidir; varsayılan değer, isteğe bağlı sütun ya da parametre yoktur. N tam sayı olmak zorunda değildir (`312.5` geçerlidir).
- Hesap adımları (hepsi `Fraction` ile kesin, ara yuvarlama yok):
  1. Kullanım değeri: PLS = G × P / 100 (%).
  2. m²'ye ekilecek tohum sayısı: S = N / (G/100 × P/100 × E/100) = N × 1 000 000 / (G × P × E).
  3. m²'ye tohum ağırlığı (g/m²): S × TKW / 1000 = N × TKW × 1000 / (G × P × E).
  4. Birim dönüşümü: 1 da = 1000 m² ve 1 kg = 1000 g olduğundan kg/da = g/m² × 1000 / 1000; sayıca g/m² ile aynıdır. Sonuç: seed_kg_da = N × TKW × 1000 / (G × P × E).
- `seed_kg_da` adım 4'teki formülle doğrudan girdi değerlerinden hesaplanır; yuvarlanmış PLS kullanılmaz.
- Yuvarlama yalnız son adımda: PLS ve seed_kg_da kesin değerden `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.5`→`1`, `21.345`→`21.35`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `100` → `decimals` 2 ile `100.00`). Her iki çıktı aynı `decimals` değerini kullanır. Sonuçlar daima ≥ 0'dır; `-0` yazılmaz. Çok küçük sonuç sıfıra yuvarlanabilir (`0.001`, `decimals` 0 → `0`); bu geçerlidir.
- Sonuç sınırı: yuvarlanmış `seed_kg_da` tam kısmı en çok 32 basamak olmalıdır (ondalık metin deseni); aşarsa bütün girdi INVALID_INPUT olur. PLS ≤ 100 olduğundan bu sınırı aşmaz.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `-1`, `9` geçersiz) ve satır olmasa da doğrulanır.
- Çıkış: girdi tablosunun bütün sütunları aynı sırayla, ardından `pure_live_seed_pct`, sonra `seed_kg_da`. Satırlar girdi sırasıyla; girdi hücreleri değiştirilmeden kopyalanır (`040` yazılmışsa `040` kalır). Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Satırsız tablo: parametreler yine doğrulanır, sonuç yalnız iki sütun adı eklenmiş satırsız tablodur.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `+`, üs, virgül, baş ya da sondaki boşluk geçersiz; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve > 0 koşulunu karşılamaz). Boş hücre (`""`) ve yalnız boşluktan oluşan hücre (`" "`) desene uymadığı için geçersizdir; kırpma yapılmaz.
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlı (`TKW` ≠ `tkw`), kırpma yok; yalnız boşluktan oluşan ad (`" "`) sıradan bir addır ve ancak tabloda aynen varsa eşleşir. Parametredeki ad boş dizgi (`""`) ise geçersizdir.
- Ortak tablo: `columns` boş olmayan, öğeleri boş olmayan ve birbirinden farklı metin dizisidir (yinelenen sütun adı geçersiz); her satır metin hücrelerinden oluşur ve başlık genişliğindedir. Adı geçen beş sütun tabloda vardır; `pure_live_seed_pct` ve `seed_kg_da` tabloda yoktur. Adı geçmeyen sütunların hücreleri metin olmak dışında denetlenmez ve aynen kopyalanır.
- Satırlar birbirinden bağımsızdır; aynı değerli satırlar yinelenebilir, birleştirilmez ve anahtar denetimi yoktur.
- JSON çözümleme (bozuk JSON, çift anahtar, boyut sınırı) ortak sarmalayıcının işidir; bu sözleşme çözümlenmiş tek bir JSON nesnesini tanımlar.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 1 (elle hesap, `decimals` 2):

Girdi `{"table":{"columns":["crop","n","tkw","g","p","e"],"rows":[["c1","400","40","90","98","85"],["c2","250","45.5","92.5","99","80"]]},"target_column":"n","tkw_column":"tkw","germination_column":"g","purity_column":"p","emergence_column":"e","decimals":2}`

- c1: PLS = 90 × 98 / 100 = 88.2 → `88.20`; seed = 400 × 40 × 1000 / (90 × 98 × 85) = 16 000 000 / 749 700 = 21.34187… → `21.34`.
- c2: PLS = 92.5 × 99 / 100 = 91.575 → `91.58`; seed = 250 × 45.5 × 1000 / (92.5 × 99 × 80) = 11 375 000 / 732 600 = 15.52689… → `15.53`.

Çıktı `{"ok":true,"result":{"table":{"columns":["crop","n","tkw","g","p","e","pure_live_seed_pct","seed_kg_da"],"rows":[["c1","400","40","90","98","85","88.20","21.34"],["c2","250","45.5","92.5","99","80","91.58","15.53"]]}}}`, çıkış 0.

Örnek 2 (elle hesap, `decimals` 0, tam yarı ve sıfıra yuvarlanma):

Girdi `{"table":{"columns":["n","tkw","g","p","e"],"rows":[["50","8","100","100","80"],["1","1","100","100","100"]]},"target_column":"n","tkw_column":"tkw","germination_column":"g","purity_column":"p","emergence_column":"e","decimals":0}`

- 1. satır: PLS = 100 → `100`; seed = 50 × 8 × 1000 / (100 × 100 × 80) = 400 000 / 800 000 = 0.5 → `half_up` ile `1`.
- 2. satır: PLS = 100 → `100`; seed = 1 × 1 × 1000 / 1 000 000 = 0.001 → `0`.

Çıktı `{"ok":true,"result":{"table":{"columns":["n","tkw","g","p","e","pure_live_seed_pct","seed_kg_da"],"rows":[["50","8","100","100","80","100","1"],["1","1","100","100","100","100","0"]]}}}`, çıkış 0.

Örnek 3 (geçersiz): Örnek 2'de ilk satırın `g` hücresi `"100.5"` (G > 100), ya da `e` hücresi `"0"` (E = 0), ya da `decimals` `9` → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
