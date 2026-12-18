# print-sheet-requirement 0.1.0 sözleşmesi

Görev: her satırda tiraj, forma sayısı, tabaka başına forma ve fire oranından net tabaka, fire tabakası ve toplam tabaka ihtiyacını hesaplar ve üç yeni sütun olarak en sona ekler. Kaynak: genel matbaacılık tanımları (forma: bir tabakaya dizilip basılan ve katlanan sayfa grubu; tabaka: baskı makinesine giren kâğıt; fire: net ihtiyacın üstüne eklenen pay); telifli bir standart ya da tablo kullanılmaz, formül bu sözleşmede tanımlanır.

Girdi: `{"table": ortak tablo, "copies_column": ad, "formes_column": ad, "formes_per_sheet_column": ad, "waste_rate_column": ad}`; başka alan yok; dört alan da zorunludur; dört sütun adı birbirinden farklıdır.

Bu beceri tek adımdır: zincirde önceki adım `csv-table-read`; sonra `table-column-multiply` (tabaka × birim fiyat), `table-group-sum` ve `table-xlsx-write` gelebilir. Kâğıt ebadı, dizim (imposition), kesim, mürekkep, kalıp ve fiyat kapsam dışıdır. Çıktı matbaa teklifi değildir. Hiçbir çıktı resmî ISBN tahsisi, matbaa teklifi, telif sözleşmesi ya da eğitim düzeyi belgesi değildir.

Dört değer de sütundan, satır başına okunur; istekte sabit değer alanı yoktur. Gerekçe: aynı tabloda kitapların boyutu (tabaka başı forma) ve tirajı (küçük tirajda fire oranı yüksektir) farklı olabilir; sabit bir değer CSV'de bir sütunla verilir; böylece girdi yalnız ortak tablo ve sütun adlarıdır, satır ile istek arasında öncelik kuralı gerekmez.

## Değerler (her satırda)

- tiraj (`copies_column`): ondalık metin, tam sayı değerli (`1000.0` tam sayıdır ve 1000 sayılır, `1000.25` geçersiz) ve > 0.
- forma sayısı (`formes_column`): ondalık metin, > 0 ve 2 ile çarpımı tam sayı (tam ya da yarım forma: `12`, `12.5`, `12.50` geçerli; `12.25` geçersiz).
- tabaka başına forma (`formes_per_sheet_column`): bir tabakadan elde edilen forma sayısı; ondalık metin, tam sayı değerli ve ≥ 1.
- fire oranı (`waste_rate_column`): ondalık metin, 0 ≤ f < 1 (`-0` sıfırdır ve kabul edilir; `1` ve üstü, negatif değer geçersiz). Yüzde değil orandır: %4 için `0.04`.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç). Boş hücre (`""`), baştaki ya da sondaki boşluk, virgül ayraç, `%` işareti, üslü yazım desene uymaz ve geçersizdir.

## Hesap (kesin kesir; kayan nokta yok)

- net = ⌈ tiraj × forma / tabaka_başı_forma ⌉ (yukarı yuvarlama, en küçük tam sayı ≥ değer; tam bölünüyorsa değişmez).
- toplam = ⌈ net × (1 + f) ⌉ (ek fire tanımı: fire net ihtiyacın üstüne eklenir; `net / (1 − f)` tanımı kullanılmaz).
- fire_tabakası = toplam − net (= ⌈ net × f ⌉).
- Ara değerler yuvarlanmaz; yalnız bu iki ⌈ ⌉ adımı vardır. `half_up` ya da başka bir yuvarlama kuralı uygulanmaz.

## Çıktı

- Girdi tablosunun bütün sütunları ve satırları aynı sırayla korunur; her satırın sonuna sırasıyla `net_sheets`, `waste_sheets`, `total_sheets` eklenir.
- Üç değer de ondalık noktasız tam sayı metnidir (kesir basamağı 0; baştaki sıfır yok; `0` fire için `"0"`; `-0` yazılmaz).
- Sonuç 32 tam basamak sınırı: üç sonuçtan herhangi biri 32 tam basamağı aşarsa (≥ 10^32) bütün girdi geçersizdir. Ara çarpım (tiraj × forma) bu sınırla denetlenmez, yalnız yazılan üç sonuç denetlenir.
- Başarı satırı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Satırsız tablo: sütunlar üç ad eklenmiş olarak, `rows` boş dizi (sütun adı koşulları yine denetlenir).

