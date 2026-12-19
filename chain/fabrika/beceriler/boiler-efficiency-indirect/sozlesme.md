# boiler-efficiency-indirect 0.1.0 sözleşmesi

Görev: her satırda baca gazı sıcaklığı, yakma havası (ortam) sıcaklığı ve baca gazı O2 oranından Siegert tipi formülle baca gazı kaybını ve dolaylı yöntemle kazan verimini hesaplar ve iki sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: Siegert formülü, genel tanım: qA = (tA − tL)·(A/(21 − O2) + B) %, η = 100 − qA − diğer kayıplar %. Formülün O2 biçimi Almanya'nın 1. BImSchV yönetmeliği (Erste Verordnung zur Durchführung des Bundes-Immissionsschutzgesetzes) Anlage III'te katsayı adı A2 ile yer alır; yasa ve yönetmelik metinleri Alman telif yasası §5 gereği resmî eserdir (amtliches Werk), telif koruması yoktur. Bu oturumda ağ olmadığı için ek numarası, katsayının orada A1 mi A2 mi adlandırıldığı ve metin doğrulanamadı; bağlayıcı olan bu sözleşmedeki formüldür. Katsayıların adı bu sözleşmede `a1` ve `b`'dir. EN 12952-15, BS 845 gibi telifli standartlardan hiçbir şey alınmadı. Yakıt katsayı tablosu gömülmedi: katsayılar istekte verilir. Kod alınmamıştır; yalnız tanım ve formül.

**Doğruluk sınırı:** sonuç verilen katsayılar kadar doğrudur; beceri yakıtı tanımaz, katsayının yakıta uygunluğunu ve hangi ısıl değer (alt/üst) tabanına ait olduğunu bilemez. Formül, yanmamış yakıt (CO) ve yoğuşma ısısını ayrıca ele almaz; bunlar gerekiyorsa "diğer kayıplar" içinde verilir.

Zincirdeki yeri (uygulama 015-03): `csv-table-read` → `boiler-efficiency-indirect` → `table-xlsx-write`.

Girdi: `{"table": ortak tablo, "flue_temp_column": ad, "air_temp_column": ad, "o2_column": ad, "a1": ondalık metin, "b": ondalık metin, "other_losses": {"column": ad} | {"constant": ondalık metin}, "decimals": 0–8 tam sayı}`. Zorunlu: `table`, `flue_temp_column`, `air_temp_column`, `o2_column`, `a1`, `b`, `decimals`. İsteğe bağlı: `other_losses` (yoksa diğer kayıplar 0 alınır). İsteğe bağlı alanın değeri `null` olamaz. Başka alan yok. `other_losses` nesnesinde tam olarak bir alan bulunur (`column` ya da `constant`; ikisi birden, hiçbiri ya da başka alan geçersiz). Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`, çıkış 0.

## Kapsam

- Tek işlev: Siegert tipi baca gazı kaybı ve ondan türeyen dolaylı verim. Doğrudan yöntem (çıkan ısı / yakıt enerjisi), CO2 biçimi (A/CO2), hava fazlalık katsayısı (λ), CO kaybı, yakıt katsayı tablosu, birim dönüşümü ve yönetmelik sınır değeri karşılaştırması KAPSAM DIŞIDIR. Sınır değeri işaretleme zincirde `table-threshold-flag`'in işidir.
- Birimler: sıcaklıklar aynı birimde ve katsayılarla uyumlu olmalıdır (yaygın kullanım °C; fark alındığı için K ile de aynı sonuç çıkar; °F katsayılarla uyumsuzdur, beceri denetlemez). O2 hacimce % kuru gazdır. qA, η ve diğer kayıplar yakıt enerjisinin yüzdesidir.

## Girdi değerleri

- `a1` (A): ondalık metin, > 0. `b` (B): ondalık metin, ≥ 0 (`0` geçerlidir). JSON metni olarak verilir (`{"a1": 0.66}` geçersiz). İkisi de satır olmasa da doğrulanır.
- Baca gazı sıcaklığı tA (`flue_temp_column`) ve yakma havası sıcaklığı tL (`air_temp_column`): ondalık metin; işaret sınırı yoktur (eksi hava sıcaklığı geçerlidir). Her satırda tA ≥ tL olmalıdır (tA = tL geçerlidir, qA = 0); tA < tL olan tek bir satır bütün girdiyi geçersiz yapar.
- O2 (`o2_column`): ondalık metin, 0 ≤ O2 < 21. O2 ≥ 21 (21 − O2 sıfır ya da eksi; payda tanımsız) ve O2 < 0 geçersizdir.
- Diğer kayıplar (`other_losses`): `constant` verilirse tek bir ondalık metin, ≥ 0, satır olmasa da doğrulanır, her satırda aynı değer kullanılır. `column` verilirse o sütunun her hücresi ondalık metin ve ≥ 0'dır. Alan yoksa 0.
- Sütun adları: `flue_temp_column`, `air_temp_column`, `o2_column` ve (verilmişse) `other_losses.column` birbirinden farklıdır ve tabloda vardır (satır olmasa da denetlenir).
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null`, `9`, `-1` geçersiz); satır olmasa da doğrulanır.
- Satırlar birbirinden bağımsızdır; anahtar sütunu yoktur, aynı değerli satırlar ayrı ayrı hesaplanır (yinelenen anahtar denetimi yapılmaz).

