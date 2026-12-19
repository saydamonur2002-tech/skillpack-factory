# glycemic-load 0.1.0 sözleşmesi

Görev: her satırda (bir besin porsiyonu) glisemik indeks ve porsiyondaki kullanılabilir karbonhidrattan glisemik yükü (GY) hesaplar, düşük/orta/yüksek sınıf etiketini belirler ve ikisini iki yeni sütun olarak en sona ekler. Kaynak: glisemik yükün genel tanımı, GY = GI × kullanılabilir karbonhidrat (g) / 100 (Salmerón ve ark. 1997; Foster-Powell, Holt ve Brand-Miller 2002); sınıf kesim noktaları yaygın kullanılan değerlerdir ve olgu olarak verilir, kendi sözlerimle yazıldı (atıf bellekten, doğrulanmadı). Kod ya da tablo kopyalanmadı.

Kapsam: bu beceri tıbbi tanı, diyet reçetesi, kilo verme ya da kalori kısıtlama hedefi, tedavi önerisi değildir. Çıktı yalnız hesaplanan sayı ve sınıf etiketidir; hedef ya da "olması gereken" değer üretilmez. Beceride besin tablosu ya da GI veritabanı yoktur: GI değerleri ve karbonhidrat miktarları girdiden gelir, beceri bunları doğrulamaz ya da tamamlamaz. Öğün ya da gün toplamı bu becerinin işi değildir (zincirde `table-group-sum`).

Girdi: `{"table": ortak tablo, "gi_column": ad, "carb_column": ad, "load_column": ad, "class_column": ad, "decimals": 0–4 tam sayı}`; beş alan da zorunlu, başka alan yok.

- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` biçimindedir (yalnız bu iki alan). Sütun adları boş değil ve benzersizdir, her satır başlık genişliğindedir, her hücre JSON dizgisidir.
- `gi_column` glisemik indeks sütunudur (glikoz = 100 ölçeği): ondalık metin, 0 ≤ GI ≤ 100 (uçlar dahil; `100.00000001` ve negatif değer geçersiz, `-0` sıfırdır ve geçerlidir).
- `carb_column` porsiyondaki kullanılabilir karbonhidrat sütunudur, birim gramdır: ondalık metin, ≥ 0 (`0` geçerli, negatif geçersiz). Üst sınır yoktur (ondalık metin deseni dışında).
- İki girdi sütunu tabloda vardır ve birbirinden farklıdır. `load_column` ve `class_column` tabloda yoktur ve birbirinden farklıdır.
- Ad kuralları: istekteki dört ad boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz. Eşleşme birebir dizgi eşitliğidir: harf duyarlıdır, kırpma yapılmaz (`GY` sütunu varken `gy` yeni ad olarak kabul edilir).
- Adı geçmeyen sütunlar (ör. besin adı, öğün) denetlenmez ve çıktıya değişmeden geçer. Adı geçen sütunda boş hücre (`""`) geçersizdir.
- Yinelenen değerler (aynı besin iki satırda) denetlenmez; her satır bağımsız hesaplanır, birleştirme yapılmaz. İstek JSON'unda yinelenen anahtar çağrı sözleşmesine göre `INVALID_JSON` hatasıdır (çıkış 2).
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 4 (`2.0`, `"2"`, `true`, `5` geçersiz) ve satır olmasa da doğrulanır.

Hesap:

- GY = GI × karbonhidrat / 100, kesin kesirle (Fraction; kayan nokta yok).
- Yazılan GY kesin değerden `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `4.785` → `4.79`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `20`, `decimals` 1 → `20.0`). Negatif sıfır yazılmaz (`0.00`).
- Yazılan GY'nin tam kısmı en çok 32 basamak olabilir; yuvarlanmış değer bunu aşarsa (ör. 32 basamaklı karbonhidrat, GI 100, yukarı yuvarlama) bütün girdi geçersizdir.
- Sınıf **kesin** GY ile belirlenir, yazılan yuvarlanmış değerle değil:
  - `low`: GY ≤ 10
  - `medium`: 10 < GY < 20
  - `high`: GY ≥ 20
