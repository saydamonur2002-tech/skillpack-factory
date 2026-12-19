# exam-net-score 0.1.0 sözleşmesi

Görev: her satırda doğru ve yanlış sayısından, yanlış götürü katsayısıyla neti, netten de taban puan ve net başına puanla puanı hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: çoktan seçmeli sınavlarda yaygın yanlış götürü hesabı, net = doğru − yanlış / k ("k yanlış bir doğruyu götürür"); puan = taban + net × net başına puan. Formül sayısal olgu olarak, kendi sözlerimizle verilir; atıf bellekten yapılmıştır, doğrulanmadı. ÖSYM, MEB ya da yayınevi belgelerinden metin ya da tablo alınmamıştır.

Bu beceri resmî sınav sonucu, yerleştirme puanı ya da öğrenci hakkında değerlendirme değildir; katsayı, taban puan ve net başına puan istekte verilir, beceri hiçbirini kendisi seçmez.

Girdi: `{"table": ortak tablo, "correct_column": ad, "wrong_column": ad, "wrong_per_correct": tam sayı 1–10 | null, "question_count": tam sayı ≥ 1, "base_score": ondalık metin, "points_per_net": ondalık metin, "net_column": ad, "score_column": ad, "net_decimals": 0–8 tam sayı, "score_decimals": 0–8 tam sayı}`; `question_count` isteğe bağlıdır, diğer bütün alanlar zorunludur; başka alan yok.

