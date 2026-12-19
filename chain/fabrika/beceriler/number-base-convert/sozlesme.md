# number-base-convert 0.1.0 sözleşmesi

Görev: her satırda `value_column` hücresindeki negatif olmayan tam sayıyı `from_base` tabanından `to_base` tabanına çevirir ve `result_column` adıyla tablonun sonuna ekler. Kaynak: konumsal sayı sistemi; özgün uygulama.

Girdi: `{"table": ortak tablo, "value_column": ad, "from_base": 2–36, "to_base": 2–36, "result_column": ad}`; beşi de zorunlu. Tabanlar JSON tam sayısıdır (`"16"`, `16.0`, `true` geçersiz); iki taban eşit olabilir.

- Rakam alfabesi `0123456789abcdefghijklmnopqrstuvwxyz`; girdi büyük ya da küçük harf olabilir (`FF` = `ff`), her rakam `from_base`’den küçük olmalıdır. Hücre 1–128 karakterdir; işaret, önek (`0x`, `0b`), boşluk, nokta, alt çizgi yok.
- Çıktı küçük harfle, öncü sıfırsız yazılır; sıfır `0` yazılır (`000` → `0`).
- Eşit tabanda da çıktı normalleştirilir (`00FF`, 16 → 16 → `ff`).

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni. Adı geçen sütunlar tabloda vardır; yeni yazılacak sütun adları tabloda yoktur ve birbirinden farklıdır. Sütun adları harf duyarlı, kırpmasız birebir karşılaştırılır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; `+1`, `1.`, `.5`, `1e3`, boşluklu metin, boş hücre geçersiz).
- Yeni sütunlar tablonun sonuna belirtilen sırayla eklenir; öteki sütunlar, hücreler ve satır sırası değişmez. Satırsız tablo: yalnız parametreler ve adlar doğrulanır, yeni sütun adları eklenir, satır yoktur.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Elle hesaplanmış örnekler

`{"table":{"columns":["v"],"rows":[["255"],["0"],["10"],["4095"]]},"value_column":"v","from_base":10,"to_base":16,"result_column":"hex"}` → `ff`, `0`, `a`, `fff`.

`from_base` 2, `to_base` 10: `1011` → `11`; `11111111` → `255`. `from_base` 36, `to_base` 10: `zz` → `1295`.

Geçersiz: `from_base` 2 iken `102`; `from_base` 1 ya da 37; hücre `""`, `"-5"`, `"0x1f"` → INVALID_INPUT, çıkış 2.
