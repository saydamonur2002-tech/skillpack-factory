# seating-capacity 0.1.0 sözleşmesi

Görev: her satırda salonun alanından kullanılamayan alanı düşüp kalan net alanı, satırın düzen tipine istekte eşlenen kişi başı alan normuna bölerek oturma kapasitesini aşağı yuvarlanmış tam kişi sayısı olarak hesaplar ve net alan, uygulanan norm ve kapasiteyi üç yeni sütun olarak en sona ekler. Kaynak: kullanım yükü (occupant load) tanımı, kişi sayısı = alan / kişi başı alan faktörü; kamu malı eşdeğeri ABD Savunma Bakanlığı belgesi UFC 3-600-01 (Unified Facilities Criteria, Fire Protection Engineering for Facilities; ABD hükümeti eseri, kamuya açık yayın). Hiçbir yönetmelik ya da standart tablosu gömülmez ve kopyalanmaz; yalnız bu tanım ve aşağıdaki formül kullanılır.

Uyarı: hiçbir çıktı resmî yangın, güvenlik ya da kapasite onayı değildir. Salonun yasal kapasitesi yetkili makamca belirlenir. Beceri çıkış genişliği, kapı sayısı, kaçış mesafesi ya da yönetmelik üst sınırı denetlemez (çıkış genişliği ayrı beceridir: egress-width-calc).

Girdi: `{"table": ortak tablo, "area_column": ad, "layout_column": ad, "unusable_column": ad, "norms": {düzen tipi: ondalık metin, ...}, "net_area_column": ad, "norm_column": ad, "capacity_column": ad}`; `unusable_column` isteğe bağlıdır, diğer bütün alanlar zorunludur; başka alan yok. Kip ya da seçenek alanı yoktur.