- Bir satır = bir sınav kâğıdı (bir öğrencinin bir sınavı ya da bir testi). Satırlar birbirinden bağımsızdır: anahtar sütun yoktur, aynı öğrenci kodu birden çok satırda geçebilir, birleştirme ya da tekilleştirme yapılmaz. Satır sırası korunur.
- Doğru ve yanlış hücreleri negatif olmayan tam sayı metnidir, desen `^(0|[1-9][0-9]{0,31})$`: baştaki sıfır geçersizdir (`0` geçerli, `07` geçersiz); ondalık (`3.0`), işaretli (`+3`, `-1`, `-0`), boş (`""`), boşluk içeren (`" 3"`, `"3 "`) ve başka karakterli hücre geçersizdir.
- `wrong_per_correct` (k): JSON tam sayı 1 ≤ k ≤ 10 ya da JSON `null`. `null` götürüsüz hesaptır: net = doğru (yanlış sütunu yine okunur ve doğrulanır). `0`, `11`, `4.0`, `"4"`, `true` geçersizdir; alanın hiç verilmemesi geçersizdir.
- `question_count` (isteğe bağlı): JSON tam sayı ≥ 1 (`40.0`, `"40"`, `true`, `null` geçersiz). Kip değil, denetim parametresidir: verilirse doğru + yanlış > `question_count` olan tek bir satır bütün girdiyi geçersiz yapar (eşitlik geçerlidir). Boş bırakılan soru sayısı hesaplanmaz ve yazılmaz. Verilmezse üst sınır denetimi yoktur.
- `base_score` ≥ 0 ve `points_per_net` > 0 ondalık metindir (`-0` sıfırdır: taban için geçerli, net başına puan için geçersiz).
- net = doğru − yanlış / k, kesin kesirle hesaplanır. Net eksi olabilir ve sıfıra kırpılmaz; puan da eksi olabilir ve kırpılmaz (kırpma, tavan puan ve en düşük puan kapsam dışıdır).
- puan = `base_score` + net × `points_per_net`; burada net **kesin** nettir, yuvarlanmış net değildir. Yazılan net ile yazılan puan arasında yuvarlama farkı olabilir (Örnek 3).
- Yuvarlama: net `net_decimals`, puan `score_decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `1.25`→`1.3`, `-1.25`→`-1.3`, `-1.5`→`-2` (0 basamak)). Her değer her zaman tam istenen kesir basamağıyla yazılır (`28`, 2 basamak → `28.00`); basamak 0 ise nokta yazılmaz. Yuvarlanmış değer sıfırsa `-0` yazılmaz (`-0.25`, 0 basamak → `0`; `-0.001`, 2 basamak → `0.00`).
- `net_decimals` ve `score_decimals` ayrı alanlardır, her biri JSON tam sayı 0–8 (`2.0`, `"2"`, `true` geçersiz).
- Yazılan net ya da puan 32 tam basamağı aşarsa (ondalık metin deseni dışına çıkarsa) bütün girdi INVALID_INPUT olur.
- Çıkış: girdi tablosunun bütün sütunları aynı sırada ve aynen, ardından `net_column`, sonra `score_column`. Satırlar girdi sırasıyla; adı geçmeyen hücreler değiştirilmeden kopyalanır.
- Sütun adları birebir, harf duyarlı dizgi eşitliğiyle eşleşir (`Dogru` ile `dogru` farklıdır); kırpma yapılmaz. İstekteki dört ad (`correct_column`, `wrong_column`, `net_column`, `score_column`) boş olmayan ve yalnız boşluk karakterlerinden (Python `str.isspace()` anlamında Unicode boşluk) oluşmayan metindir. `correct_column` ile `wrong_column` farklıdır ve tabloda vardır; `net_column` ile `score_column` farklıdır ve tabloda yoktur.
- Ortak tablo: sütun adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metnidir. Adı geçmeyen sütunların hücreleri başka türlü denetlenmez (boş ya da yalnız boşluklu olabilir).
- Satırsız tablo geçerlidir: yalnız iki sütun adı eklenir, `rows` boş kalır. Bütün parametreler (`wrong_per_correct`, `question_count`, `base_score`, `points_per_net`, iki basamak alanı, dört ad ve sütun koşulları) satır olmasa da doğrulanır.
- Kapsam dışı: ders ya da test bazında birden çok doğru/yanlış sütun çifti (zincir beceriyi her çift için ayrı çağırır), ağırlıklı alan puanı, standart puan, yüzdelik, sıralama, toplam ya da ortalama.
- Belirlenimli: kayan nokta kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar. Yinelenen JSON anahtarı standart gereği `INVALID_JSON` olur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (eksi net; k = 4, taban `100`, net başına `3`, `question_count` 40, iki basamak alanı 2):

```json
{"table":{"columns":["ogrenci","dogru","yanlis"],"rows":[["K-012","30","8"],["K-013","2","13"],["K-014","0","0"]]},"correct_column":"dogru","wrong_column":"yanlis","wrong_per_correct":4,"question_count":40,"base_score":"100","points_per_net":"3","net_column":"net","score_column":"puan","net_decimals":2,"score_decimals":2}
```

- K-012: net = 30 − 8/4 = 28 → `28.00`; puan = 100 + 28 × 3 = 184 → `184.00`.
- K-013: net = 2 − 13/4 = −1.25 → `-1.25`; puan = 100 + (−1.25) × 3 = 96.25 → `96.25`.
- K-014: net = 0 → `0.00`; puan = 100 → `100.00`.

```json
{"ok":true,"result":{"table":{"columns":["ogrenci","dogru","yanlis","net","puan"],"rows":[["K-012","30","8","28.00","184.00"],["K-013","2","13","-1.25","96.25"],["K-014","0","0","0.00","100.00"]]}}}
```

Örnek 2 (tam yarıda yuvarlanan net; k = 4, taban `50`, net başına `2`, `net_decimals` 1, `score_decimals` 2, `question_count` yok):

```json
{"table":{"columns":["ogrenci","dogru","yanlis"],"rows":[["K-021","12","3"],["K-022","1","9"]]},"correct_column":"dogru","wrong_column":"yanlis","wrong_per_correct":4,"base_score":"50","points_per_net":"2","net_column":"net","score_column":"puan","net_decimals":1,"score_decimals":2}
```

- K-021: net = 12 − 3/4 = 11.25 → tam yarı, sıfırdan uzağa `11.3`; puan = 50 + 11.25 × 2 = 72.5 → `72.50` (yuvarlanmış netten hesaplansaydı 72.60 olurdu).
- K-022: net = 1 − 9/4 = −1.25 → tam yarı, sıfırdan uzağa `-1.3`; puan = 50 + (−1.25) × 2 = 47.5 → `47.50` (yuvarlanmış netten 47.40 olurdu).

```json
{"ok":true,"result":{"table":{"columns":["ogrenci","dogru","yanlis","net","puan"],"rows":[["K-021","12","3","11.3","72.50"],["K-022","1","9","-1.3","47.50"]]}}}
```

Örnek 3 (puan kesin netten; k = 3, taban `100`, net başına `3`, iki basamak alanı 2):

```json
{"table":{"columns":["ogrenci","dogru","yanlis"],"rows":[["K-031","20","7"]]},"correct_column":"dogru","wrong_column":"yanlis","wrong_per_correct":3,"base_score":"100","points_per_net":"3","net_column":"net","score_column":"puan","net_decimals":2,"score_decimals":2}
```

- net = 20 − 7/3 = 53/3 = 17.666… → `17.67`.
- puan = 100 + (53/3) × 3 = 153 → `153.00`. Yuvarlanmış netten hesaplansaydı 100 + 17.67 × 3 = 153.01 olurdu; doğru çıktı `153.00`'dır.

```json
{"ok":true,"result":{"table":{"columns":["ogrenci","dogru","yanlis","net","puan"],"rows":[["K-031","20","7","17.67","153.00"]]}}}
```

Örnek 4 (götürüsüz; `wrong_per_correct` `null`, taban `10`, net başına `1.25`, `net_decimals` 0, `score_decimals` 1):

```json
{"table":{"columns":["ogrenci","dogru","yanlis"],"rows":[["K-041","17","6"],["K-042","0","9"]]},"correct_column":"dogru","wrong_column":"yanlis","wrong_per_correct":null,"base_score":"10","points_per_net":"1.25","net_column":"net","score_column":"puan","net_decimals":0,"score_decimals":1}
```

- K-041: net = 17 → `17`; puan = 10 + 17 × 1.25 = 31.25 → tam yarı `31.3`.
- K-042: net = 0 → `0`; puan = 10 → `10.0`.

```json
{"ok":true,"result":{"table":{"columns":["ogrenci","dogru","yanlis","net","puan"],"rows":[["K-041","17","6","17","31.3"],["K-042","0","9","0","10.0"]]}}}
```

Örnek 5 (`-0` yazılmaz, eksi tam yarı; k = 4, taban `10`, net başına `3`, iki basamak alanı 0):

```json
{"table":{"columns":["ogrenci","dogru","yanlis"],"rows":[["K-061","0","1"],["K-062","1","10"]]},"correct_column":"dogru","wrong_column":"yanlis","wrong_per_correct":4,"base_score":"10","points_per_net":"3","net_column":"net","score_column":"puan","net_decimals":0,"score_decimals":0}
```

- K-061: net = 0 − 1/4 = −0.25 → yuvarlanmış değer sıfır, `0` (`-0` değil); puan = 10 + (−1/4) × 3 = 9.25 → `9` (yuvarlanmış netten 10 olurdu).
- K-062: net = 1 − 10/4 = −1.5 → tam yarı, sıfırdan uzağa `-2`; puan = 10 + (−1.5) × 3 = 5.5 → `6` (yuvarlanmış netten 4 olurdu).

```json
{"ok":true,"result":{"table":{"columns":["ogrenci","dogru","yanlis","net","puan"],"rows":[["K-061","0","1","0","9"],["K-062","1","10","-2","6"]]}}}
```

Örnek 6 (satırsız tablo; Örnek 1'in parametreleriyle `rows` boş):

```json
{"ok":true,"result":{"table":{"columns":["ogrenci","dogru","yanlis","net","puan"],"rows":[]}}}
```

Geçersiz örnekler (her biri tek başına INVALID_INPUT, çıkış 2): Örnek 1'de K-012'nin doğru hücresi `"07"` ya da `"3.0"` ya da `""`; `question_count` 20 iken K-012 (30 + 8 > 20); `wrong_per_correct` `0`; `points_per_net` `"0"`; `net_column` `"dogru"` (tabloda var); `net_column` ile `score_column` ikisi de `"net"`; `score_column` `" "`; satır olmasa da `net_decimals` `9`.
