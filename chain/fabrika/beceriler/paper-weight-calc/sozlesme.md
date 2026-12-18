# paper-weight-calc 0.1.0 sözleşmesi

Görev: her satırda tabaka eni, boyu, gramajı ve tabaka sayısından kâğıt ağırlığını kilogram olarak hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: gramaj tanımı (birim alan kütlesi, g/m²; kütle = alan × gramaj); kamu malı eşdeğeri ABD Hükümeti Basım Ofisi (GPO) Government Paper Specification Standards belgelerindeki gramaj tanımı. Telifli ISO 536 metni ya da tablosu kullanılmaz; yalnız tanım ve aşağıdaki formül alınır.

Uygulama: 097-04 Kâğıt ağırlık hesabı (zincir: csv-table-read → paper-weight-calc → table-xlsx-write). Beceri yalnız ağırlık adımını yapar; fire, forma ya da maliyet hesabı yapmaz.

Sektör notu: hiçbir çıktı resmî fiyat teklifi, renk yönetimi (ICC profili) sonucu, prova onayı, sipariş taahhüdü ya da tedarikçi belgesi değildir. Sonuç, verilen değerlerden türetilen nominal ağırlıktır; gerçek kâğıdın nem ve gramaj toleransını içermez.

Girdi: `{"table": ortak tablo, "width_column": ad, "height_column": ad, "grammage_column": ad, "sheets_column": ad, "output_column": ad, "decimals": 0–8 tam sayı}`; hepsi zorunlu, başka alan yok (ör. `unit` alanı geçersizdir). Dört girdi sütun adı birbirinden farklıdır.

- Birimler sabittir: en ve boy milimetre, gramaj g/m², sonuç kilogram. Birim seçimi yoktur (kip alanı yok, standart §3); başka birim gerekiyorsa zincirde ayrı bir adımla dönüştürülür.
- En, boy ve gramaj ondalık metin ve > 0. Tabaka sayısı ondalık metin, tam sayı değerli (`12000.0` tam sayıdır ve 12000 sayılır, `2.5` geçersiz) ve > 0.
- Hesap kesin kesirle (Fraction) yapılır, kayan nokta yoktur: ağırlık_kg = en × boy / 1 000 000 × gramaj × tabaka / 1000 (yani en × boy × gramaj × tabaka / 10⁹).
- Yazım: kesin sonuç `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; bütün değerler pozitif olduğundan yukarı: `0.1125`, `decimals` 3 → `0.113`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `1400`, `decimals` 3 → `1400.000`). Ara sonuç yuvarlanmaz; yalnız son değer bir kez yuvarlanır.
- Yuvarlanmış sonuç ondalık metin desenine sığmalıdır (en çok 32 tam basamak); sığmayan tek bir sonuç bütün girdiyi INVALID_INPUT yapar.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0 ≤ `decimals` ≤ 8 ve satır olmasa da doğrulanır.
- Satırlar ve sütunlar korunur: girdi tablosunun bütün sütunları aynı sırayla, ardından `output_column`; satırlar girdi sırasıyla. Aynı iş kodu ya da aynı değerler taşıyan yinelenen satırlar ayrı ayrı hesaplanır; anahtar sütunu ve birleştirme yoktur.
- Satırsız tablo: yalnız sütun adı eklenir, `rows` boş kalır.
- Başarı yanıtı her zaman `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}` sarmalıyla verilir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; virgül, artı işareti, üs gösterimi ve baştaki/sondaki boşluk geçersiz; baştaki sıfır kabul edilir ve sayısal değer kullanılır; `-0` sıfırdır ve > 0 koşulunu karşılamaz; çıkışta `-0` yazılmaz).
- Boş hücre (`""`) adı geçen dört sütunda geçersizdir. Bütün hücreler JSON dizgisidir; adı geçmeyen sütunların içeriği (boş dizgi dahil) denetlenmez ve aynen korunur.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Gramaj` ≠ `gramaj`), kırpma yapılmaz (`" en"` ≠ `"en"`). İstekteki her ad boş olmayan dizgidir ve yalnız boşluk karakterlerinden (Python `str.isspace()` anlamında) oluşamaz. Adı geçmeyen tablo sütun adları yalnız ortak tablo kuralıyla denetlenir.
- Her satır başlık genişliğindedir; sütun adları benzersizdir; adı geçen sütunlar tabloda vardır; `output_column` tabloda yoktur.
- JSON'da yinelenen anahtar, eksik ya da fazla alan, yanlış tip geçersizdir.
- Belirlenimlilik: sonuç yalnız girdiye bağlıdır; saat, yerel ayar, ortam değişkeni ve kayan nokta kullanılmaz. Aynı girdi her işletim sisteminde bayt bayt aynı yanıtı verir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnek 1 (tek tabaka, tam yarı, büyük tiraj)

