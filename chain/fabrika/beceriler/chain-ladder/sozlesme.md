# chain-ladder 0.1.0 sözleşmesi

Görev: uzun biçimli kümülatif gelişim üçgeninden hacim ağırlıklı gelişim faktörlerini hesaplar ve her köken dönemi için kümülatif faktörü, nihai hasar tahminini ve rezervi (nihai − son değer) köken başına bir satırlık yeni tablo olarak döndürür. Kaynak: genel aktüerya yönteminin (chain-ladder, zincir merdiven) kamuya açık tanımı; hacim ağırlıklı faktör tanımı için başvuru Mack, T. (1993), "Distribution-free calculation of the standard error of chain ladder reserve estimates", ASTIN Bulletin 23(2) (yalnız faktör ve nihai tanımı kullanılır; standart hata kullanılmaz). Formüller kendi sözlerimizle yazılmıştır; hiçbir yönetmelik, standart, ders kitabı ya da yazılım belgesinden metin, tablo ya da kod kopyalanmamıştır. Kuyruk faktörü kodda sabit değildir, istekte verilir.

Bu beceri aktüer görüşü, rezerv yeterlilik raporu, yasal karşılık hesabı ya da hukuki görüş değildir; yalnız verilen üçgen ve kuyruk faktörüyle aritmetik yapar. Faktörlerin ve sonucun uygunluğuna kullanıcı karar verir.

Zincirdeki yeri: `csv-table-read` → `chain-ladder` → `table-xlsx-write` (060-05). Yalnız bu hesap adımını tanımlar; okuma, sıralama, toplama ve yazma başka becerilerin işidir.

Girdi: `{"table": ortak tablo, "origin_column": ad, "dev_column": ad, "value_column": ad, "tail_factor": ondalık metin, "latest_dev_column": ad, "latest_column": ad, "cdf_column": ad, "ultimate_column": ad, "reserve_column": ad, "decimals": 0–8 tam sayı, "factor_decimals": 1–10 tam sayı}`; başka alan yok.

