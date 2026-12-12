# iso286-fit-limits 0.1.0 sözleşmesi

Görev: her satırda anma ölçüsü ve tolerans sınıfından alt ve üst sapmayı (µm) ve alt ve üst sınır ölçüsünü (mm) bu sözleşmedeki sabit tablodan bulur ve dört yeni sütun olarak tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: ISO 286-1 tolerans sisteminin yaygın biçimde yayımlanmış formülleri (standart tolerans birimi, IT katsayıları, temel sapma formülleri); ISO tablo değerleri kopyalanmadı. Sabit tablo bu formüllerden aşağıdaki yuvarlama kuralıyla hesaplanmıştır ve **resmi ISO 286 tablosuyla karşılaştırılmadı**: resmi tablo özel yuvarlama kuralları kullanır, hücreleri bu tablodan farklı olabilir; sonuç ISO uygunluk kanıtı değildir.

Girdi: `{"table": ortak tablo, "size_column": ad, "class_column": ad}`; başka alan yok; iki ad birbirinden farklıdır (satır olmasa da).

- Anma ölçüsü N, `size_column` hücresidir: ondalık metin, birim mm, 3 < N ≤ 500 (3 geçersiz, `3.00000001` geçerli, `500` geçerli, `500.00000001` geçersiz). 3 mm'ye kadar olan ilk aralık kapsam dışıdır.
- Tolerans sınıfı, `class_column` hücresidir ve tam olarak `^(H|h|g|f|k)(5|6|7|8|9|10|11)$` desenine uyar: harf temel sapmayı, sayı IT derecesini verir. Harf duyarlıdır (`H` delik, `h` mil; `G7`, `F7`, `K7` kapsam dışı ve geçersiz). Kırpma yoktur (`" H7"`, `"H7 "` geçersiz); `H07`, `IT7`, `h12`, `js6`, boş hücre geçersizdir. Bu küme içindeki her harf–derece birleşimi geçerlidir.
- Aralık seçimi: N'nin düştüğü `alt < N ≤ üst` satırı kullanılır (alt sınır hariç, üst dahil; `6` → 3–6, `6.0001` → 6–10). Karşılaştırma sayısal değerle yapılır (`25.0` = `25`).

Sabit tablo (normatiftir; kod formül hesaplamaz, yalnız bu tabloyu kullanır). Değerler µm, tam sayı:

| Aralık (mm) | D | i | IT5 | IT6 | IT7 | IT8 | IT9 | IT10 | IT11 | g: es | f: es | k: ei (IT5–IT7) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 < N ≤ 6 | 4.2426 | 0.7327 | 5 | 7 | 12 | 18 | 29 | 47 | 73 | -4 | -10 | 1 |
| 6 < N ≤ 10 | 7.7460 | 0.8981 | 6 | 9 | 14 | 22 | 36 | 57 | 90 | -5 | -13 | 1 |
| 10 < N ≤ 18 | 13.4164 | 1.0827 | 8 | 11 | 17 | 27 | 43 | 69 | 108 | -6 | -16 | 1 |
| 18 < N ≤ 30 | 23.2379 | 1.3074 | 9 | 13 | 21 | 33 | 52 | 84 | 131 | -7 | -20 | 2 |
| 30 < N ≤ 50 | 38.7298 | 1.5612 | 11 | 16 | 25 | 39 | 62 | 100 | 156 | -9 | -25 | 2 |
| 50 < N ≤ 80 | 63.2456 | 1.8561 | 13 | 19 | 30 | 46 | 74 | 119 | 186 | -10 | -30 | 2 |
| 80 < N ≤ 120 | 97.9796 | 2.1725 | 15 | 22 | 35 | 54 | 87 | 139 | 217 | -12 | -36 | 3 |
| 120 < N ≤ 180 | 146.9694 | 2.5217 | 18 | 25 | 40 | 63 | 101 | 161 | 252 | -14 | -43 | 3 |
| 180 < N ≤ 250 | 212.1320 | 2.8959 | 20 | 29 | 46 | 72 | 116 | 185 | 290 | -15 | -49 | 4 |
| 250 < N ≤ 315 | 280.6243 | 3.2268 | 23 | 32 | 52 | 81 | 129 | 207 | 323 | -17 | -55 | 4 |
| 315 < N ≤ 400 | 354.9648 | 3.5412 | 25 | 35 | 57 | 89 | 142 | 227 | 354 | -18 | -61 | 4 |
| 400 < N ≤ 500 | 447.2136 | 3.8885 | 27 | 39 | 62 | 97 | 156 | 249 | 389 | -20 | -67 | 5 |

