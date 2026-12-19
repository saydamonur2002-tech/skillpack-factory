# table-allocate-by-weight 0.1.0 sözleşmesi

Görev: tek bir toplam tutarı tablonun ağırlık sütununa göre en büyük kalan (Hamilton) yöntemiyle `decimals` biriminin katları olarak satırlara dağıtır ve payı tek yeni sütun olarak en sona ekler; payların toplamı her zaman tam tutardır. Kaynak: en büyük kalan yöntemi (Hamilton/Vinton yöntemi); kamu malı dayanak: ABD Nüfus Sayım Bürosu (U.S. Census Bureau) "Methods of Apportionment" açıklaması (federal hükümet yayını, kamu malı; yöntem 1850 tarihli ABD federal yasasıyla, 9 Stat. 428, temsilci dağıtımında kullanılmıştır). Burada sandalyenin yerini en küçük para birimi (10^−`decimals`) alır. Eşit kalanlarda eşitlik bozma kuralı bu sözleşmenin kuralıdır (kaynaktan alınmamıştır). Hiçbir gider oranı ya da pay cetveli beceriye gömülmez; ağırlıklar ve tutar girdidir.

Girdi: `{"table": ortak tablo, "weight_column": ad, "amount": ondalık metin, "decimals": 0–8 tam sayı, "output_column": ad}`; beş alanın hepsi zorunludur, başka alan yok.

- Bir satır = bir pay sahibi (ör. bağımsız bölüm, kiracı). Tutar **sütun değil, tek parametredir** (`amount`): bir çağrıda tek tutar tek tabloya dağıtılır. Gruplama (grup başına ayrı tutar), birden çok tutar, ağırlığı hesaplama (ör. m² × katsayı) ve en az/en çok pay sınırı yoktur; bunlar zincirde ayrı adımdır (ör. ağırlık `table-column-multiply` ile önceden üretilir).
- Birim: paylar tutarın birimindedir; ağırlık birimsizdir (yalnız oranları önemlidir; `2`,`1` ile `200`,`100` aynı sonucu verir).
- `amount` (T): ondalık metin, ≥ 0. **Negatif tutar geçersizdir** (iade/alacak dağıtımı pozitif tutarla yapılır, işaret zincirde ayrıca ele alınır). `0` (ve `-0`) geçerlidir; bütün paylar sıfır olur. T, değerce en çok `decimals` kesir basamağı taşır (T × 10^`decimals` tam sayıdır): `decimals` 2 iken `1000.50` ve `1000.5` geçerli, `1000.005` geçersiz; `decimals` 0 iken `1000.0` geçerli, `1000.5` geçersiz. `amount` satır olmasa da doğrulanır.
- `weight_column` (ağırlık wᵢ): her hücre ondalık metin ve ≥ 0 (negatif geçersiz; `0` ve `-0` geçerlidir). Toplam ağırlık W = Σwᵢ > 0 olmalıdır; bütün ağırlıklar sıfırsa girdi geçersizdir.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0–8, ve satır olmasa da doğrulanır.
- **Satırsız tablo geçersizdir** (INVALID_INPUT; tutar `0` olsa da): dağıtılacak satır yoktur ve W > 0 koşulu sağlanamaz.

Hesap (kesin; kayan nokta yok; Fraction ile tam rasyonel):

- Birim sayısı U = T × 10^d (d = `decimals`; tam sayı).
- Her satır için kota qᵢ = U × wᵢ / W (kesin kesir); taban bᵢ = ⌊qᵢ⌋; kalan rᵢ = qᵢ − bᵢ (0 ≤ rᵢ < 1).
- Artan birim L = U − Σbᵢ (tam sayı, 0 ≤ L < satır sayısı).
- L birim, kalanı en büyük olan L satıra birer birim olarak verilir. Sıralama: rᵢ'ye göre azalan (kesin kesir karşılaştırması); **eşit kalanlarda tablo sırasında önce gelen satır önce alır**. Bir satır en çok bir ek birim alır.
- Ağırlığı sıfır olan satırın kotası ve kalanı 0'dır; L > 0 iken kalanı pozitif satır sayısı L'den büyük olduğundan sıfır ağırlıklı satır hiçbir zaman ek birim almaz ve payı her zaman `0`'dır.
- Pay sᵢ = (bᵢ + eᵢ) / 10^d, eᵢ ∈ {0, 1}. Sonuç olarak Σsᵢ = T tam olarak; her pay ⌊qᵢ⌋/10^d ile ⌈qᵢ⌉/10^d arasındadır; kota tam sayıysa pay kesin orandır.
- 32 tam basamak sınırı: her pay 0 ≤ sᵢ ≤ T olduğundan desen içindeki T ile aşılamaz; yine de yazılan pay desene uymazsa bütün girdi geçersizdir.

Çıkış:

- Girdi tablosunun bütün sütunları ve satırları aynı sırayla ve aynen kalır (satırlar sıralanmaz); sonuna `output_column` adlı tek sütun eklenir. `output_column` girdi tablosunda zaten varsa girdi geçersizdir.
- Pay her zaman tam d kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz: `5`; `decimals` 2: `0.00`, `33.34`); tam kısımda baştaki sıfır yazılmaz (`0` dışında); negatif sıfır yazılmaz.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.

