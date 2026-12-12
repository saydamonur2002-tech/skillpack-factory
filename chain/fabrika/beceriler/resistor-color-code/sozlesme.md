# resistor-color-code 0.1.0 sözleşmesi

Görev: her satırda 4, 5 ya da 6 bantlı direnç renk kodunu ohm değerine, toleransa (%) ve 6 bantta sıcaklık katsayısına (ppm/K) çevirir ve bu üç değeri üç yeni sütun olarak en sona ekler. Kaynak: renk → rakam, çarpan ve tolerans eşlemesi, ABD Savunma Bakanlığı belgesi MIL-STD-1285 (Marking of Electrical and Electronic Parts; ABD hükümeti belgesi, kamu malı) ile yayımlanan ve IEC 60062 kod düzeniyle aynı olan direnç renk kodudur; turuncu, sarı ve gri tolerans renkleri ile sıcaklık katsayısı renkleri IEC 60062:2016 düzeninin yaygın olarak yayımlanmış eşlemesidir. Telifli standart metninden tablo kopyalanmamıştır; renk → değer eşlemesi aşağıda bu sözleşmenin kendi normatif tablosu olarak yazılmıştır ve kaynaklar arasındaki farklarda (ör. gri toleransın eski tablolarda %0.05 yazılması) yalnız bu tablo geçerlidir.

Girdi: `{"table": ortak tablo, "bands_column": ad, "ohms_column": ad, "tolerance_column": ad, "tempco_column": ad}`; beş alanın hepsi zorunlu, başka alan yok. `bands_column` tabloda vardır. `ohms_column`, `tolerance_column`, `tempco_column` birbirinden farklıdır ve üçü de girdi tablosunda yoktur.

## Anlam ve kapsam

- Bir satır = bir direnç. `bands_column` hücresi bantların renk adlarını okuma sırasıyla, tek `-` (tire) ile ayrılmış olarak taşır: `yellow-violet-red-gold`. 1. parça her zaman 1. banttır (ilk anlamlı rakam); ters okuma denenmez, yön tahmini yapılmaz.
- Kapsam dışı: 3 bantlı gösterim (toleranssız direnç 4. bant `none` yazılarak verilir), tek siyah bantlı sıfır ohm direnç, pembe (×0.001) gibi tabloda olmayan renkler, kondansatör/bobin renk kodları, değerin E serisine uygunluk denetimi, tolerans sınırlarının (min/maks ohm) hesabı (sonraki adım `table-column-multiply` vb.).

## Renk adları

- Sabit küme, İngilizce, küçük harf: `black`, `brown`, `red`, `orange`, `yellow`, `green`, `blue`, `violet`, `grey`, `gray`, `white`, `gold`, `silver`, `none`. `grey` ile `gray` aynı renktir (gri); başka eş ad yoktur (`purple`, `pink` geçersiz).
- Karşılaştırma birebir dizgi eşitliğidir: kırpma ve harf dönüştürme yapılmaz. Büyük harf (`Brown`, `BROWN`), baştaki/sondaki ya da tire çevresindeki boşluk (`brown - black`), tire dışında ayraç (`brown black red gold`, `brown,black,…`), boş parça (`brown--red-gold`, baştaki ya da sondaki tire), boş hücre (`""`) ve yalnız boşluklu hücre geçersizdir.

## Renk tablosu (normatif)

| Renk | Rakam | Çarpan | Tolerans (%) | Sıcaklık katsayısı (ppm/K) |
| --- | --- | --- | --- | --- |
| black | 0 | 1 | — | 250 |
| brown | 1 | 10 | 1 | 100 |
| red | 2 | 100 | 2 | 50 |
| orange | 3 | 1000 | 0.05 | 15 |
| yellow | 4 | 10000 | 0.02 | 25 |
| green | 5 | 100000 | 0.5 | 20 |
| blue | 6 | 1000000 | 0.25 | 10 |
| violet | 7 | 10000000 | 0.1 | 5 |
| grey / gray | 8 | 100000000 | 0.01 | 1 |
| white | 9 | 1000000000 | — | — |
| gold | — | 0.1 | 5 | — |
| silver | — | 0.01 | 10 | — |
| none | — | — | 20 | — |

"—": o renk o konumda geçersizdir.

## Bant düzeni ve geçersiz konumlar

| Bant sayısı | Bantlar sırasıyla |
| --- | --- |
| 4 | rakam 1, rakam 2, çarpan, tolerans |
| 5 | rakam 1, rakam 2, rakam 3, çarpan, tolerans |
| 6 | rakam 1, rakam 2, rakam 3, çarpan, tolerans, sıcaklık katsayısı |

- Bant sayısı 4, 5 ya da 6 değilse (ör. 3 bant `brown-black-red`, 7 bant) satır geçersizdir.
- Rakam bantlarında yalnız rakamı olan renkler (`black`…`white`) geçerlidir; `gold`, `silver`, `none` rakam bandında geçersizdir (ör. ilk bantta `gold`: `gold-black-red-gold`).
- 1. bant `black` olamaz (öndeki sıfır; `black-brown-red-gold` geçersiz). 2. ve 3. rakam bandında `black` geçerlidir.
- Çarpan bandında `none` geçersizdir; diğer bütün renkler geçerlidir.
- Tolerans bandında `black` ve `white` geçersizdir; `none` geçerlidir ve %20 demektir (4, 5 ve 6 bantta aynı).
- Sıcaklık katsayısı bandında `white`, `gold`, `silver`, `none` geçersizdir.

