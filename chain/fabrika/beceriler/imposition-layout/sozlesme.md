# imposition-layout 0.1.0 sözleşmesi

Görev: her satırda tabaka ve iş (net ebat) ölçülerinden, kesim payı, iş arası boşluk ve kenar paylarıyla tek yönlü ızgara yerleşimde tabakaya sığan adedi, seçilen yönü ve kullanım oranını hesaplar ve beş yeni sütun olarak en sona ekler. Kaynak: dikdörtgen ızgara sayımının temel geometri tanımı (bir eksende sığan adet = ⌊(kullanılabilir uzunluk + boşluk) / (parça uzunluğu + boşluk)⌋); kamuya açık genel tanım, belirli bir standardın tablosu kullanılmaz.

Uygulama: 097-03 Tabaka yerleşimi (zincir: csv-table-read → imposition-layout → table-xlsx-write). Beceri yalnız tek tabakadaki yerleşim adedini hesaplar; tabaka ihtiyacı, fire, forma, kesim planı ya da maliyet hesabı yapmaz.

Sektör notu: hiçbir çıktı resmî fiyat teklifi, renk yönetimi (ICC profili) sonucu, prova onayı, sipariş taahhüdü ya da tedarikçi belgesi değildir. Sonuç makineye özgü kısıtları (kâğıt yönü, lif yönü, tutucu tarafı seçimi) içermez.

Girdi: `{"table": ortak tablo, "sheet_width_column": ad, "sheet_height_column": ad, "job_width_column": ad, "job_height_column": ad, "bleed": ondalık metin, "gutter": ondalık metin, "gripper": ondalık metin, "margin": ondalık metin, "labels": {"straight": metin, "rotated": metin}, "output_columns": {"columns": ad, "rows": ad, "count": ad, "orientation": ad, "utilization": ad}, "decimals": 0–8 tam sayı}`; hepsi zorunlu, başka alan yok; `labels` ve `output_columns` nesnelerinde tam olarak bu alanlar. Dört girdi sütun adı birbirinden farklıdır.

## Tanımlar

- Bir satır = bir iş. Bütün uzunluklar milimetredir; birim dönüşümü yoktur.
- Tabaka eni W, boyu H; iş eni w, boyu h: ondalık metin ve > 0. Tabaka döndürülmez; en x ekseni, boy y eksenidir.
- `bleed` b: kesim payı, işin her dört kenarına ayrı ayrı eklenir. `gutter` G: yan yana iki parça (kesim payları dahil) arasındaki boşluk; kenarla parça arasına eklenmez. `gripper` g: tutucu payı, tabakanın bir en kenarından (boy eksenini kısaltan kenar) düşülür. `margin` m: diğer üç kenarın her birinden düşülen pay. Karar: tutucu payı ayrı, diğer üç kenar tek değerdir; tek pay isteyen kullanıcı `gripper` = `margin` verir. Dördü de ondalık metin, ≥ 0 (`-0` sıfırdır) ve satır olmasa da doğrulanır.
- Kullanılabilir en U_x = W − 2m; kullanılabilir boy U_y = H − g − m.
- Bir eksende sığan adet: parça uzunluğu P için, U < P ise n = 0; değilse n = ⌊(U + G) / (P + G)⌋ (aşağı yuvarlama, kesin kesirle). Böylece n parça ve n − 1 boşluk U içine sığar: n × P + (n − 1) × G ≤ U. Tam eşitlikte parça sayılır (kenara tam sığan iş). U sıfır ya da negatifse de kural aynıdır (n = 0).
- Düz yön (iş eni tabaka enine): P_x = w + 2b, P_y = h + 2b. Döndürülmüş yön (90°): P_x = h + 2b, P_y = w + 2b.
- Her yön için sütun sayısı n_x (en ekseni), satır sayısı n_y (boy ekseni), adet = n_x × n_y.
- Seçim: daha çok adet veren yön seçilir. Eşitlikte düz yön seçilir (kare iş her zaman düzdür).
- Karışık yönlü yerleşim (bir kısmı döndürülmüş, bir kısmı düz parçalar), farklı iş ebatlarının aynı tabakada birleşimi ve tabakanın döndürülmesi kapsam dışıdır.
- Sığmayan iş geçersiz değildir: her iki yönde adet 0 ise satır korunur, `columns` `0`, `rows` `0`, `count` `0`, `orientation` düz etiketi (eşitlik kuralı), `utilization` 0 yazılır. Bu durumda düz yönün kendi n_x, n_y değerleri yazılmaz; ikisi de `0` yazılır. Böylece zincirde table-threshold-flag ile işaretlenebilir.
- Kullanım oranı = w × h × adet / (W × H): net iş alanı (kesim payı hariç) toplamının bütün tabaka alanına (kullanılabilir alana değil) oranı, 0 ile 1 arası; yüzde değildir.

