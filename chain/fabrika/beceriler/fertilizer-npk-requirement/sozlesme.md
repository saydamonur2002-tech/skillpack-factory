# fertilizer-npk-requirement 0.1.0 sözleşmesi

Görev: her satırda tek bir besin için hedef saf besin miktarını gübrenin o besin içerik oranına bölerek gerekli gübre (ticari ürün) miktarını hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: gübre derecesinin (grade, garanti edilen analiz) genel tanımı: etiketteki N-P₂O₅-K₂O değerleri ürün ağırlığının yüzdesidir, dolayısıyla ürün miktarı = besin miktarı / içerik oranı. Kamu malı dayanak: ABD Tarım Bakanlığı Doğal Kaynakları Koruma Hizmeti (USDA NRCS) Conservation Practice Standard 590 "Nutrient Management" ve buna bağlı NRCS besin yönetimi belgeleri (federal hükümet yayını, kamu malı); yalnız tanım ve formül alınmıştır. Hiçbir gübre tavsiye tablosu, bitki besin ihtiyacı, gübre içerik değeri ya da ticari gübre listesi beceriye gömülmez; hedef ve oran girdidir. Kod alınmamıştır.

Girdi: `{"table": ortak tablo, "nutrient_column": ad, "content_column": ad, "output_column": ad, "decimals": 0–8 tam sayı}`; beş alanın hepsi zorunludur, başka alan yok; `nutrient_column` ile `content_column` birbirinden farklıdır. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Bir satır = bir besin için bir gübre (ör. bir parselde azot için üre). Tek işlev: tek besin, tek gübre, tek bölme.
- Birden çok gübreyle optimizasyon, üç besini (N, P, K) aynı anda karşılama, bir gübrenin yan besin katkısını diğer besinden düşme, karışım hesabı yoktur. Üç besin üç ayrı satır (ya da üç ayrı çağrı) olarak verilir.
- Alan çarpanı yoktur: hedef birim alan başına verilirse (ör. kg/da) sonuç da birim alan başınadır (kg ürün/da). Parsel toplamı zincirde ayrı adımdır (ör. `table-column-multiply` ile alan çarpımı, `table-group-sum` ile toplama).
- Birim: sonuç hedefin birimindedir (hedef kg ise ürün kg); birim dönüşümü yoktur.
- İfade biçimi: hedef ile oran aynı biçimde verilmelidir (ör. fosfor P₂O₅ olarak, potasyum K₂O olarak, ya da ikisi de element olarak). Oksit–element dönüşümü (P ↔ P₂O₅, K ↔ K₂O) yapılmaz ve denetlenmez; çağıranın sorumluluğudur. Satırdaki besin adı (varsa) beceri tarafından okunmaz.

## Girdi değerleri

