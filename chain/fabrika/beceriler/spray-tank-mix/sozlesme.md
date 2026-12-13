# spray-tank-mix 0.1.0 sözleşmesi

Görev: her satırda alan, uygulama dozu ve püskürtme hacminden, istekte verilen tank hacmiyle toplam su miktarını, tank sayısını, dolu tank başına ürün miktarını ve son tankın ürün miktarını hesaplar ve dört yeni sütun olarak en sona ekler. Kaynak: pülverizatör kalibrasyonunun genel tanımı: püskürtme hacmi birim alana atılan karışım (su) miktarıdır; bir dolu tankın kapladığı alan = tank hacmi / püskürtme hacmi; tank başına ürün = alan başına doz × bir tankın kapladığı alan. Kamu malı dayanak: ABD Çevre Koruma Ajansı (US EPA) Label Review Manual'daki uygulama dozunun birim alan başına ürün miktarı olarak ifade edilmesi (federal hükümet yayını, kamu malı); yalnız tanım ve formül alınmıştır. Hiçbir ilaç etiketi, ürün dozu, önerilen püskürtme hacmi ya da tank hacmi beceriye gömülmez; hepsi girdidir. Kod alınmamıştır.

Girdi: `{"table": ortak tablo, "area_column": ad, "rate_column": ad, "volume_column": ad, "tank_volume": ondalık metin, "decimals": 0–8 tam sayı}`; altı alanın hepsi zorunludur, başka alan yok; üç girdi sütunu adı birbirinden farklıdır. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Bir satır = bir parsel (ya da bir uygulama) için bir ürün. Tek işlev: tek ürün, tek tank hacmiyle tank planı.
- Birden çok ürünün aynı tankta karışımı, karışım sırası, uyumluluk, ürün yoğunluğu/formülasyon dönüşümü (ör. % etken madde → ürün), nozul debisi ve ilerleme hızından püskürtme hacmi türetme (kalibrasyon ölçümü), ölü hacim/kalan karışım payı, tanklar arasında eşit bölüştürme ve parsellerin toplanması yoktur. Bunlar gerekiyorsa zincirde ayrı adımdır (ör. parsel toplamı `table-group-sum`, birden çok ürün ayrı satır).
- Birimler: alan da, doz birim alan başına ürün miktarı (ör. L/da ya da kg/da), püskürtme hacmi L/da, tank hacmi L. Ürün sütunları dozun ürün birimindedir (doz L/da ise ürün L). Birim dönüşümü yoktur; dekar yerine hektar kullanılacaksa alan, doz ve hacim aynı alan birimiyle verilir (sonuç aynı olur).
- **Tank hacmi sabit parametredir, sütun değildir** (`tank_volume`): bir çağrıdaki bütün satırlar aynı tankla hesaplanır.

## Girdi değerleri

