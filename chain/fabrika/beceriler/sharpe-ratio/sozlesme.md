# sharpe-ratio 0.1.0 sözleşmesi

Görev: bir dönem getirisi serisinden gözlem sayısını, aritmetik ortalamayı, örneklem standart sapmasını, yıllıklandırılmış oynaklığı ve yıllıklandırılmış Sharpe oranını hesaplayıp tek satırlık özet tablo olarak yazar. Kaynak: Sharpe oranının genel tanımı (W. F. Sharpe'ın 1966'da ödül/oynaklık oranı olarak önerdiği ölçü: risksiz orana göre fazla getirinin getirinin standart sapmasına oranı; formül kamuya açık genel bilgidir, makale metni kullanılmamıştır) ve NIST/SEMATECH e-Handbook of Statistical Methods, bölüm 1.3.5.6 "Measures of Scale" (ABD hükümeti belgesi, kamu malı): örneklem standart sapması (n − 1 paydalı). Yıllıklandırmanın √(yılda dönem sayısı) ile çarpma biçimi bu sözleşmenin kendi seçimidir. Metin, tablo ya da kod kopyalanmamıştır; tanımlar bu sözleşmenin kendi sözleriyledir.

Girdi: `{"table": ortak tablo, "return_column": ad, "risk_free_rate": ondalık metin, "periods_per_year": tam sayı, "count_column": ad, "mean_column": ad, "stdev_column": ad, "annual_volatility_column": ad, "sharpe_column": ad, "decimals": tam sayı}`; on alan da zorunludur, başka alan yok.

Sonuç: `{"table": {"columns": [count_column, mean_column, stdev_column, annual_volatility_column, sharpe_column], "rows": [[n, ortalama, sd, yıllık oynaklık, sharpe]]}}`; her zaman tam bir satır. Çıkış yeni tablodur: girdi tablosunun sütunları çıkışa aktarılmaz; beş çıkış adının girdi tablosunda bulunması sorun değildir.

## Kapsam

- Bir satır = bir dönem getirisi, kesir olarak (`0.0123` = %1,23; yüzde değil). Bütün dönemler aynı uzunluktadır (ör. hepsi aylık); beceri bunu denetleyemez. Satır sırası sonucu değiştirmez.
- `risk_free_rate` getirilerle aynı dönem uzunluğunda, dönemlik risksiz orandır (aylık getiriler için aylık oran), kesir olarak. Beceri yıllık orandan dönemlik orana çevirme yapmaz.
- `periods_per_year` yılda kaç dönem olduğudur (aylık 12, haftalık 52, günlük işlem günü sayısı gibi); kullanıcının seçimidir, beceri takvimden çıkarmaz.
- Tanımlar (n gözlem sayısı, x_i getiriler, rf dönemlik risksiz oran, p `periods_per_year`):
  - ortalama μ = Σ x_i / n (aritmetik);
  - örneklem varyansı V = Σ (x_i − μ)² / (n − 1); standart sapma sd = √V;
  - yıllık oynaklık = sd × √p;
  - Sharpe = (μ − rf) × √p / sd.
