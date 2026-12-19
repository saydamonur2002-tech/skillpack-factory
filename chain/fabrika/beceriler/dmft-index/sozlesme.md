# dmft-index 0.1.0 sözleşmesi

Görev: her satırı bir hastanın bir dişi olan ortak tablodan, hasta başına çürük (D), eksik (M) ve dolgulu (F) diş sayılarını ve bunların toplamı DMFT indeksini sayıp hasta başına bir satırlık yeni tablo döndürür. Kaynak: Klein, Palmer ve Knutson'un 1938 tarihli DMF indeksi genel tanımı (ABD Halk Sağlığı Servisi yayını Public Health Reports; ABD hükümeti belgesi olarak kamu malı) ve WHO Oral Health Surveys kılavuzunun genel yaklaşımı (DMFT = D + M + F, her diş bir kez sayılır); atıflar bellekten yapılmıştır, doğrulanmadı. Kılavuz metni, kod listesi ya da tablosu kopyalanmamıştır; tanım kendi sözlerimizle yazılmıştır. Kod kopyalama yoktur.

Bu beceri bir sayımdır; tıbbi tanı, tedavi planı ya da klinik karar değildir. Bir dişin çürük, eksik ya da dolgulu olduğuna beceri karar vermez; girdideki durum etiketini sayar.

Girdi: `{"table": ortak tablo, "patient_column": ad, "tooth_column": ad, "status_column": ad, "decayed_label": metin, "missing_label": metin, "filled_label": metin, "d_column": ad, "m_column": ad, "f_column": ad, "dmft_column": ad}`; on bir alanın hepsi zorunludur, başka alan yok (`sound_label` alanı yoktur; aşağıya bakın).

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir, başka alan yok: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı JSON metinleri; her satır başlık genişliğinde; bütün hücreler JSON metnidir (sayı, `null`, mantıksal değer geçersizdir).
- Bütün karşılaştırmalar (sütun adları, hasta, diş, durum etiketi) birebir dizgi eşitliğidir: harf duyarlıdır, kırpma ve Unicode normalleştirmesi yapılmaz (`"D"` ≠ `"d"`, `"eksik"` ≠ `"eksik "`, `"H-1"` ≠ `"h-1"`). Yalnız boşluktan oluşan bir ad ya da etiket (`" "`) boş olmadığı için geçerlidir ve birebir karşılaştırılır. Boş metin (`""`) ad ya da etiket olarak geçersizdir.
- `patient_column`, `tooth_column`, `status_column` tabloda vardır ve birbirinden farklıdır.
- `decayed_label`, `missing_label`, `filled_label` boş olmayan ve birbirinden farklı metinlerdir; satır olmasa da doğrulanır. Etiketler ile sütun adları ayrı şeylerdir: bir etiketin bir sütun adına eşit olması sorun değildir.
- Çıkış adları: `patient_column`, `d_column`, `m_column`, `f_column`, `dmft_column` beşi birbirinden farklıdır. Çıkış yeni tablodur: `d_column`, `m_column`, `f_column`, `dmft_column` adlarının girdi tablosunda bulunması sorun değildir.
- Kip alanı yoktur; etiketler yalnız verinin yazım biçimini bildirir, bağımsız görev seçmez (standart §3).

## Sayım kuralı

- Hasta, diş ve durum hücreleri boş olmayan metindir (`""` geçersiz; `" "` geçerli ve birebir).
- Diş kimliği yalnız metin olarak karşılaştırılır; numaralama sistemi denetlenmez (`"3"` ile `"03"` iki ayrı diştir, `"99"` kabul edilir). Gösterim dönüşümü gerekiyorsa zincirde önce `tooth-number-convert` kullanılır. Hasta başına diş sayısının üst sınırı yoktur.
- Bir diş bir kez sayılır: aynı hastada aynı diş kimliği iki satırda geçerse (durumları aynı olsa bile) bütün girdi geçersizdir. Aynı diş kimliğinin farklı hastalarda geçmesi serbesttir.
- Durum hücresi `decayed_label`'a eşitse D'ye, `missing_label`'a eşitse M'ye, `filled_label`'a eşitse F'ye 1 eklenir. Bu üç etiketten hiçbirine eşit olmayan her değer (sağlam diş, örtücü, sürmemiş diş, sayım dışı ya da yazım hatalı etiket) hiçbir sayıya katılmaz ve hata vermez; `sound_label` istenmez. Bu nedenle etiket yazım hataları beceri tarafından yakalanmaz: değer kümesini sınırlamak gerekiyorsa zincirde önce ayrı bir süzme ya da denetim adımı kullanılır.
- Eksik dişin çürük nedeniyle mi başka nedenle mi (ortodonti, travma, sürmeme) eksik olduğu veriden bilinemez: `missing_label` taşıyan her diş M sayılır. Ayrım gerekiyorsa veri bu beceriye gelmeden önce etiketlenir.
- Hem çürük hem dolgulu diş için ayrı etiket yoktur: tek dişe tek durum etiketi düşer; böyle bir kod veride varsa beceriye gelmeden önce üç etiketten birine eşlenmelidir, aksi halde sayım dışı kalır.
- DMFT = D + M + F. Beceri kalıcı/süt dişi ayrımı yapmaz; tabloya süt dişi satırları verilirse onlar da aynı kurala göre sayılır.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş metin dahil her metin kabul) ve çıktıya taşınmaz.

## Hesap ve çıktı

