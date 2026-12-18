# bmr-mifflin-st-jeor 0.1.0 sözleşmesi

Görev: her satırda kilo, boy, yaş ve cinsiyetten Mifflin-St Jeor denklemiyle bazal (dinlenme) enerji ihtiyacını kcal/gün olarak hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: Mifflin MD, St Jeor ST ve ark., "A new predictive equation for resting energy expenditure in healthy individuals", Am J Clin Nutr 1990; denklem katsayıları olgu olarak verilir, kendi sözlerimle yazıldı (atıf bellekten, doğrulanmadı). Kod kopyalanmadı.

Kapsam: bu beceri tıbbi tanı, diyet reçetesi, kilo verme ya da kalori kısıtlama hedefi, tedavi önerisi değildir. Çıktı yalnız denklemin verdiği sayıdır; hedef kalori, kalori açığı ya da "olması gereken" değer üretilmez. Aktivite katsayısıyla çarpma bu becerinin işi değildir (zincirde `table-column-multiply`). Harris-Benedict, Katch-McArdle ve diğer denklemler kapsam dışıdır; denklem seçen bir alan yoktur.

Girdi: `{"table": ortak tablo, "weight_column": ad, "height_column": ad, "age_column": ad, "sex_column": ad, "female_label": metin, "male_label": metin, "output_column": ad, "decimals": 0–4 tam sayı}`; sekiz alan da zorunlu, başka alan yok.

- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` biçimindedir (yalnız bu iki alan). Sütun adları boş değil ve benzersizdir, her satır başlık genişliğindedir, her hücre JSON dizgisidir.
- Dört girdi sütunu (`weight_column`, `height_column`, `age_column`, `sex_column`) tabloda vardır ve birbirinden farklıdır. `output_column` tabloda yoktur.
- Kilo: kilogram, ondalık metin, > 0. Boy: **santimetre** (metre değil; birim dönüşümü yok), ondalık metin, > 0. `0`, `-0` ve negatif değer geçersizdir. Fizyolojik akla yatkınlık denetimi yoktur.
- Yaş: tam yıl, tam sayı metni: deseni `^[0-9]{1,32}$` (nokta, işaret, boşluk yok; `30.0`, `-30`, `+30`, `30.2` geçersiz; baştaki sıfır kabul edilir, `030` = 30) ve 18 ≤ yaş ≤ 120 (uçlar dahil; `17` ve `121` geçersiz).
- Cinsiyet: hücre `female_label` ya da `male_label` ile birebir eşit olmalıdır (harf duyarlı, kırpma yok: `female_label` `"K"` iken `"k"` ve `"K "` geçersizdir). Başka değer ya da boş hücre geçersizdir. `female_label` ve `male_label` boş olamaz, yalnız boşluk karakterlerinden oluşamaz ve birbirinden farklıdır; satır olmasa da doğrulanır.
- Ad kuralları: istekteki beş sütun adı boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz. Eşleşme birebir dizgi eşitliğidir: harf duyarlıdır, kırpma yapılmaz (`BMR` sütunu varken `bmr` yeni ad olarak kabul edilir).
- Adı geçmeyen sütunlar denetlenmez ve çıktıya değişmeden geçer. Adı geçen sütunda boş hücre (`""`) geçersizdir.
- Yinelenen değerler (aynı danışan kodu iki satırda) denetlenmez; her satır bağımsız hesaplanır. İstek JSON'unda yinelenen anahtar çağrı sözleşmesine göre `INVALID_JSON` hatasıdır (çıkış 2).
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 4 (`2.0`, `"2"`, `true`, `5` geçersiz) ve satır olmasa da doğrulanır.

Hesap:

- BMR = 10 × kilo + 6.25 × boy − 5 × yaş + s; s erkekte (`male_label`) +5, kadında (`female_label`) −161. Birim kcal/gün. Kesin kesirle (Fraction; kayan nokta yok).
- Kesin BMR ≤ 0 çıkarsa (aşırı küçük kilo ve boyda, ör. kilo `1`, boy `1`, yaş 120, kadın: 10 + 6.25 − 600 − 161 = −744.75) bütün girdi geçersizdir. Karar kesin değerle verilir: kesin değer > 0 ise yuvarlanmış yazım `0` olsa da geçerlidir (ör. kesin 0.4, `decimals` 0 → `0`).
- Yazılan değer kesin BMR'den `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `1271.125` → `1271.13`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `1780`, `decimals` 2 → `1780.00`).
- Yazılan değerin tam kısmı en çok 32 basamak olabilir; aşarsa (ör. 32 basamaklı kilo × 10) bütün girdi geçersizdir.