- Bütün alanlar zorunludur. Eksik alan, fazla alan ya da `null` değer girdiyi geçersiz yapar.
- `tail_factor` JSON dizgisidir (sayı değil: `1.02` geçersiz, `"1.02"` geçerli), ondalık metin desenine uyar ve değeri ≥ 1'dir. `"1"` (ya da `"1.0"`) kuyruk yok demektir; `"0.99"` geçersizdir.
- `decimals` ve `factor_decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz); `decimals` 0–8, `factor_decimals` 1–10.
- `tail_factor`, `decimals`, `factor_decimals` ve bütün adlar satır olmasa da doğrulanır.

## Adlar

- Her ad boş olmayan JSON dizgisidir. Ad kırpılmaz ve harf duyarlıdır (`Koken` ≠ `koken`); eşleşme birebir dizgi eşitliğiyle yapılır. Yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız birebir aynı başlıkla eşleşir.
- Girdi sütunları (`origin_column`, `dev_column`, `value_column`) tabloda bulunur ve üçü birbirinden farklıdır.
- Çıkış yeni tablodur. Çıkış sütun adları (`origin_column` ve beş yeni ad: `latest_dev_column`, `latest_column`, `cdf_column`, `ultimate_column`, `reserve_column`) altısı birbirinden farklıdır; aynı ad iki kez geçerse girdi geçersizdir. Yeni adların girdi tablosunda bulunması sorun değildir (girdinin diğer sütunları çıkışa alınmaz; Örnek 2'de `latest_column` `"c"`, girdideki tutar sütununun adıdır).

## Hücreler

- Ortak tablo: sütun adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON dizgisi.
- Bir satır = bir (köken, gelişim) çifti ve o noktadaki kümülatif tutar.
- Köken hücresi: metin etiket, boş olamaz (`""` geçersiz); kırpılmaz, harf duyarlıdır; yalnız boşluktan oluşan hücre geçerli bir etikettir. Kökenler birebir dizgi eşitliğiyle ayırt edilir (`2021` ≠ `2021 `). Etiket sayı ya da tarih olarak yorumlanmaz ve sıralanmaz.
- Gelişim hücresi: tam sayı metni, desen `^[1-9][0-9]?$`, değer 1–50 (`0`, `51`, `01`, `1.0`, `-1`, `+1`, `" 1"` ve boş hücre geçersiz).
- Tutar hücresi: ondalık metin, desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve geçerlidir), değer ≥ 0. Boşluk, `+`, virgül, üs gösterimi ve boş hücre geçersizdir. Tutar kümülatiftir (artımlı değil); dönemden döneme azalabilir.
- Yinelenen anahtar: aynı (köken, gelişim) çifti iki satırda geçerse, tutarlar aynı olsa da girdi geçersizdir.
- Boşluksuz dizi: her kökenin gelişim değerleri tam olarak {1, 2, …, m} kümesidir (1'den başlar, ara yoktur). Ör. bir köken için yalnız `1` ve `3` varsa ya da `1` yoksa girdi geçersizdir. Satırların girdideki sırası serbesttir.
- Üçgen şekli zorunlu değildir: farklı kökenlerin m değerleri herhangi bir sırada olabilir, birden çok köken aynı m'ye sahip olabilir.
- Adı geçmeyen sütunların hücreleri denetlenmez (dizgi olmaları dışında) ve çıkışa alınmaz.

## Hesap

Bütün aritmetik kesin kesirle (Fraction) yapılır; kayan nokta yoktur. Ara sonuçlar (faktörler, kümülatif faktör, nihai) yuvarlanmaz.

- C(i,k): i kökeninin k gelişim dönemindeki kümülatif tutarı. m_i: i kökeninin son (en büyük) gelişim dönemi. n = bütün kökenlerdeki en büyük m_i.
- Gelişim faktörü, k = 1, …, n − 1 için: f_k = Σ C(i,k+1) / Σ C(i,k); iki toplam da yalnız m_i ≥ k + 1 olan (k + 1 dönemine ulaşmış) kökenler üzerindendir. Bu küme boş olmaz (m = n olan köken içindedir). Payda 0 ise girdi geçersizdir. f_k 1'den küçük ya da 0 olabilir.
- Kümülatif faktör: cdf_i = f_(m_i) × f_(m_i+1) × … × f_(n−1) × tail_factor; m_i = n ise cdf_i = tail_factor. n = 1 ise faktör yoktur ve her kökende cdf = tail_factor.
- Nihai: U_i = C(i, m_i) × cdf_i, kesin (yuvarlanmamış) cdf ile. Rezerv: R_i = U_i − C(i, m_i), kesin değerlerden. cdf < 1 ise rezerv negatif olabilir.
- Köken sırası faktörleri etkilemez (toplamlar sıradan bağımsızdır); yalnız çıkış satır sırasını belirler.
- Yuvarlama: son tutar, nihai ve rezerv `decimals`, cdf `factor_decimals` kesir basamağına, kesin değerden tek adımda `half_up` ile (tam yarıda sıfırdan uzağa: `2.125`→`2.13`, `-2.125`→`-2.13`) yuvarlanır. Üçü birbirinden bağımsız yuvarlandığı için yuvarlanmış nihai − yuvarlanmış son tutar, yuvarlanmış rezerve eşit olmayabilir (Örnek 2, Z). Rezerv yuvarlanmış değerlerden çıkarılarak bulunmaz.
- Gelişim faktörleri f_k çıkışa yazılmaz; yalnız kümülatif faktör yazılır.
- Kapsam dışı: Bornhuetter-Ferguson ve beklenen hasar oranı yöntemleri, Mack standart hatası ve diğer belirsizlik ölçüleri, enflasyon ya da kur ayarı, artımlı (kümülatif olmayan) veri, basit ortalama ya da ağırlıklı başka faktör tanımları, faktör seçimi, eleme ve düzeltme, kuyruk faktörü tahmini, iskonto. Bunlar için ayrı beceri gerekir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: `origin_column` (girdideki adıyla), `latest_dev_column`, `latest_column`, `cdf_column`, `ultimate_column`, `reserve_column`. Girdi sütunlarının geri kalanı (gelişim, tutar ve adı geçmeyen sütunlar) çıktıya alınmaz.
- Satır sırası: köken başına bir satır, kökenlerin girdide ilk göründüğü satır sırasıyla. Köken hücresi girdideki gibi bayt bayt yazılır.
- `latest_dev_column`: m_i, ondalıksız tam sayı metni (`4`).
- `latest_column`, `ultimate_column`, `reserve_column`: her zaman tam `decimals` kesir basamağıyla; `decimals` 0 ise nokta yazılmaz (son tutar `96.4`, `decimals` 0 → `96`).
- `cdf_column`: her zaman tam `factor_decimals` kesir basamağıyla (`1` → `1.000000`).
- Negatif sıfır yazılmaz (`-0.004`, 2 basamak → `0.00`).
- Kesir basamağı uyarısı: `factor_decimals` 9 ya da 10 ise cdf hücresi 8'den çok kesir basamağı taşır; bu hücre ortak ondalık desenine (`{1,8}` kesir) uymaz ve zincirde onu ondalık olarak okuyan beceriler reddeder. Bu beceri yazarken ortak desenin 8 kesir sınırını uygulamaz; cdf için tam kısım ≤ 32 basamak ve kesir tam `factor_decimals` basamaktır. Aritmetik zincir için `factor_decimals` ≤ 8 seçilmelidir.
- Sonuç sınırı: yuvarlanmış yazılan bir değerin (son tutar, cdf, nihai, rezerv) tam kısmı 32 basamağı aşarsa (|değer| ≥ 10^32) bütün girdi geçersizdir.
- Satırsız tablo: altı sütun adıyla satırsız sonuç (`rows` boş); istek alanları, `tail_factor`, basamaklar ve sütun adları yine doğrulanır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; saat, yerel ayar ve ortam kullanılmaz.

## Hata

- Kurala uymayan tek bir alan ya da hücre bütün girdiyi geçersiz yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Bozuk JSON, BOM, çift anahtar ve boyut sınırı ortak çağrı katmanının kurallarıdır; bu sözleşme onları değiştirmez.

## Örnekler (elle hesaplanmış)

### Örnek 1: 4 kökenli üçgen, kuyruk yok

Üçgen (kümülatif):

| köken | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| 2021 | 1000 | 1500 | 1800 | 1872 |
| 2022 | 1200 | 1700 | 2100 | |
| 2023 | 1100 | 1600 | | |
| 2024 | 1300 | | | |

Girdi (uzun biçim; `not` sütunu adı geçmediği için denetlenmez ve çıkışa alınmaz):

```json
{"table":{"columns":["kaza_yili","gelisim","kumulatif","not"],"rows":[["2021","1","1000","x"],["2021","2","1500",""],["2021","3","1800",""],["2021","4","1872",""],["2022","1","1200",""],["2022","2","1700",""],["2022","3","2100",""],["2023","1","1100",""],["2023","2","1600",""],["2024","1","1300","y"]]},"origin_column":"kaza_yili","dev_column":"gelisim","value_column":"kumulatif","tail_factor":"1","latest_dev_column":"son_gelisim","latest_column":"son_tutar","cdf_column":"kum_faktor","ultimate_column":"nihai","reserve_column":"rezerv","decimals":2,"factor_decimals":6}
```

Hesap (n = 4):

- f_1: 2. döneme ulaşan kökenler 2021, 2022, 2023. f_1 = (1500 + 1700 + 1600) / (1000 + 1200 + 1100) = 4800 / 3300 = 16/11 = 1.45454545…
- f_2: 3. döneme ulaşanlar 2021, 2022. f_2 = (1800 + 2100) / (1500 + 1700) = 3900 / 3200 = 39/32 = 1.21875.
- f_3: 4. döneme ulaşan yalnız 2021. f_3 = 1872 / 1800 = 1.04.
- 2021 (m = 4 = n): cdf = 1 → `1.000000`; nihai = 1872 → `1872.00`; rezerv = 0 → `0.00`.
- 2022 (m = 3): cdf = f_3 × 1 = 1.04 → `1.040000`; nihai = 2100 × 1.04 = 2184 → `2184.00`; rezerv = 84 → `84.00`.
- 2023 (m = 2): cdf = f_2 × f_3 = 1.21875 × 1.04 = 1.2675 → `1.267500`; nihai = 1600 × 1.2675 = 2028 → `2028.00`; rezerv = 428 → `428.00`.
- 2024 (m = 1): cdf = f_1 × f_2 × f_3 = 16/11 × 1.2675 = 1.84363636… → `1.843636`; nihai = 1300 × 1.84363636… = 2396.72727272… → `2396.73`; rezerv = 1096.72727272… → `1096.73`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kaza_yili","son_gelisim","son_tutar","kum_faktor","nihai","rezerv"],"rows":[["2021","4","1872.00","1.000000","1872.00","0.00"],["2022","3","2100.00","1.040000","2184.00","84.00"],["2023","2","1600.00","1.267500","2028.00","428.00"],["2024","1","1300.00","1.843636","2396.73","1096.73"]]}}}
```

