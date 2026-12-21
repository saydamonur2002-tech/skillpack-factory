---
name: skillpack-dil-buyuk-kucuk-harf
description: "Metni o dilin kuralıyla büyük harfe, küçük harfe ya da başlık biçimine çevirir; Türkçe ve Azerbaycancada i/İ, ı/I ayrı harflerdir, öteki diller Unicode kuralıyla. Paket çağırmaz; büyük-küçük harf dönüşümü dile göre doğru yapılmak gerektiğinde seçilir."
---

# skillpack-dil-buyuk-kucuk-harf

## Görev

Bir metnin harflerini o dilin kuralıyla büyük harfe, küçük harfe ya da başlık biçimine çevirir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: hafızadaki 50 dilden birinin kodu (assets/diller/<dil>.json (dil başına ayrı küme), `_diller`). Listede olmayan kod `INVALID_INPUT` olur.
- `metin`: en çok 4096 karakter.
- `yon`: `buyuk`, `kucuk` ya da `baslik`.
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `metin` verilir; `bilmiyorum` ise `neden` (`harf-ayrimi-yok`: metinde büyük-küçük ayrımı olan hiçbir karakter yok).

## Kural

- `tr`, `az`: i -> İ, ı -> I (büyütme); I -> ı, İ -> i (küçültme). Kalan harfler Unicode kuralıyla.
- Öteki diller: Python'un Unicode kuralı (ör. Almanca ß -> SS; Yunanca sözcük sonundaki Σ -> ς).
- `baslik`: sözcük boşlukla ayrılan parçadır. Her parçanın ilk harfi büyütülür (tr/az için Türkçe kural, öteki diller için Unicode başlık harfi), kalanı küçültülür. İlk harften önceki harf dışı karakterler (ör. ayraç) ve boşluklar aynen kalır. Kesme işareti sözcüğü bölmez: "istanbul'a" -> "İstanbul'a".

## Sınırlar

Dile özgü öteki özel kurallar yok: Litvanca noktalı i, Felemenkçe IJ başlık biçimi, İrlandaca önek kuralları, Almanca büyük ẞ uygulanmaz. Başlık biçiminde bağlaçlar ve edatlar da büyütülür.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, hafızada olmayan dil kodu), `INTERNAL_ERROR`.