Çıkış: başarı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`. Sütunlar: girdi sütunları aynı sırayla, sonra `output_column`. Satırlar girdi sırasıyla; girdi hücreleri değişmeden kalır. Satırsız tablo: yalnız sütun adı eklenir, `rows` boş dizidir.

Örnek 1 (elle hesap: erkek 10×80 + 6.25×180 − 5×30 + 5 = 800 + 1125 − 150 + 5 = 1780 → `1780.00`; kadın 10×62.4 + 6.25×165.3 − 5×45 − 161 = 624 + 1033.125 − 225 − 161 = 1271.125 → `1271.13`):

```json
{"table":{"columns":["danisan","kilo","boy","yas","cinsiyet"],"rows":[["D-011","80","180","30","E"],["D-012","62.4","165.3","45","K"]]},"weight_column":"kilo","height_column":"boy","age_column":"yas","sex_column":"cinsiyet","female_label":"K","male_label":"E","output_column":"bmr","decimals":2}
```
→
```json
{"ok":true,"result":{"table":{"columns":["danisan","kilo","boy","yas","cinsiyet","bmr"],"rows":[["D-011","80","180","30","E","1780.00"],["D-012","62.4","165.3","45","K","1271.13"]]}}}
```

Örnek 2 (yaş uçları ve `decimals` 0: kadın 10×55 + 6.25×160 − 5×18 − 161 = 550 + 1000 − 90 − 161 = 1299; erkek 10×72.4 + 6.25×171.2 − 5×120 + 5 = 724 + 1070 − 600 + 5 = 1199; kadın 1271.125 → `1271`):

```json
{"table":{"columns":["kod","sex","kg","cm","age"],"rows":[["D-021","female","55","160","18"],["D-022","male","72.4","171.2","120"],["D-023","female","62.4","165.3","45"]]},"weight_column":"kg","height_column":"cm","age_column":"age","sex_column":"sex","female_label":"female","male_label":"male","output_column":"bmr_kcal","decimals":0}
```
→
```json
{"ok":true,"result":{"table":{"columns":["kod","sex","kg","cm","age","bmr_kcal"],"rows":[["D-021","female","55","160","18","1299"],["D-022","male","72.4","171.2","120","1199"],["D-023","female","62.4","165.3","45","1271"]]}}}
```

Örnek 3 (satırsız tablo):

```json
{"table":{"columns":["kilo","boy","yas","cinsiyet"],"rows":[]},"weight_column":"kilo","height_column":"boy","age_column":"yas","sex_column":"cinsiyet","female_label":"K","male_label":"E","output_column":"bmr","decimals":1}
```
→
```json
{"ok":true,"result":{"table":{"columns":["kilo","boy","yas","cinsiyet","bmr"],"rows":[]}}}
```

Geçersiz örnekler (her biri INVALID_INPUT): yaş `"17"`, `"121"`, `"30.0"` ya da `""`; cinsiyet hücresi `"k"` iken `female_label` `"K"`; `female_label` = `male_label`; `male_label` `""`; kilo `"0"`; boy `"-170"`; kesin BMR ≤ 0; `output_column` tabloda zaten var; `age_column` = `weight_column`; `decimals` `"2"`; fazladan `"activity"` alanı.

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `+`, üs, binlik ayraç, boşluk yok; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
