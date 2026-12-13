# reliability-saidi-saifi 0.1.0 sözleşmesi

Görev: kesinti kayıtları tablosundan (satır başına etkilenen abone sayısı ve kesinti süresi) ve istekte verilen toplam abone sayısından SAIDI, SAIFI ve CAIDI dağıtım güvenilirlik göstergelerini hesaplayıp tek satırlık yeni bir özet tablo olarak yazar. Kaynak: IEEE Std 1366 (Guide for Electric Power Distribution Reliability Indices) gösterge tanımları; telifli metin ve tablo kopyalanmaz, kullanılan tanımlar ABD Enerji Bilgi İdaresi Form EIA-861 (Annual Electric Power Industry Report) talimatlarında güvenilirlik verisi için verilen kamu malı tanımlarla aynıdır (ABD hükümeti belgesi): SAIDI = Σ(ri·Ni)/NT, SAIFI = ΣNi/NT, CAIDI = Σ(ri·Ni)/ΣNi = SAIDI/SAIFI. Madde ya da sayfa numarası verilmez. Kod alınmamıştır; yalnız tanım ve formül.

Zincirdeki yeri (uygulama 016-03): `csv-table-read` → `reliability-saidi-saifi` → `table-xlsx-write`.

Girdi: `{"table": ortak tablo, "customers_column": ad, "duration_column": ad, "total_customers": ondalık metin, "decimals": 0–8 tam sayı}`; beş alanın beşi de zorunlu, başka alan yok; `customers_column` ile `duration_column` birbirinden farklıdır ve ikisi de tabloda vardır.

## Anlam ve kapsam

- Bir satır = bir kesinti kaydı (bir olayın bir abone grubunu etkilemesi). Ni: o kayıtta kesintiye uğrayan abone sayısı (`customers_column`); ri: o kaydın kesinti süresi (`duration_column`), dakika. NT: dönem için sistemin (ya da incelenen bölgenin) toplam abone sayısı (`total_customers`).
- Birim: süre dakika verilirse SAIDI abone başına dakika, CAIDI kesinti başına dakikadır; SAIFI birimsizdir (abone başına kesinti sayısı). Beceri birim dönüştürmez: süre saat verilirse SAIDI ve CAIDI saat olur.
- Tek işlev: yalnız bu üç göstergenin hesabı. Kapsam dışı ve yapılmayanlar: anlık kesintileri süre eşiğiyle ayıklama ve MAIFI; büyük olay günü (MED, 2.5β yöntemi) ayıklaması; planlı/plansız ayrımı; bölge ya da fider bazında gruplama; dönem içinde değişen abone sayısını ortalama. Kayıtlar beceriye verilmeden önce süzülmelidir (ör. `table-filter-rows`); beceri gelen her satırı sayar.

## Girdi değerleri

- Ni: ondalık metin, tam sayı değerli (`200.0` = 200, `200.5` geçersiz), 1 ≤ Ni ≤ NT. **Ni > NT olan tek bir satır bütün girdiyi INVALID_INPUT yapar** (bir olay toplam aboneden fazlasını etkileyemez). `0` ve eksi değer geçersizdir.
- ΣNi'nin NT'yi aşması geçerlidir: aynı aboneler dönem içinde birden çok kez kesintiye uğrayabilir (SAIFI > 1 olabilir). Toplam için üst sınır denetimi yoktur.
- ri: ondalık metin, ri > 0 (kesirli dakika geçerlidir: `12.5`). `0` ve eksi süre geçersizdir.
- NT (`total_customers`): JSON metni (JSON sayısı `1000` geçersiz), ondalık metin, tam sayı değerli, NT ≥ 1; satır olmasa da doğrulanır.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz); satır olmasa da doğrulanır. Üç gösterge aynı `decimals` ile yazılır.
- Kayıtların kimliği yoktur: aynı olay numarası ya da birebir aynı satır iki kez gelirse iki ayrı kayıt sayılır ve ikisi de toplama girer; tekilleştirme ve yinelenme denetimi yapılmaz.

## Hesap (kesin kesir; kayan nokta yok, ara yuvarlama yok)

