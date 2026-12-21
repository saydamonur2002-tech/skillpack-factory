---
name: table-svg-line-chart
description: "Draw an SVG line chart from a label column and a decimal value column (negatives allowed) of the shared table, with fixed margins, min-max scaling, exact-fraction coordinates rounded half up to 2 decimals."
---

# table-svg-line-chart

Ortak tablonun bir etiket ve bir değer sütunundan çizgi grafiği (SVG 1.1: polyline, circle, line, text) çizer; yerleşim kuralları sabittir.

Girdi: `table` (ortak tablo, 1–200 satır), `label_column` ve `value_column` (tabloda bulunan, birbirinden farklı adlar), `title` (0–200 karakter), `width` (200–2000 tam sayı), `height` (150–2000 tam sayı); hepsi zorunlu, başka alan yok. Değer hücreleri `-?[0-9]{1,15}(\.[0-9]{1,8})?` ondalık metnidir; eksi olabilir. Etiket hücreleri herhangi bir metindir.

Sayı yazımı: her koordinat kesin kesirle hesaplanır, ⌊x·100 + ½⌋ / 100 ile 2 basamağa yuvarlanır, kesirli kısmın sondaki sıfırları ve gereksiz nokta atılır, `-0` → `0`. Metin kaçışı: `&` → `&amp;`, `<` → `&lt;`, `>` → `&gt;`, `"` → `&quot;`.

Yerleşim: T = 40, PW = width − 80, PH = height − 90. Satırlar LF ile biter, girinti yok: `<svg …>`, beyaz arka plan `rect`, başlık boş değilse `text` (x = W/2, y = 24, font-size 16), eksen `line` (60, T+PH) → (60+PW, T+PH), sonra `polyline` (noktalar `X,Y` biçiminde tek boşlukla ayrılır), sonra her satır için `circle` (r 3) ve hemen ardından etiket `text` (x = X(i), y = H−30, font-size 12), en son `</svg>`. X(i) = (n = 1 ise 60 + PW/2, değilse 60 + i·PW/(n−1)); Y(i) = (en büyük = en küçük ise T + PH/2, değilse T + PH − PH·(v − mn)/(mx − mn)). Çıktı: `svg` (metin).

Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

[Girdi şeması](schema/input.schema.json) ve [çıktı şeması](schema/output.schema.json).

Hata davranışı: şemaya ya da yukarıdaki koşullara uymayan girdi `INVALID_INPUT` döndürür, çıkış kodu 2. Bozuk JSON `INVALID_JSON`, 65536 baytı aşan girdi `INPUT_TOO_LARGE` (çıkış 2). Beklenmeyen iç hata `INTERNAL_ERROR`, çıkış 3. Sınırlar künyenin `limits` alanında.

## Örnekler

Geçerli çağrı, `ornek` vektörü. Çıkış kodu 0.

```sh
printf '%s' '{"height":150,"label_column":"gün","table":{"columns":["gün","°C"],"rows":[["Pzt","-2"],["Sal","4"],["Çar","1"]]},"title":"","value_column":"°C","width":200}' | python -B tool/main.py
echo "$?"
```

Geçersiz çağrı, `value-abc` vektörü. `INVALID_INPUT`, çıkış kodu 2.

```sh
printf '%s' '{"height":150,"label_column":"e","table":{"columns":["e","v"],"rows":[["a","1"],["b","abc"]]},"title":"","value_column":"v","width":200}' | python -B tool/main.py
echo "$?"
```

## Kapsam kimlikleri

- `mixed-sign`: Eksi ve artı değerler birlikte (sözleşme örneği): mn eksi, ölçek mx − mn. Vektör: ornek, rows-200, rounding-half-up, large-decimals.
- `negative-values`: Yalnız eksi değerler (−5, −10, −7.5): en büyük −5 üstte. Vektör: negative-values.
- `positive-values`: Yalnız artı değerler, başka sütunlu tablo; Y kesirli (186,66… → 186.67). Vektör: positive-values, rounding-carry.
- `equal-values`: mx = mn (`-3`, `-3.00000000`, `-003`): bütün Y = T + PH/2. Vektör: single-row, equal-values.
- `row-count`: 1 satır (X = 60 + PW/2, Y = T + PH/2, tek noktalı polyline) ve 200 satır geçerli; 0 ve 201 satır INVALID_INPUT. Vektör: single-row, rows-200, rows-0, rows-201.
- `size-range`: Genişlik 200 ve 2000, yükseklik 150 ve 2000 geçerli; 199, 2001, 149, 2001, kesirli ve metin INVALID_INPUT. Vektör: ornek, size-max, width-199, width-2001, height-149, width-fraction, height-string, height-2001.
- `title-empty`: Boş başlık: başlık satırı yazılmaz (sözleşme örneği dahil). Vektör: ornek, rows-200, equal-values, rounding-carry, large-decimals.
- `title-length`: 200 karakterlik başlık geçerli, 201 INVALID_INPUT. Vektör: size-max, title-201.
- `empty-label`: Boş etiket boş `text` öğesi verir. Vektör: escape.
- `escape`: Başlık ve etiketlerde `&`, `<`, `>`, `"` kaçırılır; `'` kaçırılmaz; `&amp;` yeniden kaçırılır. Vektör: escape.
- `large-decimals`: 15 basamaklı ±999999999999999 ve `000.00000001`: Y 100, 40, 70. Vektör: large-decimals.
- `rounding-carry`: Y 67.005 → `67.01`, 66.995 → `67`: yuvarlama tam sayıya taşar, sıfırlar atılır. Vektör: rounding-carry.
- `rounding-half-up`: Tam yarımlar yukarı: X 75.125 → 75.13, 135.625 → 135.63; Y 78.125 → 78.13, 47.625 → 47.63 (çifte yuvarlama ya da ikili kayan nokta farklı verir). Vektör: rounding-half-up.
- `trailing-zeros`: Sondaki sıfırlar atılır: 85.750 → `85.75`, 120.50 → `120.5`, 181.00 → `181`. Vektör: rounding-half-up, rounding-carry.
