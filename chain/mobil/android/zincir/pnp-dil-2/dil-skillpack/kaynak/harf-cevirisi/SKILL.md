---
name: skillpack-dil-harf-cevirisi
description: "Kiril (ISO 9:1995), Yunan (ELOT 743 basit harf-harf biçimi) ve Arap (DIN 31635 ünsüz değerleri) harflerini tabloyla Latin harflerine çevirir. Paket çağırmaz; Latin dışı bir yazıdaki metni Latin harfleriyle okumak gerektiğinde seçilir."
---

# skillpack-dil-harf-cevirisi

## Görev

Bir metnin Kiril, Yunan ya da Arap harflerini harf harf Latin harflerine çevirir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `metin`: çevrilecek metin (en çok 4096 karakter). Önce NFC biçimine getirilir.
- `yazi`: `kiril`, `yunan` ya da `arap`.
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `metin` (çeviri) ve `cevrilmeyen` (tabloda olmayan harfler, ilk görülme sırasıyla, tekrarsız) verilir; `bilmiyorum` ise `neden` (`yazi-harfi-yok`: metinde seçilen yazının hiçbir harfi yok).

## Kural

- Kiril: ISO 9:1995 tablosu. а a, б b, в v, г g, д d, е e, ё ë, ж ž, з z, и i, й j, к k, л l, м m, н n, о o, п p, р r, с s, т t, у u, ф f, х h, ц c, ч č, ш š, щ ŝ, ъ ʺ, ы y, ь ʹ, э è, ю û, я â; Ukrayna і ì, ї ï, є ê, ґ g̀; Belarus ў ŭ; Sırp ђ đ, ј ǰ, љ l̂, њ n̂, ћ ć, џ d̂; Makedon ѓ ǵ, ќ ḱ, ѕ ẑ. Büyük harfler büyük karşılığıyla (Ъ, Ь büyük-küçük ayrımsız ʺ, ʹ).
- Yunan: ELOT 743'ün basit harf-harf biçimi. α a, β v, γ g, δ d, ε e, ζ z, η i, θ th, ι i, κ k, λ l, μ m, ν n, ξ x, ο o, π p, ρ r, σ/ς s, τ t, υ y, φ f, χ ch, ψ ps, ω o. Vurgulu ve iki noktalı ünlüler vurgusuz karşılığına çevrilir. Büyük Θ, Χ, Ψ "Th", "Ch", "Ps" olur.
- Arap: DIN 31635 ünsüz değerleri. ء/أ/إ/ؤ/ئ ʾ, آ ʾā, ا ā, ى ā, ب b, ت t, ث ṯ, ج ǧ, ح ḥ, خ ḫ, د d, ذ ḏ, ر r, ز z, س s, ش š, ص ṣ, ض ḍ, ط ṭ, ظ ẓ, ع ʿ, غ ġ, ف f, ق q, ك k, ل l, م m, ن n, ه h, ة h, و w, ي y. Arap yazısında kısa ünlüler (harekeler) genellikle yazılmadığı için çıktı sözcüğün **ünsüz iskeletidir**; okunuşu vermez. Girdide hareke (U+064B..U+065F, U+0670) ya da uzatma çizgisi (U+0640) varsa atılır. و ve ي her zaman ünsüz değeriyle (w, y) verilir.
- Tabloda olmayan harf aynen kalır ve `cevrilmeyen` listesine girer. Harf olmayan karakterler (boşluk, rakam, noktalama) aynen kalır.

## Sınırlar

Yunan çift harf kuralları (αυ, ευ, μπ, ντ, γγ, γκ) ve çok tonlu (politonik) harfler yok; politonik harfler `cevrilmeyen` olur. Farsça/Urduca ek harfler (پ چ ژ گ ک ی) ve sunum biçimleri tabloda yok. Tümü büyük Yunan sözcükte Θ "TH" değil "Th" olur.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, listede olmayan yazı), `INTERNAL_ERROR`.
