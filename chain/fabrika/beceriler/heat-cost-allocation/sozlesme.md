# heat-cost-allocation 0.1.0 sözleşmesi

Görev: tek bir toplam ısınma giderini, verilen ortak oranla ortak kısım ve tüketim kısmı olarak ikiye ayırır; ortak kısmı ağırlık sütununa (m² ya da arsa payı), tüketim kısmını pay ölçer okuma sütununa göre en büyük kalan yöntemiyle `decimals` biriminin katları olarak satırlara dağıtır ve ortak pay, tüketim payı, toplam pay sütunlarını en sona ekler; her sütunun toplamı tam olarak kendi kısmına, toplam pay sütununun toplamı tam tutara eşittir. Kaynak: merkezi ısıtmada gider paylaştırmanın genel tanımı (giderin sabit bir oranı ortak kısım olarak alan ya da pay ölçüsüne göre, kalanı ölçülen tüketime göre oransal dağıtılır); resmî dayanak olarak yalnız tanım: Almanya Isınma Gideri Yönetmeliği (Heizkostenverordnung) §7(1) (resmî mevzuat metni; Alman Telif Kanunu UrhG §5 gereği telif koruması yoktur) ve Türkiye'deki merkezi ısıtma giderlerinin paylaştırılmasına ilişkin yönetmelik (resmî mevzuat metni; FSEK md. 31 gereği üzerinde fikrî hak yoktur); alt sayaçla (submetering) tüketime göre maliyet paylaştırma kavramı için ABD Enerji Bakanlığı FEMP "Metering Best Practices" kılavuzu (federal hükümet yayını, kamu malı). Kuruş yuvarlaması için en büyük kalan (Hamilton) yöntemi; kamu malı dayanak: ABD Nüfus Sayım Bürosu (U.S. Census Bureau) "Methods of Apportionment" açıklaması (federal hükümet yayını, kamu malı); kural `table-allocate-by-weight` 0.1.0 ile aynıdır. Yönetmeliklerdeki oran aralıkları, değerlendirme katsayıları ve tablolar alınmaz; ortak oran, tutar, ağırlıklar ve okumalar girdidir. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "weight_column": ad, "reading_column": ad, "amount": ondalık metin, "common_ratio": ondalık metin, "decimals": 0–8 tam sayı}`; altı alanın hepsi zorunludur, başka alan yok; `weight_column` ile `reading_column` birbirinden farklıdır. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Bir satır = bir bağımsız bölüm (daire, dükkân). Tek işlev: bir dönemin tek toplam ısınma giderini ortak ve tüketim kısmına ayırıp dağıtmak.
- Tutar **sütun değil, tek parametredir** (`amount`): bir çağrıda tek tutar tek tabloya dağıtılır. Grup başına ayrı tutar (ör. blok başına), birden çok dönem, sıcak su gideri ayrımı, ölçülmeyen bölüm için tahmini tüketim, en az/en çok pay sınırı yoktur.
- Okuma sütunu **dönem tüketimidir** (pay ölçer birimi ya da kWh): son okuma − ilk okuma farkı, pay ölçer değerlendirme katsayıları (radyatör gücü, konum katsayısı vb.) ve birim dönüşümü bu becerinin işi değildir; zincirde önceden üretilir (ör. `table-column-subtract`, `table-column-multiply`). Ağırlık da hazır verilir (m² × katsayı gibi ağırlıklar önceden `table-column-multiply` ile üretilir).
- Ortak oran gömülü değildir (0.30, 0.50 gibi değerler varsayılan değildir); her istekte `common_ratio` olarak verilir. Yönetmelikteki izinli aralığa uygunluk denetlenmez; yalnız 0 ≤ oran ≤ 1 denetlenir.
- 029-03 zincirinde (`csv-table-read` → `heat-cost-allocation` → `table-xlsx-write`) çıkış doğrudan yazdırılır.

## Girdi değerleri

