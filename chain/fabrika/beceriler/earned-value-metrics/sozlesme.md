# earned-value-metrics 0.1.0 sözleşmesi

Görev: her satırda (bir kontrol hesabı, iş paketi ya da dönem) planlanan değer PV, kazanılmış değer EV, gerçekleşen maliyet AC ve tamamlanmadaki bütçe BAC'tan maliyet ve takvim sapmalarını (CV, SV), performans indekslerini (CPI, SPI), tamamlanmadaki tahmini (EAC) ve tamamlanmadaki sapmayı (VAC) hesaplar ve altı yeni sütun olarak en sona ekler. Kaynak: kamu malı ABD GAO Cost Estimating and Assessment Guide (GAO-20-195G), kazanılmış değer yönetimi bölümündeki tanımlar; telifli ANSI/EIA-748 metni ya da tablosu kullanılmaz, kod kopyalanmaz. Birden çok EAC varyantı arasından yalnız EAC = BAC / CPI seçilmiştir.

Girdi: `{"table": ortak tablo, "pv_column": ad, "ev_column": ad, "ac_column": ad, "bac": kaynak, "amount_decimals": 0–8 tam sayı, "index_decimals": 0–8 tam sayı}`; bütün alanlar zorunlu; başka alan yok.

- Kaynak (`bac` için): `{"column": ad}` (değer satırın o sütunundaki hücredir) ya da `{"constant": ondalık metin}` (değer her satırda aynıdır); nesnede tam olarak bu iki anahtardan biri bulunur (`{}`, iki anahtar birden, başka anahtar ya da JSON sayısı `{"constant": 1000}` geçersiz).
- `pv_column`, `ev_column`, `ac_column` ve (sütundan verilmişse) `bac` sütunu birebir dizgi eşitliğiyle birbirinden farklıdır.
- Değerler aynı para (ya da iş-saati) birimindedir ve kümülatiftir (aynı durum tarihine kadar); beceri birim dönüşümü, dönem toplama ya da kümülatife çevirme yapmaz (gerekiyorsa zincirde table-group-sum).
- Aralıklar (satır başına; sabit BAC satır olmasa da denetlenir): PV ≥ 0, EV ≥ 0, AC ≥ 0, BAC > 0. EV ≤ BAC, PV ≤ BAC gibi alanlar arası ilişkiler denetlenmez.
- Formüller (tek varyant; kesin kesir aritmetiği, kayan nokta yok):
  - `cv` = EV − AC
  - `sv` = EV − PV
  - `cpi` = EV / AC
  - `spi` = EV / PV
  - `eac` = BAC / CPI (= BAC × AC / EV), CPI yuvarlanmamış kesin değeriyle
  - `vac` = BAC − EAC, EAC yuvarlanmamış kesin değeriyle
- Sıfır payda (hata değildir; tanımsız hücre boş metin `""` yazılır, satırın diğer değerleri yine hesaplanır):
  - AC = 0 ise CPI tanımsızdır: `cpi` = `""`.
  - PV = 0 ise SPI tanımsızdır: `spi` = `""`.
  - EAC ve VAC yalnız CPI tanımlı ve sıfırdan farklıysa (AC > 0 ve EV > 0) hesaplanır; AC = 0 ya da EV = 0 ise `eac` = `""` ve `vac` = `""`.
  - `cv` ve `sv` her zaman hesaplanır. EV = 0 ve AC > 0 iken `cpi` sayısal 0'dır (boş değildir); EV = 0 ve PV > 0 iken `spi` sayısal 0'dır.
  - Not: boş hücreler, zincirde sayısal sütun bekleyen becerilere doğrudan verilirse o becerinin hatasına yol açar; bu davranış bilinçlidir.