- Sınıra tam eşitlik: kesin GY tam 10 → `low`, tam 20 → `high`. Kesin 10.0035 `decimals` 2 ile `10.00` yazılır ama sınıfı `medium`dır; kesin 10.01 `decimals` 0 ile `10` yazılır ve sınıfı `medium`dır.
- Etiketler bu sabit ASCII dizgileridir; çeviri ya da başka etiket seçeneği yoktur.

Çıkış: başarı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`. Sütunlar: girdi sütunları aynı sırayla, sonra `load_column`, sonra `class_column`. Satırlar girdi sırasıyla; girdi hücreleri değişmeden kalır. Satırsız tablo: iki sütun adı eklenir, `rows` boş dizidir.

Örnek 1 (elle hesap: 72 × 30 / 100 = 21.6 → `high`; 50 × 20 / 100 = 10 tam → `low`; 40 × 50 / 100 = 20 tam → `high`; 0 × 35 / 100 = 0 → `low`):

```json
{"table":{"columns":["ogun","besin","gi","karb_g"],"rows":[["kahvalti","B-11","72","30"],["kahvalti","B-12","50","20"],["ogle","B-13","40","50"],["ogle","B-14","0","35"]]},"gi_column":"gi","carb_column":"karb_g","load_column":"gy","class_column":"gy_sinif","decimals":1}
```
→
```json
{"ok":true,"result":{"table":{"columns":["ogun","besin","gi","karb_g","gy","gy_sinif"],"rows":[["kahvalti","B-11","72","30","21.6","high"],["kahvalti","B-12","50","20","10.0","low"],["ogle","B-13","40","50","20.0","high"],["ogle","B-14","0","35","0.0","low"]]}}}
```

Örnek 2 (yuvarlama sınıfı değiştirmez: 45 × 22.23 / 100 = 10.0035 → `10.00` ama `medium`; 100 × 9.995 / 100 = 9.995 → `10.00` ve `low`; 38 × 12.6 / 100 = 4.788 → `4.79`):

```json
{"table":{"columns":["besin","GI","KH"],"rows":[["B-21","45","22.23"],["B-22","100","9.995"],["B-23","38","12.6"]]},"gi_column":"GI","carb_column":"KH","load_column":"GL","class_column":"GL_class","decimals":2}
```
→
```json
{"ok":true,"result":{"table":{"columns":["besin","GI","KH","GL","GL_class"],"rows":[["B-21","45","22.23","10.00","medium"],["B-22","100","9.995","10.00","low"],["B-23","38","12.6","4.79","low"]]}}}
```

Örnek 3 (`decimals` 0: 55 × 18.2 / 100 = 10.01 → `10`, `medium`):

```json
{"table":{"columns":["gi","kh"],"rows":[["55","18.2"]]},"gi_column":"gi","carb_column":"kh","load_column":"gy","class_column":"sinif","decimals":0}
```
→
```json
{"ok":true,"result":{"table":{"columns":["gi","kh","gy","sinif"],"rows":[["55","18.2","10","medium"]]}}}
```

Satırsız tablo örneği: `{"table":{"columns":["gi","kh"],"rows":[]},"gi_column":"gi","carb_column":"kh","load_column":"gy","class_column":"sinif","decimals":2}` → `{"ok":true,"result":{"table":{"columns":["gi","kh","gy","sinif"],"rows":[]}}}`.

Geçersiz örnekler (her biri INVALID_INPUT): GI `"101"`, `"-1"` ya da `""`; karbonhidrat `"-0.1"`; `load_column` = `class_column`; `class_column` tabloda zaten var; `gi_column` = `carb_column`; `gi_column` `"gi"` iken tablo sütunu `GI` (tabloda `gi` yoksa); `decimals` `2.0`; fazladan `"meal_total"` alanı.

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `+`, üs, binlik ayraç, boşluk yok; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