- Bir satır = bir salon ya da alan. `area_column` salon alanını (m²), `layout_column` düzen tipini, `unusable_column` (verilmişse) sahne, büfe, koridor gibi oturmaya kullanılamayan alanı (m²) taşır. Birim girdideki birimdir; birim dönüşümü yoktur (alan ve norm aynı birimde verilmelidir).
- `norms` düzen tipi → kişi başı alan (m²/kişi) eşlemesidir ve istekte verilir; becerinin içinde gömülü norm tablosu yoktur. Bu sözleşmedeki örnek değerler (`tiyatro` 0.8, `sınıf` 1.4, `ziyafet` 1.2, `kokteyl` 0.6) uydurma, ders kitabı yaklaşığı değerlerdir; yönetmelik değeri değildir.
- `norms` en az bir anahtarlı JSON nesnesidir. Her anahtar boş olmayan metindir ve yalnız boşluk karakterlerinden oluşamaz (Python `str.isspace()` doğru dönen anahtar geçersizdir). Her değer ondalık metindir (JSON sayısı, `null`, mantıksal değer geçersizdir) ve sayısal değerce > 0'dır (`0`, `-0`, `-1.2` geçersiz). Kullanılmayan anahtarlar da dahil bütün `norms` öğeleri satır olmasa da doğrulanır. Aynı anahtarın JSON içinde iki kez yazılması §5.2 gereği `INVALID_JSON` olur.
- Düzen tipi eşleşmesi birebir dizgi eşitliğidir: harf duyarlıdır (`Tiyatro` ≠ `tiyatro`), kırpma yapılmaz (`tiyatro ` ≠ `tiyatro`), Unicode normalleştirmesi ya da Türkçe büyük/küçük harf katlaması yapılmaz. Hücredeki düzen tipi `norms` anahtarlarından biri değilse (boş hücre `""` dahil) girdi geçersizdir; bilinmeyen tip için varsayılan norm yoktur.
- Alan hücresi ondalık metin ve sayısal değerce > 0'dır (`0`, `-0`, boş hücre geçersiz).
- Kullanılamayan alan: `unusable_column` verilmemişse her satır için 0 sayılır. Verilmişse hücre ya boş metindir (`""`, 0 sayılır) ya da ondalık metin ve sayısal değerce ≥ 0'dır (`-0` sıfırdır ve kabul edilir). Yalnız boşluklu hücre (`" "`) boş sayılmaz ve geçersizdir.
- Net alan = alan − kullanılamayan alan, kesin hesaplanır. Net alan ≤ 0 ise (kullanılamayan alan salon alanına eşit ya da büyükse) girdi geçersizdir; bu veri hatası sayılır ve kapasite 0 yazılmaz.
- Kapasite = ⌊net alan / norm⌋, kesin kesirle (Fraction) hesaplanır ve aşağı yuvarlanır: kesirli kişi olmaz, yukarı yuvarlama normun öngördüğü alanı kişi başına sağlamaz. Net alan > 0 ama normdan küçükse kapasite `0`'dır ve bu geçerli bir sonuçtur. Net alan normun tam katıysa bölüm aynen alınır (net = norm → `1`).
- Üst sınır yoktur: çıkış kapasitesinden ya da başka kaynaktan gelen tavan sütunu veya tek değer alınmaz; bu kapsam dışıdır.
- Yazım: `net_area_column` net alanı, `norm_column` satıra uygulanan normu en kısa ondalık biçimde yazar (sondaki kesir sıfırları ve boş kalan nokta atılır: `75.40`→`75.4`, `138.00`→`138`, norm `0.80`→`0.8`); negatif sıfır yazılmaz. Net alan girdideki alanı aşamadığı için 32 tam / 8 kesir basamağı sınırında kalır. `capacity_column` ondalıksız tam sayı metnidir (`0`, `83`); kapasite 32 tam basamaktan uzunsa girdi geçersizdir. Kayan nokta kullanılmaz.
- Çıkış: girdi tablosunun bütün sütunları ve hücreleri aynen, ardından sırasıyla `net_area_column`, `norm_column`, `capacity_column` sütunları. Satır sırası girdi sırasıdır. Yinelenen satırlar (aynı salon kodu ya da birebir aynı satır) birleştirilmez, ayıklanmaz; her biri ayrı hesaplanıp ayrı satır olarak kalır. Salon kimliği sütunu istenmez ve denetlenmez.
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş, yalnız boşluk, sayı olmayan metin) olduğu gibi kopyalanır. Tablo şeması gereği her hücre JSON metnidir; metin olmayan hücre her sütunda geçersizdir.
- Sütun adları: altı ad alanı da boş olmayan ve yalnız boşluktan oluşmayan metindir; eşleşme birebir ve harf duyarlıdır. `area_column`, `layout_column` ve (verilmişse) `unusable_column` tabloda vardır ve birbirinden farklıdır. `net_area_column`, `norm_column`, `capacity_column` tabloda yoktur ve birbirinden farklıdır (çakışma geçersizdir; mevcut sütunun üzerine yazılmaz).
- Satırsız tablo: yalnız üç sütun adı eklenir, `rows` boş kalır; sütun adları ve `norms` yine doğrulanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; binlik ayraç, virgül, baştaki `+`, üs gösterimi geçersiz; `-0` sıfırdır ve çıkışta `-0` yazılmaz); alan, kullanılamayan alan hücreleri ve `norms` değerleri buna uyar.
- Her satır başlık genişliğindedir; tablonun en az bir sütunu vardır ve sütun adları benzersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam değişkeni kullanılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Bütün örneklerde `norms` = `{"tiyatro":"0.8","sınıf":"1.4","ziyafet":"1.2","kokteyl":"0.6"}` (uydurma değerler) ve çıkış adları `"net_area_column":"net_alan_m2","norm_column":"norm_m2","capacity_column":"kapasite"`. Salon kodları uydurmadır.

1. Tam bölünen (kullanılamayan alan sütunu yok). Girdi tablosu `{"columns":["salon","alan_m2","duzen"],"rows":[["SL-12","120","tiyatro"],["SL-14","84","sınıf"]]}`, `"area_column":"alan_m2","layout_column":"duzen"`. Hesap: 120 / 0.8 = 150; 84 / 1.4 = 60.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["salon","alan_m2","duzen","net_alan_m2","norm_m2","kapasite"],"rows":[["SL-12","120","tiyatro","120","0.8","150"],["SL-14","84","sınıf","84","1.4","60"]]}}}`, çıkış 0.

2. Aşağı yuvarlanan. Girdi tablosu `{"columns":["salon","alan_m2","duzen"],"rows":[["SL-21","100","ziyafet"],["SL-22","75.40","kokteyl"]]}`, aynı ad alanları. Hesap: 100 / 1.2 = 83 1/3 → 83; 75.4 / 0.6 = 125 2/3 → 125 (yukarı yuvarlanmaz). Net alan en kısa biçimde `75.4`.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["salon","alan_m2","duzen","net_alan_m2","norm_m2","kapasite"],"rows":[["SL-21","100","ziyafet","100","1.2","83"],["SL-22","75.40","kokteyl","75.4","0.6","125"]]}}}`, çıkış 0.