- Kapsam dışı: geometrik ortalama, yıllıklandırılmış bileşik getiri, Sortino oranı, aşağı yönlü sapma, bilgi oranı, anakütle (n paydalı) standart sapması, otokorelasyon düzeltmesi, eksik dönem doldurma.
- Beceri yatırım tavsiyesi, alım-satım emri ya da SPK lisanslı yatırım danışmanlığı değildir; yalnız verilen seriden aritmetik hesap yapar.

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler (adı geçmeyen sütunlarda da) JSON metnidir. Metin olmayan hücre girdiyi geçersiz yapar.
- Adlar birebir dizgidir: kırpma ve Unicode normalleştirmesi yoktur, harf duyarlıdır (`Getiri` ≠ `getiri`); yalnız `""` boş sayılır; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız tam o adla eşleşir.
- `return_column` tabloda vardır. Beş çıkış adı (`count_column`, `mean_column`, `stdev_column`, `annual_volatility_column`, `sharpe_column`) boş olmayan ve birbirinden farklı metinlerdir; aynı ad iki kez verilirse girdi geçersizdir.
- Tablo en az 2 satırdır; satırsız ve tek satırlı tablo geçersizdir (n − 1 paydası).
- Getiri hücresi ondalık metindir; işareti serbesttir. Değer aralığı denetlenmez: −1'den küçük getiri (kaldıraçlı kayıp) de kabul edilir. Boş hücre (`""`) geçersizdir; eksik dönem atlanmaz.
- Bütün getiriler sayısal değerce eşitse (sd = 0; `0.02` ile `0.020` eşittir) Sharpe tanımsızdır ve girdi geçersizdir.
- `risk_free_rate` ondalık metindir; eksi olabilir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır). Boşluk içeren hücre, `+5`, `5.`, `.5`, `1e3`, `%2`, virgüllü yazım geçersizdir.
- `periods_per_year` JSON tam sayısıdır, 1 ≤ p ≤ 366 (`12.0`, `"12"`, `true`, `null`, `0`, `367` geçersiz).
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz). Beş değer de bu basamakla yazılır.
- Adı geçmeyen sütunların içeriği denetlenmez ve çıkışa aktarılmaz.

## Hesap

- μ ve V kesin kesirle (Fraction) hesaplanır. Kayan nokta, `math.sqrt`, Decimal karekökü ve Decimal yaklaşığı kullanılmaz.
- Yuvarlama `half_up`'tır (tam yarıda sıfırdan uzağa); d = `decimals`. Her değer kesin tanımından tek adımda yuvarlanır; bir değer yuvarlanmış başka bir değerden türetilmez.
- `count`: n, ondalıksız tam sayı metni.
- `mean`: kesin μ, d basamağa `half_up`.
- Karekök kuralı: X ≥ 0 rasyonel için √X'in d basamağa `half_up` yuvarlanmışı N × 10^−d'dir; N, (2N − 1)² ≤ 4 × X × 10^(2d) koşulunu sağlayan en büyük tam sayıdır (koşulu sağlayan pozitif tam sayı yoksa N = 0). Hesap yolu (bağlayıcı değil, aynı sonucu verir): Y = ⌊4 × X × 10^(2d)⌋ (kesin tam kısım), N = ⌊(isqrt(Y) + 1) / 2⌋; `math.isqrt` kullanılabilir. Bu yöntem √X tam bir yarım noktadaysa da (ör. √X = 1.25, d = 1 → `1.3`) kesin `half_up` sonucunu verir.
- `stdev`: √V, karekök kuralıyla.
- `annual_volatility`: sd × √p = √(V × p), karekök kuralıyla X = V × p.
- `sharpe`: e = μ − rf (kesin). Sharpe'ın mutlak değeri √(e² × p / V)'dir; karekök kuralıyla X = e² × p / V ile N bulunur; e < 0 ise yazılan değer −N × 10^−d'dir, e ≥ 0 ise N × 10^−d. Böylece işaret ve bölme de kesin tamsayı karşılaştırmasıyla, eksi değerde sıfırdan uzağa yuvarlanır. e = 0 ise sonuç sıfırdır.
- Yazım: beş değerden `count` dışındakiler her zaman tam d kesir basamağıyla yazılır (d 0 ise nokta yazılmaz). Negatif sıfır yazılmaz (`-0.00001` ortalama, d 2 → `0.00`; yuvarlanmış Sharpe 0 ise `0.00`).
- Yazılacak herhangi bir değerin tam kısmı 32 basamağı aşarsa (yuvarlanmış metin `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` desenine sığmazsa; ör. çok büyük getirilerde oynaklık ya da çok küçük sd'de Sharpe) bütün girdi geçersizdir.
- Kayan nokta kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[count_column,mean_column,stdev_column,annual_volatility_column,sharpe_column],"rows":[[...]]}}}`; sütun sırası tam olarak budur, tek satır.

## Hata

- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Bozuk JSON ve yinelenen JSON anahtarı protokol gereği `INVALID_JSON`'dur.

## Örnekler (elle hesaplanmış)

Örnek 1 (aylık getiriler, irrasyonel sonuçlar, `decimals` 4):

Girdi:

```json
{"table":{"columns":["ay","r","not"],"rows":[["A1","0.01",""],["A2","0.03",""],["A3","-0.02","dusus"],["A4","0.06",""]]},"return_column":"r","risk_free_rate":"0.004","periods_per_year":12,"count_column":"n","mean_column":"ortalama","stdev_column":"sd","annual_volatility_column":"yillik_oynaklik","sharpe_column":"sharpe","decimals":4}
```

Elle hesap:

- n = 4; μ = 0.08 / 4 = 0.02 → `0.0200`.
- Sapmalar −0.01, 0.01, −0.04, 0.04; kareler toplamı 0.0001 + 0.0001 + 0.0016 + 0.0016 = 0.0034; V = 0.0034 / 3 = 17/15000.
- sd = √(17/15000) ≈ 0.0336650; Y = ⌊4 × 17/15000 × 10^8⌋ = ⌊453333.3…⌋ = 453333, isqrt = 673, N = ⌊674/2⌋ = 337 → `0.0337`.
- Yıllık oynaklık = √(12 × 17/15000) = √0.0136 ≈ 0.1166190 → `0.1166`.
- e = 0.02 − 0.004 = 0.016; Sharpe² = 0.016² × 12 / (17/15000) = 46.08 / 17 ≈ 2.7106; Sharpe ≈ 1.6463864 → `1.6464`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["n","ortalama","sd","yillik_oynaklik","sharpe"],"rows":[["4","0.0200","0.0337","0.1166","1.6464"]]}}}
```

