# link-budget 0.1.0 sözleşmesi

Görev: her satırda verici gücü, anten kazançları, frekans ve mesafeden serbest uzay yol kaybını (FSPL) ve alınan gücü, alıcı duyarlılığı verilmişse payı (margin) hesaplar ve yeni sütunlar olarak en sona ekler. Kaynak: H. T. Friis, "A Note on a Simple Transmission Formula", Proc. IRE, 1946 (Friis iletim denklemi); ITU-R P.525 serbest uzay zayıflaması (ikisi de atıf bellekten, doğrulanmadı). Kod kopyalanmaz; yalnız aşağıdaki formül kullanılır.

Girdi: `{"table": ortak tablo, "tx_power_column": ad, "tx_gain_column": ad, "rx_gain_column": ad, "frequency_column": ad, "distance_column": ad, "loss_column": ad, "sensitivity_column": ad, "fspl_column": ad, "received_column": ad, "margin_column": ad}`; `loss_column`, `sensitivity_column` ve `margin_column` isteğe bağlıdır, diğerleri zorunludur; `margin_column` yalnız ve ancak `sensitivity_column` verilmişse verilir (biri var öteki yoksa geçersiz); başka alan yok.

- Zincir: önceki adım `csv-table-read`, sonraki `table-xlsx-write`. Beceri yalnız bu bütçe adımını yapar.
- Kapsam dışı: atmosfer ve gaz soğurması, yağmur zayıflaması, Fresnel bölgesi ve engel kaybı, çok yollu sönümleme, polarizasyon kaybı, uzak alan koşulu denetimi. Çıktı şebeke planlama onayı ya da mühendislik onayı değildir; yalnız formülün sonucudur.
- Girdi sütunları (verilen beş ya da yedi ad) birbirinden farklıdır. Çıkış sütunları (`fspl_column`, `received_column`, verilmişse `margin_column`) birbirinden farklıdır ve tabloda yoktur. Çıkış sütun adları istekte verilir (sabit ad yok), çünkü sütunlar girdi tablosuna eklenir ve çakışmayı kullanıcı önler.
- İstekteki her ad boş olmayan ve en az bir boşluk dışı karakter içeren dizgidir (bütün karakterleri Python `str.isspace()` anlamında boşluk olan ad geçersizdir). Adlar kırpılmaz; karşılaştırma birebir ve harf duyarlıdır.
- Birimler sabittir: verici gücü Pt (dBm), verici kazancı Gt (dBi), alıcı kazancı Gr (dBi), ek kayıp L (dB), alıcı duyarlılığı S (dBm), frekans f (MHz), mesafe d (km). Birim dönüşümü yoktur.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Ek olarak:
  - dB/dBm/dBi hücreleri (Pt, Gt, Gr, L, S) en çok 2 kesir basamağıyla yazılır (yazımdaki basamak sayılır: `20.125` ve `20.100` geçersiz, `20.10` geçerli) ve −1000 ≤ değer ≤ 1000. L ≥ 0. Pt, Gt, Gr, S negatif olabilir.
  - f ve d en çok 4 kesir basamağıyla yazılır (yazımdaki basamak sayılır), 0 < f ≤ 1000000 ve 0 < d ≤ 100000.
