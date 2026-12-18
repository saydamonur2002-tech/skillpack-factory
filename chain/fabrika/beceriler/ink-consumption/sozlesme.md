# ink-consumption 0.1.0 sözleşmesi

Görev: her satırda baskı alanı, mürekkep kaplama oranı ve tirajdan, istekte verilen sarfiyat katsayısı ve fire oranıyla mürekkep tüketimini gram olarak hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: alan ağırlıklı kütle tanımı (kütle = kaplanan alan × birim alan sarfiyatı); kamuya açık genel tanım, belirli bir standardın tablosu kullanılmaz. Sarfiyat katsayısı bir kaynaktan alınmaz, kullanıcı verir.

Uygulama: 097-02 Mürekkep tüketimi (zincir: csv-table-read → ink-consumption → table-xlsx-write). Beceri yalnız tüketim adımını yapar; renkleri, işleri ya da satırları toplamaz (toplam gerekiyorsa zincirde table-group-sum kullanılır).

Sektör notu: hiçbir çıktı resmî fiyat teklifi, renk yönetimi (ICC profili) sonucu, prova onayı, sipariş taahhüdü ya da tedarikçi belgesi değildir. Sonuç, verilen katsayıyla yapılmış bir tahmindir.

Girdi: `{"table": ortak tablo, "area_column": ad, "coverage_column": ad, "run_column": ad, "area_unit": "m2" | "cm2", "ink_factor": ondalık metin, "waste_rate": ondalık metin, "output_column": ad, "decimals": 0–8 tam sayı}`; `waste_rate` isteğe bağlıdır, diğerleri zorunludur; başka alan yok. Üç girdi sütun adı birbirinden farklıdır.

- Bir satır = bir işin bir rengi (bir baskı ünitesi). Renk başına ayrı hesap gerekiyorsa her renk ayrı satırdır; renk adı ya da iş kodu adı geçmeyen sütunlarda taşınır ve denetlenmez.
- Baskı alanı: bir tabakada (bir baskıda) o rengin basıldığı alan, ondalık metin ve > 0. Birimi bütün satırlar için `area_unit` ile sabitlenir: `"m2"` (m²) ya da `"cm2"` (cm²; m² değeri = cm² değeri / 10 000). Satır başına karışık birim yoktur. `area_unit` yalnız bu iki küçük harfli değerden biri olabilir (`"M2"`, `"m²"` geçersiz); aynı hesabın birim parametresidir, ayrı görev seçmez (standart §3).
- Kaplama oranı: ondalık metin, 0 ≤ kaplama ≤ 1 (0 ve 1 dahil; `-0` sıfırdır). Yüzde değil orandır (`25` geçersiz, `0.25` geçerli).
- Tiraj: ondalık metin, tam sayı değerli (`1000.0` tam sayıdır ve 1000 sayılır, `2.5` geçersiz) ve > 0.
- `ink_factor`: %100 kaplamada birim alana düşen mürekkep kütlesi, g/m², ondalık metin ve > 0. Değer kâğıt, mürekkep türü, baskı yöntemi ve makine ayarına bağlıdır; beceri varsayılan değer vermez, verilen değeri doğrulamaz. Örneklerdeki katsayılar uydurmadır.
- `waste_rate` (fire oranı): ondalık metin, 0 ≤ fire ≤ 1. Alan yoksa fire 0 sayılır. Alan varsa doğrulanır; `null` ya da boş dizgi geçersizdir.
- `ink_factor`, `waste_rate`, `area_unit` ve `decimals` satır olmasa da doğrulanır.
- Hesap kesin kesirle (Fraction) yapılır, kayan nokta yoktur: tüketim_g = alan_m² × kaplama × tiraj × ink_factor × (1 + fire). Sonuç birimi gramdır (kilogram dönüşümü yapılmaz).
- Yazım: kesin sonuç `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; değerler negatif olmadığından yukarı: `0.165`, `decimals` 2 → `0.17`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; kaplama 0 iken sonuç `0.00`, `decimals` 0 ise `0`). Ara sonuç yuvarlanmaz. Çıkışta `-0` yazılmaz.
- Yuvarlanmış sonuç ondalık metin desenine sığmalıdır (en çok 32 tam basamak); sığmayan tek bir sonuç bütün girdiyi INVALID_INPUT yapar.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0 ≤ `decimals` ≤ 8.
- Satırlar ve sütunlar korunur: girdi tablosunun bütün sütunları aynı sırayla, ardından `output_column`; satırlar girdi sırasıyla. Yinelenen satırlar ayrı ayrı hesaplanır; anahtar sütunu yoktur.
- Satırsız tablo: yalnız sütun adı eklenir, `rows` boş kalır.
- Başarı yanıtı her zaman `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}` sarmalıyla verilir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; virgül, artı işareti, üs gösterimi, yüzde işareti ve baştaki/sondaki boşluk geçersiz; baştaki sıfır kabul edilir ve sayısal değer kullanılır); hem hücreler hem `ink_factor` ve `waste_rate` buna uyar.
- Boş hücre (`""`) adı geçen üç sütunda geçersizdir. Bütün hücreler JSON dizgisidir; adı geçmeyen sütunların içeriği (boş dizgi dahil) denetlenmez ve aynen korunur.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır, kırpma yapılmaz. İstekteki her ad boş olmayan dizgidir ve yalnız boşluk karakterlerinden (Python `str.isspace()` anlamında) oluşamaz. Adı geçmeyen tablo sütun adları yalnız ortak tablo kuralıyla denetlenir.
- Her satır başlık genişliğindedir; sütun adları benzersizdir; adı geçen sütunlar tabloda vardır; `output_column` tabloda yoktur.
- JSON'da yinelenen anahtar, eksik zorunlu alan, fazla alan ya da yanlış tip geçersizdir.
- Belirlenimlilik: sonuç yalnız girdiye bağlıdır; saat, yerel ayar, ortam değişkeni ve kayan nokta kullanılmaz. Aynı girdi her işletim sisteminde bayt bayt aynı yanıtı verir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnek 1 (m², fire var; kaplama 1, tiraj 1, kaplama 0 sınırları)

Girdi:

```json
{"table":{"columns":["is","renk","alan","kaplama","tiraj"],"rows":[["IS-31","C","0.62","0.25","1000"],["IS-31","K","0.62","1","1"],["IS-31","Y","0.62","0","3000"]]},"area_column":"alan","coverage_column":"kaplama","run_column":"tiraj","area_unit":"m2","ink_factor":"1.2","waste_rate":"0.04","output_column":"murekkep_g","decimals":2}
```

Elle hesap (1 + fire = 1.04):

- C: 0.62 × 0.25 = 0.155 m²; × 1000 = 155 m²; × 1.2 = 186 g; × 1.04 = 193.44 g → `193.44`.
- K: 0.62 × 1 × 1 = 0.62 m²; × 1.2 = 0.744 g; × 1.04 = 0.77376 g → `0.77`.
- Y: kaplama 0 → 0 g → `0.00`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["is","renk","alan","kaplama","tiraj","murekkep_g"],"rows":[["IS-31","C","0.62","0.25","1000","193.44"],["IS-31","K","0.62","1","1","0.77"],["IS-31","Y","0.62","0","3000","0.00"]]}}}
```

