# linear-system-solve 0.1.0 sözleşmesi

Görev: her satırı bir doğrusal denklem olan tablodaki n bilinmeyenli n denklemlik sistemi kesin rasyonel Gauss yok etmesiyle çözer ve çözüm durumunu ile değerlerini yeni bir tablo olarak verir. Kaynak: Gauss yok etmesi (kesin kesirlerle, kısmi seçimsiz; sonuç seçimden bağımsızdır); özgün uygulama.

Girdi: `{"table": ortak tablo, "variables": [sütun adı, ...], "constant_column": ad, "decimals": 0–8, "rounding": "half_up"|"half_even"}`; beşi de zorunlu.

- Her satır: `Σ katsayı(değişken) · değişken = sabit`. `variables` 1–10 öğeli, birbirinden farklı, tabloda bulunan sütun adlarıdır; `constant_column` `variables` içinde olmamalıdır. Satır sayısı `variables` sayısına eşit olmalıdır (kare sistem); değilse girdi geçersizdir. Satırsız tablo geçersizdir.
- `variables` ve `constant_column` dışındaki sütunlar yok sayılır (denetlenmez). Kullanılan her hücre ondalık metindir.
- Çıkış: `{"status": "unique"|"none"|"infinite", "table": {"columns": ["variable", "value"], "rows": [...]}}`.
  - `unique`: tek çözüm; satırlar `variables` sırasıyla `[ad, değer]`, değer kesin kesirden yuvarlanır.
  - `none`: çelişkili sistem (çözüm yok); `rows` boş dizi.
  - `infinite`: sonsuz çözüm; `rows` boş dizi.
- Yuvarlanmış bir değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir.

- Yuvarlama: `rounding` `"half_up"` (tam yarıda sıfırdan uzağa: `0.125`→`0.13`, `-0.125`→`-0.13`) ya da `"half_even"` (tam yarıda son basamak çift: `0.125`→`0.12`, `0.135`→`0.14`). Sonuç tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); sıfıra inen sonuç işaretsiz yazılır (`-0.001`, 2 basamak → `0.00`). Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir. `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz).

- Ortak tablo kuralları: başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni; adlar harf duyarlı, kırpmasız karşılaştırılır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$`.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar standart §5.2’ye göredir.
- Başarı yanıtı `{"ok":true,"result":{"status":...,"table":{...}}}`.

## Elle hesaplanmış örnekler

`{"table":{"columns":["x","y","c"],"rows":[["2","1","5"],["1","-1","1"]]},"variables":["x","y"],"constant_column":"c","decimals":2,"rounding":"half_up"}`
→ 2x + y = 5, x − y = 1 → x = 2, y = 1 → `{"status":"unique","table":{"columns":["variable","value"],"rows":[["x","2.00"],["y","1.00"]]}}`.

x + y = 1, x + y = 2 → `none`; x + y = 1, 2x + 2y = 2 → `infinite`.

3x = 1, `decimals` 4 → x = 0.3333.

Geçersiz: 2 değişken 3 satır; `variables` boş; `constant_column` `variables` içinde; hücre `"a"` → INVALID_INPUT, çıkış 2.
