# bmi-class 0.1.0 sözleşmesi

Görev: her satırda kilo (kg) ve boydan (cm) beden kütle indeksini (BKİ) hesaplar, yetişkin WHO sınıf etiketini belirler ve ikisini iki yeni sütun olarak en sona ekler. Kaynak: BKİ'nin genel tanımı (Quetelet indeksi, kg/m²) ve WHO yetişkin BKİ sınıflaması; sınıf sınırları olgu olarak verilir, kendi sözlerimle yazıldı (atıf bellekten, doğrulanmadı). Kod ya da tablo kopyalanmadı.

Kapsam: bu beceri tıbbi tanı, diyet reçetesi, kilo verme ya da kalori kısıtlama hedefi, tedavi önerisi değildir. Çıktı yalnız hesaplanan sayı ve sınıf etiketidir; hedef kilo, "olması gereken" kilo ya da BKİ üretilmez. Yalnız 18 yaş üstü yetişkin kesim noktaları uygulanır; çocuk ve ergen persentilleri, yaşlılara, gebelere ve etnik gruplara özgü kesim noktaları kapsam dışıdır. Beceri yaşı bilmez ve denetlemez: her satıra yetişkin sınırlarını uygular, uygun satırları seçmek zincirin işidir.

Girdi: `{"table": ortak tablo, "weight_column": ad, "height_column": ad, "bmi_column": ad, "class_column": ad, "decimals": 0–4 tam sayı}`; beş alan da zorunlu, başka alan yok.

- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` biçimindedir (yalnız bu iki alan). Sütun adları boş değil ve benzersizdir, her satır başlık genişliğindedir, her hücre JSON dizgisidir.
- `weight_column` kilo sütunudur, birim kilogramdır. `height_column` boy sütunudur, birim **santimetredir** (metre değil; `1.75` 1.75 cm sayılır ve geçerli ama çok büyük bir BKİ verir, beceri birimi tahmin etmez ve dönüştürmez). İki sütun tabloda vardır ve birbirinden farklıdır.
- Kilo ve boy hücreleri ondalık metindir ve > 0'dır (`0`, `-0`, negatif değer geçersiz). Fizyolojik akla yatkınlık denetimi yoktur; tek sınır > 0 ve ondalık metin desenidir.
- `bmi_column` ve `class_column` tabloda yoktur ve birbirinden farklıdır.
- Ad kuralları: istekteki dört ad boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz. Eşleşme birebir dizgi eşitliğidir: harf duyarlıdır (`Kilo` ≠ `kilo`; `BKI` adlı sütun varken `bki` yeni ad olarak kabul edilir), kırpma yapılmaz (`" kilo"` ≠ `"kilo"`).
- Adı geçmeyen sütunlar denetlenmez: içerikleri boş ya da sayısal olmayan metin olabilir, çıktıya değişmeden geçer. Adı geçen sütunda boş hücre (`""`) ya da yalnız boşluklu hücre ondalık metin değildir, geçersizdir.
- Yinelenen değerler (örneğin aynı danışan kodu iki satırda) denetlenmez; her satır bağımsız hesaplanır. İstek JSON'unda yinelenen anahtar ise çağrı sözleşmesine göre `INVALID_JSON` hatasıdır (çıkış 2, "Girdi geçerli JSON değil.").
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 4 (`2.0`, `"2"`, `true`, `5`, `-1` geçersiz) ve satır olmasa da doğrulanır.

Hesap:

- BKİ = kilo / (boy / 100)² = 10000 × kilo / boy², kesin kesirle (Fraction; kayan nokta yok).
- Yazılan BKİ kesin değerden `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `22.85`→`22.9`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `25`, `decimals` 2 → `25.00`).
- Yazılan BKİ'nin tam kısmı en çok 32 basamak olabilir (ondalık metin deseni); yuvarlanmış değer bunu aşarsa (ör. çok küçük boy) bütün girdi geçersizdir.
- Sınıf **kesin** BKİ ile belirlenir, yazılan yuvarlanmış değerle değil. Alt sınır dahil, üst sınır hariçtir:
  - `underweight`: BKİ < 18.5
  - `normal`: 18.5 ≤ BKİ < 25
  - `overweight`: 25 ≤ BKİ < 30
  - `obese_class_1`: 30 ≤ BKİ < 35
  - `obese_class_2`: 35 ≤ BKİ < 40
  - `obese_class_3`: BKİ ≥ 40