- `amount` (T): JSON metni olarak ondalık metin (`1000` sayı tipi geçersiz), T ≥ 0. Negatif tutar geçersizdir. `0` (ve `-0`) geçerlidir; bütün paylar sıfır olur. T, değerce en çok `decimals` kesir basamağı taşır (T × 10^`decimals` tam sayıdır): `decimals` 2 iken `1000.50` ve `1000.5` geçerli, `1000.005` geçersiz; `decimals` 0 iken `1000.0` geçerli, `1000.5` geçersiz. Satır olmasa da doğrulanır.
- `common_ratio` (r): JSON metni olarak ondalık metin, **oran olarak, yüzde değil** (%30 → `0.30`), 0 ≤ r ≤ 1 (`0` ve `1` geçerlidir; `1.0001`, `-0.1`, `30`, `30%` geçersiz). Satır olmasa da doğrulanır.
- `decimals` (d): JSON tam sayısı (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ d ≤ 8; satır olmasa da doğrulanır. Üç çıkış sütunu aynı d ile yazılır.
- `weight_column` (ağırlık wᵢ): her hücre ondalık metin ve ≥ 0 (negatif geçersiz; `0` ve `-0` geçerlidir). Toplam ağırlık W = Σwᵢ > 0 olmalıdır; bütün ağırlıklar sıfırsa girdi geçersizdir (r = 0 olsa da).
- `reading_column` (okuma kᵢ): her hücre ondalık metin ve ≥ 0 (negatif geçersiz; `0` ve `-0` geçerlidir). **Toplam okuma R = Σkᵢ = 0 ise girdi geçersizdir** (seçilen kural: tüketim kısmı ağırlığa göre dağıtılmaz; okumalar eksik ya da hatalı sayılır). Bu kural r = 1 (tüketim kısmı 0) ve T = 0 iken de uygulanır.
- **Satırsız tablo geçersizdir** (INVALID_INPUT; tutar `0` olsa da): W > 0 ve R > 0 koşulları sağlanamaz.

## Hesap

Kesin hesap (Fraction ile tam rasyonel ya da tablo.py bağlamı); kayan nokta yok. d = `decimals`.

1. Birim sayısı U = T × 10^d (tam sayı).
2. Ortak kısım birimi U_o = T × r × 10^d'nin `half_up` ile tam sayıya yuvarlanmışı (tam yarıda sıfırdan uzağa; değer ≥ 0 olduğundan yukarı). Yani ortak kısım O = T × r, d kesir basamağına `half_up` yuvarlanır: T = 100.05, r = 0.5, d = 2 → 50.025 → `50.03` (`half_even` olsaydı `50.02`). Bu becerinin tek yuvarlaması budur; geri kalan her şey tam birimlerle yapılır.
3. Tüketim kısmı birimi U_t = U − U_o (0 ≤ U_o ≤ U olduğundan U_t ≥ 0). r = 0 ise U_o = 0; r = 1 ise U_t = 0.
4. U_o birim ağırlık sütununa, U_t birim okuma sütununa, birbirinden bağımsız olarak en büyük kalan yöntemiyle dağıtılır. Bir kısım için (birim sayısı N, değerler vᵢ, toplam V):
   - kota qᵢ = N × vᵢ / V (kesin kesir); taban bᵢ = ⌊qᵢ⌋; kalan ρᵢ = qᵢ − bᵢ (0 ≤ ρᵢ < 1);
   - artan birim L = N − Σbᵢ (tam sayı, 0 ≤ L < satır sayısı);
   - L birim, kalanı en büyük olan L satıra birer birim olarak verilir; sıralama ρᵢ'ye göre azalan (kesin kesir karşılaştırması), **eşit kalanlarda tablo sırasında önce gelen satır önce alır**; bir satır en çok bir ek birim alır;
   - değeri sıfır olan satırın kotası ve kalanı 0'dır ve hiçbir zaman ek birim almaz (payı her zaman 0).
5. Satır payları: ortak pay oᵢ = (ağırlık dağıtımındaki birim) / 10^d; tüketim payı tᵢ = (okuma dağıtımındaki birim) / 10^d; toplam pay = oᵢ + tᵢ (kesin toplam; yeniden yuvarlama yok).
6. Sonuç olarak Σoᵢ = U_o / 10^d, Σtᵢ = U_t / 10^d ve Σ(oᵢ + tᵢ) = T tam olarak. Toplam pay sütunu ayrıca en büyük kalanla dağıtılmaz; iki payın toplamıdır.
- 32 tam basamak sınırı: her pay 0 ile T arasındadır; desen içindeki T ile aşılamaz. Yine de yazılan bir değer desene uymazsa bütün girdi geçersizdir.

## Çıkış

- Girdi tablosunun bütün sütunları ve satırları aynı sırayla ve hücreleri değiştirilmeden kalır (satırlar sıralanmaz; `120.0` yine `120.0`); sonuna sırasıyla sabit adlı `common_cost`, `consumption_cost`, `total_cost` sütunları eklenir.
- Bu üç addan biri girdi tablosunda zaten varsa girdi geçersizdir (birebir eşitlik, harf duyarlı: `Total_Cost` sorun değildir ve aynen taşınır).
- Her değer her zaman tam d kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz: `5`; `decimals` 2: `0.00`, `427.78`); tam kısımda baştaki sıfır yazılmaz (`0` dışında); negatif sıfır yazılmaz.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Alan` ≠ `alan`), kırpma ve Unicode normalleştirmesi yapılmaz (`"alan "` ≠ `"alan"`); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, tabloda birebir varsa geçerlidir. Boş ad (`""`) geçersizdir. `weight_column` ve `reading_column` tabloda vardır ve birbirinden farklıdır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz; baştaki sıfırlar geçerlidir, `0120` = 120). Ağırlık ve okuma hücreleri, `amount` ve `common_ratio` buna uyar. Boş hücre (`""`), yalnız boşluk, baştaki/sondaki boşluk (`" 55"`), `+` işareti, `.5`, `5.`, virgül (`0,30`), binlik ayraç, `%` işareti ve üslü gösterim (`1e2`) geçersizdir. Okunmamış sayaç için varsayılan değer verilmez (boş okuma geçersizdir; tahmin zincirde önceden yapılır).
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş hücre, sayı olmayan metin dahil) olduğu gibi taşınır. Aynı değerli satırlar (yinelenen bölüm kimliği dahil) ayrı pay sahibi olarak işlenir; tekillik denetlenmez ve birleştirme yapılmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. (JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur.)
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz; eşitlik bozma yalnız tablo sırasına dayanır.

## Elle hesaplanmış örnekler

Örnek 1 — 1000 TL gider, ortak oran 0.30, dört bölüm, `decimals` 2 (değerler yalnız örnektir):

```json
{"table":{"columns":["bolum","m2","okuma"],
 "rows":[["A","70","55"],["B","80","30"],["C","60","5"],["D","45","0"]]},
 "weight_column":"m2","reading_column":"okuma","amount":"1000","common_ratio":"0.30","decimals":2}