## Hesap ve yazım

Her satırda, tamamı kesin kesirle (Python `fractions.Fraction` ya da eşdeğeri; kayan nokta YASAK):

1. qA = (tA − tL) · (A / (21 − O2) + B)
2. η = 100 − qA − Q (Q: o satırın diğer kayıpları)

- η, yuvarlanmamış kesin qA'dan hesaplanır; yuvarlanmış qA'dan hesaplanmaz. Bu yüzden yazılı `flue_gas_loss` + `efficiency` + Q toplamı yuvarlama nedeniyle 100'den son basamakta sapabilir (beklenen davranıştır).
- Verim eksiye düşerse: kesin η < 0 olan tek bir satır bütün girdiyi geçersiz yapar (INVALID_INPUT). η = 0 geçerlidir. Karşılaştırma yuvarlamadan önce kesin değerle yapılır (kesin η = −0.001 ve `decimals` 2 ise yuvarlanmış `0.00` olacak olsa da girdi geçersizdir). qA ≥ 0 ve Q ≥ 0 olduğundan η ≤ 100'dür; ayrı bir üst sınır yoktur.
- Yazım: qA ve η kendi kesin kesirlerinden ayrı ayrı, tek adımda `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `7.245`→`7.25`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Üs gösterimi yoktur. Negatif sıfır yazılmaz (`0.00`).
- Yuvarlanmış bir değerin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Girdi sütunları, sırası, hücreleri ve satır sırası aynen korunur. Sona sırasıyla iki sabit adlı sütun eklenir: `flue_gas_loss` (qA), `efficiency` (η).
- Bu iki addan biri girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `Efficiency` farklı bir addır ve sorun değildir).
- Satırsız tablo: yalnız iki sütun adı eklenir, `rows` boş kalır (`a1`, `b`, `other_losses.constant`, `decimals`, sütun varlığı ve ad çakışmaları yine denetlenir).

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`O2` ile `o2` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `0180` = 180; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 180"`), `+180`, `.5`, `180.`, `180,5`, `1.8e2` geçersizdir; eksik değer atlanmaz, varsayılan değer yoktur.
- Adı geçmeyen sütunlar denetlenmez; hücreleri (boş ya da sayısal olmayan dahil) aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örneklerdeki katsayılar yalnız hesap kuralını göstermek için seçilmiş sayılardır; bir yakıtın resmî katsayısı olarak kullanılamaz.

Örnek 1 (sabit diğer kayıplar 1.5; `a1` 0.66, `b` 0.009; `decimals` 2; tam yarı; eksi hava sıcaklığı; qA = 0):

Girdi:
`{"table":{"columns":["kazan","t_baca","t_hava","o2"],"rows":[["K1","180","20","3"],["K2","125","20","10"],["K3","210.5","-5","4.5"],["K4","20","20","0"]]},"flue_temp_column":"t_baca","air_temp_column":"t_hava","o2_column":"o2","a1":"0.66","b":"0.009","other_losses":{"constant":"1.5"},"decimals":2}`