3. Kullanılamayan alanlı. Girdi tablosu `{"columns":["salon","alan_m2","duzen","kullanilamaz_m2"],"rows":[["SL-31","260","tiyatro","36.8"],["SL-32","90","sınıf",""],["SL-33","150.25","ziyafet","12.25"]]}`, `"area_column":"alan_m2","layout_column":"duzen","unusable_column":"kullanilamaz_m2"`. Hesap: 260 − 36.8 = 223.2, 223.2 / 0.8 = 279; boş hücre 0 sayılır, 90 / 1.4 = 64 2/7 → 64; 150.25 − 12.25 = 138, 138 / 1.2 = 115.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["salon","alan_m2","duzen","kullanilamaz_m2","net_alan_m2","norm_m2","kapasite"],"rows":[["SL-31","260","tiyatro","36.8","223.2","0.8","279"],["SL-32","90","sınıf","","90","1.4","64"],["SL-33","150.25","ziyafet","12.25","138","1.2","115"]]}}}`, çıkış 0.

4. Net alanın normdan küçük olduğu ve norma eşit olduğu satırlar (sınır). Girdi tablosu `{"columns":["salon","alan_m2","duzen","kullanilamaz_m2"],"rows":[["SL-41","1","sınıf","0.2"],["SL-42","2.4","ziyafet","1.2"]]}`, örnek 3'teki ad alanları. Hesap: 1 − 0.2 = 0.8 < 1.4 → ⌊0.8 / 1.4⌋ = 0 (geçerli, kapasite 0); 2.4 − 1.2 = 1.2 = norm → 1.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["salon","alan_m2","duzen","kullanilamaz_m2","net_alan_m2","norm_m2","kapasite"],"rows":[["SL-41","1","sınıf","0.2","0.8","1.4","0"],["SL-42","2.4","ziyafet","1.2","1.2","1.2","1"]]}}}`, çıkış 0.

5. Bilinmeyen düzen tipi (geçersiz). Örnek 1'in tablosunda ikinci satırın düzen tipi `Tiyatro` (büyük harf) ya da `u-düzen` olsun: ikisi de `norms` anahtarı değildir (harf duyarlı, katlama yok). Çıktı: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Birinci satır geçerli olsa da kısmi sonuç verilmez.

6. Net alanı sıfır olan satır (geçersiz). Tablo `{"columns":["salon","alan_m2","duzen","kullanilamaz_m2"],"rows":[["SL-61","40","kokteyl","40"]]}`, örnek 3'teki ad alanları: 40 − 40 = 0 ≤ 0. Çıktı: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Kullanılamayan alan `48` olsaydı da (net eksi) aynı hata.

7. Satırsız tablo. Tablo `{"columns":["salon","alan_m2","duzen"],"rows":[]}`, örnek 1'in ad alanları. Çıktı: `{"ok":true,"result":{"table":{"columns":["salon","alan_m2","duzen","net_alan_m2","norm_m2","kapasite"],"rows":[]}}}`, çıkış 0. Aynı istekte `norms` içinde `"kokteyl":"0"` olsaydı satır olmamasına rağmen INVALID_INPUT, çıkış 2.

8. Çıkış adı çakışması (geçersiz). Örnek 1'de `"capacity_column":"alan_m2"` verilirse ad tabloda zaten vardır; `"norm_column":"net_alan_m2"` verilirse iki çıkış adı aynıdır. İkisi de INVALID_INPUT, çıkış 2.

## Zincir

Zincirde önceki adım csv-table-read (bütün hücreler metin), sonraki adım table-xlsx-write'tır. Girdi ve çıktı ortak tablodur (`{"columns","rows"}`); başarı yanıtı her zaman `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}` sarmalıyla verilir.
