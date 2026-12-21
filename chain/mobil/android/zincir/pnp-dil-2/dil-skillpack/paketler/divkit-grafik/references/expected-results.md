# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Adres = `data:image/svg+xml;base64,` + base64(UTF-8(svg)); base64 alfabesi A–Z (0–25), a–z
(26–51), 0–9 (52–61), `+` (62), `/` (63); son grup 1 bayt → 2 harf + `==`, 2 bayt → 3 harf + `=`.
R = ⌊(width/height)·10000 + ½⌋ / 10000, Python float olarak yazıldı (JCS'de 2.0 → `2`). Kart gövdesi sözleşmedeki
D ile birebir; yalnız `image_url`, `aspect.ratio` ve `text` değişir.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- "`<svg` ile başlar" büyük-küçük harfe duyarlı ve harfi harfine alındı: `<SVG/>` ve baştaki boşluk/BOM INVALID_INPUT;
  `<svg` sonrası herhangi bir karakter (`<svgx`, `<svg&`) geçerli. Bu yüzden asgari geçerli uzunluk 4 karakterdir,
  sözleşmedeki "1–60000" alt sınırı fiilen 4'tür.
- 60000 sınırı kod noktasıyla sayıldı. 60000 karakter Türkçe harfle 65536 baytlık girdi sınırını aşabilir; sınır
  vektörü ASCII (`<svg/>` × 10000, 60000 bayt) ile yazıldı. Çıktı ≈ 80 400 bayt, 524288 çıktı sınırının altında.
- Oran JSON sayısı; tam çıkan oran (2, 1) için `2` mi `2.0` mı yazılacağı JCS ile önemsizleşir (ikisi de `2`).
- Kesirli JSON sayısı `300.0`: JSON Schema 2020-12 bunu tam sayı sayar; sözleşme "tam sayı" diyor. Vektöre
  konmadı (yalnız `300.5` INVALID_INPUT).
- `templates` boş nesne; kart sabit değerleri sözleşmeden kopyalandı (renkler büyük harf onaltılık).

## guven-k
`<svg/>` = 3C 73 76 67 2F 3E → 3C7376 = 001111 000111 001101 110110 → P H N 2; 672F3E = 011001 110010 111100 111110
→ Z y 8 + → `PHN2Zy8+`. R = 300/200 = 1.5. Etiket `K: kesin (güvenilir kaynak)`.

## guven-z
`<svg>` = 3C 73 76 67 3E → `PHN2` + 67 3E = 011001 110011 1110(00) → Z z 4 + `=` → `PHN2Zz4=`.
R = 200/150 = 1,33333… → ⌊13333,33… + 0,5⌋ = 13333 → 1.3333. Etiket `Z: zannî`.

## guven-b
`<svg` = 3C 73 76 67 → `PHN2` + 67 = 011001 11(0000) → Z w + `==` → `PHN2Zw==`.
R = 2000/150 = 13,33333… → 133333 → 13.3333. Etiket `B: bilinmiyor`.

## guven-sayilmaz
`<svg>` LF `</svg>` LF = 3C 73 76 67 3E 0A 3C 2F 73 76 67 3E 0A (13 bayt):
3C7376 → PHN2; 673E0A = 011001 110011 111000 001010 → Z z 4 K; 3C2F73 = 001111 000010 111101 110011 → P C 9 z;
76673E = 011101 100110 011100 111110 → d m c +; 0A = 000010 10(0000) → C g `==` → `PHN2Zz4KPC9zdmc+Cg==`.
R = 400/200 = 2. Etiket `Gündelik sohbet, doğruluk sayılmaz`.

## size-range
200×150 (guven-z vektörü), 2000×150 (guven-b vektörü), 200×2000 (svg-length vektörü, R = 0.1),
2000×2000: `<svg/>`, Z → `PHN2Zy8+`, R = 1.

## svg-length
4 karakter: `<svg` (guven-b). 60000 karakter: `<svg/>` × 10000; 6 bayt 3'ün katı olduğundan base64 her tekrar için
aynı 8 harftir → `PHN2Zy8+` × 10000 (80000 harf, dolgusuz). 200×2000 → R = 0.1, K.

## base64-padding
4 bayt `PHN2Zw==` (guven-b), 5 bayt `PHN2Zz4=` (guven-z), 6 bayt `PHN2Zy8+` (guven-k), 13 bayt `…Cg==`
(guven-sayilmaz); `+` guven-k'de, `/` utf8-svg'de.

## ratio-half-up
`<svg/>`, 201×160, Z: 201/160 = 1,25625 → ⌊12562,5 + 0,5⌋ = 12563 → 1.2563.

## ratio-exact
`<svg/>`, 201×200, B: 201/200 = 1,005 → 10050 → 1.005. Ayrıca svg-opaque (1999/2000 = 0,9995 → 0.9995),
svg-length (0.1), size-max (1).

## utf8-svg
`<svg>ğüşİıöç</svg>`: ğ C4 9F, ü C3 BC, ş C5 9F, İ C4 B0, ı C4 B1, ö C3 B6, ç C3 A7; toplam 25 bayt.
3C7376 → PHN2; 673EC4 = 011001 110011 111011 000100 → Z z 7 E; 9FC3BC = 100111 111100 001110 111100 → n 8 O 8;
C59FC4 = 110001 011001 111111 000100 → x Z / E; B0C4B1 = 101100 001100 010010 110001 → s M S x;
C3B6C3 = 110000 111011 011011 000011 → w 7 b D; A73C2F = 101001 110011 110000 101111 → p z w v;
737667 = 011100 110111 011001 100111 → c 3 Z n; 3E = 001111 10(0000) → P g `==`
→ `PHN2Zz7En8O8xZ/EsMSxw7bDpzwvc3ZnPg==`. 1000×1500: 0,66666… → 6667 → 0.6667. K.

## svg-opaque
`<svg&"` = 3C 73 76 67 26 22 → PHN2; 672622 = 011001 110010 011000 100010 → Z y Y i → `PHN2ZyYi`.
1999×2000 → 0.9995. sayilmaz.
