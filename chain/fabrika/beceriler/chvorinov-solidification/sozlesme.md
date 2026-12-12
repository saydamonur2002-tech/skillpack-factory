# chvorinov-solidification 0.1.0 sözleşmesi

Görev: her satırda dökümün hacmi V, soğuma yüzeyi alanı A, kalıp sabiti B ve üs n'den Chvorinov kuralı t = B·(V/A)^n ile katılaşma süresini hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: N. Chvorinov, "Theorie der Erstarrung von Gußstücken", Die Gießerei, 1940; katılaşma süresinin döküm modülü M = V/A'nın kuvvetiyle orantılı olduğunu söyleyen yaygın yayımlanmış bilimsel kuraldır (klasik biçimde n = 2). Yalnız formül alınmıştır; uygulama bağlamındaki depolardan kod alınmamıştır.

Girdi: `{"table": ortak tablo, "volume_column": ad, "area_column": ad, "mold_constant": P, "exponent": ondalık metin, "output_column": ad, "decimals": 0–8 tam sayı}`; burada P = `{"column": ad} | {"constant": ondalık metin}` ve P nesnesinde tam olarak bir alan; `exponent` isteğe bağlıdır (yoksa `"2"` kabul edilir), diğerleri zorunludur; başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir satırın V, A, B ve n değerlerinden tek katılaşma süresi. V ve A'nın parça geometrisinden hesaplanması, besleyici boyutlandırma (besleyici süresinin parça süresinden büyük olması gibi karşılaştırmalar table-threshold-flag'in işidir), B'nin malzeme/kalıp verisinden türetilmesi kapsam dışıdır. B tablosu gömülü değildir; gerekirse önce table-join ile satıra eklenir.
- Modül M = V/A ayrı sütun olarak yazılmaz.

## Birimler (bağlayıcı)

- Beceri birim dönüşümü yapmaz ve birimi denetleyemez. V ile A aynı uzunluk birimi u'dan verilir: V u³, A u² (A, ısının kalıba geçtiği soğuma yüzeyidir; kalıba değmeyen yüzeyler, ör. besleyiciyle ortak kesit, kullanıcı tarafından dışarıda bırakılmış olmalıdır). M = V/A u birimindedir.
- B'nin birimi z/u^n'dir (z bir zaman birimi); sonuç t, z birimindedir. Örnek bağlama: V cm³, A cm², B dk/cm², n = 2 → t dakika. B'nin uzunluk birimi V ve A'nınkiyle aynı olmalıdır (B s/mm² iken V cm³ verilirse sonuç yanlış çıkar; beceri bunu sezmez).

## Girdi değerleri

- V (`volume_column`), A (`area_column`), B (`mold_constant`): ondalık metin, her biri > 0.
- n (`exponent`): JSON metni olarak ondalık metin (`{"exponent": 2}` geçersiz), 0 < n ≤ 10. Sabittir (sütundan verilemez); satır olmasa da doğrulanır. n tam sayı değerliyse (`2`, `2.0`, `02` aynı değerdir) kesin yol, değilse (`1.5`, `2.25`) bağlam yolu kullanılır.
- `-0` sıfırdır; > 0 koşulunu sağlamaz.
- `mold_constant` `constant` ise JSON metnidir ve satır olmasa da desene ve > 0 koşuluna uyar; `column` ise her satırda ayrı doğrulanır ve satırdan satıra farklı olabilir.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Kayan nokta, `math` modülü ve `power`/`**` ile kesirli üs YASAKTIR. Girdi metinleri kesin Decimal'e ya da kesin kesre (Fraction) çevrilir (çevirme yuvarlamaz).

Durum 1, n tam sayı değerli (n = k, 1 ≤ k ≤ 10): t = B × (V/A)^k kesin kesir olarak hesaplanır (k kez kesin çarpma ya da kesin kesrin tam sayı kuvveti); Decimal bağlamı kullanılmaz. Kesin t, `decimals` kesir basamağına `half_up` ile yuvarlanır.

Durum 2, n tam sayı değil: Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Her adım tam olarak bu sırayla, bu bağlamda yapılır:

1. m = K.divide(V, A)
2. L = K.ln(m)
3. x = K.multiply(n, L)
4. e = K.exp(x)
5. T50 = K.multiply(B, e)
6. T = T50, `decimals` kesir basamağına `half_up` ile yuvarlanır (`quantize`, ROUND_HALF_UP; yuvarlamayı kendisi bozmayacak yeterli duyarlıklı bir bağlamda, ör. prec=100). `half_up` yalnız bu son adımda kullanılır.