- Tablonun kökeni (bilgi amaçlı; D ve i sütunları 4 kesir basamağına kesilmiş gösterimdir, tamsayı sütunlar normatiftir): D = √(alt × üst) mm, aralık sınırlarının geometrik ortalaması. i = 0.45·∛D + 0.001·D µm. IT katsayıları: IT5 7, IT6 10, IT7 16, IT8 25, IT9 40, IT10 64, IT11 100; ITn = katsayı × i. Temel sapmalar: g için es = −2.5·D^0.34; f için es = −5.5·D^0.41; k için ei = +0.6·∛D (IT5–IT7). Ara değerler yuvarlanmadan (60 anlamlı basamakla) hesaplanmış, her tablo hücresi en son ve yalnız bir kez en yakın tam µm'ye `half_up` (tam yarıda sıfırdan uzağa) yuvarlanmıştır. Yarıma en yakın ham değer 250–315 IT10 = 206.5133'tür; hiçbir hücre yuvarlama sınırına 0.013 µm'den yakın değildir.
- Sapmalar (tam sayı µm, tablo hücrelerinden kesin tam sayı aritmetiğiyle; ikinci kez yuvarlama yok), IT = sınıfın derecesine ait IT hücresi:
  - `H`: alt = 0, üst = +IT.
  - `h`: üst = 0, alt = −IT.
  - `g`: üst = g hücresi, alt = g hücresi − IT.
  - `f`: üst = f hücresi, alt = f hücresi − IT.
  - `k`: derece 5, 6, 7 ise alt = k hücresi; derece 8, 9, 10, 11 ise alt = 0; üst = alt + IT.
- Sınır ölçüleri: alt sınır = N + alt sapma / 1000, üst sınır = N + üst sapma / 1000 (mm), kesin hesaplanır; yuvarlama yoktur.

Çıkış:

- Sonuç `{"table": ortak tablo}`: girdi sütunları kendi sırasıyla, ardından sabit adlı dört sütun bu sırayla: `lower_deviation_um`, `upper_deviation_um`, `lower_limit_mm`, `upper_limit_mm`. Satırlar girdi sırasıyla, her girdi satırına bir çıkış satırı; diğer hücreler aynen taşınır.
- Sapma yazımı: ondalıksız tam sayı, baştaki sıfırsız, eksi işaretli negatif, artı işaretsiz pozitif, sıfır `0` (`-20`, `0`, `21`).
- Sınır yazımı: kesir basamağı sayısı = max(3, N hücresinde noktadan sonra yazılı basamak sayısı); tam kısım baştaki sıfırsız (N `25`, sapma 21 → `25.021`; N `25.50`, sapma 0 → `25.500`; N `10.0001`, sapma 27 → `10.0271`; N `007.5`, sapma 0 → `7.500`). Bu biçimde değer kesin yazılır, yuvarlama gerekmez. Kapsamda sınır her zaman pozitiftir (en küçük alt sınır N = `3.00000001`, `f11` için alt sapma −83 ile `2.91700001`); negatif sıfır oluşmaz. Sonuçlar en çok 3 tam ve 8 kesir basamaklıdır; 32 tam basamak sınırı aşılamaz.
- Satırsız tablo: yalnız dört sütun adı eklenir, satırsız sonuç (adlar ve sütun koşulları yine denetlenir).

