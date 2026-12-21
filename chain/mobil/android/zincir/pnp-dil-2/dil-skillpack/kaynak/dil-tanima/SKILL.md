---
name: skillpack-dil-dil-tanima
description: "Bir metnin 50 dilden hangisinde yazıldığını bulur: önce yazı sistemi (Unicode blokları) aday dilleri daraltır, sonra ayırt edici harfler ve Leibniz dil hafızasındaki sözcük eşleşmeleri sayılır. Eşitlikte ya da kanıt yoksa bilmiyorum der. Paket çağırmaz; metnin dili gerektiğinde seçilir."
---

# skillpack-dil-dil-tanima

## Görev

Metnin dilini bulur. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `metin`: 1-10.000 karakter. NFC'ye çevrilir.
- `kesin`: `dil`, `yontem` (`yazi` ya da `puan`), `yazi` (görülen yazı sistemleri), `kanit` {sozcuk, harf}, `puanlar` (kanıtı sıfır olmayan adaylar, sıralı), `eslesen_sozcukler` [{sozcuk, etiket, leibniz}].
- `bilmiyorum`: `neden` = `harf-yok` | `yazi-bilinmiyor` | `kanit-yok` | `esitlik`; `adaylar`, `yazi`, `puanlar`.

## Kural

(a) Yazı sistemi. Kategorisi L ya da M olan her karakter Unicode bloğuna göre atanır:

| yazı | bloklar | aday diller |
|---|---|---|
| latin | 0041-005A, 0061-007A, 00C0-024F, 02BB, 1E00-1EFF | en de fr es it pt nl sv nb da fi is pl cs sk sl hr ro hu et lv lt tr az uz vi id ms tl sw |
| kiril | 0400-052F | ru uk bg sr kk |
| yunan | 0370-03FF, 1F00-1FFF | el |
| arap | 0600-06FF, 0750-077F, FB50-FDFF, FE70-FEFF | ar fa ur |
| ibrani | 0590-05FF | he |
| devanagari | 0900-097F | hi mr |
| bengal | 0980-09FF | bn |
| tamil | 0B80-0BFF | ta |
| telugu | 0C00-0C7F | te |
| tay | 0E00-0E7F | th |
| hangul | 1100-11FF, 3130-318F, AC00-D7AF | ko |
| kana | 3040-30FF, 31F0-31FF | ja |
| han | 3400-4DBF, 4E00-9FFF, F900-FAFF | Kana varsa ja, yoksa zh |
| gurcu | 10A0-10FF, 1C90-1CBF | ka |

Birden çok yazı varsa adaylar birleşimdir. Harf yoksa `harf-yok`; harfler bu blokların hiçbirinde değilse `yazi-bilinmiyor`.

(b) Kanıt, her aday dil için:

- `sozcuk`: metin o dilin küçük harf kuralıyla küçültülür (tr/az: I -> ı, İ -> i). zh, ja, th'de soldan sağa en uzun hafıza sözcüğü aranır; öteki dillerde metin harf/işaret dizilerine bölünür, soldan en uzun eşleşme (çok sözcüklü girdiler dahil) sayılır.
- `harf`: metindeki ayırt edici harflerin sayısı (büyük/küçük ayrımsız):

| dil | harfler | dil | harfler |
|---|---|---|---|
| tr | ğ ş ı İ | az | ə ğ ş ı İ |
| de | ß | fr | œ ÿ ù ë |
| es | ñ | pt | ã õ |
| it | ì ò | sv | å ä |
| nb | å æ ø | da | å æ ø |
| fi | ä | is | ð þ æ |
| pl | ą ę ł ń ś ź ż ć | cs | ě ř ů |
| sk | ľ ĺ ŕ ô ä | sl | č š ž |
| hr | đ ć č š ž | ro | ă ș ț |
| hu | ő ű | et | õ ä |
| lv | ā ē ģ ī ķ ļ ņ ū | lt | ė į ų ū ą ę |
| uz | ʻ | vi | ơ ư đ ă ve 1EA0-1EF9 |
| ru | ы э ё ъ | uk | і ї є ґ |
| bg | ъ | sr | ђ ј љ њ ћ џ |
| kk | ә ғ қ ң ө ұ ү һ і | ar | ة ى ك ي |
| fa | پ چ ژ گ ک ی | ur | ٹ ڈ ڑ ں ے ھ پ چ ژ گ ک ی |
| mr | ळ | ötekiler | yok |

Puan ve sıralama: adaylar önce `sozcuk` (büyükten küçüğe), eşitse `harf` (büyükten küçüğe), eşitse hafızanın `_diller` sırasıyla dizilir.

Karar: aday tek dilse `kesin` (yöntem `yazi`). Değilse ilk dilin (sozcuk, harf) ikilisi ikinciden büyükse `kesin` (yöntem `puan`); ilk ikisi eşitse `bilmiyorum` (`esitlik`, adaylar = eşit olanlar); ilk dilde ikisi de 0 ise `bilmiyorum` (`kanit-yok`, adaylar = tüm adaylar).

## Sınırlar

Hafıza tr ve en dışında yalnız 10 temel sözcük taşır; bu sözcükleri ve ayırt edici harfleri içermeyen metinlerde Latin/Kiril/Arap dilleri ayrılamaz (`kanit-yok`). Yalnız Han yazılı metin hep zh sayılır (kural gereği; kanji'li Japonca kana yoksa zh çıkar). Hi/mr ayrımı yalnız ळ ve sözcüklerle yapılır. Ayırt edici harf tablosu benim seçimimdir, dilbilim kaynağıyla denetlenmedi.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, boş metin), `INTERNAL_ERROR`.
