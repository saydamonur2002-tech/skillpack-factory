# lime-requirement 0.1.0 sözleşmesi

Görev: her satırda mevcut toprak pH'ı, hedef pH ve tampon katsayısından, istekte verilen kireç malzemesi etkinlik oranıyla kireç ihtiyacını (ihtiyaç = max(0, hedef − mevcut) × tampon / etkinlik) hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: genel toprak bilimi tanımı: toprağın pH tampon kapasitesi, pH'ı bir birim yükseltmek için gereken saf kireç (CaCO₃ eşdeğeri) miktarıdır; kireç ihtiyacı pH farkı ile bu katsayının çarpımıdır ve kireç malzemesinin etkinliği (CaCO₃ eşdeğeri ile incelik etkinliğinden oluşan etkin nötrleştirme oranı) ihtiyacı malzeme miktarına çevirmek için bölen olarak kullanılır. Kamu malı dayanak: ABD Tarım Bakanlığı Doğal Kaynakları Koruma Hizmeti (USDA NRCS) toprak kalitesi bilgi notları (Soil Quality Indicators: Soil pH; federal hükümet yayını, kamu malı); yalnız tanım ve formül alınmıştır. Hiçbir laboratuvar yorum tablosu, tampon pH (ör. SMP) → kireç dönüşüm tablosu, bitki hedef pH tablosu ya da kireç malzemesi etkinlik değeri beceriye gömülmez; tampon katsayısı, hedef pH ve etkinlik girdidir. Kod alınmamıştır.

Girdi: `{"table": ortak tablo, "current_ph_column": ad, "target_ph_column": ad, "buffer_column": ad, "efficiency": ondalık metin, "output_column": ad, "decimals": 0–8 tam sayı}`; yedi alanın hepsi zorunludur, başka alan yok; üç girdi sütunu adı birbirinden farklıdır. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Bir satır = bir toprak örneği ya da parsel. Tek işlev: doğrusal tampon katsayısıyla pH yükseltme için kireç ihtiyacı.
- Tampon pH ölçümünden (ör. SMP, Adams-Evans, Mehlich tampon pH) katsayı türetme, toprak türüne/organik maddeye göre katsayı seçimi, işleme derinliği düzeltmesi, pH düşürme (kükürt) hesabı, uygulamayı yıllara bölme ve azami tek seferlik doz sınırı yoktur. Bunlar gerekiyorsa zincirde ayrı adımdır (ör. katsayı `table-join` ile bir başvuru tablosundan getirilir).
- Alan çarpanı yoktur: tampon birim alan başına verilirse (ör. kg/da per pH) sonuç da birim alan başınadır. Parsel toplamı zincirde ayrı adımdır (`table-column-multiply`).
- Birim: sonuç tampon katsayısının miktar birimindedir (tampon kg/da per pH ise sonuç kg malzeme/da); birim dönüşümü yoktur.
- **Etkinlik sabit parametredir, sütun değildir ve isteğe bağlı değildir** (`efficiency`): bir çağrıdaki bütün satırlara aynı kireç malzemesi uygulanır. Etkinlik **oran olarak verilir, yüzde değil** (%90 → `0.9`). Saf CaCO₃ eşdeğeri istenirse `1` verilir; varsayılan değer yoktur.

## Girdi değerleri

- `current_ph_column` (mevcut pH M) ve `target_ph_column` (hedef pH Y): her hücre ondalık metin, 0 ≤ değer ≤ 14 (`0`, `-0` ve `14` geçerlidir; `14.01`, `-0.1`, `15` geçersiz). Kesir basamağı sınırı yalnız desendir (`6.25` geçerli).
- `buffer_column` (tampon katsayısı B, birim pH başına kireç miktarı): her hücre ondalık metin, B ≥ 0 (`0` geçerlidir; sonuç sıfır olur). Negatif geçersizdir. Üst sınır yalnız desendir.
- `efficiency` (etkinlik e): JSON metni olarak ondalık metin (JSON sayısı `0.9` geçersiz), 0 < e ≤ 1. `0`, `-0`, negatif ve 1'den büyük değer geçersizdir; böylece yüzde olarak yazılmış `90` geçersizdir. `%` işareti geçersizdir. Satır olmasa da doğrulanır.
- `decimals` (d): JSON tam sayısı (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ d ≤ 8; satır olmasa da doğrulanır.
- `output_column`: JSON dizgisi, boş olmayan, girdi tablosunda bulunmayan ad.

## Hesap

Kesin hesap (Fraction ile tam rasyonel ya da tablo.py'nin 100 basamaklı Decimal bağlamı); kayan nokta ve ara yuvarlama yok. Her satır için:

1. pH farkı Δ = Y − M (kesin).
2. Δ ≤ 0 ise (mevcut pH hedefe eşit ya da yüksek) ihtiyaç 0'dır; bu durum geçersiz değildir. Δ > 0 ise kesin ihtiyaç K = Δ × B / e.
3. K, d kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `52.5` → d = 0'da `53`; `half_even` olsaydı `52`).
4. Sonuç her zaman tam d kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `125` → d = 2'de `125.00`, sıfır ihtiyaç → `0.00`); tam kısımda baştaki sıfır yazılmaz (`0` dışında); negatif sıfır yazılmaz. K ≥ 0 olduğundan negatif sonuç çıkmaz.
- 32 tam basamak sınırı: yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük B ile çok küçük e) bütün girdi geçersizdir. Δ = 0 ya da negatifken B ne kadar büyük olursa olsun sonuç `0`'dır ve bu sınıra takılmaz.

## Çıkış

- Girdi tablosunun bütün sütunları ve satırları aynı sırayla ve hücreleri değiştirilmeden kalır (`6.50` yine `6.50`, `-0` yine `-0`); sonuna `output_column` adlı tek sütun eklenir. Satır sayısı ve sırası değişmez; satırlar sıralanmaz.
- Satırsız tablo: `efficiency` ve `decimals` doğrulanır, adı geçen üç sütunun varlığı ve farklılığı ile `output_column` çakışması denetlenir; yalnız `output_column` adı eklenir, satır yoktur.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`pH` ≠ `ph`), kırpma ve Unicode normalleştirmesi yapılmaz (`"ph "` ≠ `"ph"`); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz: girdi sütunları için tabloda birebir varsa, `output_column` için tabloda yoksa geçerlidir. Boş ad (`""`) her alanda geçersizdir. Üç girdi sütunu tabloda vardır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz; baştaki sıfırlar geçerlidir, `06.5` = 6.5). Adı geçen üç sütunun her hücresi ve `efficiency` buna uyar. Boş hücre (`""`), yalnız boşluk, baştaki/sondaki boşluk (`" 6.5"`), `+` işareti, `.5`, `6.`, virgül (`6,5`), binlik ayraç, `%` işareti ve üslü gösterim (`1e2`) geçersizdir; varsayılan değer yoktur (boş hedef pH hücresi geçersizdir, sıfır sayılmaz).
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş hücre, sayı olmayan metin dahil) olduğu gibi taşınır. Aynı değerli satırlar (yinelenen parsel ya da örnek kimliği dahil) ayrı ayrı hesaplanır; tekillik denetlenmez ve birleştirme yapılmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. (JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur.)
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.