- `area_column` (alan A): her hücre ondalık metin, A ≥ 0. **Sıfır alan geçerlidir** (`0`, `-0`): toplam su `0`, tank sayısı `0`, son tank ürünü `0`; dolu tank başına ürün yine hesaplanır (alandan bağımsız kalibrasyon değeridir). Negatif geçersizdir.
- `rate_column` (doz R, ürün/da): her hücre ondalık metin, R ≥ 0 (`0` geçerlidir; iki ürün sütunu sıfır olur). Negatif geçersizdir.
- `volume_column` (püskürtme hacmi V, L/da): her hücre ondalık metin, **V > 0**. **Sıfır hacim geçersizdir** (`0`, `-0`; bir tankın kapladığı alan tanımsızdır); negatif geçersizdir.
- `tank_volume` (tank hacmi T, L): JSON metni olarak ondalık metin (JSON sayısı `600` geçersiz), T > 0 (`0`, `-0`, negatif geçersiz). Satır olmasa da doğrulanır.
- `decimals` (d): JSON tam sayısı (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ d ≤ 8; satır olmasa da doğrulanır. Tank sayısına uygulanmaz.

## Hesap

Kesin hesap (Fraction ile tam rasyonel ya da tablo.py'nin 100 basamaklı Decimal bağlamı); kayan nokta ve ara yuvarlama yok. Her satır için, hepsi kesin değerlerden:

1. Toplam su W = A × V (L).
2. Tank sayısı n = ⌈W / T⌉ (kesin W ve T ile; yuvarlanmış W kullanılmaz). W = 0 ise n = 0. W, T'nin tam katıysa n = W / T (fazladan tank yok).
3. Dolu tank başına ürün Pd = R × T / V (bir tankın kapladığı alan T / V da × doz). n'den bağımsızdır; n = 0 ya da 1 olsa da yazılır.
4. Son tank: n ≥ 1 ise son tanktaki su Ws = W − (n − 1) × T (0 < Ws ≤ T) ve son tank ürünü Ps = R × Ws / V (son tankın kapladığı kalan alan A − (n − 1) × T / V da × doz). W, T'nin tam katıysa son tank doludur ve Ps = Pd. n = 1 ise tek tank son tanktır (Ps ≤ Pd). n = 0 ise Ps = 0.
5. Yuvarlama: W, Pd ve Ps ayrı ayrı d kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `2.45` → d = 1'de `2.5`; `half_even` olsaydı `2.4`). Yuvarlanmış değerler arasında uzlaştırma yapılmaz ((n − 1) × Pd + Ps toplamının yuvarlanmış A × R'ye eşit çıkması güvence edilmez).
- Biçim: `total_water`, `product_per_full_tank`, `product_last_tank` her zaman tam d kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `750` → d = 2'de `750.00`); `tank_count` ondalıksız tam sayı metnidir (`0`, `2`; nokta, işaret, baştaki sıfır yok). Tam kısımda baştaki sıfır yazılmaz (`0` dışında); negatif sıfır yazılmaz. Bütün sonuçlar ≥ 0'dır.
- 32 tam basamak sınırı: yazılan dört değerden herhangi birinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük alan × hacim ya da çok küçük tank) bütün girdi geçersizdir.

## Çıkış

- Girdi tablosunun bütün sütunları ve satırları aynı sırayla ve hücreleri değiştirilmeden kalır (`25.0` yine `25.0`, `-0` yine `-0`); sonuna sırasıyla sabit adlı `total_water`, `tank_count`, `product_per_full_tank`, `product_last_tank` sütunları eklenir. Satır sayısı ve sırası değişmez; satırlar sıralanmaz.
- Bu dört addan biri girdi tablosunda zaten varsa girdi geçersizdir (birebir eşitlik, harf duyarlı: `Tank_Count` sorun değildir ve aynen taşınır).
- Satırsız tablo: `tank_volume` ve `decimals` doğrulanır, adı geçen üç sütunun varlığı ve farklılığı ile dört sabit adın çakışması denetlenir; yalnız dört sütun adı eklenir, satır yoktur.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Alan` ≠ `alan`), kırpma ve Unicode normalleştirmesi yapılmaz (`"alan "` ≠ `"alan"`); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, tabloda birebir varsa geçerlidir. Boş ad (`""`) geçersizdir. Üç girdi sütunu tabloda vardır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz; baştaki sıfırlar geçerlidir, `025` = 25). Adı geçen üç sütunun her hücresi ve `tank_volume` buna uyar. Boş hücre (`""`), yalnız boşluk, baştaki/sondaki boşluk (`" 25"`), `+` işareti, `.5`, `5.`, virgül (`0,15`), binlik ayraç, `%` işareti ve üslü gösterim (`1e2`) geçersizdir; varsayılan değer yoktur.
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş hücre, sayı olmayan metin dahil) olduğu gibi taşınır. Aynı değerli satırlar (yinelenen parsel ya da ürün kimliği dahil) ayrı ayrı hesaplanır; tekillik denetlenmez ve birleştirme yapılmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. (JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur.)
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.

## Elle hesaplanmış örnekler

Değerler yalnız örnektir; ilaç etiketi verisi değildir.

Örnek 1 — tank 600 L, `decimals` 2:

```json
{"table":{"columns":["parsel","alan","doz","hacim"],
 "rows":[["F1","25","0.15","30"],["F2","40","0.2","15"],["F3","12.5","0.075","20"],["F4","0","0.15","30"]]},
 "area_column":"alan","rate_column":"doz","volume_column":"hacim","tank_volume":"600","decimals":2}