Örnek 2 (tam yarıdaki Sharpe, iki işaret, `decimals` 1): getiriler `0`, `0.2`, `0.4`; `periods_per_year` 4.

- n = 3; μ = 0.2 → `0.2`; V = (0.04 + 0 + 0.04) / 2 = 0.04; sd = 0.2 → `0.2`; yıllık oynaklık = 0.2 × 2 = 0.4 → `0.4`.
- `risk_free_rate` `"0.075"`: e = 0.125; Sharpe = 0.125 × 2 / 0.2 = 1.25 tam yarıda; X = 1.5625, Y = 4 × 1.5625 × 100 = 625, isqrt = 25, N = 13 → `1.3`. Satır `["3","0.2","0.2","0.4","1.3"]`.
- `risk_free_rate` `"0.325"`: e = −0.125; Sharpe = −1.25 → sıfırdan uzağa → `-1.3`. Satır `["3","0.2","0.2","0.4","-1.3"]`.

Örnek 2'nin ilk durumu tam olarak:

```json
{"table":{"columns":["r"],"rows":[["0"],["0.2"],["0.4"]]},"return_column":"r","risk_free_rate":"0.075","periods_per_year":4,"count_column":"count","mean_column":"mean","stdev_column":"stdev","annual_volatility_column":"annual_volatility","sharpe_column":"sharpe","decimals":1}
```

→ `{"ok":true,"result":{"table":{"columns":["count","mean","stdev","annual_volatility","sharpe"],"rows":[["3","0.2","0.2","0.4","1.3"]]}}}`

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): tek satırlı ya da satırsız tablo; getiriler `0.02`, `0.020`, `0.02` (sd = 0); getiri `""`; `periods_per_year` `0`, `367` ya da `12.0`; `risk_free_rate` `"%1"`; `mean_column` ile `stdev_column` aynı ad; `return_column` tabloda yok; `decimals` `9`.