```

Hesap: U = 100000; U_o = 1000 × 0.30 × 100 = 30000 (tam); U_t = 70000.
- Ortak kısım, W = 255: `A` q = 30000 × 70 / 255 = 8235 5/17; `B` q = 9411 13/17; `C` q = 7058 14/17; `D` q = 5294 2/17. Σb = 29998, L = 2 → kalan sırası `C` (14/17), `B` (13/17) → `A` 8235, `B` 9412, `C` 7059, `D` 5294 → `82.35`, `94.12`, `70.59`, `52.94` (toplam 300.00).
- Tüketim kısmı, R = 90: `A` q = 70000 × 55 / 90 = 42777 7/9; `B` q = 23333 1/3; `C` q = 3888 8/9; `D` q = 0. Σb = 69998, L = 2 → `C` (8/9), `A` (7/9) → `A` 42778, `B` 23333, `C` 3889, `D` 0 → `427.78`, `233.33`, `38.89`, `0.00` (toplam 700.00).
- Toplam pay: `A` 82.35 + 427.78 = `510.13`; `B` 94.12 + 233.33 = `327.45`; `C` 70.59 + 38.89 = `109.48`; `D` 52.94 + 0 = `52.94`. Denetim: 510.13 + 327.45 + 109.48 + 52.94 = 1000.00.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["bolum","m2","okuma","common_cost","consumption_cost","total_cost"],
 "rows":[["A","70","55","82.35","427.78","510.13"],
         ["B","80","30","94.12","233.33","327.45"],
         ["C","60","5","70.59","38.89","109.48"],
         ["D","45","0","52.94","0.00","52.94"]]}}}
```