## Geçerli girdi koşulları

- `table` ortak tablodur: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; sütun adları boş olmayan, birbirinden farklı JSON dizgileridir; her satır başlık genişliğindedir; her hücre JSON dizgisidir (adı geçmeyen sütunlarda da). Adı geçmeyen sütunların içeriği bunun dışında denetlenmez ve birebir kopyalanır.
- Sütun adı eşleşmesi birebir dizgi eşitliğidir: harf duyarlıdır (`Tiraj` ile `tiraj` farklıdır), kırpma yapılmaz. Yalnız boşluktan oluşan sütun adı ortak tablo kuralınca geçerli bir addır ve olduğu gibi eşleşir.
- Adı geçen dört sütun tabloda vardır; `net_sheets`, `waste_sheets`, `total_sheets` adlarından hiçbiri girdi tablosunda yoktur.
- Aynı değerlerin (ör. aynı kitap kodu) birden çok satırda geçmesi hata değildir: her satır bağımsız hesaplanır, satır birleştirilmez. Aynı JSON nesnesinde yinelenen anahtar standart §5.2 gereği `INVALID_JSON` (çıkış 2) olur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Kodlar uydurmadır.

Girdi:

```json
{"table":{"columns":["kod","tiraj","forma","tbf","fire"],"rows":[["A","2000","12","2","0.03"],["B","333","7","2","0.04"],["C","1500","9","1","0"],["D","640","12.5","2","0.02"],["E","400000000","20","1","0.03"]]},"copies_column":"tiraj","formes_column":"forma","formes_per_sheet_column":"tbf","waste_rate_column":"fire"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","tiraj","forma","tbf","fire","net_sheets","waste_sheets","total_sheets"],"rows":[["A","2000","12","2","0.03","12000","360","12360"],["B","333","7","2","0.04","1166","47","1213"],["C","1500","9","1","0","13500","0","13500"],["D","640","12.5","2","0.02","4000","80","4080"],["E","400000000","20","1","0.03","8000000000","240000000","8240000000"]]}}}
```

Hesaplar:

1. A, tam bölünen: net = 2000 × 12 / 2 = 12000 (tam); toplam = ⌈12000 × 1.03⌉ = ⌈12360⌉ = 12360; fire = 360.
2. B, yukarı yuvarlanan: 333 × 7 / 2 = 2331/2 = 1165.5 → net = 1166; 1166 × 1.04 = 1212.64 → toplam = 1213; fire = 1213 − 1166 = 47.
3. C, sıfır fire: net = 1500 × 9 / 1 = 13500; toplam = ⌈13500 × 1⌉ = 13500; fire = 0.
4. D, tabaka başı 2 forma ve yarım forma: net = 640 × 12.5 / 2 = 8000/2 = 4000; 4000 × 1.02 = 4080 → toplam 4080; fire 80.
5. E, büyük tiraj: net = 400000000 × 20 / 1 = 8000000000 (10 basamak); 8000000000 × 1.03 = 8240000000 → toplam 8240000000; fire 240000000. Hepsi 32 tam basamak sınırının içindedir.

Geçersiz girdi örnekleri (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2):

- 32 basamak sınırı: tiraj 10^31 (1 ve ardından 31 sıfır, 32 basamaklı geçerli ondalık metin; burada üslü gösterildi), forma `20`, tabaka başı `1`, fire `0` → net = 2 × 10^32, 33 tam basamak → bütün girdi geçersiz.
- fire `1` (f < 1 değil) ya da `-0.01`.
- tiraj `333.5` (tam sayı değil) ya da `0`.
- forma `12.25` (yarım forma katı değil) ya da `0`.
- tabaka başı forma `0` ya da `1.5`.
- Bir hücre `""` (boş) ya da `" 2000"` (baştaki boşluk) ya da `"0,04"` (virgül).
- `copies_column` ile `formes_column` aynı ad; adı geçen sütun tabloda yok; girdi tablosunda `total_sheets` zaten var.

## Belirlenimlilik

Hesap kesin kesirle (ya da kesin tam sayı aritmetiğiyle) yapılır; kayan nokta kullanılmaz. Aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
