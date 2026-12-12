# stock-weight-calc 0.1.0 sözleşmesi

Görev: her satırda profil tipi, ölçüler (mm), boy (mm) ve yoğunluktan bir ham parçanın ağırlığını kg olarak hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: tanım gereği kütle = hacim × yoğunluk, hacim = kesit alanı × boy; daire alanı π·D²/4 (geometri tanımı); birim eşdeğerliği 1 g/cm³ = 1 kg/dm³ = 1000 kg/m³ (NIST SP 811, ABD federal yayını, kamu malı). π için sabit ondalık değer kullanılır (aşağıda). Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "shape_column": ad, "dim_a_column": ad, "dim_b_column": ad, "length_column": ad, "density": {"column": ad} | {"constant": ondalık metin}, "output_column": ad, "decimals": 0–8 tam sayı}`; `dim_b_column` isteğe bağlıdır, diğer bütün alanlar zorunludur; başka alan yok; `density` nesnesinde tam olarak bir alan. Sütun olarak verilen bütün adlar (`shape_column`, `dim_a_column`, varsa `dim_b_column`, `length_column`, `density` sütun ise onun `column` değeri) birbirinden farklıdır.

Kapsam: yalnız bir parçanın ağırlığı. Adet ile çarpma (table-column-multiply), toplama (table-group-sum), fire ve talaş payı kapsam dışıdır; ölçüler ham (kesim öncesi) ölçü olarak verilir.

## Profil tipleri

`shape_column` hücresi tam olarak aşağıdaki beş metinden biridir (birebir dizgi eşitliği: harf duyarlı, kırpma yok; `Round_bar`, `round bar`, `" round_bar"`, `""` geçersizdir). Bütün ölçüler milimetredir.

| Profil (`shape`) | a (`dim_a_column`) | b (`dim_b_column`) | Kesit alanı S (mm²) | Ek koşul |
| --- | --- | --- | --- | --- |
| `round_bar` (yuvarlak dolu çubuk) | çap D | kullanılmaz | π·a²/4 | — |
| `square_bar` (kare dolu çubuk) | kenar | kullanılmaz | a² | — |
| `rect_bar` (dikdörtgen dolu çubuk, lama) | genişlik | yükseklik (kalınlık) | a·b | — |
| `round_tube` (yuvarlak boru) | dış çap | et kalınlığı | π·b·(a − b) | 2·b < a |
| `plate` (levha, sac) | genişlik | kalınlık | a·b | — |

- `round_tube` alanı π/4·(a² − (a − 2b)²) tanımının sadeleşmiş biçimidir. 2·b = a (iç çap sıfır) ya da 2·b > a geçersizdir; dolu çubuk için `round_bar` kullanılır.
- `rect_bar` ile `plate` aynı formülü kullanır; ayrım yalnız adlandırmadır. Kare/dikdörtgen boru, altıgen, köşebent, U/I profiller listede yoktur ve geçersizdir.
- Kullanılmayan b: `round_bar` ve `square_bar` satırlarında, `dim_b_column` verilmişse o satırın b hücresi tam olarak boş metin `""` olmalıdır (`"0"`, `" "` ya da herhangi bir sayı geçersizdir). `dim_b_column` verilmemişse bu iki profil b'siz hesaplanır.
- b gereken profiller (`rect_bar`, `round_tube`, `plate`): `dim_b_column` verilmemişse böyle bir satırın bulunması girdiyi geçersiz yapar; verilmişse b hücresi ondalık metin ve > 0'dır.

## Girdi değerleri ve birimler

- a: ondalık metin, > 0 (mm). b (kullanıldığında): ondalık metin, > 0 (mm). Boy (`length_column`): ondalık metin, > 0 (mm).
- Yoğunluk: ondalık metin, > 0; birimi g/cm³'tür ve kg/dm³ ile sayısal olarak aynıdır (`7.85` iki birimde de aynı yazılır); birim alanı ya da dönüşüm yoktur. kg/m³ verilmez (o birimde değer 1000 katıdır ve sonuç 1000 kat çıkar; beceri bunu sezmez).
- `-0` sıfırdır; > 0 koşulunu sağlamaz.
- `decimals`: JSON tam sayısı 0–8 (`2.0`, `"2"`, `true` geçersiz); satır olmasa da doğrulanır.
- Sabit (`constant`) yoğunluk JSON metni olmalıdır (`{"constant": 7.85}` geçersiz) ve satır olmasa da desene ve > 0 koşuluna uyar.

## Hesap

- π = 3.14159265358979323846 (20 kesir basamaklı sabit ondalık; tam bu kesin kesir olarak kullanılır, matematik kütüphanesinin π'si kullanılmaz).
- Ağırlık (kg) = S (mm²) × boy (mm) × yoğunluk (g/cm³) / 1 000 000 (mm³ → cm³ için /1000, g → kg için /1000).
- Bütün ara adımlar kesin kesirdir (Fraction ya da eşdeğer kesin ondalık); kayan nokta ve ara yuvarlama yoktur.
- Sonuç kesin değerden bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; tam yarı yalnız kesin değer tam yarıysa olur: `25.3125` → `25.313`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `6.28`, `decimals` 3 → `6.280`). Yuvarlanınca sıfır kalırsa `0`, `0.000` vb. yazılır; `-0` yazılmaz.
- Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`50.0` yine `50.0`), ardından `output_column` adlı tek sütun. Satır sayısı ve sırası değişmez.
- `output_column` boş olmayan metindir ve girdi tablosunda zaten varsa girdi geçersizdir.
- Satırlar bağımsızdır: aynı parça kodu ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; birleştirme yoktur.
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır. Adı geçen sütunların (varsa `dim_b_column` dahil) tabloda bulunması, `density` sabiti ve `decimals` yine denetlenir.

## Ortak kurallar ve geçersizlik

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sayı sütunlarında boş hücre (`""`, yalnız `round_bar`/`square_bar` satırının b hücresi dışında), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 50"`), `+5`, `.5`, `5.`, `5,5`, `1e2` desene uymaz ve geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Boy` ile `boy` farklıdır); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Adı geçen sütunlar tabloda vardır.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik, sabit π; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (karışık profiller, yoğunluk sütundan, `decimals` 3):

Girdi: `{"table":{"columns":["parca","profil","a","b","boy","yog"],"rows":[["P1","round_bar","50","","200","7.85"],["P2","round_tube","60","5","1000","7.85"],["P3","plate","1250","3","2500","2.70"]]},"shape_column":"profil","dim_a_column":"a","dim_b_column":"b","length_column":"boy","density":{"column":"yog"},"output_column":"kg","decimals":3}`

Hesap:
- P1: S = π·50²/4 = 625π; kg = 625π × 200 × 7.85 / 10^6 = 0.98125π = 0.98125 × 3.14159265358979323846 = 3.082687791334984615238875 → `3.083`.
- P2: S = π·5·(60 − 5) = 275π; kg = 275π × 1000 × 7.85 / 10^6 = 2.15875π = 6.781913140936966153525525 → `6.782`.
- P3: S = 1250 × 3 = 3750; kg = 3750 × 2500 × 2.70 / 10^6 = 25.3125 → `25.313` (tam yarı, sıfırdan uzağa).

Çıktı: `{"ok":true,"result":{"table":{"columns":["parca","profil","a","b","boy","yog","kg"],"rows":[["P1","round_bar","50","","200","7.85","3.083"],["P2","round_tube","60","5","1000","7.85","6.782"],["P3","plate","1250","3","2500","2.70","25.313"]]}}}`

Örnek 2 (`dim_b_column` yok, yoğunluk sabit, `decimals` 2):

Girdi: `{"table":{"columns":["kod","tip","olcu","L"],"rows":[["S1","square_bar","40","500"],["S2","round_bar","20","1000"]]},"shape_column":"tip","dim_a_column":"olcu","length_column":"L","density":{"constant":"7.85"},"output_column":"agirlik_kg","decimals":2}`

Hesap:
- S1: S = 40² = 1600; kg = 1600 × 500 × 7.85 / 10^6 = 6.28 → `6.28`.
- S2: S = π·20²/4 = 100π; kg = 100π × 1000 × 7.85 / 10^6 = 0.785π = 2.4661502330679876921911 → `2.47`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","tip","olcu","L","agirlik_kg"],"rows":[["S1","square_bar","40","500","6.28"],["S2","round_bar","20","1000","2.47"]]}}}`

Örnek 3 (geçersiz): Örnek 1'de P1'in profil hücresi `"Round_bar"` ise; ya da P1'in b hücresi `"0"` ise; ya da P2'nin b hücresi `"30"` ise (2·30 = 60, iç çap sıfır); ya da Örnek 2'ye `["S3","plate","100","500"]` satırı eklenirse (`dim_b_column` yok) çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
