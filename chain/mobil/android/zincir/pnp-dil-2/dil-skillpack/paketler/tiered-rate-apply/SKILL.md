---
name: tiered-rate-apply
description: "Apply a user-supplied block (tiered) rate table to a quantity column, exactly, and append the charge rounded half-up as a new column of the shared table. Use it for tiered utility or volume pricing."
---

# tiered-rate-apply

Her satırda `quantity_column` miktarına istekte verilen kademe tablosunu (`tiers`) uygular ve kademeli tutarı (her kademeye düşen miktar × o kademenin birim fiyatı, kademeler üzerinden toplam) `output_column` adıyla tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Gömülü tarife yoktur; tarife tamamen kullanıcıdan gelir. Kapsam dışı: sabit bedel, vergi, gün oranlaması, sezon/saat tarifesi, birim dönüşümü.

Girdi: `table`, `quantity_column`, `tiers`, `output_column`, `decimals` (0–8 JSON tam sayısı); beşi de zorunlu, başka alan yok. Her kademe nesnesinde yalnız `up_to` ve `price` bulunur.

- `tiers` en az 1 öğelidir. `up_to` birikimli üst sınırdır (genişlik değil). Son öğenin `up_to` değeri JSON `null`'dır (sınırsız); diğerleri ondalık metin, > 0 ve bir öncekinden sayısal değerce kesin büyüktür (`100` ile `100.0` eşittir → geçersiz). Tek öğeli tablo düz fiyattır. `price` ondalık metin ve ≥ 0'dır; fiyatların artan olması gerekmez. `tiers` ve `decimals` satır olmasa da doğrulanır.
- Miktar q ondalık metin ve q ≥ 0'dır; tek bir eksi hücre bütün girdiyi geçersiz kılar; `-0` sıfırdır.
- Kademe i (b(i−1), bi] aralığını kapsar (alt sınır hariç, üst sınır dahil); mi = max(0, min(q, bi) − b(i−1)), tutar = Σ mi × pi; q = 0 → 0.
- Tutar kesin kesirle hesaplanır, sonda bir kez `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise noktasız); `-0` yazılmaz. Yuvarlanmış tutarın tam kısmı 32 basamağı aşarsa (≥ 10^32) bütün girdi geçersizdir.
- Satırlar bağımsızdır: aynı ad birden çok satırda geçse de her satır ayrı ücretlendirilir.

Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç). `quantity_column` tabloda vardır, `output_column` tabloda yoktur; ad eşleşmesi birebir ve harf duyarlıdır. Adı geçmeyen sütunlar denetlenmez ve aynen taşınır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız `output_column` adı eklenir.

[Girdi şeması](schema/input.schema.json) ve [çıktı şeması](schema/output.schema.json).

Hata davranışı: şemaya ya da yukarıdaki koşullara uymayan girdi `INVALID_INPUT` döndürür, çıkış kodu 2. Bozuk JSON `INVALID_JSON`, 65536 baytı aşan girdi `INPUT_TOO_LARGE` (çıkış 2). Beklenmeyen iç hata `INTERNAL_ERROR`, çıkış 3. Sınırlar künyenin `limits` alanında.

## Örnekler

Geçerli çağrı, `increasing-block` vektörü. Çıkış kodu 0.

```sh
printf '%s' '{"decimals":2,"output_column":"tutar","quantity_column":"kwh","table":{"columns":["abone","kwh"],"rows":[["A","0"],["B","100"],["C","100.5"],["D","250"],["E","300"],["F","450.25"]]},"tiers":[{"price":"0.5","up_to":"100"},{"price":"0.8","up_to":"300"},{"price":"1.2","up_to":null}]}' | python -B tool/main.py
echo "$?"
```

Geçersiz çağrı, `quantity-negative` vektörü. `INVALID_INPUT`, çıkış kodu 2.

```sh
printf '%s' '{"decimals":2,"output_column":"tutar","quantity_column":"kwh","table":{"columns":["abone","kwh"],"rows":[["A","0"],["B","100"],["C","100.5"],["D","-5"],["E","300"],["F","450.25"]]},"tiers":[{"price":"0.5","up_to":"100"},{"price":"0.8","up_to":"300"},{"price":"1.2","up_to":null}]}' | python -B tool/main.py
echo "$?"
```

## Kapsam kimlikleri

- `declining-block`: Azalan blok: 0–50 × 2, 50–150 × 1.5, 150 üstü × 1; fiyatların artması gerekmez. Vektör: declining-block.
- `flat-rate`: Tek sınırsız kademe düz fiyattır; `decimals` 0 ile tam yarılar sıfırdan uzağa. Vektör: flat-rate.
- `increasing-block`: Üç kademe 0–100 × 0.5, 100–300 × 0.8, 300 üstü × 1.2 (artan blok); sınırda tam eşitlik. Vektör: increasing-block.
- `decimals-range`: `decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve alanın yokluğu INVALID_INPUT. Vektör: flat-rate, tier-boundary, decimals-zero, decimals-nine, decimals-negative, decimals-missing.
- `first-up-to`: İlk `up_to` 0.00000001 geçerli; `0` ve `-0` (> 0 değil) INVALID_INPUT. Vektör: fraction-digits-max, first-up-to-zero, first-up-to-negative-zero.
- `fraction-digits-max`: 8 kesir basamaklı miktar, sınır ve fiyat kesin çarpılır (1e-16 payı yarıyı belirler); 9 kesir basamaklı miktar INVALID_INPUT. Vektör: fraction-digits-max, fraction-digits-over.
- `integer-digits-max`: 32 tam basamaklı tutar geçerli; çarpımla ya da yuvarlamayla 10^32'ye ulaşan tutar INVALID_INPUT. Vektör: integer-digits-max, integer-digits-over, integer-digits-over-by-rounding.
- `no-rows`: Satırsız tablo: yalnız `output_column` eklenir; bozuk `tiers` satırsız tabloda da INVALID_INPUT. Vektör: no-rows, no-rows-bad-tiers.
- `tier-boundary`: q = 100 ve 300 sınırda; hemen altı (99.99999999, 299.99999999) ve hemen üstü (100.00000001, 300.00000001) tutarı sürekli değiştirir. Vektör: increasing-block, tier-boundary.
- `tier-count`: Tek öğeli kademe tablosu geçerli; boş `tiers` (`[]`) INVALID_INPUT. Vektör: flat-rate, tiers-empty.
- `zero-price`: Fiyat `0` ve `0.00` (ücretsiz kademe) geçerli; `-0.00000001` INVALID_INPUT. Vektör: zero-price, price-negative-tiny.
- `zero-quantity`: q `0`, `-0`, `0.00000000`, `-0.0` → `0.00`; `-0.00000001` INVALID_INPUT. Vektör: zero-quantity, quantity-negative-tiny.
- `decimal-forms`: `0100`, `100.000`, `00.5`, `0100.0`, `00.8` gibi yazımlar sayısal değeriyle kullanılır; hücreler olduğu gibi kalır. Vektör: decimal-forms, up-to-equal-value.
- `half-up-tie`: Tam yarı sıfırdan uzağa: 0.125 → 0.13, 0.005 → 0.01, 2.5 → 3, 0.5 → 1. Vektör: flat-rate, decimals-zero, half-up-tie.
- `independent-rows`: Aynı ad iki satırda: her satır kademe tablosuna baştan uygulanır, toplanmaz. Vektör: flat-rate, independent-rows.
- `name-matching`: Yalnız boşluktan oluşan ad (`" "`) eşlenir; `Tutar` ile `tutar` farklıdır; `KWH` ile `kwh` eşleşmez. Vektör: independent-rows, quantity-column-case.
- `negative-zero`: `-0` miktar ve `-0` fiyat sıfırdır; çıkışta `-0.00` yazılmaz. Vektör: flat-rate, zero-quantity, negative-zero, first-up-to-negative-zero.
- `not-a-tie`: Yarıya çok yakın ama yarı olmayan tutarlar (0.12499999, 0.12500001) en yakına. Vektör: not-a-tie.
- `strict-increase`: Genişliği 0.00000001 olan kademe geçerli; azalan `up_to` ya da `100` ile `100.0` INVALID_INPUT. Vektör: narrow-tier, up-to-decreasing, up-to-equal-value.
- `unnamed-columns`: Adı geçmeyen sütunlarda boş ya da sayı olmayan hücreler denetlenmez ve aynen taşınır. Vektör: half-up-tie, independent-rows.
