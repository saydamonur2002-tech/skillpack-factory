# utm-parse 0.1.0 sözleşmesi

Görev: her satırda URL sütununun sorgu kısmından `utm_source`, `utm_medium` ve `utm_campaign` değerlerini ayırır ve üç yeni sütun olarak en sona ekler. Kaynak: URI genel sözdizimi (RFC 3986, kamuya açık IETF belgesi: sorgu `?` ile başlar, parça `#` ile başlar, yüzde kodlama `%` ve iki onaltılık basamaktır), `application/x-www-form-urlencoded` ayrıştırması (WHATWG URL Standard, kamuya açık: `&` ile bölme, ilk `=` ile ad/değer ayırma, `+` boşluktur) ve UTF-8 (RFC 3629, kamuya açık). UTM parametre adları yaygın kampanya izleme kuralıdır (standart kuruluşu yoktur). Tanımlar burada kendi sözlerimizle yazılmıştır; belge metni ya da kod kopyalanmamıştır.

Girdi: `{"table": ortak tablo, "url_column": ad, "source_column": ad, "medium_column": ad, "campaign_column": ad, "missing_label": metin}`; altı alanın hepsi zorunludur; başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`, çıkış 0.

- Zincir yeri: 095-07'de `csv-table-read` → bu beceri → `table-group-count` → `table-xlsx-write`. Tek adım: `utm_term`, `utm_content` ve başka parametreler, alan adı ya da yol ayrıştırma, değerleri küçük harfe çevirme ya da eşleme (normalleştirme) kapsam dışıdır.
- URL'ye ağ erişimi yoktur; hücre yalnız metin olarak işlenir. URL'nin geçerli bir adres olup olmadığı (şema, alan adı) denetlenmez.

## Tablo ve hücreler

- Ortak tablo `{"columns": [...], "rows": [[...], ...]}`, yalnız bu iki alan; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinler; her satır başlık genişliğinde; her hücre JSON metnidir (sayı, `null`, mantıksal değer, dizi ya da nesne olan hücre hangi sütunda olursa olsun geçersizdir).
- Adlar: birebir dizgi eşitliği; harf duyarlı (`URL` ≠ `url`), kırpma yok; yalnız boşluktan oluşan ad (`" "`) boş sayılmaz ve geçerli bir addır; boş ad (`""`) geçersizdir.
- `url_column` tabloda vardır. `source_column`, `medium_column`, `campaign_column` boş olmayan, birbirinden farklı ve tabloda bulunmayan adlardır (tabloda var olan adla ya da birbiriyle çakışma geçersizdir; satır olmasa da denetlenir). Adı geçmeyen sütunlar denetlenmez ve olduğu gibi kopyalanır.
- `missing_label`: boş olmayan metin; hücreye birebir yazılır. Gerçek bir parametre değeri eksik etiketiyle aynı olabilir; beceri ikisini ayırt etmez.
- URL hücresi herhangi bir metindir; boş hücre (`""`) geçerlidir ve sorgusuz sayılır. Kırpma yapılmaz.

## Ayrıştırma

1. Parça ayırma: hücredeki ilk `#` ve sonrası atılır (yoksa hücrenin tamamı kalır). Parça içindeki hiçbir şey okunmaz; `#` ilk `?`'ten önce geliyorsa sorgu yoktur (`https://example.com/#bolum?utm_source=arama` → sorgu yok).
2. Sorgu: kalan metinde ilk `?`'ten sonraki her şeydir (ilk `?` ile `#` arası). `?` yoksa sorgu yoktur ve üç sütuna da `missing_label` yazılır. Sorgu içindeki sonraki `?` karakterleri sıradan karakterdir.
3. Bölme: sorgu yalnız `&` ile bölünür (`;` ayırıcı değildir). Boş parçalar (`&&`, baştaki ya da sondaki `&`) atlanır. Her parça ilk `=` ile ad ve değere ayrılır; `=` yoksa parçanın tamamı ad, değer boştur; değerdeki sonraki `=` karakterleri değere aittir (`utm_campaign=a=b` → `a=b`).
4. Çözme (ad ve değer için aynı): önce her `+` boşluğa (U+0020) çevrilir, sonra yüzde kodlama çözülür. Metin UTF-8 baytlarına çevrilir; `%` ardından iki onaltılık basamak (`0-9`, `A-F`, `a-f`; harf büyüklüğü önemsiz) bir bayttır; sonuç bayt dizisi katı UTF-8 olarak çözülür. `%2B` → `+` (çözme sonrası `+` artık boşluğa çevrilmez). Çözülen değer olduğu gibi yazılır: harf büyüklüğü korunur, kırpma yok.
5. Bozuk kodlama: `%` ardından iki onaltılık basamak gelmemesi (`%`, `%4`, `%G1`) ya da çözülen baytların geçerli katı UTF-8 olmaması (yarım dizi `%C4`, aşırı uzun kodlama, vekil kod noktası) çözülen bir metinde görülürse bütün girdi geçersizdir (INVALID_INPUT; değiştirme karakteri U+FFFD kullanılmaz). Çözülen metinler: sorgudaki her parçanın adı ve aşağıdaki kurala göre seçilen üç parametrenin değeri. Diğer parametrelerin değerleri çözülmez ve denetlenmez; parça (`#` sonrası) ve yol denetlenmez.
6. Eşleme: çözülmüş ad birebir `utm_source`, `utm_medium` ya da `utm_campaign` ise o parametredir. Adlar harf duyarlıdır (`UTM_Source`, `Utm_medium` tanınmaz; o parametre eksik sayılır); kırpma yok (`utm_source+` çözülünce `utm_source ` olur ve tanınmaz); `utm%5Fsource` çözülünce `utm_source` olur ve tanınır.
7. Yinelenen anahtar: aynı parametre birden çok geçerse soldan ilk geçişin değeri kullanılır; sonraki geçişlerin değerleri çözülmez ve yok sayılır. İlk geçişin değeri boşsa parametre eksik sayılır (sonraki dolu geçişe bakılmaz).
8. Eksik: parametre yoksa ya da çözülmüş değeri boş dizgiyse (`utm_medium=`, `utm_medium`) hücreye `missing_label` yazılır; böylece sonraki `table-group-count` boş anahtar görmez. Yalnız boşluktan oluşan değer (`utm_medium=+` → `" "`) boş sayılmaz ve olduğu gibi yazılır.
- Parametre sırası önemsizdir.

