# prime-factorize 0.1.0 sözleşmesi

Görev: her satırda 2 ile 1000000000 (10^9, dahil) arasındaki bir tam sayıyı asal çarpanlarına ayırır ve çarpanlamayı `result_column` adıyla tablonun sonuna metin olarak ekler. Kaynak: aritmetiğin temel teoremi; deneme bölmesi; özgün uygulama.

Girdi: `{"table": ortak tablo, "number_column": ad, "result_column": ad}`; üçü de zorunlu.

- Hücre deseni `^[0-9]{1,10}$`; değer 2 ≤ n ≤ 1000000000 olmalıdır (0, 1 ve 10^9’dan büyük değer geçersiz). Öncü sıfır geçerlidir (`012` = 12).
- Yazım: asallar küçükten büyüğe, aralarında `*`, boşluk yok; üs 1’den büyükse `asal^üs`, 1 ise yalnız asal. Örnek: 360 → `2^3*3^2*5`; 97 → `97`; 1000000000 → `2^9*5^9`.

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni. Adı geçen sütunlar tabloda vardır; yeni yazılacak sütun adları tabloda yoktur ve birbirinden farklıdır. Sütun adları harf duyarlı, kırpmasız birebir karşılaştırılır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; `+1`, `1.`, `.5`, `1e3`, boşluklu metin, boş hücre geçersiz).
- Yeni sütunlar tablonun sonuna belirtilen sırayla eklenir; öteki sütunlar, hücreler ve satır sırası değişmez. Satırsız tablo: yalnız parametreler ve adlar doğrulanır, yeni sütun adları eklenir, satır yoktur.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Elle hesaplanmış örnekler

`{"table":{"columns":["n"],"rows":[["360"],["97"],["2"],["1024"],["999999937"],["1001"]]},"number_column":"n","result_column":"carpanlar"}`
→ `2^3*3^2*5`, `97`, `2`, `2^10`, `999999937` (asal), `7*11*13`.

Geçersiz: `"1"`, `"0"`, `"1000000001"`, `"-6"`, `"6.0"` → INVALID_INPUT, çıkış 2.
