# half-life 0.1.0 sözleşmesi

Görev: her satırda başlangıç miktarı N0, yarı ömür T½ ve geçen süre t'den kalan miktarı N = N0·(1/2)^(t/T½) ile hesaplar ve sonucu (isteğe bağlı olarak kalan yüzdeyi de) yeni sütun olarak en sona ekler. Kaynak: ABD Nükleer Düzenleme Komisyonu (U.S. NRC) sözlüğündeki "half-life (radiological)" tanımı (ABD hükümeti metni, kamu malı): yarı ömür, maddenin yarısının bozunduğu süredir; her yarı ömürde kalan miktar yarıya indiğinden t süre sonra kalan oran (1/2)^(t/T½)'dir (üstel bozunma yasası). Aynı tanım ilaç eliminasyonu için de kullanılır (birinci derece kinetik).

Girdi: `{"table": ortak tablo, "initial_column": ad, "half_life_column": ad, "time_column": ad, "output_column": ad, "percent_column": ad, "decimals": 0–8 tam sayı}`; `percent_column` isteğe bağlıdır (yoksa yüzde sütunu yazılmaz), diğerleri zorunludur; başka alan yok. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

- Bir satır = bir hesap. Satırlar birbirinden bağımsızdır; anahtar sütunu yoktur, yinelenen satırlar olduğu gibi işlenir.
- Birimler: T½ ile t aynı birimde verilir (ikisi de gün, ikisi de saat ...); beceri birim dönüşümü yapmaz, birimi denetleyemez. N0 hangi birimdeyse (mg, Bq, %) N de o birimdedir.
- Değer aralıkları: N0 > 0, T½ > 0, t ≥ 0 (t = 0 → N = N0). Üçü de ondalık metindir.
- Üç girdi sütun adı (`initial_column`, `half_life_column`, `time_column`) birbirinden farklıdır ve tabloda vardır. `output_column` ve (verilmişse) `percent_column` tabloda yoktur ve birbirinden farklıdır.
- Hesap yolu, r = t/T½ kesin kesir (Fraction) olarak bulunduktan sonra üç durumdan biri:
  1. r ≥ 200: hesap yapılmaz; N = 0 ve yüzde = 0 kabul edilir. (Gerçek değer N ≤ 10^32·2^−200 < 10^−28 olduğundan 8 kesir basamağına kadar her `decimals` için yuvarlanmış sonuç zaten 0'dır; kural yalnız 2^r'nin dev tam sayı olmasını önler.)
  2. r tam sayı (r = k, 0 ≤ k < 200): N = N0 / 2^k ve yüzde = 100 / 2^k kesin kesir olarak hesaplanır; Decimal bağlamı kullanılmaz.
  3. r tam sayı değil (r < 200): sonuç irrasyoneldir. Python `decimal` bağlamı C = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])` ile, sırası değişmeden: `rd = C.divide(Decimal(t), Decimal(T½))`; `ln2 = C.ln(Decimal(2))`; `x = C.multiply(rd, ln2)`; `f = C.exp(C.minus(x))`; `N = C.multiply(Decimal(N0), f)`; yüzde = `C.multiply(Decimal(100), f)`. Girdi metinleri Decimal'e kesin çevrilir (kurucu yuvarlamaz). `ln`, `exp`, `divide`, `multiply` doğru yuvarlanmış (correctly rounded) işlemlerdir, bu yüzden her uyumlu uygulama aynı 50 basamaklı değeri verir. `power`/`**` ile kesirli üs, `math` modülü ve kayan nokta YASAKTIR (doğru yuvarlanma garantisi yoktur).
- Yüzde her zaman 100·N/N0'dır, yuvarlanmış N'den değil kesin (durum 2) ya da 50 basamaklı (durum 3) değerden türetilir.
- Yazım: N ve yüzde ayrı ayrı `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) tek adımda yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Ara adımlarda yuvarlama yoktur (durum 3'teki bağlam yuvarlaması dışında). Sonuç 0 ise `0.000…` yazılır, negatif sıfır yazılmaz. N ≤ N0 ve yüzde ≤ 100 olduğundan 32 tam basamak sınırı aşılamaz.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ `decimals` ≤ 8, ve satır olmasa da doğrulanır.
- Sütun sırası: girdi sütunları aynen, sonra `output_column`, sonra (verilmişse) `percent_column`. Satır sırası girdiyle aynıdır. Adı geçmeyen sütunların hücreleri denetlenmez (yalnız ortak tablo gereği metin olmaları gerekir) ve değişmeden kopyalanır.
- Satırsız tablo: yalnız yeni sütun adları eklenir, satırsız sonuç.
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır, kırpma yoktur. Boş ad (`""`) geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli ve kendisinden başka hiçbir adla eşleşmeyen bir addır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır). Boş hücre, boşluk içeren hücre (`" 5"`), `+5`, `5.`, `.5`, `1e3`, virgüllü yazım desene uymaz ve geçersizdir.
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (r tam sayı, kesin yol; yarıda yukarı yuvarlama):

Girdi: `{"table":{"columns":["madde","N0","T","t"],"rows":[["A","100","5","10"],["B","1","1","3"]]},"initial_column":"N0","half_life_column":"T","time_column":"t","output_column":"N","percent_column":"kalan_yuzde","decimals":2}`

- A: r = 10/5 = 2 → N = 100/4 = 25 → `25.00`; yüzde 100/4 = 25 → `25.00`.
- B: r = 3 → N = 1/8 = 0.125 → `half_up` → `0.13`; yüzde 100/8 = 12.5 → `12.50`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["madde","N0","T","t","N","kalan_yuzde"],"rows":[["A","100","5","10","25.00","25.00"],["B","1","1","3","0.13","12.50"]]}}}`

Örnek 2 (r tam sayı değil, bağlam yolu; yüzde sütunu yok):

Girdi: `{"table":{"columns":["izotop","N0","T","t"],"rows":[["I-131","80","8.02","3"],["X","250","6","9"]]},"initial_column":"N0","half_life_column":"T","time_column":"t","output_column":"N","decimals":4}`

- I-131: rd = 3/8.02 = 0.37406483790523690773067331670822942643391521197007; ln2 = 0.69314718055994530941723212145817656807550013436026; x = 0.25928198774062792122839106787712340451702000038413; f = 0.77160540909694536696830580052797928378333973224515; N = 61.728432727755629357464464042238342702667178579612 → `61.7284`.
- X: r = 9/6 = 3/2; rd = 1.5; f = 0.35355339059327376220042218105242451964241796884423 (= 2^−1.5); N = 88.388347648318440550105545263106129910604492211058 → `88.3883`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["izotop","N0","T","t","N"],"rows":[["I-131","80","8.02","3","61.7284"],["X","250","6","9","88.3883"]]}}}`

Örnek 3 (r ≥ 200): N0 `5`, T½ `0.5`, t `100`, `decimals` 2 → r = 200 → N `0.00`, yüzde `0.00`.

Örnek 4 (geçersiz): N0 hücresi `"0"` ya da `""`, T½ `"-1"`, t `"-0.5"`, `decimals` `9`, `output_column` tabloda zaten var, ya da `initial_column` ile `time_column` aynı ad → INVALID_INPUT, çıkış 2.
