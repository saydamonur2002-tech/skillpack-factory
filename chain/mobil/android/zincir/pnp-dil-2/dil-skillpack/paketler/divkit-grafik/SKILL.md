---
name: divkit-grafik
description: "Place a ready SVG chart, as a base64 data URI with its width/height aspect ratio rounded half up to 4 decimals, and a trust label into a fixed DivKit card document for the Android client."
---

# divkit-grafik

Hazır bir SVG grafiği ve güven etiketini bir DivKit kartına yerleştirir; Android istemcisinin (Jetchat + DivKit) çizeceği DivKit belgesini döndürür. SVG'yi okumaz ya da değiştirmez.

Girdi: `svg` (1–60000 karakter, `<svg` ile başlar), `width` (200–2000 tam sayı), `height` (150–2000 tam sayı), `guven` (`K`, `Z`, `B`, `sayilmaz`); hepsi zorunlu, başka alan yok.

Etiket: K → `K: kesin (güvenilir kaynak)`, Z → `Z: zannî`, B → `B: bilinmiyor`, sayilmaz → `Gündelik sohbet, doğruluk sayılmaz`. Görsel adresi: `data:image/svg+xml;base64,` + svg metninin UTF-8 baytlarının RFC 4648 standart base64 kodu (dolgu dahil, satır sonu yok). Oran R = width/height, kesin kesirden ⌊x·10000 + ½⌋ / 10000 ile 4 ondalığa yuvarlanır, JSON sayısı olarak yazılır.

Çıktı: `templates` boş nesne, `card` = `log_id` `grafik`, tek durum (`state_id` 0) ve sabit dikey `container`: beyaz arka plan, köşe 12, kenar `#DADCE0` 1, iç boşluk 12/12/14/14; öğeler `image` (match_parent genişlik, aspect ratio R, scale fit) ve `text` (etiket, font 12, üst boşluk 4, renk `#5F6368`). Anahtar sırası JCS.

Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

[Girdi şeması](schema/input.schema.json) ve [çıktı şeması](schema/output.schema.json).

Hata davranışı: şemaya ya da yukarıdaki koşullara uymayan girdi `INVALID_INPUT` döndürür, çıkış kodu 2. Bozuk JSON `INVALID_JSON`, 65536 baytı aşan girdi `INPUT_TOO_LARGE` (çıkış 2). Beklenmeyen iç hata `INTERNAL_ERROR`, çıkış 3. Sınırlar künyenin `limits` alanında.

## Örnekler

Geçerli çağrı, `ornek` vektörü. Çıkış kodu 0.

```sh
printf '%s' '{"guven":"K","height":200,"svg":"<svg/>","width":300}' | python -B tool/main.py
echo "$?"
```

Geçersiz çağrı, `svg-div` vektörü. `INVALID_INPUT`, çıkış kodu 2.

```sh
printf '%s' '{"guven":"K","height":200,"svg":"<div/>","width":300}' | python -B tool/main.py
echo "$?"
```

## Kapsam kimlikleri

- `guven-b`: B → `B: bilinmiyor`; 2000×150 → 13.3333. Vektör: guven-b.
- `guven-k`: Sözleşme örneği: `<svg/>`, 300×200, K → `PHN2Zy8+`, oran 1.5, `K: kesin (güvenilir kaynak)`. Vektör: ornek.
- `guven-sayilmaz`: sayilmaz → `Gündelik sohbet, doğruluk sayılmaz`; satır sonlu SVG; 400×200 → 2. Vektör: guven-sayilmaz.
- `guven-z`: Z → `Z: zannî` (î = U+00EE); 200×150 → 1.3333. Vektör: guven-z.
- `size-range`: Genişlik 200 ve 2000, yükseklik 150 ve 2000 geçerli; 199, 2001, 149, 2001 ve kesirli INVALID_INPUT. Vektör: guven-z, guven-b, svg-60000, size-max, width-2001, height-149, height-2001, width-fraction, width-199.
- `svg-length`: 4 karakterlik `<svg` ve 60000 karakterlik SVG geçerli; boş ve 60001 karakter INVALID_INPUT. Vektör: guven-b, svg-60000, svg-empty, svg-60001.
- `base64-padding`: Bayt sayısı mod 3: 4 bayt `==`, 5 bayt `=`, 6 bayt dolgusuz; `+` ve `/` harfleri. Vektör: ornek, guven-z, guven-b, guven-sayilmaz, utf8-svg.
- `ratio-exact`: Sonlu kesirler: 201/200 = 1.005, 1999/2000 = 0.9995, 200/2000 = 0.1, 2000/2000 = 1. Vektör: size-max, ratio-exact, svg-opaque.
- `ratio-half-up`: 201/160 = 1.25625 → 1.2563 (yarım yukarı; çift yuvarlama ya da ikili kayan nokta 1.2562 verir). Vektör: ratio-half-up.
- `svg-opaque`: SVG okunmaz: `<svg&"` (iyi biçimli değil, `<svg` sonrası boşluk yok) olduğu gibi kodlanır. Vektör: svg-opaque.
- `svg-prefix`: `<div/>`, ` <svg/>` (baştaki boşluk) ve `<SVG/>` INVALID_INPUT. Vektör: svg-leading-space, svg-uppercase, svg-div.
- `utf8-svg`: Türkçe harfli SVG (`ğüşİıöç`): base64 UTF-8 baytlardan (2 bayt/harf); 1000×1500 → 0.6667. Vektör: utf8-svg.