## Elle hesaplanmış örnekler

Değerler yalnız örnektir; laboratuvar yorumu ya da resmî katsayı değildir.

Örnek 1 — etkinlik 0.9, `decimals` 2:

```json
{"table":{"columns":["parsel","ph","hedef","tampon"],
 "rows":[["T1","5.5","6.5","200"],["T2","6.8","6.5","300"],["T3","5.25","6.0","150"],["T4","6.5","6.5","200"],["T5","4.85","6.3","120"]]},
 "current_ph_column":"ph","target_ph_column":"hedef","buffer_column":"tampon",
 "efficiency":"0.9","output_column":"kirec","decimals":2}
```

Hesap:
- `T1`: Δ = 1.0; 1.0 × 200 / 0.9 = 2000/9 = 222.222… → `222.22`.
- `T2`: Δ = −0.3 ≤ 0 → `0.00`.
- `T3`: Δ = 0.75; 0.75 × 150 / 0.9 = 112.5 / 0.9 = 125 → `125.00`.
- `T4`: Δ = 0 → `0.00`.
- `T5`: Δ = 1.45; 1.45 × 120 / 0.9 = 174 / 0.9 = 580/3 = 193.333… → `193.33`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["parsel","ph","hedef","tampon","kirec"],
 "rows":[["T1","5.5","6.5","200","222.22"],["T2","6.8","6.5","300","0.00"],["T3","5.25","6.0","150","125.00"],["T4","6.5","6.5","200","0.00"],["T5","4.85","6.3","120","193.33"]]}}}
```

Örnek 2 — etkinlik 1 (saf eşdeğer), `decimals` 0, tam yarı:

```json
{"table":{"columns":["m","y","b"],"rows":[["4.9","6.4","35"],["5.6","6.0","2.5"],["5.0","6.0","0"]]},
 "current_ph_column":"m","target_ph_column":"y","buffer_column":"b",
 "efficiency":"1","output_column":"k","decimals":0}
```

Hesap: 1.5 × 35 / 1 = 52.5 → `half_up` → `53`; 0.4 × 2.5 = 1 → `1`; tampon 0 → `0`.

```json
{"ok":true,"result":{"table":{"columns":["m","y","b","k"],"rows":[["4.9","6.4","35","53"],["5.6","6.0","2.5","1"],["5.0","6.0","0","0"]]}}}
```

Örnek 3 — satırsız tablo `{"columns":["m","y","b"],"rows":[]}`, `efficiency` `"0.9"`, `decimals` 2, `output_column` `"k"` → `{"ok":true,"result":{"table":{"columns":["m","y","b","k"],"rows":[]}}}`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): pH hücresi `"14.5"`, `"-1"`, `""`, `" 6.5"` ya da `"6,5"` (mevcut ya da hedef sütununda); tampon `"-10"`; `efficiency` `"0"`, `"-0"`, `"90"` (yüzde yazımı), `"1.1"`, `"90%"`, JSON sayısı `0.9` ya da alanın hiç verilmemesi (satırsız tabloda da); `decimals` `9`, `-1`, `2.0` ya da `"2"`; iki girdi sütunu adının aynı olması (ör. `current_ph_column` ve `target_ph_column` ikisi de `"ph"`); tabloda olmayan sütun adı; `output_column` tabloda zaten var (ör. `"tampon"`) ya da `""`; fazladan alan (ör. `"efficiency_column"`, `"depth"` ya da `"area_column"`).