`ln` ve `exp` Python `decimal`'de doğru yuvarlanır (ROUND_HALF_EVEN); öteki adımlar da bağlamın tanımlı yuvarlamasıyla yapıldığından T50 her platformda bayt bayt aynıdır. `half_up` matematiksel kesin değere değil T50'ye uygulanır; başka işlem sırası (ör. önce ln V − ln A, ya da B·m^n'yi `power` ile) son basamakta farklı T50 verebilir ve bu sözleşmeye aykırıdır. m = 1 ise L = 0, e = 1 ve T50 = B'dir.

Ortak:
- Yazım: her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz). t > 0 olduğundan eksi sonuç çıkmaz; yuvarlanınca sıfır kalan sonuç `0`, `0.00` gibi yazılır ve geçerlidir; `-0` yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış t'nin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir. Durum 2'de bu büyüklükte bir T50'nin `quantize` adımında doğan `InvalidOperation` da INVALID_INPUT'tur. Emin/Emax geniş olduğundan geçerli aralıktaki girdilerle `Overflow` oluşmaz; oluşursa da INVALID_INPUT'tur. Alt taşma tuzak değildir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `output_column`. Satır sayısı ve sırası değişmez.
- Satırlar bağımsızdır: aynı parça adı ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar teklik denetimi yoktur.
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır. `exponent`, sabit B, adı geçen sütunların varlığı, ad çakışmaları ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`V` ile `v` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Sütun olarak verilen bütün adlar (`volume_column`, `area_column` ve verilmişse `mold_constant.column`) tabloda vardır ve birbirinden farklıdır; `output_column` tabloda yoktur.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hücreler, `constant` ve `exponent` buna uyar. Adı geçen sayı sütunlarında boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 4"`), `+4`, `.5`, `4.`, `4,5`, `1e2` desene uymaz ve geçersizdir; varsayılan değer yoktur.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (durum 2'de ara değerler adımların 50 basamaklı sonuçlarıdır)

Örnek 1 (n verilmemiş → 2, kesin yol; B sütundan; `decimals` 2; tam yarı):

Girdi: `{"table":{"columns":["parca","V","A","B"],"rows":[["K1","1000","600","2"],["K2","2000","800","2"],["K3","1","2","0.5"]]},"volume_column":"V","area_column":"A","mold_constant":{"column":"B"},"output_column":"t_kat","decimals":2}`

Hesap:
- K1 (10 cm küp): M = 1000/600 = 5/3; t = 2 × 25/9 = 50/9 = 5.5555… → `5.56`.
- K2: M = 2.5; t = 2 × 6.25 = 12.5 → `12.50`.
- K3: M = 0.5; t = 0.5 × 0.25 = 0.125 → `0.13` (tam yarı, sıfırdan uzağa).

Çıktı: `{"ok":true,"result":{"table":{"columns":["parca","V","A","B","t_kat"],"rows":[["K1","1000","600","2","5.56"],["K2","2000","800","2","12.50"],["K3","1","2","0.5","0.13"]]}}}`, çıkış 0. Aynı girdide `"exponent":"2.0"` verilmesi aynı çıktıyı verir.

Örnek 2 (n = 1.5, bağlam yolu; B sabit; `decimals` 4):

Girdi: `{"table":{"columns":["parca","V","A"],"rows":[["K1","1000","600"],["K4","600","600"]]},"volume_column":"V","area_column":"A","mold_constant":{"constant":"2"},"exponent":"1.5","output_column":"t","decimals":4}`

Hesap:
- K1: m = `1.6666666666666666666666666666666666666666666666667`; L = `0.51082562376599068320551409630366193487811079644579`; x = `0.76623843564898602480827114445549290231716619466868`; e = `2.1516574145596760473218141109902220060182898362732`; T50 = `4.3033148291193520946436282219804440120365796725464` → `4.3033`. (Kaba denetim: (5/3)^1.5 ≈ 1.6667 × 1.2910 ≈ 2.1517; × 2 ≈ 4.303.)
- K4: m = 1; L = 0; x = 0; e = 1; T50 = 2 → `2.0000`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["parca","V","A","t"],"rows":[["K1","1000","600","4.3033"],["K4","600","600","2.0000"]]}}}`, çıkış 0.

Örnek 3 (n = 1.8, bağlam yolu; `decimals` 4):

Girdi: `{"table":{"columns":["no","hacim","yuzey"],"rows":[["D1","1250","450"]]},"volume_column":"hacim","area_column":"yuzey","mold_constant":{"constant":"3.1"},"exponent":"1.8","output_column":"t","decimals":4}`

Hesap: m = `2.7777777777777777777777777777777777777777777777778`; L = `1.0216512475319813664110281926073238697562215928915`; x = `1.8389722455575664595398507466931829655611988672047`; e = `6.2900702901691569844510129777978725619461011253367`; T50 = `19.499217899524386651798140231173404942032913488544` → `19.4992`. (Kaba denetim: ln 2.7778 ≈ 1.0217; × 1.8 ≈ 1.839; e^1.839 ≈ 6.290; × 3.1 ≈ 19.50.)

Çıktı: `{"ok":true,"result":{"table":{"columns":["no","hacim","yuzey","t"],"rows":[["D1","1250","450","19.4992"]]}}}`, çıkış 0.

Örnek 4 (satırsız): Örnek 2'nin `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["parca","V","A","t"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `exponent` `"0"`, `"10.5"` ya da `mold_constant` `{"constant":"0"}` INVALID_INPUT verir.

Örnek 5 (geçersiz; her biri INVALID_INPUT, çıkış 2): V, A ya da B hücresi `"0"`, `"-0"`, `"-2"`, `""`, `" 2"`, `"2,5"`; `exponent` `"0"`, `"-2"`, `"10.00000001"`, `2` (JSON sayısı) ya da `"1e0"`; P nesnesinde iki alan ya da hiç alan yok; `volume_column` ile `area_column` aynı ad; `output_column` tabloda zaten var; `decimals` `9`, `-1` ya da `2.0`; fazladan alan; V `"10000000000000000"`, A `"0.00000001"`, n `"2"`, B `"1"` (t = 10^48, 32 tam basamağı aşar).