Sınırlar ve geçersiz durumlar:

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; virgül, artı işareti, üs gösterimi, boşluk geçersiz).
- Ortak tablo: sütun adları boş olmayan ve benzersiz metinlerdir, birebir dizgi eşitliğiyle karşılaştırılır (harf duyarlı, kırpma yok; yalnız boşluktan oluşan ad geçerli bir addır ve olduğu gibi eşleşir). Her satır başlık genişliğindedir; bütün hücreler JSON metnidir.
- `size_column` ve `class_column` tabloda vardır ve birbirinden farklıdır. Dört sabit çıkış adından biri girdi tablosunda varsa girdi geçersizdir.
- Yalnız `size_column` ve `class_column` hücreleri denetlenir; adı geçmeyen sütunların hücreleri (boş metin dahil) denetlenmez ve aynen taşınır.
- Anahtar yoktur: aynı ölçü ve sınıfı taşıyan yinelenen satırlar ayrı ayrı ve aynı biçimde işlenir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yok).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimlilik: kayan nokta ve kök alma yoktur; aralık seçimi ve sınır hesabı kesin ondalık/tam sayı aritmetiğidir; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

Örnek 1 (elle hesaplı, tablodan):

Girdi:
`{"table":{"columns":["part","size","class"],"rows":[["P1","25","H7"],["P2","25","g6"],["P3","40.5","k6"],["P4","6","f7"],["P5","120.25","h11"],["P6","10.0001","k8"]]},"size_column":"size","class_column":"class"}`

- P1: 18–30, IT7 = 21 → alt 0, üst 21 → 25.000, 25.021.
- P2: 18–30, g = −7, IT6 = 13 → üst −7, alt −20 → 24.980, 24.993.
- P3: 30–50, k = 2 (IT6), IT6 = 16 → alt 2, üst 18 → 40.502, 40.518.
- P4: 6 → 3–6, f = −10, IT7 = 12 → üst −10, alt −22 → 5.978, 5.990.
- P5: 120.25 → 120–180, IT11 = 252 → üst 0, alt −252 → 119.998, 120.250.
- P6: 10.0001 → 10–18, k8 → alt 0, IT8 = 27 → üst 27 → 10.0001, 10.0271 (4 kesir basamağı).

Çıktı:
`{"ok":true,"result":{"table":{"columns":["part","size","class","lower_deviation_um","upper_deviation_um","lower_limit_mm","upper_limit_mm"],"rows":[["P1","25","H7","0","21","25.000","25.021"],["P2","25","g6","-20","-7","24.980","24.993"],["P3","40.5","k6","2","18","40.502","40.518"],["P4","6","f7","-22","-10","5.978","5.990"],["P5","120.25","h11","-252","0","119.998","120.250"],["P6","10.0001","k8","0","27","10.0001","10.0271"]]}}}`, çıkış 0.

Örnek 2 (sınır ve satırsız):

- `{"table":{"columns":["d","c"],"rows":[["500","f9"]]},"size_column":"d","class_column":"c"}` → 400–500, f = −67, IT9 = 156 → üst −67, alt −223 → `{"ok":true,"result":{"table":{"columns":["d","c","lower_deviation_um","upper_deviation_um","lower_limit_mm","upper_limit_mm"],"rows":[["500","f9","-223","-67","499.777","499.933"]]}}}`, çıkış 0.
- `{"table":{"columns":["d","c"],"rows":[]},"size_column":"d","class_column":"c"}` → `{"ok":true,"result":{"table":{"columns":["d","c","lower_deviation_um","upper_deviation_um","lower_limit_mm","upper_limit_mm"],"rows":[]}}}`, çıkış 0.

Örnek 3 (geçersiz, her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2):

- Örnek 2'nin tek satırında ölçü `3` (ilk aralık kapsam dışı) ya da `500.1`.
- Sınıf `H12`, `G7`, `h7 ` (sondaki boşluk) ya da boş metin.
- Ölçü `25,0` ya da boş metin.
- Girdi tablosunda `lower_limit_mm` adlı sütun bulunması; `size_column` ile `class_column` aynı ad.