## Çıkış

- Sütun sırası: girdi sütunları aynen, sonra `source_column`, `medium_column`, `campaign_column`. Satır sırası ve diğer hücreler değişmez.
- Satırsız tablo: yalnız üç sütun adı eklenir (`rows` boş).
- Belirlenimlilik: yalnız metin işlenir; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Kapsam notu: ayrılan değerler kampanya kodlarıdır; doğrulanmış kanal sınıflandırması değildir. Hiçbir çıktı reklam bütçesi kararı, istatistik danışmanlığı, denetlenmiş kampanya raporu ya da yatırım tavsiyesi değildir.
- Yinelenen JSON anahtarı bu sözleşmenin konusu değildir: ortak çağrı katmanında bozuk JSON olarak reddedilir; beceri ona dayanan bir davranış tanımlamaz.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (altı durum; eksik etiket `(yok)`). Satır 1: üç parametre tam → `arama`, `cpc`, `KMP-7`. Satır 2: `utm_medium` yok → `eposta`, `(yok)`, `KMP-8`. Satır 3: `k%C4%B1%C5%9F+indirimi`: `+` → boşluk, `%C4%B1` → ı, `%C5%9F` → ş → `kış indirimi`; `utm_medium=` boş → `(yok)`. Satır 4: `#` sonrası atılır, `utm_medium` parçadadır ve okunmaz → `sosyal`, `(yok)`, `(yok)`. Satır 5: sorgu yok → üçü `(yok)`. Satır 6: sıraları karışık, araya başka parametre girmiş → `video`, `banner`, `KMP-9`.