Girdi:

```json
{"table":{"columns":["is","en_mm","boy_mm","gramaj","tabaka"],"rows":[["IS-12","700","1000","100","1"],["IS-13","450","1000","250","1"],["IS-14","700","1000","80","25000"]]},"width_column":"en_mm","height_column":"boy_mm","grammage_column":"gramaj","sheets_column":"tabaka","output_column":"agirlik_kg","decimals":3}
```

Elle hesap:

- IS-12: 700 × 1000 / 1 000 000 = 0.7 m²; × 100 = 70 g; × 1 = 70 g; / 1000 = 0.07 kg → `0.070`.
- IS-13: 450 × 1000 / 1 000 000 = 0.45 m²; × 250 = 112.5 g; / 1000 = 0.1125 kg. Dördüncü basamak tam yarı: `half_up` → `0.113` (`half_even` `0.112` verirdi; yanlış).
- IS-14: 0.7 m² × 80 = 56 g; × 25000 = 1 400 000 g; / 1000 = 1400 kg → `1400.000`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["is","en_mm","boy_mm","gramaj","tabaka","agirlik_kg"],"rows":[["IS-12","700","1000","100","1","0.070"],["IS-13","450","1000","250","1","0.113"],["IS-14","700","1000","80","25000","1400.000"]]}}}
```

## Örnek 2 (tam sayı değerli tabaka metni, decimals 0)

Girdi:

```json
{"table":{"columns":["is","en","boy","g","adet"],"rows":[["IS-21","640","900","90","12000.0"]]},"width_column":"en","height_column":"boy","grammage_column":"g","sheets_column":"adet","output_column":"kg","decimals":0}
```

Elle hesap: 640 × 900 = 576 000 mm²; × 90 / 1 000 000 = 51.84 g (bir tabaka); × 12000 = 622 080 g; / 1000 = 622.08 kg → `decimals` 0 → `622`. Girdi hücresi `12000.0` olduğu gibi korunur.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["is","en","boy","g","adet","kg"],"rows":[["IS-21","640","900","90","12000.0","622"]]}}}
```

## Örnek 3 (satırsız tablo)

Girdi: `{"table":{"columns":["is","en","boy","g","adet"],"rows":[]},"width_column":"en","height_column":"boy","grammage_column":"g","sheets_column":"adet","output_column":"kg","decimals":2}`

Çıktı (çıkış 0): `{"ok":true,"result":{"table":{"columns":["is","en","boy","g","adet","kg"],"rows":[]}}}`

## Geçersiz örnekler (her biri çıkış 2, yukarıdaki hata yanıtı)

- Tabaka hücresi `"2.5"` (tam sayı değil), `"0"` ya da `"-3"` (> 0 değil).
- Gramaj hücresi `""` (boş), `" 80"` (boşluklu) ya da `"80,0"` (virgül).
- `decimals` 9, `-1` ya da `"3"`.
- `output_column` tabloda zaten var; `width_column` ile `height_column` aynı ad; adı geçen sütun tabloda yok.
- Fazla alan (ör. `"unit":"kg"`) ya da eksik `sheets_column`.