```

Hesap:
- `F1`: W = 25 × 30 = 750; n = ⌈750/600⌉ = 2; Pd = 0.15 × 600 / 30 = 3; Ws = 750 − 600 = 150, Ps = 0.15 × 150 / 30 = 0.75 → `750.00`, `2`, `3.00`, `0.75`.
- `F2`: W = 40 × 15 = 600 (tank hacminin tam katı); n = 1; Pd = 0.2 × 600 / 15 = 8; Ws = 600 (dolu), Ps = 8 → `600.00`, `1`, `8.00`, `8.00`.
- `F3`: W = 12.5 × 20 = 250; n = 1; Pd = 0.075 × 600 / 20 = 2.25; Ws = 250, Ps = 0.075 × 250 / 20 = 0.9375 → `0.94` → `250.00`, `1`, `2.25`, `0.94`.
- `F4`: alan 0 → W = 0, n = 0, Pd = 3, Ps = 0 → `0.00`, `0`, `3.00`, `0.00`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["parsel","alan","doz","hacim","total_water","tank_count","product_per_full_tank","product_last_tank"],
 "rows":[["F1","25","0.15","30","750.00","2","3.00","0.75"],
         ["F2","40","0.2","15","600.00","1","8.00","8.00"],
         ["F3","12.5","0.075","20","250.00","1","2.25","0.94"],
         ["F4","0","0.15","30","0.00","0","3.00","0.00"]]}}}
```

Örnek 2 — tank 400 L, `decimals` 1, tam yarı:

```json
{"table":{"columns":["a","r","v"],"rows":[["7","0.35","35"],["20","1","30"]]},
 "area_column":"a","rate_column":"r","volume_column":"v","tank_volume":"400","decimals":1}
```

Hesap:
- 1. satır: W = 245; n = 1; Pd = 0.35 × 400 / 35 = 4 → `4.0`; Ps = 0.35 × 245 / 35 = 2.45 → `half_up` → `2.5`.
- 2. satır: W = 600; n = ⌈1.5⌉ = 2; Pd = 1 × 400 / 30 = 13.333… → `13.3`; Ws = 200, Ps = 200 / 30 = 6.666… → `6.7`.

```json
{"ok":true,"result":{"table":{"columns":["a","r","v","total_water","tank_count","product_per_full_tank","product_last_tank"],
 "rows":[["7","0.35","35","245.0","1","4.0","2.5"],["20","1","30","600.0","2","13.3","6.7"]]}}}
```

Örnek 3 — satırsız tablo `{"columns":["a","r","v"],"rows":[]}`, `tank_volume` `"400"`, `decimals` 2 → `{"ok":true,"result":{"table":{"columns":["a","r","v","total_water","tank_count","product_per_full_tank","product_last_tank"],"rows":[]}}}`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): hacim `"0"`, `"-0"` ya da `"-15"`; alan `"-1"`, `""` ya da `" 25"`; doz `"-0.1"` ya da `"0,15"`; `tank_volume` `"0"`, `"-600"`, JSON sayısı `600` ya da `"600 L"` (satırsız tabloda da); `decimals` `9`, `-1`, `2.0` ya da `"2"`; iki girdi sütunu adının aynı olması; tabloda olmayan sütun adı; tabloda zaten `total_water`, `tank_count`, `product_per_full_tank` ya da `product_last_tank` adlı sütun bulunması; eksik alan (ör. `tank_volume`); fazladan alan (ör. `"tank_volume_column"`, `"output_column"` ya da `"products"`).