## Hesap (satır başına, kesin ondalık; kayan nokta yok, yuvarlama yok)

- Anlamlı sayı N, rakam bantlarının rakamlarının yan yana yazılmasıdır (4 bantta 2 hane, 5 ve 6 bantta 3 hane; `brown-black-black` → 100, `green-blue-black` → 560).
- Direnç (ohm) = N × çarpan, kesin (Decimal ya da Fraction). Sonuç her zaman kesindir ve en çok 2 kesir basamaklıdır; yuvarlama gerekmez.
- Değer aralığı: en küçük 10 × 0.01 = `0.1`, en büyük 999 × 1000000000 = `999000000000` (12 tam basamak). Hiçbir geçerli girdi 32 tam ya da 8 kesir basamağı sınırına ulaşmaz; bu becerinin bu sınırdan doğan ayrı bir hatası yoktur.
- Tolerans ve sıcaklık katsayısı tablodan doğrudan okunur.

## Yazım

- Üç çıkış değeri de en kısa ondalık biçimde yazılır: sondaki kesir sıfırları ve boş kalan nokta atılır (`1.0`→`1`, `4.70`→`4.7`), üs gösterimi, binlik ayırıcı, işaret, birim ya da önek yoktur. Ohm `4700` yazılır (`4.7k`, `4K7` değil); tolerans `5`, `0.25`, `20` (`%` ve `±` yazılmaz); sıcaklık katsayısı tam sayı metnidir (`50`).
- 4 ve 5 bantlı satırda `tempco_column` hücresi boş dizgidir (`""`).

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından sırasıyla `ohms_column`, `tolerance_column`, `tempco_column`. Satır sayısı ve sırası değişmez. Satırlar bağımsızdır; aynı kodun birden çok satırda geçmesi sorun değildir, tekilleştirme ya da birleştirme yapılmaz (bu becerinin anahtar sütunu yoktur).
- Satırsız tablo: yalnız üç sütun adı eklenir, `rows` boş kalır.

## Ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerlidir ve olduğu gibi eşlenir (çıkış sütun adları dahil). Girdideki dört ad alanı da boş olmayan JSON metnidir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- `bands_column` sütununda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (4, 5 ve 6 bant; `none`, `gold`, `silver`, `grey`/`gray`):

Girdi: `{"table":{"columns":["ref","bands"],"rows":[["R1","yellow-violet-red-gold"],["R2","brown-black-black-brown-brown"],["R3","orange-orange-white-silver-violet-red"],["R4","brown-black-gold-none"],["R5","white-white-white-white-grey-gray"]]},"bands_column":"bands","ohms_column":"ohm","tolerance_column":"tol_pct","tempco_column":"tc_ppm"}`

Hesap: R1: 47 × 100 = 4700; gold → 5; 4 bant → tc boş. R2: 100 × 10 = 1000; brown → 1. R3: 339 × 0.01 = 3.39; violet → 0.1; red → 50. R4: 10 × 0.1 = 1.0 → `1`; none → 20. R5: 999 × 1000000000 = 999000000000 (en büyük değer); grey → 0.01; gray → 1.

Çıktı: `{"ok":true,"result":{"table":{"columns":["ref","bands","ohm","tol_pct","tc_ppm"],"rows":[["R1","yellow-violet-red-gold","4700","5",""],["R2","brown-black-black-brown-brown","1000","1",""],["R3","orange-orange-white-silver-violet-red","3.39","0.1","50"],["R4","brown-black-gold-none","1","20",""],["R5","white-white-white-white-grey-gray","999000000000","0.01","1"]]}}}`

Örnek 2 (yinelenen kod, adı geçmeyen sütunda boş hücre, en küçük değer):

Girdi: `{"table":{"columns":["not","kod"],"rows":[["","green-blue-black-black-orange"],["x","brown-black-silver-silver"],["","green-blue-black-black-orange"]]},"bands_column":"kod","ohms_column":"R","tolerance_column":"T","tempco_column":"TC"}`

Hesap: 1. ve 3. satır: 560 × 1 = 560; orange → 0.05. 2. satır: 10 × 0.01 = 0.10 → `0.1` (en küçük değer); silver → 10.

Çıktı: `{"ok":true,"result":{"table":{"columns":["not","kod","R","T","TC"],"rows":[["","green-blue-black-black-orange","560","0.05",""],["x","brown-black-silver-silver","0.1","10",""],["","green-blue-black-black-orange","560","0.05",""]]}}}`

Örnek 3 (geçersiz): Örnek 1'de herhangi bir `bands` hücresi `gold-black-red-gold` (ilk bantta gold), `black-brown-red-gold` (ilk rakam 0), `brown-black-red` (3 bant), `Brown-black-red-gold` (büyük harf), `brown-black-red-black` (tolerans black), `brown-black-none-gold` (çarpan none), `brown-black-black-red-brown-white` (sıcaklık katsayısı white), `brown-black-red-gold ` (sondaki boşluk) ya da `""` ise; ya da `ohms_column` `"bands"` (tabloda var) veya `tempco_column` `tolerance_column` ile aynıysa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