Örnek 2 — ortak kısımda tam yarı yuvarlama ve eşit kalanda tablo sırası; `decimals` 2:

```json
{"table":{"columns":["k","w","r"],"rows":[["X","1","1"],["Y","1","3"]]},
 "weight_column":"w","reading_column":"r","amount":"100.05","common_ratio":"0.5","decimals":2}
```

Hesap: U = 10005; T × r × 100 = 5002.5 → `half_up` → U_o = 5003 (ortak kısım 50.03); U_t = 5002.
- Ortak: iki kota 2501 1/2, b = 2501, L = 1; kalanlar eşit → tablo sırasında ilk `X` alır → `25.02`, `25.01`.
- Tüketim, R = 4: `X` q = 1250 1/2, `Y` q = 3751 1/2; Σb = 5001, L = 1; kalanlar eşit (1/2) → `X` alır → `12.51`, `37.51`.
- Toplam: `X` `37.53`, `Y` `62.52` (toplam 100.05).

```json
{"ok":true,"result":{"table":{"columns":["k","w","r","common_cost","consumption_cost","total_cost"],
 "rows":[["X","1","1","25.02","12.51","37.53"],["Y","1","3","25.01","37.51","62.52"]]}}}
```

Örnek 3 — `decimals` 0: tablo `{"columns":["w","r"],"rows":[["1","0"],["1","2"],["1","2"]]}`, `weight_column` `"w"`, `reading_column` `"r"`, `amount` `"10"`, `common_ratio` `"0.35"`. T × r = 3.5 → `half_up` → U_o = 4; U_t = 6. Ortak: üç kota 1 1/3, b = 1, L = 1 → ilk satır → 2, 1, 1. Tüketim, R = 4: q = 0, 3, 3 (tam) → 0, 3, 3. Toplam 2, 4, 4 (toplam 10). Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["w","r","common_cost","consumption_cost","total_cost"],"rows":[["1","0","2","0","2"],["1","2","1","3","4"],["1","2","1","3","4"]]}}}
```

Örnek 4 — sınır oranlar: Örnek 2'nin tablosuyla `amount` `"100"`, `decimals` 2:
- `common_ratio` `"0"` → ortak 0, tüketim 100: `X` `0.00`/`25.00`/`25.00`, `Y` `0.00`/`75.00`/`75.00`.
- `common_ratio` `"1"` → ortak 100, tüketim 0: `X` `50.00`/`0.00`/`50.00`, `Y` `50.00`/`0.00`/`50.00`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): satırsız tablo (`amount` `"0"` olsa da); bütün okumaları `"0"` olan tablo (`common_ratio` `"1"` olsa da); bütün ağırlıkları `"0"` olan tablo; okuma ya da ağırlık `"-1"`, `""`, `" 5"` ya da `"1,5"`; `amount` `"-100"`, JSON sayısı `1000` ya da `decimals` 2 iken `"100.005"`; `common_ratio` `"1.01"`, `"-0.1"`, `"30%"` ya da JSON sayısı `0.3`; `decimals` `9`, `-1`, `2.0` ya da `"2"`; `weight_column` ile `reading_column` aynı ad; tabloda olmayan sütun adı; tabloda zaten `common_cost`, `consumption_cost` ya da `total_cost` adlı sütun bulunması; eksik alan (ör. `common_ratio`); fazladan alan (ör. `"output_column"` ya da `"group_column"`).