- Boş hücre geçersizdir; isteğe bağlı sütun verilmişse onun her hücresi de kurala uymalıdır. `loss_column` verilmezse L = 0.
- Sabit: K = 32.44 (d km, f MHz için FSPL sabiti; istek alanı değildir). Gerekçe: K = 20·log10(4π·10⁹/c); c ≈ 3·10⁸ m/s ile 32.4418… → 32.44 çıkar ve yaygın kullanılan değer budur; c = 299792458 m/s ile 32.4478… → 32.45 çıkar ve bazı kaynaklar 32.45 kullanır. Fark 0.01 dB'dir. Sözleşme 32.44'ü sabitler; değişirse yeni sürüm gerekir.
- Formül: r = d·f (kesin kesir). FSPL = 20·log10(r) + K. Alınan güç Pr = Pt + Gt + Gr − FSPL − L. Pay = Pr − S.
- Kesin yuvarlama yolu (kayan nokta ve yaklaşık logaritma yok): bütün çıktılar 2 kesir basamağıyla `half_up` yazılır. 100·FSPL = 2000·log10(r) + 3244 olduğundan yuvarlanmış FSPL = (m + 3244)/100'dür; burada m, 2000·log10(r)'ye en yakın tam sayıdır ve şu tamsayı karşılaştırmasıyla kesin bulunur: 10^(2m−1) ≤ r^4000 < 10^(2m+1). r = p/q (tam sayılar) için bu p^4000 ile 10^(2m±1)·q^4000 karşılaştırmasıdır. Eşitlik ve tam yarı durumu oluşmaz (log10 r ya tam sayıdır ya da rasyonel değildir; 2m−1 tektir), bu yüzden `half_up` ile en yakına yuvarlama aynıdır ve m tektir. Eşdeğer: e, 10^e ≤ r^4000 < 10^(e+1) olan tam sayı ise m = ⌈e/2⌉.
- Pt, Gt, Gr, L, S 2 kesir basamaklı olduğundan 100·Pr = 100·(Pt + Gt + Gr − L) − 3244 − 2000·log10(r) olur; ilk terim tam sayı olduğundan yuvarlanmış Pr = Pt + Gt + Gr − L − yuvarlanmış FSPL, yuvarlanmış pay = yuvarlanmış Pr − S'dir (kesin değerin yuvarlamasıyla aynı sonuç).
- Yazım: her çıktı her zaman tam 2 kesir basamağıyla yazılır; negatif sıfır yazılmaz (`0.00`). FSPL negatif olabilir (20·log10(r) < −32.44, yani d·f yaklaşık 0.024'ten küçükse; uzak alan denetimi yoktur).
- Sonuç sınırı: yukarıdaki aralıklarla −127.56 ≤ FSPL ≤ 252.44, |Pr| ≤ 4252.44 ve |pay| ≤ 5252.44 kalır; 32 tam basamak sınırı aşılamaz. Hesap süresi r^4000 tamsayılarıyla sınırlıdır (p en çok 10^19 mertebesinde).
- Çıkış: girdi tablosunun bütün sütunları ve satırları aynı sırayla, değişmeden; en sona sırasıyla `fspl_column`, `received_column`, (verilmişse) `margin_column` eklenir. Satırlar birbirinden bağımsızdır; yinelenen bağlantı kimliği birleştirilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez ve aynen kopyalanır (tablo kuralı gereği yine JSON dizgisi olmalıdır).
- Satırsız tablo: yalnız yeni sütun adları eklenir, `rows` boş kalır.
- Her satır başlık genişliğindedir; sütun adları boş değil ve benzersizdir; her hücre JSON dizgisidir; adı geçen girdi sütunları tabloda vardır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Yinelenen JSON anahtarı standart gereği `INVALID_JSON` olur.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0. Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

Örnek 1 (ek kayıp ve duyarlılık yok):

Girdi:
`{"table":{"columns":["link","pt_dbm","gt_dbi","gr_dbi","f_mhz","d_km"],"rows":[["AB-12","20","10","3","1000","1"],["BZ-14","20","10","3","900","2"]]},"tx_power_column":"pt_dbm","tx_gain_column":"gt_dbi","rx_gain_column":"gr_dbi","frequency_column":"f_mhz","distance_column":"d_km","fspl_column":"fspl_db","received_column":"rx_dbm"}`

Elle hesap:
- AB-12 (d·f = 1000, log tam): r = 1000, r^4000 = 10^12000 → e = 12000, m = 6000 (2000·3 tam). FSPL = (6000 + 3244)/100 = `92.44`. Pr = 20 + 10 + 3 − 92.44 = `-59.44`.
- BZ-14 (d·f = 1800, 10'un kuvveti değil): r = 1800. 1800^4000 tamsayısı ondalık yazımda 13022 basamaklıdır, yani 10^13021 ≤ 1800^4000 < 10^13022 → e = 13021 → m = ⌈13021/2⌉ = 6511. Denetim: 2m − 1 = 13021 ve 10^13021 ≤ 1800^4000 tutar; 2m + 1 = 13023 ve 1800^4000 < 10^13022 < 10^13023 tutar; m = 6510 için üst koşul 1800^4000 < 10^13021 tutmaz. (Bilgi amaçlı, normatif değil: kayan noktalı tahmin de 6511'e yuvarlanır.) FSPL = (6511 + 3244)/100 = `97.55`. Pr = 33 − 97.55 = `-64.55`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["link","pt_dbm","gt_dbi","gr_dbi","f_mhz","d_km","fspl_db","rx_dbm"],"rows":[["AB-12","20","10","3","1000","1","92.44","-59.44"],["BZ-14","20","10","3","900","2","97.55","-64.55"]]}}}`

Örnek 2 (ek kayıplı ve duyarlılıklı):

Girdi:
`{"table":{"columns":["link","pt_dbm","gt_dbi","gr_dbi","f_mhz","d_km","loss_db","sens_dbm"],"rows":[["AB-12","20","10","3","1000","1","0","-85"],["BZ-14","20","10","3","900","2","3","-85"]]},"tx_power_column":"pt_dbm","tx_gain_column":"gt_dbi","rx_gain_column":"gr_dbi","frequency_column":"f_mhz","distance_column":"d_km","loss_column":"loss_db","sensitivity_column":"sens_dbm","fspl_column":"fspl_db","received_column":"rx_dbm","margin_column":"margin_db"}`

Elle hesap:
- AB-12: FSPL `92.44`, L = 0 → Pr = `-59.44`; pay = −59.44 − (−85) = `25.56`.
- BZ-14: FSPL `97.55`, L = 3 → Pr = 33 − 97.55 − 3 = `-67.55`; pay = −67.55 + 85 = `17.45`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["link","pt_dbm","gt_dbi","gr_dbi","f_mhz","d_km","loss_db","sens_dbm","fspl_db","rx_dbm","margin_db"],"rows":[["AB-12","20","10","3","1000","1","0","-85","92.44","-59.44","25.56"],["BZ-14","20","10","3","900","2","3","-85","97.55","-67.55","17.45"]]}}}`

Örnek 3 (geçersiz, 3 kesir basamaklı dB girdisi): Örnek 1'de AB-12 verici gücü `"20.125"` → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Aynı hata: `sensitivity_column` verilip `margin_column` verilmezse, frekans `"0"` ya da `"1000000.1"` ise, mesafe `"1.00001"` (5 kesir basamağı) ise.