- Hesap tam sayı sayımıdır: kayan nokta, bölme ve yuvarlama yoktur, kesir basamağı 0'dır. Sayılar ondalıksız, başında sıfır olmayan tam sayı metni olarak yazılır (`0`, `2`, `14`). Girdi 65.536 bayt ile sınırlı olduğundan sayılar 32 tam basamak sınırına ulaşamaz; ayrıca denetim gerekmez.
- Çıkış sütunları bu sırayla: `patient_column`, `d_column`, `m_column`, `f_column`, `dmft_column`.
- Hasta başına bir satır; hastalar girdide ilk görüldükleri satır sırasıyla. Hiçbir dişi sayılmayan hasta da `0`, `0`, `0`, `0` ile yazılır.
- Satırsız tablo: beş sütunlu, satırsız sonuç (etiket ve ad kuralları yine doğrulanır).
- Başarı çıktısı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Kapsam dışı: süt dişi dmft/dmfs ayrı hesabı, yüzey sayımı (DMFS), yaş grubu ortalaması, topluluk indeksi, SiC gibi türev indeksler. Grup ortalaması zincirde `table-column-stats` ile, eşik işaretleme `table-threshold-flag` ile yapılır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz.

## Geçersiz durumlar

Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar ve hiçbir satır yazılmaz. Geçersiz olanlar:

- Şemaya uymayan girdi: eksik ya da fazla alan (`sound_label` dahil), `table` nesne değil, `table` içinde `columns`/`rows` dışında alan, ad ya da etiket alanının metin olmaması.
- Ortak tablo kuralı ihlali: sütunsuz başlık, boş ya da yinelenen sütun adı, başlık genişliğinde olmayan satır, metin olmayan hücre.
- Üç girdi sütunundan biri tabloda yok ya da ikisi aynı; üç etiketten biri boş ya da ikisi aynı; beş çıkış adından biri boş ya da ikisi aynı.
- Hasta, diş ya da durum hücresi boş (`""`).
- Aynı hastada aynı diş kimliği birden çok satırda.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (tek harfli etiketler; küçük harf `d` sayılmaz; `not` sütunu denetlenmez).

Girdi:

```json
{"d_column":"D","decayed_label":"D","dmft_column":"DMFT","f_column":"F","filled_label":"F","m_column":"M","missing_label":"M","patient_column":"hasta","status_column":"durum","table":{"columns":["hasta","dis","durum","not"],"rows":[["H-012","16","D","x"],["H-012","11","S",""],["H-012","26","F",""],["H-007","36","M",""],["H-012","46","D",""],["H-007","11","D",""],["H-007","21","d",""],["H-021","11","S",""]]},"tooth_column":"dis"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hasta","D","M","F","DMFT"],"rows":[["H-012","2","0","1","3"],["H-007","1","1","0","2"],["H-021","0","0","0","0"]]}}}
```

Elle yol: H-012 dişleri 16 `D`, 11 `S`, 26 `F`, 46 `D` → D 2, M 0, F 1, DMFT 3. H-007 dişleri 36 `M`, 11 `D`, 21 `d` (etikete birebir eşit değil, sayılmaz) → D 1, M 1, F 0, DMFT 2. H-021 dişi 11 `S` → 0, 0, 0, 0. Diş 11 üç hastada geçer; farklı hastalarda olduğu için yineleme değildir. Sıra ilk görülmeye göre H-012, H-007, H-021.

Örnek 2 (Türkçe etiketler, sütun sırası farklı, diş kimliği birebir).

Girdi:

```json
{"d_column":"d","decayed_label":"çürük","dmft_column":"dmft","f_column":"f","filled_label":"dolgulu","m_column":"m","missing_label":"eksik","patient_column":"hasta","status_column":"durum","table":{"columns":["durum","hasta","dis"],"rows":[["çürük","H-101","3"],["dolgulu","H-101","03"],["Dolgulu","H-101","14"],["eksik","H-102","30"],["eksik","H-102","19"],["sağlam","H-101","19"],["eksik ","H-103","8"]]},"tooth_column":"dis"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hasta","d","m","f","dmft"],"rows":[["H-101","1","0","1","2"],["H-102","0","2","0","2"],["H-103","0","0","0","0"]]}}}
```

Elle yol: H-101: `3` çürük (D 1); `03` dolgulu (F 1; `3` ile aynı diş sayılmaz çünkü metinler farklıdır); `14` `Dolgulu` (büyük harf, sayılmaz); `19` `sağlam` (sayılmaz) → 1, 0, 1, 2. H-102: `30` ve `19` eksik → 0, 2, 0, 2 (diş 19 H-101'de de var; farklı hasta). H-103: `eksik ` sonda boşluklu, `eksik`'e eşit değil → 0, 0, 0, 0.

Örnek 3 (satırsız tablo).

Girdi:

```json
{"d_column":"D","decayed_label":"D","dmft_column":"DMFT","f_column":"F","filled_label":"F","m_column":"M","missing_label":"M","patient_column":"hasta","status_column":"durum","table":{"columns":["hasta","dis","durum"],"rows":[]},"tooth_column":"dis"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hasta","D","M","F","DMFT"],"rows":[]}}}
```

Örnek 4 (geçersiz): Örnek 1 girdisine `["H-012","16","F",""]` satırı eklenirse (H-012'de diş 16 ikinci kez); Örnek 1'de bir durum hücresi `""` olursa; Örnek 1'de `filled_label` `"D"` olursa (etiketler aynı); Örnek 1'de `dmft_column` `"hasta"` olursa (çıkış adları aynı); Örnek 3 girdisine `"sound_label":"S"` eklenirse (fazla alan) çıktı (çıkış 2):

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```

## Zincirde yeri

Tek beceri tek işlev (standart §2, §3): yalnız hasta başına DMF sayımını yapar. Okuma `csv-table-read`, birleştirme `table-join`, sıralama `table-sort-rows`, ortalama `table-column-stats`, eşik `table-threshold-flag`, yazma `table-xlsx-write` ile yapılır; çıktı ortak tablo olduğu için bu becerilere doğrudan girer.