## Örnek 2 (cm², fire alanı yok, tam yarı)

Girdi:

```json
{"table":{"columns":["is","renk","alan_cm2","kaplama","tiraj"],"rows":[["IS-32","M","6000","0.25","1"],["IS-32","C","2480","0.4","2000"]]},"area_column":"alan_cm2","coverage_column":"kaplama","run_column":"tiraj","area_unit":"cm2","ink_factor":"1.1","output_column":"g","decimals":2}
```

Elle hesap (fire 0):

- M: 6000 / 10 000 = 0.6 m²; × 0.25 = 0.15; × 1 = 0.15; × 1.1 = 0.165 g. Üçüncü basamak tam yarı: `half_up` → `0.17` (`half_even` `0.16` verirdi; yanlış).
- C: 2480 / 10 000 = 0.248 m²; × 0.4 = 0.0992; × 2000 = 198.4; × 1.1 = 218.24 g → `218.24`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["is","renk","alan_cm2","kaplama","tiraj","g"],"rows":[["IS-32","M","6000","0.25","1","0.17"],["IS-32","C","2480","0.4","2000","218.24"]]}}}
```

## Örnek 3 (satırsız tablo)

Girdi: `{"table":{"columns":["alan","kaplama","tiraj"],"rows":[]},"area_column":"alan","coverage_column":"kaplama","run_column":"tiraj","area_unit":"m2","ink_factor":"1.2","output_column":"g","decimals":1}`

Çıktı (çıkış 0): `{"ok":true,"result":{"table":{"columns":["alan","kaplama","tiraj","g"],"rows":[]}}}`

## Geçersiz örnekler (her biri çıkış 2, yukarıdaki hata yanıtı)

- Kaplama `"1.2"` (1'den büyük), `"25"` (yüzde) ya da `"-0.1"`.
- Tiraj `"0"`, `"2.5"` ya da `""`.
- Alan `"0"` (> 0 değil).
- `ink_factor` `"0"` ya da `"-1"`; `waste_rate` `"1.2"` ya da `""`.
- `area_unit` `"M2"`, `"mm2"` ya da eksik.
- Fazla alan (ör. `"colors":4`), `output_column` tabloda zaten var, adı geçen sütun tabloda yok.
