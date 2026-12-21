---
name: grafik-sutun-sec
description: "Pick the chart's label column (the first column), its single value column (the only other column whose Turkish-lowercased name occurs in the lowercased message) and its title from a shared table and a message."
---

# grafik-sutun-sec

Ortak tablodan ve kullanıcının mesajından grafiğin neyi göstereceğini seçer: etiket sütunu, değer sütunu ve başlık. Grafik çizmez, değerlere bakmaz.

Girdi: `table` (ortak tablo; en az 2 sütun, 1–200 satır) ve `mesaj` (1–2000 Unicode kod noktası); ikisi zorunlu, başka alan yok.

Karşılaştırma biçimi K(x): önce `İ` → `i`, `I` → `ı`, sonra Unicode tam küçük harf eşlemesi (Python 3.13 `str.lower`). Yalnız karşılaştırmada kullanılır, çıktıya girmez.

Etiket sütunu `columns[0]`. Değer sütunu: ilk sütun dışındaki sütunlardan K(ad) metni K(mesaj) içinde alt metin olarak geçenler; tam olarak bir tane olmalıdır, hiçbiri ya da birden çoğu INVALID_INPUT (tahmin yok). Başlık: değer sütununun tablodaki yazımı. Çıktı: `label_column`, `value_column`, `title`.

Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

[Girdi şeması](schema/input.schema.json) ve [çıktı şeması](schema/output.schema.json).

Hata davranışı: şemaya ya da yukarıdaki koşullara uymayan girdi `INVALID_INPUT` döndürür, çıkış kodu 2. Bozuk JSON `INVALID_JSON`, 65536 baytı aşan girdi `INPUT_TOO_LARGE` (çıkış 2). Beklenmeyen iç hata `INTERNAL_ERROR`, çıkış 3. Sınırlar künyenin `limits` alanında.

## Örnekler

Geçerli çağrı, `ornek` vektörü. Çıkış kodu 0.

```sh
printf '%s' '{"mesaj":"Vergileri grafikle göster","table":{"columns":["mukellef","matrah","vergi"],"rows":[["MK-12","9876.50","1086.42"],["MK-14","30000","3300.00"]]}}' | python -B tool/main.py
echo "$?"
```

Geçersiz çağrı, `multiple-match` vektörü. `INVALID_INPUT`, çıkış kodu 2.

```sh
printf '%s' '{"mesaj":"Matrah ve vergi grafiği","table":{"columns":["mukellef","matrah","vergi"],"rows":[["MK-12","9876.50","1086.42"],["MK-14","30000","3300.00"]]}}' | python -B tool/main.py
echo "$?"
```

## Kapsam kimlikleri

- `inflected-word`: Sütun adı mesajda ekli bir sözcüğün içinde geçer (`Vergileri` → `vergi`, sözleşme örneği). Vektör: ornek.
- `multiword-name`: Boşluklu, büyük harfli sütun adı (`Satış Tutarı`): eşleşme K ile, başlık tablodaki yazımla. Vektör: multiword-name.
- `values-ignored`: Hücreler sayı değil (`x`, `1,5`, boş): değerlere bakılmaz, seçim yine yapılır. Vektör: values-ignored.
- `column-count`: 2 sütun geçerli; 1 sütun INVALID_INPUT. Vektör: minimum, columns-1.
- `message-length`: 1 ve 2000 karakterlik mesaj geçerli (2000 kod noktası, 3995 bayt); 0 ve 2001 INVALID_INPUT. Vektör: minimum, message-2000, message-empty, message-2001.
- `row-count`: 1 ve 200 satır geçerli; 0 ve 201 satır INVALID_INPUT. Vektör: minimum, rows-200, rows-0, rows-201.
- `dotless-i`: `ISKONTO` → K `ıskonto` eşleşir; `ID` → K `ıd`, `id` sütunuyla eşleşmez (INVALID_INPUT). Vektör: dotless-i, id-no-match.
- `dotted-i`: `İHRACAT` → K `ihracat`; düz `str.lower` `i̇hracat` (birleşen nokta) verir ve eşleşmezdi. Vektör: dotted-i.
- `first-column-ignored`: İlk sütunun adı mesajda geçse de sayılmaz; yalnız o geçiyorsa INVALID_INPUT. Vektör: first-column-ignored, first-column-only.
- `multiple-match`: İki sütun geçer (`matrah` ve `vergi`; iç içe `vergi` ve `vergi_orani`): INVALID_INPUT. Vektör: nested-names, multiple-match.
- `no-match`: Hiçbir sütun geçmez (`grafik çiz`): INVALID_INPUT. Vektör: no-match.