```json
{"table":{"columns":["url","tarih"],"rows":[["https://example.com/urun?utm_source=arama&utm_medium=cpc&utm_campaign=KMP-7","2026-11-02"],["https://example.com/?utm_source=eposta&utm_campaign=KMP-8","2026-11-02"],["https://example.org/kampanya?utm_source=arama&utm_medium=&utm_campaign=k%C4%B1%C5%9F+indirimi","2026-11-03"],["https://example.org/a?utm_source=sosyal#utm_medium=gizli","2026-11-03"],["https://example.com/hakkinda","2026-11-04"],["https://example.com/?utm_campaign=KMP-9&x=1&utm_medium=banner&utm_source=video","2026-11-04"]]},"url_column":"url","source_column":"kaynak","medium_column":"ortam","campaign_column":"kampanya","missing_label":"(yok)"}
```
```json
{"ok":true,"result":{"table":{"columns":["url","tarih","kaynak","ortam","kampanya"],"rows":[["https://example.com/urun?utm_source=arama&utm_medium=cpc&utm_campaign=KMP-7","2026-11-02","arama","cpc","KMP-7"],["https://example.com/?utm_source=eposta&utm_campaign=KMP-8","2026-11-02","eposta","(yok)","KMP-8"],["https://example.org/kampanya?utm_source=arama&utm_medium=&utm_campaign=k%C4%B1%C5%9F+indirimi","2026-11-03","arama","(yok)","kış indirimi"],["https://example.org/a?utm_source=sosyal#utm_medium=gizli","2026-11-03","sosyal","(yok)","(yok)"],["https://example.com/hakkinda","2026-11-04","(yok)","(yok)","(yok)"],["https://example.com/?utm_campaign=KMP-9&x=1&utm_medium=banner&utm_source=video","2026-11-04","video","banner","KMP-9"]]}}}
```

Örnek 2 (harf duyarlı ad, yinelenen anahtar, `%2B`, `#` sorgudan önce, boş hücre; eksik etiket `-`). Satır 1: `UTM_SOURCE` tanınmaz → kaynak `-`; `utm_medium` iki kez: ilk değer `eposta` kullanılır; `utm_campaign=A%2BB` → `A+B`. Satır 2: `#` ilk `?`'ten önce → sorgu yok → üçü `-`. Satır 3: boş hücre → üçü `-`. Satır 4: `utm%5Fsource` → `utm_source` tanınır; `utm_source` ikinci geçişi yok sayılır; çözülmeyen `x=%ZZ` başka bir parametrenin değeri olduğu için denetlenmez → `arama`, `-`, `KMP-7`.

```json
{"table":{"columns":["url"],"rows":[["https://example.com/?UTM_SOURCE=arama&utm_medium=eposta&utm_medium=sosyal&utm_campaign=A%2BB"],["https://example.com/#bolum?utm_source=arama"],[""],["https://example.org/?utm%5Fsource=arama&utm_source=video&x=%ZZ&utm_campaign=KMP-7"]]},"url_column":"url","source_column":"kaynak","medium_column":"ortam","campaign_column":"kampanya","missing_label":"-"}
```
```json
{"ok":true,"result":{"table":{"columns":["url","kaynak","ortam","kampanya"],"rows":[["https://example.com/?UTM_SOURCE=arama&utm_medium=eposta&utm_medium=sosyal&utm_campaign=A%2BB","-","eposta","A+B"],["https://example.com/#bolum?utm_source=arama","-","-","-"],["","-","-","-"],["https://example.org/?utm%5Fsource=arama&utm_source=video&x=%ZZ&utm_campaign=KMP-7","arama","-","KMP-7"]]}}}
```

Geçersiz örnekler: `utm_source=ara%ZZma` (bozuk yüzde dizisi seçilen değerde); `utm_campaign=k%C4` (yarım UTF-8 dizisi); `utm_campaign=%C0%AF` (aşırı uzun kodlama); `bo%zuk=1` (bozuk kodlama bir parametre adında); `source_column` tabloda zaten var; `medium_column` ile `campaign_column` aynı; `missing_label` `""`; `url_column` tabloda yok; URL hücresi JSON sayısı ya da `null`; fazladan bir alan.