## Çıkış

- Girdi tablosunun bütün sütunları aynı sırayla, ardından bu sabit sırayla beş yeni sütun: `output_columns.columns`, `output_columns.rows`, `output_columns.count`, `output_columns.orientation`, `output_columns.utilization` (JSON nesnesindeki alan sırası önemsizdir). Satırlar girdi sırasıyla; yinelenen satırlar ayrı ayrı hesaplanır.
- `columns`, `rows`, `count`: noktasız, baştaki sıfırı olmayan tam sayı metni (`0`, `84`).
- `orientation`: seçilen yöne göre `labels.straight` ya da `labels.rotated`, birebir.
- `utilization`: kesin kesirden `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `1`, `decimals` 2 → `1.00`). Çıkışta `-0` yazılmaz.
- Yazılan her sayı ondalık metin desenine sığmalıdır (en çok 32 tam basamak); sığmayan tek bir sonuç bütün girdiyi INVALID_INPUT yapar.
- Satırsız tablo: yalnız beş sütun adı eklenir, `rows` boş kalır.
- Başarı yanıtı her zaman `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}` sarmalıyla verilir.

## Doğrulama

- `labels.straight` ve `labels.rotated` boş olmayan, yalnız boşluk karakterlerinden (Python `str.isspace()` anlamında) oluşmayan ve birbirinden farklı (birebir dizgi eşitliği, harf duyarlı) metinlerdir.
- `output_columns` içindeki beş ad birbirinden farklıdır ve hiçbiri girdi tablosunda yoktur.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0 ≤ `decimals` ≤ 8 ve satır olmasa da doğrulanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; virgül, artı işareti, üs gösterimi ve baştaki/sondaki boşluk geçersiz; baştaki sıfır kabul edilir ve sayısal değer kullanılır); hem hücreler hem dört pay alanı buna uyar.
- Boş hücre (`""`) adı geçen dört sütunda geçersizdir. Bütün hücreler JSON dizgisidir; adı geçmeyen sütunların içeriği (boş dizgi dahil) denetlenmez ve aynen korunur.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır, kırpma yapılmaz. İstekteki her ad boş olmayan dizgidir ve yalnız boşluk karakterlerinden oluşamaz. Adı geçmeyen tablo sütun adları yalnız ortak tablo kuralıyla denetlenir.
- Her satır başlık genişliğindedir; sütun adları benzersizdir; adı geçen sütunlar tabloda vardır.
- JSON'da yinelenen anahtar, eksik ya da fazla alan, yanlış tip geçersizdir.
- Belirlenimlilik: hesap kesin kesir ve tam sayıyla yapılır, kayan nokta yoktur; saat, yerel ayar ve ortam değişkeni kullanılmaz. Aynı girdi her işletim sisteminde bayt bayt aynı yanıtı verir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnek 1 (döndürme iyi, düz iyi, eşit, sığmayan, kenara tam sığan)

Girdi:

```json
{"table":{"columns":["is","tabaka_en","tabaka_boy","is_en","is_boy"],"rows":[["IS-41","700","1000","60","100"],["IS-42","700","1000","120","90"],["IS-43","700","1000","70","90"],["IS-44","700","1000","400","1100"],["IS-45","700","1000","90","48"]]},"sheet_width_column":"tabaka_en","sheet_height_column":"tabaka_boy","job_width_column":"is_en","job_height_column":"is_boy","bleed":"3","gutter":"4","gripper":"12","margin":"6","labels":{"straight":"duz","rotated":"donuk"},"output_columns":{"columns":"sutun","rows":"sira","count":"adet","orientation":"yon","utilization":"kullanim"},"decimals":4}
```

Ortak: U_x = 700 − 2 × 6 = 688; U_y = 1000 − 12 − 6 = 982; U_x + G = 692; U_y + G = 986; tabaka alanı 700 000 mm².

- IS-41 (60 × 100). Düz: P_x = 66, ⌊692 / 70⌋ = 9; P_y = 106, ⌊986 / 110⌋ = 8; adet 72. Döndürülmüş: P_x = 106, ⌊692 / 110⌋ = 6; P_y = 66, ⌊986 / 70⌋ = 14; adet 84. Döndürülmüş seçilir. Kullanım 60 × 100 × 84 / 700 000 = 0.72 → `0.7200`.
- IS-42 (120 × 90). Düz: P_x = 126, ⌊692 / 130⌋ = 5; P_y = 96, ⌊986 / 100⌋ = 9; adet 45. Döndürülmüş: P_x = 96, ⌊692 / 100⌋ = 6; P_y = 126, ⌊986 / 130⌋ = 7; adet 42. Düz seçilir. Kullanım 486 000 / 700 000 = 0.694285… → `0.6943`.
- IS-43 (70 × 90). Düz: P_x = 76, ⌊692 / 80⌋ = 8; P_y = 96, ⌊986 / 100⌋ = 9; adet 72. Döndürülmüş: P_x = 96, ⌊692 / 100⌋ = 6; P_y = 76, ⌊986 / 80⌋ = 12; adet 72. Eşit: düz seçilir (8 × 9). Kullanım 453 600 / 700 000 = 0.648 → `0.6480`.
- IS-44 (400 × 1100). Düz: P_x = 406 ≤ 688, ⌊692 / 410⌋ = 1; P_y = 1106 > 982 → 0; adet 0. Döndürülmüş: P_x = 1106 > 688 → 0; adet 0. Sığmaz: `0`, `0`, `0`, `duz`, `0.0000`.
- IS-45 (90 × 48). Düz: P_x = 96, ⌊692 / 100⌋ = 6; P_y = 54, 986 / 58 = 17 tam (17 × 54 + 16 × 4 = 982 = U_y, kenara tam sığar); adet 102. Döndürülmüş: P_x = 54, ⌊692 / 58⌋ = 11; P_y = 96, ⌊986 / 100⌋ = 9; adet 99. Düz seçilir. Kullanım 90 × 48 × 102 / 700 000 = 440 640 / 700 000 = 0.629485… → `0.6295`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["is","tabaka_en","tabaka_boy","is_en","is_boy","sutun","sira","adet","yon","kullanim"],"rows":[["IS-41","700","1000","60","100","6","14","84","donuk","0.7200"],["IS-42","700","1000","120","90","5","9","45","duz","0.6943"],["IS-43","700","1000","70","90","8","9","72","duz","0.6480"],["IS-44","700","1000","400","1100","0","0","0","duz","0.0000"],["IS-45","700","1000","90","48","6","17","102","duz","0.6295"]]}}}
```

