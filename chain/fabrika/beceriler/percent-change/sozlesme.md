# percent-change 0.1.0 sözleşmesi

Görev: her satırda eski ve yeni değerden yüzde değişimi `(yeni − eski) / |eski| × 100` olarak kesin hesaplar, `decimals` basamağa yuvarlayıp `result_column` adıyla tablonun sonuna ekler. Kaynak: yüzde değişim tanımı; özgün uygulama.

Girdi: `{"table": ortak tablo, "old_column": ad, "new_column": ad, "result_column": ad, "decimals": 0–8, "rounding": "half_up"|"half_even"}`; altısı da zorunlu. `old_column` ile `new_column` aynı ad olabilir (sonuç her satırda 0; eski sıfır olan satırda boş).

- Paydada eski değerin mutlak değeri kullanılır: eski -50, yeni -25 → (−25 − (−50)) / 50 × 100 = 50.
- Eski değer sıfırsa (`0`, `0.00`, `-0`) o satırın sonuç hücresi boş metin `""` olur; bu geçerlidir ve girdiyi bozmaz.
- İki sütunun her hücresi ondalık metin olmalıdır.

- Yuvarlama: `rounding` `"half_up"` (tam yarıda sıfırdan uzağa: `0.125`→`0.13`, `-0.125`→`-0.13`) ya da `"half_even"` (tam yarıda son basamak çift: `0.125`→`0.12`, `0.135`→`0.14`). Sonuç tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); sıfıra inen sonuç işaretsiz yazılır (`-0.001`, 2 basamak → `0.00`). Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir. `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz).

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni. Adı geçen sütunlar tabloda vardır; yeni yazılacak sütun adları tabloda yoktur ve birbirinden farklıdır. Sütun adları harf duyarlı, kırpmasız birebir karşılaştırılır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; `+1`, `1.`, `.5`, `1e3`, boşluklu metin, boş hücre geçersiz).
- Yeni sütunlar tablonun sonuna belirtilen sırayla eklenir; öteki sütunlar, hücreler ve satır sırası değişmez. Satırsız tablo: yalnız parametreler ve adlar doğrulanır, yeni sütun adları eklenir, satır yoktur.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Elle hesaplanmış örnekler

`{"table":{"columns":["urun","eski","yeni"],"rows":[["a","200","250"],["b","80","60"],["c","0","10"],["d","-50","-25"],["e","3","4"]]},"old_column":"eski","new_column":"yeni","result_column":"degisim","decimals":2,"rounding":"half_up"}`
→ 25.00, -25.00, "", 50.00, 33.33.

`decimals` 1, `half_even`: eski 40, yeni 40.1 → 0.25 → 0.2 (tam yarı, `half_up` ile 0.3); eski 8, yeni 8.028 → 0.35 → 0.4.

Geçersiz: hücre `"abc"`, `decimals` 9, `result_column` tabloda var → INVALID_INPUT, çıkış 2.