- S = Σ(Ni × ri), C = ΣNi, kesin.
- SAIDI = S / NT, SAIFI = C / NT, CAIDI = S / C; üçü de girdiden ayrı ayrı kesin kesir olarak hesaplanır. **CAIDI yuvarlanmış SAIDI ve SAIFI'dan türetilmez** (kesin değerde CAIDI = SAIDI/SAIFI eşitliği zaten sağlanır).
- Her değer en sonda bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.625`→`0.63`, `0.125`→`0.13`; yarımda çift kuralı `0.62`, `0.12` verirdi, bu yanlıştır).
- Yazım: her zaman tam `decimals` kesir basamağıyla (`decimals` 0 ise nokta yazılmaz: `32.000`, `25`). Değerler ≥ 0'dır; `-0` yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış bir göstergenin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) bütün girdi geçersizdir.

## Hiç kesinti yokken (satırsız tablo)

- Satırsız tablo hata değildir: dönemde kesinti yoktur. S = 0, C = 0: SAIDI = 0 ve SAIFI = 0, tam `decimals` basamakla yazılır (`0.00`); CAIDI tanımsızdır (0/0) ve **boş hücre `""`** olarak yazılır. Sonuç yine tek satırdır. `total_customers` ve `decimals` yine doğrulanır, `customers_column` ve `duration_column` tabloda olmalıdır.
- Satır varsa her satırda Ni ≥ 1 olduğundan C ≥ 1'dir ve CAIDI her zaman sayıdır. CAIDI'nin boş olduğu tek durum satırsız tablodur.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış yeni tablodur, girdi sütunları taşınmaz: sütunlar sabit adlarla ve bu sırayla `saidi`, `saifi`, `caidi`; tam olarak bir satır. Sabit adların girdi tablosunda bulunması sorun değildir.

## Ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Abone` ile `abone` farklıdır); yalnız boşluktan oluşan ad (`" "`) geçerlidir ve olduğu gibi eşlenir. Ad alanları boş olmayan JSON metinleridir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+5`, `.5`, `5.`, `12,5`, `1e3`, `90dk` geçersizdir.
- Adı geçmeyen sütunların (ör. olay no, neden, tarih) hücreleri denetlenmez (boş olabilir) ve sonuca etkisi yoktur.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre ya da koşulu sağlamayan tek bir satır bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (üç kayıt, biri bütün sistemi etkiliyor, `decimals` 3):

Girdi: `{"table":{"columns":["olay","abone","sure_dk"],"rows":[["K1","200","90"],["K2","50","30"],["K3","1000","12.5"]]},"customers_column":"abone","duration_column":"sure_dk","total_customers":"1000","decimals":3}`

Hesap: S = 200·90 + 50·30 + 1000·12.5 = 18000 + 1500 + 12500 = 32000; C = 1250. SAIDI = 32000/1000 = 32 → `32.000`; SAIFI = 1250/1000 = 1.25 → `1.250`; CAIDI = 32000/1250 = 25.6 → `25.600`. K3'te Ni = NT (sınır, geçerli); ΣNi = 1250 > NT (geçerli).

Çıktı: `{"ok":true,"result":{"table":{"columns":["saidi","saifi","caidi"],"rows":[["32.000","1.250","25.600"]]}}}`, çıkış 0.

Örnek 2 (tam yarı, `decimals` 2):

Girdi: `{"table":{"columns":["n","r"],"rows":[["1","5"]]},"customers_column":"n","duration_column":"r","total_customers":"8","decimals":2}`

Hesap: S = 5, C = 1. SAIDI = 5/8 = 0.625 → `0.63`; SAIFI = 1/8 = 0.125 → `0.13`; CAIDI = 5/1 = 5 → `5.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["saidi","saifi","caidi"],"rows":[["0.63","0.13","5.00"]]}}}`, çıkış 0.

Örnek 3 (CAIDI kesin değerden; yuvarlanmış değerlerden türetilmez):

Girdi: `{"table":{"columns":["n","r"],"rows":[["1","5"],["2","0.25"]]},"customers_column":"n","duration_column":"r","total_customers":"8","decimals":2}`

Hesap: S = 5 + 0.5 = 5.5; C = 3. SAIDI = 5.5/8 = 0.6875 → `0.69`; SAIFI = 3/8 = 0.375 → `0.38`; CAIDI = 5.5/3 = 1.8333… → `1.83` (yuvarlanmış 0.69/0.38 = 1.8157… → `1.82` olurdu; bu yanlıştır).

Çıktı: `{"ok":true,"result":{"table":{"columns":["saidi","saifi","caidi"],"rows":[["0.69","0.38","1.83"]]}}}`, çıkış 0.

Örnek 4 (birebir aynı iki satır iki kayıt sayılır, `decimals` 4):

Girdi: `{"table":{"columns":["olay","abone","dk"],"rows":[["X","120","45"],["Y","35","7.5"],["X","120","45"]]},"customers_column":"abone","duration_column":"dk","total_customers":"1500","decimals":4}`

Hesap: S = 5400 + 262.5 + 5400 = 11062.5; C = 275. SAIDI = 11062.5/1500 = 7.375 → `7.3750`; SAIFI = 275/1500 = 0.18333… → `0.1833`; CAIDI = 11062.5/275 = 40.227272… → `40.2273`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["saidi","saifi","caidi"],"rows":[["7.3750","0.1833","40.2273"]]}}}`, çıkış 0.

Örnek 5 (hiç kesinti yok): Örnek 1'de `"rows":[]`, `"decimals":2` → `{"ok":true,"result":{"table":{"columns":["saidi","saifi","caidi"],"rows":[["0.00","0.00",""]]}}}`, çıkış 0.

Örnek 6 (geçersiz; her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- Bir `abone` hücresi `"1001"` (NT'den büyük), `"0"`, `"-50"`, `"50.5"`, `""` ya da `" 50"`; bir `sure_dk` hücresi `"0"`, `"-30"`, `""` ya da `"30dk"`.
- `"total_customers":"0"`, `"total_customers":"1000.5"`, `"total_customers":1000` (JSON sayısı); `total_customers` alanı yok.
- `"duration_column":"abone"` (`customers_column` ile aynı); `"customers_column":"Abone"` (tabloda yok, harf duyarlı); `"decimals":9`, `"decimals":"3"`; fazladan `"group_column"` alanı.
