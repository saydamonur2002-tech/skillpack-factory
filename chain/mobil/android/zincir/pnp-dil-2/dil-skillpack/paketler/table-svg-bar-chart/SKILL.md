---
name: table-svg-bar-chart
description: "Draw an SVG bar chart from a label column and a non-negative decimal value column of the shared table, with fixed margins, exact-fraction coordinates rounded half up to 2 decimals and escaped text."
---

# table-svg-bar-chart

Ortak tablonun bir etiket ve bir değer sütunundan sütun grafiği (SVG 1.1: rect, line, text) çizer; yerleşim kuralları sabittir.

Girdi: `table` (ortak tablo, 1–200 satır), `label_column` ve `value_column` (tabloda bulunan, birbirinden farklı adlar), `title` (0–200 karakter), `width` (200–2000 tam sayı), `height` (150–2000 tam sayı); hepsi zorunlu, başka alan yok. Değer hücreleri `-?[0-9]{1,15}(\.[0-9]{1,8})?` ondalık metnidir ve 0 ya da pozitif olmalıdır (eksi değer INVALID_INPUT). Etiket hücreleri herhangi bir metindir.

Sayı yazımı: her koordinat ve uzunluk kesin kesirle hesaplanır, ⌊x·100 + ½⌋ / 100 ile 2 basamağa yuvarlanır, kesirli kısmın sondaki sıfırları ve gereksiz nokta atılır, `-0` → `0`. Metin kaçışı: `&` → `&amp;`, `<` → `&lt;`, `>` → `&gt;`, `"` → `&quot;`.

Yerleşim: L = 60, T = 40, PW = width − 80, PH = height − 90. Satırlar LF ile biter, girinti yok: `<svg …>`, beyaz arka plan `rect`, başlık boş değilse `text` (x = W/2, y = 24, font-size 16), eksen `line` (60, T+PH) → (60+PW, T+PH), sonra her satır için `rect` ve etiket `text` (y = H−30, font-size 12), en son `</svg>`. n satır, S = PW/n, M = en büyük değer: BW = 0,8·S, x = 60 + i·S + 0,1·S, h = (M = 0 ise 0, değilse PH·v/M), y = T + PH − h, etiket X = 60 + i·S + S/2. Çıktı: `svg` (metin).

Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

[Girdi şeması](schema/input.schema.json) ve [çıktı şeması](schema/output.schema.json).

Hata davranışı: şemaya ya da yukarıdaki koşullara uymayan girdi `INVALID_INPUT` döndürür, çıkış kodu 2. Bozuk JSON `INVALID_JSON`, 65536 baytı aşan girdi `INPUT_TOO_LARGE` (çıkış 2). Beklenmeyen iç hata `INTERNAL_ERROR`, çıkış 3. Sınırlar künyenin `limits` alanında.

## Örnekler

Geçerli çağrı, `ornek` vektörü. Çıkış kodu 0.

```sh
printf '%s' '{"height":150,"label_column":"ay","table":{"columns":["ay","adet"],"rows":[["Oca","10"],["Şub","5"]]},"title":"Satış","value_column":"adet","width":200}' | python -B tool/main.py
echo "$?"
```

Geçersiz çağrı, `value-negative` vektörü. `INVALID_INPUT`, çıkış kodu 2.

```sh
printf '%s' '{"height":150,"label_column":"e","table":{"columns":["e","v"],"rows":[["a","1"],["b","-1"]]},"title":"","value_column":"v","width":200}' | python -B tool/main.py
echo "$?"
```

## Kapsam kimlikleri

- `decimal-values`: Ondalık değerler (`2.5`, `7.25`, `0.125`): yükseklik PH·v/M kesin kesirle. Vektör: decimal-values, rounding-half-up.
- `integer-values`: Tam sayı değerler (sözleşme örneği dahil): koordinatlar kesin ya da iki basamağa yuvarlı. Vektör: ornek, other-columns.
- `other-columns`: Tabloda başka sütunlar da var; değer sütunu etiketten önce: yalnız iki sütun kullanılır. Vektör: other-columns.
- `row-count`: 1 satır (S = PW) ve 200 satır geçerli; 0 ve 201 satır INVALID_INPUT. Vektör: single-row, rows-200, rows-0, rows-201.
- `size-range`: Genişlik 200 ve 2000, yükseklik 150 ve 2000 geçerli; 199, 2001, 149, 2001, kesirli ve metin INVALID_INPUT. Vektör: ornek, size-max, width-2001, height-149, height-2001, width-fraction, width-string, width-199.
- `title-empty`: Boş başlık: başlık satırı yazılmaz. Vektör: single-row, rounding-carry, tiny-ratio.
- `title-length`: 200 karakterlik başlık geçerli, 201 INVALID_INPUT. Vektör: size-max, title-201.
- `zero-max`: M = 0 (`0`, `000.00000000`): bütün yükseklikler 0, y = T + PH. Vektör: zero-max.
- `empty-label`: Boş etiket boş `text` öğesi verir. Vektör: escape.
- `escape`: Başlık ve etiketlerde `&`, `<`, `>`, `"` kaçırılır; `'` kaçırılmaz; `&amp;` yeniden kaçırılır. Vektör: escape.
- `rounding-carry`: 33.995 → `34`, 67.005 → `67.01`: yuvarlama tam sayıya taşar, sıfırlar atılır. Vektör: rounding-carry.
- `rounding-half-up`: Tam yarımlar yukarı: 63.025 → 63.03, 123.525 → 123.53, 75.125 → 75.13, 7.625 → 7.63 (çifte yuvarlama ya da ikili kayan nokta farklı verir). Vektör: rounding-half-up.
- `tiny-ratio`: 15 basamaklı en büyük değer, 8 ondalıklı ve baştaki sıfırlı değer: yükseklik `0`, y `100`. Vektör: tiny-ratio.
- `trailing-zeros`: Sondaki sıfırlar atılır: 24.20 → `24.2`, 70.50 → `70.5`, 40.00 → `40`. Vektör: rounding-half-up, rounding-carry.