### Örnek 2: karışık satır sırası, kuyruk faktörü, 1'den küçük faktör, `decimals` 0

Girdi (satırlar karışık; kökenler ilk görünme sırasıyla Y, X, Z; `latest_column` girdideki `c` adını yeniden kullanır):

```json
{"table":{"columns":["koken","d","c"],"rows":[["Y","2","196"],["X","1","100"],["Z","1","200.4"],["X","3","96.4"],["Y","1","200"],["X","2","90"]]},"origin_column":"koken","dev_column":"d","value_column":"c","tail_factor":"1.02","latest_dev_column":"m","latest_column":"c","cdf_column":"cdf","ultimate_column":"nihai","reserve_column":"rezerv","decimals":0,"factor_decimals":4}
```

Hesap (X: 1, 2, 3; Y: 1, 2; Z: 1; n = 3):

- f_1: 2. döneme ulaşanlar X, Y. f_1 = (90 + 196) / (100 + 200) = 286 / 300 = 0.95333333… (1'den küçük; X'in tutarı 100'den 90'a düşmüştür).
- f_2: 3. döneme ulaşan yalnız X. f_2 = 96.4 / 90 = 1.07111111…
- Y (m = 2): cdf = f_2 × 1.02 = 1.09253333… → `1.0925`; nihai = 196 × 1.09253333… = 214.13653333… → `214`; rezerv = 18.13653333… → `18`.
- X (m = 3 = n): cdf = 1.02 → `1.0200`; son tutar 96.4 → `96`; nihai = 96.4 × 1.02 = 98.328 → `98`; rezerv = 1.928 → `2`.
- Z (m = 1): cdf = f_1 × f_2 × 1.02 = 1.04154844… → `1.0415`; son tutar 200.4 → `200`; nihai = 200.4 × 1.04154844… = 208.72630826… → `209`; rezerv = 8.32630826… → `8`. Yuvarlanmış nihai − yuvarlanmış son tutar = 209 − 200 = 9 olurdu; rezerv kesin değerden yuvarlandığı için `8` yazılır.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["koken","m","c","cdf","nihai","rezerv"],"rows":[["Y","2","196","1.0925","214","18"],["X","3","96","1.0200","98","2"],["Z","1","200","1.0415","209","8"]]}}}
```

### Örnek 3: satırsız tablo

Girdi: Örnek 1'in isteği, `"rows":[]` ile. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kaza_yili","son_gelisim","son_tutar","kum_faktor","nihai","rezerv"],"rows":[]}}}
```

