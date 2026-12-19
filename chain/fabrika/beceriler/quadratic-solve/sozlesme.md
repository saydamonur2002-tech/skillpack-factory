# quadratic-solve 0.1.0 sözleşmesi

Görev: her satırda ax² + bx + c = 0 denkleminin köklerini (gerçek ya da karmaşık) hesaplar ve kök türünü ile iki kökün gerçel ve sanal kısımlarını tablonun sonuna ekler. Kaynak: ikinci derece denklem formülü x = (−b ± √Δ) / 2a, Δ = b² − 4ac; özgün uygulama.

Girdi: `{"table": ortak tablo, "a_column": ad, "b_column": ad, "c_column": ad, "decimals": 0–8, "rounding": "half_up"|"half_even"}`; altısı da zorunlu.

- Hücreler ondalık metindir; a sıfırsa (`0`, `0.0`, `-0`) bütün girdi geçersizdir.
- Eklenen sütunlar, bu sırayla ve bu adlarla: `kind`, `root1_re`, `root1_im`, `root2_re`, `root2_im`. Bu adlardan biri tabloda varsa girdi geçersizdir.
- `kind`: Δ > 0 → `two_real`; Δ = 0 → `double`; Δ < 0 → `complex`.
  - `two_real`: `root1_re` < `root2_re` (kesin değerlerin sırası), iki sanal kısım `0` yuvarlanmış biçimde (ör. `decimals` 2 → `0.00`).
  - `double`: iki kök eşit, `-b/2a`; sanal kısımlar sıfır.
  - `complex`: iki gerçel kısım `-b/2a`; `root1_im` = −√(−Δ)/(2|a|), `root2_im` = +√(−Δ)/(2|a|) (önce negatif sanal kısım).
- Hesap: Δ kesin hesaplanır. √|Δ| kesin bir ondalıksa (rasyonel karekök) kökler kesin hesaplanır; değilse √|Δ| 100 anlamlı basamakla, en yakına yuvarlanmış (tam yarıda çift) olarak hesaplanır ve kökler bu değerden 100 anlamlı basamakla bulunur; sonra her değer `decimals` basamağa `rounding` kuralıyla yuvarlanır.
- Yuvarlanmış bir değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir.

- Yuvarlama: `rounding` `"half_up"` (tam yarıda sıfırdan uzağa: `0.125`→`0.13`, `-0.125`→`-0.13`) ya da `"half_even"` (tam yarıda son basamak çift: `0.125`→`0.12`, `0.135`→`0.14`). Sonuç tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); sıfıra inen sonuç işaretsiz yazılır (`-0.001`, 2 basamak → `0.00`). Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir. `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz).

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni. Adı geçen sütunlar tabloda vardır; yeni yazılacak sütun adları tabloda yoktur ve birbirinden farklıdır. Sütun adları harf duyarlı, kırpmasız birebir karşılaştırılır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; `+1`, `1.`, `.5`, `1e3`, boşluklu metin, boş hücre geçersiz).
- Yeni sütunlar tablonun sonuna belirtilen sırayla eklenir; öteki sütunlar, hücreler ve satır sırası değişmez. Satırsız tablo: yalnız parametreler ve adlar doğrulanır, yeni sütun adları eklenir, satır yoktur.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Elle hesaplanmış örnekler

`{"table":{"columns":["a","b","c"],"rows":[["1","-3","2"],["1","2","1"],["1","0","1"],["1","0","-2"],["2","-4","10"]]},"a_column":"a","b_column":"b","c_column":"c","decimals":3,"rounding":"half_up"}`
→ `two_real` 1.000, 0.000, 2.000, 0.000; `double` -1.000, 0.000, -1.000, 0.000; `complex` 0.000, -1.000, 0.000, 1.000; `two_real` -1.414, 0.000, 1.414, 0.000; `complex` 1.000, -2.000, 1.000, 2.000 (Δ = 16 − 80 = −64, √64/4 = 2).

Not: −1 katsayılı a’da sıra yine kesin değere göredir: a −1, b 0, c 4 → kökler −2 ve 2 → root1_re -2.000, root2_re 2.000.

Geçersiz: a `0`; hücre `"x"`; `kind` adlı sütun tabloda var → INVALID_INPUT, çıkış 2.