- `nutrient_column` (hedef saf besin miktarı H): her hücre ondalık metin, H ≥ 0 (`0` ve `-0` geçerlidir; sonuç sıfır olur). Negatif geçersizdir. Üst sınır yalnız desendir.
- `content_column` (içerik oranı r): her hücre ondalık metin, **oran olarak, yüzde değil**: %46 N içeren üre için `0.46`, %18 P₂O₅ için `0.18`. Koşul 0 < r ≤ 1. `0`, `-0`, negatif ve 1'den büyük değer geçersizdir; böylece yüzde olarak yazılmış `46` ya da `18` geçersizdir. `1` (saf besin) geçerlidir. `%` işareti geçersizdir.
- `decimals` (d): JSON tam sayısı (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ d ≤ 8; satır olmasa da doğrulanır.
- `output_column`: JSON dizgisi, boş olmayan, girdi tablosunda bulunmayan ad.

## Hesap

Kesin hesap (Fraction ile tam rasyonel ya da tablo.py'nin 100 basamaklı Decimal bağlamı); kayan nokta ve ara yuvarlama yok. Her satır için:

1. Kesin gübre miktarı G = H / r.
2. G, d kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `1.25` → d = 1'de `1.3`; `half_even` olsaydı `1.2`).
3. Sonuç her zaman tam d kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `20` → d = 2'de `20.00`); tam kısımda baştaki sıfır yazılmaz (`0` dışında: `0.50`); negatif sıfır yazılmaz (H = `-0` → `0.00`). G ≥ 0 olduğundan negatif sonuç çıkmaz.
- 32 tam basamak sınırı: yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük H ile çok küçük r) bütün girdi geçersizdir.

## Çıkış

- Girdi tablosunun bütün sütunları ve satırları aynı sırayla ve hücreleri değiştirilmeden kalır (`0.460` yine `0.460`, `012` yine `012`); sonuna `output_column` adlı tek sütun eklenir. Satır sayısı ve sırası değişmez; satırlar sıralanmaz.
- Satırsız tablo: `decimals` doğrulanır, adı geçen iki sütunun varlığı ve farklılığı ile `output_column` çakışması denetlenir; yalnız `output_column` adı eklenir, satır yoktur.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Hedef` ≠ `hedef`), kırpma ve Unicode normalleştirmesi yapılmaz (`"hedef "` ≠ `"hedef"`); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz: `nutrient_column`/`content_column` için tabloda birebir varsa, `output_column` için tabloda yoksa geçerlidir. Boş ad (`""`) her alanda geçersizdir. `nutrient_column` ve `content_column` tabloda vardır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz; baştaki sıfırlar geçerlidir, `012` = 12). Adı geçen iki sütunun her hücresi buna uyar. Boş hücre (`""`), yalnız boşluk, baştaki/sondaki boşluk (`" 0.46"`), `+` işareti, `.46`, `46.`, virgül (`0,46`), binlik ayraç, `%` işareti (`46%`) ve üslü gösterim (`4.6e-1`) geçersizdir; varsayılan değer yoktur.
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş hücre, sayı olmayan metin dahil) olduğu gibi taşınır. Aynı değerli satırlar (yinelenen parsel ya da besin kimliği dahil) ayrı ayrı hesaplanır; tekillik denetlenmez ve birleştirme yapılmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. (JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur.)
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.

## Elle hesaplanmış örnekler

Değerler yalnız örnektir; resmî tavsiye ya da etiket verisi değildir.

Örnek 1 — dört parsel, `decimals` 2:

```json
{"table":{"columns":["parsel","besin","hedef","oran"],
 "rows":[["P1","N","12","0.46"],["P2","P2O5","6","0.18"],["P3","K2O","10","0.5"],["P4","N","0","0.21"]]},
 "nutrient_column":"hedef","content_column":"oran","output_column":"gubre","decimals":2}
```

Hesap:
- `P1`: 12 / 0.46 = 600/23 = 26.0869… → `26.09`.
- `P2`: 6 / 0.18 = 100/3 = 33.333… → `33.33`.
- `P3`: 10 / 0.5 = 20 → `20.00`.
- `P4`: 0 / 0.21 = 0 → `0.00`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["parsel","besin","hedef","oran","gubre"],
 "rows":[["P1","N","12","0.46","26.09"],["P2","P2O5","6","0.18","33.33"],["P3","K2O","10","0.5","20.00"],["P4","N","0","0.21","0.00"]]}}}
```

Örnek 2 — tam yarı ve farklı `decimals`:

- `{"table":{"columns":["h","r"],"rows":[["1","0.8"]]},"nutrient_column":"h","content_column":"r","output_column":"g","decimals":1}` → 1 / 0.8 = 1.25 → `half_up` → `1.3`: `{"ok":true,"result":{"table":{"columns":["h","r","g"],"rows":[["1","0.8","1.3"]]}}}`.
- Aynı yapıda `rows` `[["5","0.4"],["3","0.33"],["25","1"]]`, `decimals` 0 → 12.5 → `13`; 100/11 = 9.09… → `9`; 25 / 1 = 25 → `25`: `{"ok":true,"result":{"table":{"columns":["h","r","g"],"rows":[["5","0.4","13"],["3","0.33","9"],["25","1","25"]]}}}`.

Örnek 3 — satırsız tablo `{"columns":["h","r"],"rows":[]}`, `decimals` 2, `output_column` `"g"` → `{"ok":true,"result":{"table":{"columns":["h","r","g"],"rows":[]}}}`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): oran `"46"` (yüzde yazımı, > 1), `"0"`, `"-0"`, `"-0.46"`, `"1.01"`, `"46%"`, `"0,46"` ya da `""`; hedef `"-5"`, `" 12"` ya da `""`; `decimals` `9`, `-1`, `2.0` ya da `"2"` (satırsız tabloda da); `nutrient_column` ile `content_column` aynı ad; tabloda olmayan sütun adı (ör. `"Hedef"` varken `"hedef"`); `output_column` tabloda zaten var (ör. `"oran"`) ya da `""`; eksik alan (ör. `output_column`); fazladan alan (ör. `"area_column"`, `"area"` ya da `"nutrient"`).