## Örnek 2 (paylar sıfır, iki eksende kenara tam sığan)

Girdi:

```json
{"table":{"columns":["is","W","H","w","h"],"rows":[["IS-46","640","900","160","225"]]},"sheet_width_column":"W","sheet_height_column":"H","job_width_column":"w","job_height_column":"h","bleed":"0","gutter":"0","gripper":"0","margin":"0","labels":{"straight":"D","rotated":"R"},"output_columns":{"columns":"nx","rows":"ny","count":"n","orientation":"yon","utilization":"oran"},"decimals":2}
```

Elle hesap: U_x = 640, U_y = 900, G = 0. Düz: 640 / 160 = 4 tam, 900 / 225 = 4 tam; adet 16. Döndürülmüş: ⌊640 / 225⌋ = 2, ⌊900 / 160⌋ = 5; adet 10. Düz seçilir. Kullanım 160 × 225 × 16 / (640 × 900) = 576 000 / 576 000 = 1 → `1.00`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["is","W","H","w","h","nx","ny","n","yon","oran"],"rows":[["IS-46","640","900","160","225","4","4","16","D","1.00"]]}}}
```

## Örnek 3 (satırsız tablo)

Girdi: Örnek 2'deki istek, `"rows":[]` ile.

Çıktı (çıkış 0): `{"ok":true,"result":{"table":{"columns":["is","W","H","w","h","nx","ny","n","yon","oran"],"rows":[]}}}`

## Geçersiz örnekler (her biri çıkış 2, yukarıdaki hata yanıtı)

- İş eni `"0"`, tabaka boyu `""` ya da `"-700"`.
- `bleed` `"-1"`; `gutter` `""`; `margin` eksik.
- `labels` iki değeri aynı (`"duz"`, `"duz"`), boş ya da `"  "`; `labels` içinde fazla alan.
- `output_columns` içinde iki ad aynı ya da bir ad girdi tablosunda var.
- `decimals` 9 ya da `"4"`; fazla alan (ör. `"mode":"mixed"`).
