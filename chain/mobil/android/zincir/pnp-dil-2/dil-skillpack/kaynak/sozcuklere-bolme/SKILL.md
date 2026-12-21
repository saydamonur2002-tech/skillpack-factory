---
name: skillpack-dil-sozcuklere-bolme
description: "Tümceyi sözcüklerine, sayılarına ve noktalama işaretlerine ayırır; kesmeyle ek alan ad (İstanbul'a) ve ondalık/binlik ayraçlı sayı (3,5 ; 1.000) tek öge kalır. Paket çağırmaz; bir metni ögelerine bölmek gerektiğinde seçilir."
---

# skillpack-dil-sozcuklere-bolme

## Görev

Bir tümceyi sözcük, sayı ve noktalama ögelerine ayırır. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `metin`: 1-4096 karakter.
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `ogeler`: metindeki sırayla `{metin, tur}` listesi, `tur` `sozcuk`, `sayi` ya da `noktalama`. `bilmiyorum` ise `neden` (`oge-yok`: metin yalnız boşluk).

## Kural

- Boşluklar ögeleri ayırır, öge olmaz.
- `sozcuk`: harfle başlar; harf, birleşik işaret ve rakamla sürer. Kesme işaretinden (' ya da ’) hemen sonra harf geliyorsa kesme ve ek aynı ögededir: "İstanbul'a", "Ali'nin", "don't".
- `sayi`: rakamla başlar. İki rakam arasındaki tek nokta ya da virgül sayının içindedir: "3,5", "1.000", "1.000.000,25". Ardından kesme ve harf gelirse ek de aynı ögededir: "3'te".
- `noktalama`: geri kalan her karakter (. , ; : ! ? ( ) " ' - — … ve % $ + gibi simgeler) tek başına bir ögedir; "..." üç ögedir.
- Kesmenin ardında harf yoksa ya da önünde harf/rakam yoksa kesme noktalamadır.

## Sınırlar

Tire sözcüğü böler (Türk-Yunan, well-known üç öge). Kısaltmanın noktası ayrı ögedir (Dr. -> Dr, .); kısaltma listesi kullanılmaz. Sayının sonundaki nokta (sıra sayısı "5.") ayrı ögedir. Boşluksuz yazılan dillerde (Çince, Japonca, Tayca) sözcük sınırı bulunmaz: bitişik harf dizisi tek öge olur. Adresler, e-posta, saat (14:30 üç öge) ve tarih (19.12.2026 tek sayı ögesi) özel olarak tanınmaz.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, boş metin), `INTERNAL_ERROR`.