### Örnek 4: geçersiz girdiler

Aşağıdakilerin her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}` ve çıkış 2 verir:

- Örnek 1'de 2022'nin `2` satırı silinmiş (gelişim 1 ve 3 var, 2 yok); ya da 2024 için yalnız `2` satırı var (1 yok).
- Örnek 1'e ikinci bir `["2021","2","1500",""]` satırı eklenmiş (yinelenen çifti, aynı tutarla da).
- Gelişim hücresi `"0"`, `"51"`, `"01"` ya da `"1.0"`.
- Tutar `"-1"`, `"1,5"` ya da `""`; köken hücresi `""`.
- Payda 0: 2. döneme ulaşan bütün kökenlerin 1. dönem tutarı `0`.
- `tail_factor` `"0.99"`, `"1,02"`, `1.02` (JSON sayısı) ya da eksik; satır olmasa da.
- `decimals` `9`; `factor_decimals` `0`, `11` ya da `"4"`; satır olmasa da.
- `ultimate_column` ile `reserve_column` aynı ad, ya da `cdf_column` `origin_column` ile aynı ad.
- `origin_column` ile `dev_column` aynı sütun; ya da `value_column` tabloda yok.
- Yuvarlanmış nihai tutarın tam kısmı 32 basamağı aşıyor.
