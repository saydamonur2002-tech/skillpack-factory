# fraction-reduce 0.1.0 sözleşmesi

Görev: her satırda `fraction_column` hücresindeki `p/q` kesrini en sade biçimine indirip `result_column` adıyla tablonun sonuna ekler. Kaynak: Öklid algoritmasıyla en büyük ortak bölene bölme; özgün uygulama.

Girdi: `{"table": ortak tablo, "fraction_column": ad, "result_column": ad}`; üçü de zorunlu.

- Hücre deseni `^-?[0-9]{1,32}/-?[0-9]{1,32}$` (boşluk yok; `+` yok). Payda sıfırsa geçersizdir. `-0/5` geçerlidir.
- Sonuç her zaman `p/q` biçimindedir: q > 0, ebob(|p|, q) = 1, işaret yalnız payda yazılır, öncü sıfır yazılmaz. Sıfır `0/1` yazılır (`-0/5` → `0/1`). Payda 1 olsa da `/1` yazılır (`6/3` → `2/1`).
- İşaret: payda negatifse iki işaret birleştirilir (`3/-6` → `-1/2`, `-3/-6` → `1/2`).
- Öncü sıfırlı girdi geçerlidir (`007/014` → `1/2`).

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni. Adı geçen sütunlar tabloda vardır; yeni yazılacak sütun adları tabloda yoktur ve birbirinden farklıdır. Sütun adları harf duyarlı, kırpmasız birebir karşılaştırılır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; `+1`, `1.`, `.5`, `1e3`, boşluklu metin, boş hücre geçersiz).
- Yeni sütunlar tablonun sonuna belirtilen sırayla eklenir; öteki sütunlar, hücreler ve satır sırası değişmez. Satırsız tablo: yalnız parametreler ve adlar doğrulanır, yeni sütun adları eklenir, satır yoktur.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Elle hesaplanmış örnekler

`{"table":{"columns":["k"],"rows":[["6/8"],["-10/4"],["3/-6"],["0/9"],["17/1"],["12/36"]]},"fraction_column":"k","result_column":"sade"}`
→ `3/4`, `-5/2`, `-1/2`, `0/1`, `17/1`, `1/3`.

Geçersiz: `"1/0"`, `"1.5/2"`, `"1 /2"`, `"3"`, `"+1/2"` → INVALID_INPUT, çıkış 2.