- Sınıra tam eşitlik: kesin BKİ tam 18.5 → `normal`, tam 25 → `overweight`, tam 30 → `obese_class_1`, tam 35 → `obese_class_2`, tam 40 → `obese_class_3`. Kesin 24.9975 `decimals` 2 ile `25.00` yazılır ama sınıfı `normal`dır.
- Etiketler bu sabit ASCII dizgileridir; çeviri ya da başka etiket seçeneği yoktur.

Çıkış: başarı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`. Sütunlar: girdi sütunları aynı sırayla, sonra `bmi_column`, sonra `class_column`. Satırlar girdi sırasıyla; girdi hücreleri değişmeden kalır. Satırsız tablo: iki sütun adı eklenir, `rows` boş dizidir (adlar ve `decimals` yine doğrulanır).

Örnek 1 (elle hesap: 70 / 1.75² = 22.857142…→`22.9`; 72.25 / 1.70² = 25 tam → `overweight`; 50 / 1.70² = 17.301…→`17.3`; 118.4 / 1.60² = 46.25 → `46.3`):

```json
{"table":{"columns":["danisan","kilo","boy"],"rows":[["D-011","70","175"],["D-012","72.25","170"],["D-013","50","170"],["D-014","118.4","160"]]},"weight_column":"kilo","height_column":"boy","bmi_column":"bki","class_column":"sinif","decimals":1}
```
→
```json
{"ok":true,"result":{"table":{"columns":["danisan","kilo","boy","bki","sinif"],"rows":[["D-011","70","175","22.9","normal"],["D-012","72.25","170","25.0","overweight"],["D-013","50","170","17.3","underweight"],["D-014","118.4","160","46.3","obese_class_3"]]}}}
```

Örnek 2 (yuvarlama sınıfı değiştirmez: 99.99 / 2.00² = 24.9975 → `25.00` ama `normal`; 74 / 2.00² = 18.5 tam → `normal`; 74.0 / 1.72² = 25.01352…→`25.01`):

```json
{"table":{"columns":["kod","kg","cm"],"rows":[["D-021","99.99","200"],["D-022","74","200"],["D-023","74.0","172"]]},"weight_column":"kg","height_column":"cm","bmi_column":"BKI","class_column":"WHO","decimals":2}
```
→
```json
{"ok":true,"result":{"table":{"columns":["kod","kg","cm","BKI","WHO"],"rows":[["D-021","99.99","200","25.00","normal"],["D-022","74","200","18.50","normal"],["D-023","74.0","172","25.01","overweight"]]}}}
```

Örnek 3 (satırsız tablo, `decimals` 0):

```json
{"table":{"columns":["kilo","boy"],"rows":[]},"weight_column":"kilo","height_column":"boy","bmi_column":"bki","class_column":"sinif","decimals":0}
```
→
```json
{"ok":true,"result":{"table":{"columns":["kilo","boy","bki","sinif"],"rows":[]}}}
```

Geçersiz örnekler (her biri INVALID_INPUT): boy hücresi `"0"`; kilo hücresi `""`; kilo hücresi `"70,2"`; `decimals` `5`; `bmi_column` tabloda zaten var; `bmi_column` = `class_column`; `weight_column` = `height_column`; `weight_column` `"Kilo"` iken tablo sütunu `kilo`; `class_column` `" "`; fazladan `"mode"` alanı.

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `+`, üs, binlik ayraç, baştaki ya da sondaki boşluk yok; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