Hesap:
- K1: 160 · (0.66/18 + 0.009) = 160 · 137/3000 = 548/75 = 7.30666… → `7.31`; η = 100 − 548/75 − 1.5 = 91.19333… → `91.19`.
- K2: 105 · (0.66/11 + 0.009) = 105 · 0.069 = 7.245 → `7.25` (tam yarı); η = 100 − 7.245 − 1.5 = 91.255 → `91.26` (tam yarı).
- K3: 215.5 · (0.66/16.5 + 0.009) = 215.5 · 0.049 = 10.5595 → `10.56`; η = 87.9405 → `87.94`.
- K4: tA = tL → qA = 0 → `0.00`; η = 98.5 → `98.50`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["kazan","t_baca","t_hava","o2","flue_gas_loss","efficiency"],"rows":[["K1","180","20","3","7.31","91.19"],["K2","125","20","10","7.25","91.26"],["K3","210.5","-5","4.5","10.56","87.94"],["K4","20","20","0","0.00","98.50"]]}}}`, çıkış 0.

Örnek 2 (diğer kayıplar sütundan; denetlenmeyen ek sütun; `a1` 0.68, `b` 0.007; `decimals` 1):

Girdi:
`{"table":{"columns":["id","tA","tL","O2","diger","not"],"rows":[["B1","200","15","6","2.0","gece"],["B2","160","25","8.5","0",""],["B3","240","10","2","3.25","?"]]},"flue_temp_column":"tA","air_temp_column":"tL","o2_column":"O2","a1":"0.68","b":"0.007","other_losses":{"column":"diger"},"decimals":1}`

Hesap:
- B1: 185 · (0.68/15 + 0.007) = 5809/600 = 9.681666… → `9.7`; η = 100 − 9.681666… − 2 = 88.318333… → `88.3`.
- B2: 135 · (0.68/12.5 + 0.007) = 135 · 0.0614 = 8.289 → `8.3`; η = 91.711 → `91.7`.
- B3: 230 · (0.68/19 + 0.007) = 18699/1900 = 9.841578… → `9.8`; η = 100 − 9.841578… − 3.25 = 86.908421… → `86.9`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["id","tA","tL","O2","diger","not","flue_gas_loss","efficiency"],"rows":[["B1","200","15","6","2.0","gece","9.7","88.3"],["B2","160","25","8.5","0","","8.3","91.7"],["B3","240","10","2","3.25","?","9.8","86.9"]]}}}`, çıkış 0.

Örnek 3 (`other_losses` yok, satırsız tablo): Örnek 2'de `"rows":[]` ve `other_losses` alanı çıkarılmış → `{"ok":true,"result":{"table":{"columns":["id","tA","tL","O2","diger","not","flue_gas_loss","efficiency"],"rows":[]}}}`, çıkış 0. (`other_losses` yoksa satırlı bir tabloda Q = 0 alınır: Örnek 1'in K4 satırı `0.00`, `100.00` verirdi.)

Örnek 4 (geçersiz; her biri tek başına `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 2'den tek değişiklikle:
- Bir `O2` hücresi `21` ya da `21.5` ya da `-1`.
- B1 satırında `tA` `1000`, `tL` `0`, `O2` `20`: qA = 1000 · (0.68/1 + 0.007) = 687, η = 100 − 687 − 2 = −589 < 0.
- B2 satırında `tA` `20`, `tL` `25` (tA < tL).
- Bir `diger` hücresi `-0.5` ya da `""`; bir `tA` hücresi `" 200"`.
- `"a1":"0"`; `"b":"-0.001"`; `"decimals":9`; `"other_losses":{"constant":"1","column":"diger"}`; `"other_losses":null`; `"other_losses":{"column":"O2"}` (O2 sütunuyla aynı ad).
- Tabloda `efficiency` adlı sütun var; `o2_column` tabloda yok; fazladan `"fuel":"gas"` alanı.
