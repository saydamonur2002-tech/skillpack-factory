# gcd-lcm 0.1.0 sözleşmesi

Görev: her satırda iki negatif olmayan tam sayının en büyük ortak bölenini (EBOB) ve en küçük ortak katını (EKOK) hesaplayıp `gcd_column` ve `lcm_column` adlarıyla, bu sırayla, tablonun sonuna ekler. Kaynak: Öklid algoritması ve ekok(a, b) = a·b / ebob(a, b); özgün uygulama.

Girdi: `{"table": ortak tablo, "a_column": ad, "b_column": ad, "gcd_column": ad, "lcm_column": ad}`; beşi de zorunlu. `a_column` ile `b_column` aynı ad olabilir.

- Hücre deseni `^[0-9]{1,32}$` (işaret yok, nokta yok). Öncü sıfır geçerlidir; sonuç öncü sıfırsız yazılır.
- ebob(0, 0) = 0; ebob(a, 0) = a. ekok(a, 0) = ekok(0, b) = 0.
- EKOK 32 basamağı aşarsa bütün girdi geçersizdir.
- `gcd_column` ile `lcm_column` birbirinden farklı olmalı ve tabloda bulunmamalıdır.

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni. Adı geçen sütunlar tabloda vardır; yeni yazılacak sütun adları tabloda yoktur ve birbirinden farklıdır. Sütun adları harf duyarlı, kırpmasız birebir karşılaştırılır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; `+1`, `1.`, `.5`, `1e3`, boşluklu metin, boş hücre geçersiz).
- Yeni sütunlar tablonun sonuna belirtilen sırayla eklenir; öteki sütunlar, hücreler ve satır sırası değişmez. Satırsız tablo: yalnız parametreler ve adlar doğrulanır, yeni sütun adları eklenir, satır yoktur.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Elle hesaplanmış örnekler

`{"table":{"columns":["a","b"],"rows":[["12","18"],["7","13"],["0","5"],["0","0"],["21","6"],["0100","10"]]},"a_column":"a","b_column":"b","gcd_column":"ebob","lcm_column":"ekok"}`
→ (6, 36), (1, 91), (5, 0), (0, 0), (3, 42), (10, 100).

Geçersiz: `"-4"`, `"2.0"`, `""`, 33 haneli sayı → INVALID_INPUT, çıkış 2.