Ortak kurallar:

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz; baştaki sıfırlar geçerlidir, `0120` = 120). Hem ağırlık hücreleri hem `amount` buna uyar. Boş hücre (`""`), yalnız boşluk, baştaki/sondaki boşluk, `+` işareti, virgül, binlik ayraç, `%` işareti ve üslü gösterim (`1e2`) geçersizdir. `amount` JSON sayısı (ör. `1000`) değil metindir (`"1000"`); sayı verilirse girdi geçersizdir.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Pay` ≠ `pay`), kırpma yapılmaz (`"pay "` ≠ `"pay"`); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz: `weight_column` için tabloda birebir varsa, `output_column` için tabloda yoksa geçerlidir. Boş ad (`""`) iki alanda da geçersizdir. `weight_column` tabloda vardır.
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş hücre, sayı olmayan metin dahil) olduğu gibi taşınır; yalnız ortak tablo şeması gereği her hücre JSON metnidir. Aynı değerli satırlar (yinelenen bölüm/kiracı kimliği dahil) ayrı pay sahibi olarak işlenir; tekillik denetlenmez ve birleştirme yapılmaz.
- Her satır başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. (JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur.)
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz; eşitlik bozma yalnız tablo sırasına dayanır.

## Elle hesaplanmış örnekler

Örnek 1 — 1000 TL ortak gider, beş bölüm, `decimals` 2 (yalnız örnek değerleri):

```json
{"table":{"columns":["bolum","agirlik"],
 "rows":[["A","120"],["B","85.5"],["C","94.5"],["D","0"],["E","50"]]},
 "weight_column":"agirlik","amount":"1000","decimals":2,"output_column":"pay"}
```

Hesap: W = 350; U = 1000 × 100 = 100000.
- `A`: q = 100000 × 120 / 350 = 34285 5/7 → b = 34285, r = 5/7.
- `B`: q = 100000 × 85.5 / 350 = 24428 4/7 → b = 24428, r = 4/7.
- `C`: q = 100000 × 94.5 / 350 = 27000 → b = 27000, r = 0.
- `D`: q = 0 → b = 0, r = 0.
- `E`: q = 100000 × 50 / 350 = 14285 5/7 → b = 14285, r = 5/7.
- Σb = 99998; L = 2. Kalan sırası: `A` (5/7), `E` (5/7; `A` ile eşit, tablo sırasında sonra), `B` (4/7), … İlk iki satır `A` ve `E` birer birim alır.
- Paylar: `A` 34286 → `342.86`; `B` 24428 → `244.28`; `C` 27000 → `270.00`; `D` → `0.00`; `E` 14286 → `142.86`. Denetim: 342.86 + 244.28 + 270.00 + 0.00 + 142.86 = 1000.00.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["bolum","agirlik","pay"],
 "rows":[["A","120","342.86"],["B","85.5","244.28"],["C","94.5","270.00"],["D","0","0.00"],["E","50","142.86"]]}}}
```

Örnek 2 — eşit kalanda tablo sırası; `decimals` 2:

```json
{"table":{"columns":["k","w"],"rows":[["X","1"],["Y","1"],["Z","1"]]},
 "weight_column":"w","amount":"100","decimals":2,"output_column":"s"}
```

Hesap: W = 3; U = 10000; her satırda q = 3333 1/3, b = 3333, r = 1/3; Σb = 9999, L = 1. Üç kalan eşit → tablo sırasında ilk satır `X` birimi alır: `X` `33.34`, `Y` `33.33`, `Z` `33.33` (toplam 100.00).

```json
{"ok":true,"result":{"table":{"columns":["k","w","s"],"rows":[["X","1","33.34"],["Y","1","33.33"],["Z","1","33.33"]]}}}
```

Örnek 3 — `decimals` 0, yarım kalanlar: tablo `{"columns":["k","w"],"rows":[["P","2"],["Q","1"],["R","1"],["S","0"]]}`, `amount` `"10"`, `output_column` `"s"`. W = 4; U = 10; q = 5, 2.5, 2.5, 0; b = 5, 2, 2, 0; Σb = 9, L = 1; `Q` ve `R` kalanı eşit (1/2) → önce gelen `Q` alır. Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["k","w","s"],"rows":[["P","2","5"],["Q","1","3"],["R","1","2"],["S","0","0"]]}}}
```

Örnek 4 — birimden az tutar: yedi eşit ağırlık (`"1"`), `amount` `"0.05"`, `decimals` 2. U = 5; her q = 5/7, b = 0, r = 5/7; L = 5; ilk beş satır `0.01`, son iki satır `0.00` alır (toplam 0.05).

Örnek 5 — sıfır tutar: tablo `{"columns":["w"],"rows":[["3"],["1"]]}`, `amount` `"0"`, `decimals` 2, `output_column` `"s"` → `{"ok":true,"result":{"table":{"columns":["w","s"],"rows":[["3","0.00"],["1","0.00"]]}}}`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): satırsız tablo (`amount` `"0"` olsa da); bütün ağırlıkları `"0"` olan tablo; ağırlık `"-1"`, `""`, `" 2"` ya da `"1,5"`; `amount` `"-100"`, `"1,000"`, JSON sayısı `1000` ya da `decimals` 2 iken `"100.005"`; `decimals` 0 iken `amount` `"10.5"`; `decimals` `9`, `-1`, `2.0` ya da `"2"`; `output_column` tabloda zaten var (ör. `"agirlik"`) ya da `""`; tabloda olmayan `weight_column`; fazladan alan (ör. `"group_column"` ya da `"amount_column"`); eksik `output_column`.