- Yuvarlama: her çıkış değeri kesin değerinden bir kez `half_up` ile (tam yarıda sıfırdan uzağa: `0.125`→`0.13`, `-2.125`→`-2.13`) yuvarlanır; ara değerler yuvarlanmaz. `cv`, `sv`, `eac`, `vac` `amount_decimals` kesir basamağına; `cpi`, `spi` `index_decimals` kesir basamağına yuvarlanır ve her zaman tam o sayıda kesir basamağıyla yazılır (0 ise nokta yazılmaz; `1.1` ve `index_decimals` 4 → `1.1000`). Yuvarlanmış EAC ile yuvarlanmış VAC'ın toplamı BAC'tan son basamakta 1 birim farklı olabilir; düzeltme yapılmaz.
- `cv`, `sv`, `vac` negatif olabilir; sıfıra yuvarlanan değer `-0` olarak yazılmaz (`0.00`, `0`).
- `amount_decimals` ve `index_decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Sonuç sınırı: yazılacak (boş olmayan) bir çıkış değerinin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir (ör. çok küçük EV ile çok büyük EAC).
- Çıkış: girdi tablosunun sütunları ve hücreleri değişmeden, sonuna sırasıyla `cv`, `sv`, `cpi`, `spi`, `eac`, `vac` eklenir; satır sırası korunur. Bu altı ad girdi tablosunda bulunursa girdi geçersizdir.
- Satırlar birbirinden bağımsızdır; anahtar sütunu yoktur, yinelenen satır hata değildir, birleştirme ya da tekilleştirme yapılmaz.
- Satırsız tablo: sütunlara altı ad eklenir, `rows` boş dizidir; adı geçen sütunlar yine tabloda bulunmalıdır, sabit BAC ve iki basamak alanı yine doğrulanır.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir (JSON sayısı ya da `null` hücre geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır (`PV` ile `pv` farklı sütundur), kırpma yapılmaz; yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, yazıldığı gibi geçerli bir addır. Verilen her sütun adı boş metin olamaz ve tabloda bulunmalıdır.
- Adı geçen sütunlarda (PV, EV, AC ve sütundan verilmişse BAC) her hücre ondalık metin olmalıdır; boş hücre (`""`), yalnız boşluk, virgüllü ya da `+` işaretli sayı geçersizdir. Adı geçmeyen sütunların hücreleri denetlenmez (boş olabilir) ve olduğu gibi kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır); hem hücreler hem `constant` değeri buna uyar. `.5`, `5.`, `1e3` geçersizdir.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 1 (elle hesap, BAC sütundan): girdi
`{"table":{"columns":["wbs","BAC","PV","EV","AC"],"rows":[["W1","100000","40000","35000","38000"],["W2","50000","20000","22000","20000"]]},"pv_column":"PV","ev_column":"EV","ac_column":"AC","bac":{"column":"BAC"},"amount_decimals":2,"index_decimals":4}`

- W1: CV = 35000 − 38000 = −3000 → `-3000.00`; SV = 35000 − 40000 = −5000 → `-5000.00`; CPI = 35000/38000 = 0.92105263… → `0.9211`; SPI = 35000/40000 = 0.875 → `0.8750`; EAC = 100000 × 38000/35000 = 108571.428571… → `108571.43`; VAC = 100000 − 108571.428571… = −8571.428571… → `-8571.43`.
- W2: CV = 22000 − 20000 = 2000 → `2000.00`; SV = 22000 − 20000 = 2000 → `2000.00`; CPI = 1.1 → `1.1000`; SPI = 1.1 → `1.1000`; EAC = 50000 / 1.1 = 45454.545454… → `45454.55`; VAC = 4545.454545… → `4545.45`.

çıktı
`{"ok":true,"result":{"table":{"columns":["wbs","BAC","PV","EV","AC","cv","sv","cpi","spi","eac","vac"],"rows":[["W1","100000","40000","35000","38000","-3000.00","-5000.00","0.9211","0.8750","108571.43","-8571.43"],["W2","50000","20000","22000","20000","2000.00","2000.00","1.1000","1.1000","45454.55","4545.45"]]}}}`, çıkış 0.

Örnek 2 (elle hesap, sabit BAC, sıfır paydalar, tam yarı): girdi
`{"table":{"columns":["donem","pv","ev","ac"],"rows":[["D0","0","0","0"],["D1","100","0","50"],["D2","0","10","0"],["D3","200","150","160"],["D4","200","25","20"]]},"pv_column":"pv","ev_column":"ev","ac_column":"ac","bac":{"constant":"1000"},"amount_decimals":0,"index_decimals":2}`

- D0: CV 0 → `0`; SV 0 → `0`; AC = 0 → CPI `""`; PV = 0 → SPI `""`; EAC, VAC `""`.
- D1: CV = −50 → `-50`; SV = −100 → `-100`; CPI = 0/50 = 0 → `0.00`; SPI = 0/100 = 0 → `0.00`; EV = 0 → EAC, VAC `""`.
- D2: CV = 10 → `10`; SV = 10 → `10`; AC = 0 → CPI `""`; PV = 0 → SPI `""`; EAC, VAC `""`.
- D3: CV = −10 → `-10`; SV = −50 → `-50`; CPI = 150/160 = 0.9375 → `0.94`; SPI = 0.75 → `0.75`; EAC = 1000 × 160/150 = 1066.666… → `1067`; VAC = −66.666… → `-67`.
- D4: CV = 5 → `5`; SV = −175 → `-175`; CPI = 25/20 = 1.25 → `1.25`; SPI = 25/200 = 0.125 → tam yarı, `0.13`; EAC = 1000 / 1.25 = 800 → `800`; VAC = 200 → `200`.

çıktı
`{"ok":true,"result":{"table":{"columns":["donem","pv","ev","ac","cv","sv","cpi","spi","eac","vac"],"rows":[["D0","0","0","0","0","0","","","",""],["D1","100","0","50","-50","-100","0.00","0.00","",""],["D2","0","10","0","10","10","","","",""],["D3","200","150","160","-10","-50","0.94","0.75","1067","-67"],["D4","200","25","20","5","-175","1.25","0.13","800","200"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 2'nin parametreleriyle `{"columns":["donem","pv","ev","ac"],"rows":[]}` → `{"ok":true,"result":{"table":{"columns":["donem","pv","ev","ac","cv","sv","cpi","spi","eac","vac"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz): Örnek 2'de `"bac":{"constant":"0"}` (BAC = 0), ya da `"bac":{"constant":1000}` (JSON sayısı), ya da D3 satırı `["D3","200","-150","160"]` (negatif EV), ya da `["D3","200","","160"]` (boş hücre), ya da `"index_decimals":9`, ya da `"ac_column":"ev"` (aynı sütun iki alanda), ya da tabloda zaten `cpi` sütunu varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
