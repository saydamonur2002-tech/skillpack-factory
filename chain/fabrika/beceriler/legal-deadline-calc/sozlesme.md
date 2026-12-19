# legal-deadline-calc 0.1.0 sözleşmesi

Görev: her satırda başlangıç (tebliğ) tarihi, süre miktarı ve süre biriminden, hafta sonu, istekte verilen tatil günleri ve isteğe bağlı adli tatil kuralıyla sürenin son gününü hesaplar ve son günü ile ham son günden uzatılan gün sayısını iki yeni sütun olarak en sona ekler. Kaynak: 6100 sayılı Hukuk Muhakemeleri Kanunu (HMK) m. 92–93 (sürelerin hesaplanması: başlangıç günü sayılmaz, ay ve yıl sürelerinde karşılık gelen gün, son gün tatile rastlarsa izleyen ilk iş günü) ve m. 102–104 (adli tatil 20 Temmuz–31 Ağustos; adli tatile rastlayan süre tatilin bittiği günden itibaren bir hafta uzatılmış sayılır); kanun metinleri 5846 sayılı FSEK m. 31 gereği serbestçe çoğaltılabilir ve işlenebilir (kamu malı eşdeğeri). Takvim: proleptik Gregoryen takvim. Atıflar bellekten yazılmıştır, doğrulanmadı; metin kopyalanmaz, kod alınmaz, yalnız aşağıdaki kurallar kullanılır.

Girdi: `{"table": ortak tablo, "start_column": ad, "amount_column": ad, "unit_column": ad, "holidays": [tarih metni, ...], "judicial_recess": boolean, "deadline_column": ad, "extension_column": ad}`; yedi alan da zorunludur; başka alan yok.

## Kapsam ve uyarı

- Zincir: hukuk büroları sektöründe 091-02 (Süre hesabı, tebliğden itibaren) uygulaması; önceki adım `csv-table-read`, sonraki `table-xlsx-write`. Beceri ortak tabloyu alır ve ortak tablo verir; yalnız son gün hesabı adımını yapar. Satırları süzme, sıralama, yaklaşan süreleri işaretleme ya da rapor bu becerinin işi değildir (`table-sort-rows`, `table-threshold-flag` gibi becerilerle birleşir).
- Hiçbir çıktı hukuki görüş, avukatlık hizmeti, mahkeme kararı, resmî süre tespiti ya da usul işlemi değildir. Sonuç yalnız bu sözleşmedeki kuralların verilen girdiye mekanik uygulamasıdır. Süre kaçırma riskine karşı her sonucu yetkili kişi (dosyadan sorumlu avukat) kendi kaynaklarıyla denetlemelidir.
- Kapsam dışı: tebliğ tarihinin kendisinin belirlenmesi (ör. elektronik tebligatta tebliğ sayılan gün; başlangıç tarihi hazır verilir), saat ve "çalışma saatinin sonu" (çıktı yalnız gündür), yarım gün tatil (arife), hangi işte adli tatil hükmünün uygulandığı (ör. adli tatilde de görülen işler; kullanıcı `judicial_recess` ile karar verir), diğer usul kanunlarındaki farklı süre ve tatil kuralları (ceza, idari yargı, icra gibi; modellenmez), sürenin durması ya da kesilmesi, mahkemece verilen kesin süre ve süre uzatımı.
- Resmî tatil takvimi beceriye gömülmez: dinî bayramlar ay takvimine bağlıdır ve kural ile hesaplanamaz; ulusal bayramlar da dahil bütün tatil tarihleri istekte `holidays` ile verilir. Sabit tatil yalnız cumartesi ve pazardır.
- Kip (`mode`, `action`) alanı yoktur. `judicial_recess` bağımsız bir görev seçmez; aynı hesabın tek bir kuralını (adli tatil uzatması) açar ya da kapatır (standart §3: aynı dönüşümün belgelenmiş parametresi).

## Girdi kuralları

- `table` ortak tablodur: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON dizgileri; her satır başlık genişliğinde; her hücre JSON dizgisidir (adı geçmeyen sütunlarda da; JSON sayısı ya da `null` hücre INVALID_INPUT).
- `start_column`, `amount_column`, `unit_column`, `deadline_column`, `extension_column` JSON dizgileridir, boş değildir ve en az bir boşluk dışı karakter içerir (bütün karakterleri Python `str.isspace()` anlamında boşluk olan ad geçersizdir). Adlar kırpılmaz; eşleşme birebir ve harf duyarlıdır (`Teblig` ile `teblig` farklı sütundur).
- `start_column`, `amount_column`, `unit_column` tabloda vardır ve üçü birbirinden farklıdır. `deadline_column` ve `extension_column` tabloda yoktur ve birbirinden farklıdır. Ad kuralları satır olmasa da doğrulanır.
- Başlangıç hücresi (`start_column`): tarih metni, tanım aşağıda.
- Miktar hücresi (`amount_column`): pozitif tam sayı metni, desen `^[1-9][0-9]*$` (yalnız ASCII rakam, baştaki sıfır yok). `0`, `010`, `+3`, `-2`, `1.0`, `10 ` (sonda boşluk), boş hücre, tam genişlikli rakam geçersizdir. Ayrıca uzunluk sınırı yoktur: 8 ve daha çok haneli her miktar her birimde 9999-12-31'i aşar ve aşağıdaki aralık kuralıyla zaten geçersizdir.
- Birim hücresi (`unit_column`): tam olarak `gun`, `hafta`, `ay` ya da `yil` (ASCII, küçük harf, birebir). `gün`, `Gun`, `GUN`, `yıl`, `ay ` (sonda boşluk), `g`, boş hücre ve başka her değer geçersizdir; kırpma, harf dönüştürme ya da Unicode normalizasyonu yapılmaz.
- Karar (birim satırda bir sütun): birim istekte tek alan değil, satırda bir sütundur. Gerekçe: bir büronun süre listesinde aynı tabloda farklı birimli süreler bulunur (ör. iki haftalık istinaf süresi ile bir aylık süre yan yana); tek alan olsaydı tablo birimlere göre bölünüp zincir birim sayısı kadar çalıştırılmak zorunda kalırdı. ASCII yazım, CSV'den gelen değerin kodlama ve harf farkıyla sessizce başka birime dönüşmesini önler.
- Tarih metni (başlangıç hücresi ve `holidays` öğeleri): desen `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` (tam eşleşme, satır sonu dahil hiçbir ek karakter yok), takvimde var olan bir gün olmalı (proleptik Gregoryen; `2026-02-29` geçersiz, `2028-02-29` geçerli; `2026-13-01`, `2026-04-31`, `0000-01-01` geçersiz). Aralık `0001-01-01` ile `9999-12-31`. `2026-3-2`, `2026/03/02`, `02.03.2026` geçersizdir.
- `holidays`: JSON dizisi; her öğe tarih metni olan JSON dizgisidir. Boş liste `[]` geçerlidir. Sıra serbesttir (sıralı olması gerekmez). Hafta sonuna denk gelen tatil tarihi geçerlidir (etkisi yoktur). Alan zorunludur: tatil yoksa `[]` yazılır.
- Karar (yinelenen tatil tarihi geçersiz): `holidays` içinde aynı tarih iki kez geçerse bütün girdi INVALID_INPUT'tur. Gerekçe: liste elle derlenir; aynı tarihin iki kez yazılması çoğu kez bir bayram gününün yanlış yazıldığını gösterir (ör. ikinci gün yerine birinci gün tekrar). Sessizce tekilleştirmek eksik kalan tatil gününü gizler ve son günü erkene çekebilir. Tarih deseni katı olduğundan yineleme birebir dizgi eşitliğiyle denetlenir.
- Tatil listesinin hesaplanan yılları kapsayıp kapsamadığı denetlenmez; beceri eksik yıl için uyarmaz. Listede olmayan gün iş günü sayılır. Listenin eksiksiz olması kullanıcının sorumluluğundadır.
- Yarım gün desteği yoktur: arife gibi yarım gün tatiller ya tam gün olarak listeye yazılır ya hiç yazılmaz; beceri ayrım yapmaz.
- `judicial_recess`: JSON boolean (`true` ya da `false`); `"true"`, `1`, `null` geçersizdir. Alan zorunludur, varsayılanı yoktur. Gerekçe: adli tatilin uygulanıp uygulanmayacağı işin türüne bağlıdır; sessiz bir varsayılan, yanlış kipte hesaplanmış sonucu gizler.
- `holidays` ve `judicial_recess` satır olmasa da doğrulanır.
- Adı geçmeyen sütunların hücreleri denetlenmez ve aynen kopyalanır (yine JSON dizgisi olmalıdır). Tablo başlığında yalnız boşluklu bir ad bulunması, istekte geçmedikçe sorun değildir.
- Karar (hesaplayıcı): kurala uymayan tek bir hücre (geçersiz tarih, birim ya da miktar) ya da aralık dışına çıkan tek bir sonuç bütün girdiyi INVALID_INPUT yapar; satır satır hata etiketi yazılmaz, kısmi sonuç yoktur. Gerekçe: bir süre satırının sessizce boş kalması, o dosyada süre kaçırma riskini gizler.

## Hesap

Satır başına, başlangıç tarihi S, miktar n, birim u için:

1. Ham son gün H (başlangıç günü hesaba katılmaz; tatil ve hafta sonu günleri sürenin içinde sayılır; S'nin kendisinin tatil ya da hafta sonu olması hesabı değiştirmez):
   - `gun`: H = S + n gün.
   - `hafta`: H = S + 7·n gün.
   - `ay`: hedef ay = S'nin ayı + n (12'yi aşan kısım yıla taşınır); H = hedef ayda S'nin gün numarasına sayıca karşılık gelen gün; o ayda bu gün yoksa ayın son günü (ör. 31 Ocak + 1 ay = 28 Şubat, artık yılda 29 Şubat; 31 Mart + 1 ay = 30 Nisan).
   - `yil`: H = S'nin yılı + n, aynı ay ve gün; o ayda bu gün yoksa (yalnız 29 Şubat) ayın son günü (29 Şubat + 1 yıl = 28 Şubat; 29 Şubat + 4 yıl artık yıla düşerse 29 Şubat).
   - Ay ve yıl hesabı her zaman S'den bir kerede yapılır, ay ay ilerlenmez (31 Ocak + 2 ay = 31 Mart, 30 Mart değil).
2. Adli tatil (yalnız `judicial_recess` `true` ise): Y = H'nin yılı. Y-07-20 ≤ H ≤ Y-08-31 (iki uç dahil) ise D = Y-09-07 (31 Ağustos'tan itibaren bir hafta); değilse D = H. `false` ise D = H. Sürenin adli tatil içinde başlaması ya da adli tatili kesmesi hesabı değiştirmez; ölçüt yalnız H'dir.
3. Tatil kaydırması: D cumartesi, pazar ya da `holidays` içinde olduğu sürece D bir gün ileri alınır. Sonuç son gün T = D.
4. Uzatma E = T − H (gün, tam sayı, ≥ 0).

- Sıra kararı (önce adli tatil, sonra hafta sonu ve tatil; tek geçiş): adli tatil kuralı H'ye bir kez uygulanır, ardından tatil kaydırması bir kez uygulanır; kaydırma sonucu 20 Temmuz–31 Ağustos arasına düşse bile adli tatil kuralı yeniden uygulanmaz. Gerekçe: (a) adli tatil hükmü "adli tatile rastlayan süre"yi ölçüt alır; süre kendi kuralıyla H'de biter. Ters sıra (önce hafta sonu) 31 Ağustos cumartesiye düşen süreyi 2 Eylül pazartesiye kaydırıp adli tatil dışına çıkarır ve uzatmayı kaybettirir (Örnek 2, DS-20). (b) Tatil kuralı her zaman en son belirlenen son güne uygulanır; 7 Eylül hafta sonu ya da tatilse izleyen ilk iş günü son gündür. (c) H 20 Temmuz'dan önce olup tatil kaydırmasıyla adli tatile giren süre (Örnek 2, DS-23) uzatılmaz; bu seçim daha erken tarihi verir, dolayısıyla süre kaçırma yönünde risk yaratmaz; bu durumun değerlendirilmesi yetkili kişiye aittir.
- Haftanın günü proleptik Gregoryen takvimde hesaplanır (0001-01-01 pazartesidir; denetim değerleri: 2026-03-14 cumartesi, 2024-09-07 cumartesi, 9999-12-31 cuma). Saat dilimi, yerel ayar ya da bugünün tarihi kullanılmaz.
- Aralık: H, D ya da kaydırma sırasında ulaşılan herhangi bir gün 9999-12-31'i aşarsa (yıl 9999'u aşan sonuç) bütün girdi INVALID_INPUT'tur (ör. 9999-12-22 + 10 gün; ya da T 9999-12-31 iken bu gün `holidays` içindeyse).
- Kesinlik: hesap yalnız tam sayı gün aritmetiğidir (kesir yoktur; Decimal ya da Fraction gerekmez); kayan nokta kullanılmaz. Yuvarlama yoktur (`half_up` uygulanacak kesirli değer oluşmaz), kesir basamağı 0'dır.

## Çıktı

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütunlar: girdi tablosunun bütün sütunları aynı sırayla, hücreleri değişmeden; en sona sırasıyla `deadline_column`, `extension_column`.
- `deadline_column` hücresi: T, `YYYY-MM-DD` biçiminde (4 haneli yıl, 2 haneli ay ve gün, baştaki sıfırlarla).
- `extension_column` hücresi: E, baştaki sıfırı olmayan tam sayı metni (`0`, `2`, `49`); işaret yok. Karar: ham son gün H ayrıca yazılmaz; H = T − E ile geri bulunur. Gerekçe: uzatma sütunu, yetkili kişinin hangi satırda kaydırma olduğunu ve ne kadar olduğunu tek bakışta görmesini sağlar; iki sütunun adı istekte verilir ki zincirdeki `table-xlsx-write` sütun adlarını büronun diliyle yazabilsin.
- 32 tam basamak sınırı: E en çok 0001-01-01 ile 9999-12-31 arasındaki gün sayısıdır (7 haneli bir sayı), tarih 10 karakterdir; çıktı ortak ondalık sınırına her zaman sığar. Ondalık metin deseni bu becerinin girdi hücrelerine uygulanmaz (miktar ve tarih kendi desenlerine uyar).
- Satırlar girdi sırasıyla; her girdi satırına bir çıktı satırı. Yinelenen anahtar: aynı dosya kodu ya da aynı satır birden çok kez geçebilir; her satır ayrı hesaplanır, tekilleştirme, birleştirme ya da yinelenme denetimi yoktur.
- Satırsız tablo: yalnız iki sütun adı eklenir, `rows` boş kalır; ad kuralları, `holidays` ve `judicial_recess` yine doğrulanır.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2; kısmi sonuç yazılmaz. Aynı JSON nesnesinde yinelenen anahtar standart §5.2 gereği `INVALID_JSON` olur.
- Belirlenimli: yalnız tam sayı takvim aritmetiği ve dizgi eşleme; kayan nokta, saat, saat dilimi, yerel ayar ve ortam değişkeni kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Dosya kodları (`DS-11` …) ve tatil listeleri uydurmadır; hiçbir gerçek dosyaya, kişiye ya da resmî tatil takvimine karşılık gelmez.

Örnek 1 (`judicial_recess` `false`, tatil listesi sırasız):

Girdi:

```json
{"table":{"columns":["dosya","teblig","sure","birim"],"rows":[["DS-11","2026-03-02","10","gun"],["DS-12","2026-03-04","10","gun"],["DS-13","2026-03-11","10","gun"],["DS-14","2026-03-31","10","gun"],["DS-15","2026-01-31","1","ay"],["DS-16","2028-01-31","1","ay"],["DS-17","2028-02-29","1","yil"],["DS-18","2026-03-02","2","hafta"],["DS-19","2026-07-27","10","gun"],["DS-20","2024-08-21","10","gun"]]},"start_column":"teblig","amount_column":"sure","unit_column":"birim","holidays":["2026-04-10","2026-03-21","2026-03-23"],"judicial_recess":false,"deadline_column":"son_gun","extension_column":"uzatma_gun"}
```

Elle hesap:

1. DS-11, 10 gün sıradan: H = 2026-03-02 + 10 = 2026-03-12 (perşembe, listede yok) → T = 2026-03-12, E = 0.
2. DS-12, son gün cumartesi: H = 2026-03-04 + 10 = 2026-03-14 (cumartesi) → 15 pazar → 16 pazartesi; T = 2026-03-16, E = 2.
3. DS-13, son gün tatil listesinde ve ertesi gün pazar: H = 2026-03-11 + 10 = 2026-03-21 (cumartesi ve listede) → 22 pazar → 23 pazartesi ama listede → 24 salı; T = 2026-03-24, E = 3.
4. DS-14, hafta içi tatil ve ardından hafta sonu: H = 2026-03-31 + 10 = 2026-04-10 (cuma, listede) → 11 cumartesi → 12 pazar → 13 pazartesi; T = 2026-04-13, E = 3.
5. DS-15, 1 ay 31 Ocak'tan (artık olmayan yıl): şubat 2026'da 31 yok → H = 2026-02-28 (cumartesi) → 2026-03-02 pazartesi; T = 2026-03-02, E = 2.
6. DS-16, 1 ay 31 Ocak'tan (artık yıl): H = 2028-02-29 (salı) → T = 2028-02-29, E = 0.
7. DS-17, 1 yıl 29 Şubat'tan: 2029 artık değil → H = 2029-02-28 (çarşamba) → T = 2029-02-28, E = 0.
8. DS-18, 2 hafta: H = 2026-03-02 + 14 = 2026-03-16 (pazartesi) → T = 2026-03-16, E = 0.
9. DS-19, adli tatile düşen, kural kapalı: H = 2026-07-27 + 10 = 2026-08-06 (perşembe) → adli tatil uygulanmaz → T = 2026-08-06, E = 0.
10. DS-20, adli tatile düşen, kural kapalı: H = 2024-08-21 + 10 = 2024-08-31 (cumartesi) → 1 Eylül pazar → 2 Eylül pazartesi; T = 2024-09-02, E = 2.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["dosya","teblig","sure","birim","son_gun","uzatma_gun"],"rows":[["DS-11","2026-03-02","10","gun","2026-03-12","0"],["DS-12","2026-03-04","10","gun","2026-03-16","2"],["DS-13","2026-03-11","10","gun","2026-03-24","3"],["DS-14","2026-03-31","10","gun","2026-04-13","3"],["DS-15","2026-01-31","1","ay","2026-03-02","2"],["DS-16","2028-01-31","1","ay","2028-02-29","0"],["DS-17","2028-02-29","1","yil","2029-02-28","0"],["DS-18","2026-03-02","2","hafta","2026-03-16","0"],["DS-19","2026-07-27","10","gun","2026-08-06","0"],["DS-20","2024-08-21","10","gun","2024-09-02","2"]]}}}
```

Örnek 2 (`judicial_recess` `true`, boş tatil listesi):

Girdi:

```json
{"table":{"columns":["dosya","teblig","sure","birim"],"rows":[["DS-19","2026-07-27","10","gun"],["DS-20","2024-08-21","10","gun"],["DS-22","2026-07-10","10","gun"],["DS-23","2026-07-08","10","gun"],["DS-24","2026-08-22","10","gun"],["DS-25","2026-06-30","2","ay"],["DS-11","2026-03-02","10","gun"]]},"start_column":"teblig","amount_column":"sure","unit_column":"birim","holidays":[],"judicial_recess":true,"deadline_column":"son_gun","extension_column":"uzatma_gun"}
```

Elle hesap:

1. DS-19, adli tatile düşen, kural açık: H = 2026-08-06, 20 Temmuz–31 Ağustos içinde → D = 2026-09-07 (pazartesi) → T = 2026-09-07; E = 25 (ağustosun kalan günleri) + 7 = 32.
2. DS-20, adli tatil ile hafta sonunun etkileşimi ve 7 Eylül'ün hafta sonuna denk geldiği yıl: H = 2024-08-31 (cumartesi), adli tatil içinde → önce adli tatil: D = 2024-09-07 (cumartesi) → sonra hafta sonu: 8 pazar → 9 pazartesi; T = 2024-09-09, E = 9. Ters sıra uygulansaydı (önce hafta sonu) H 2024-09-02 pazartesiye kayar, adli tatil dışına çıkar ve sonuç 2024-09-02 olurdu; bu sözleşme bunu yasaklar.
3. DS-22, adli tatilin ilk günü (alt uç dahil): H = 2026-07-10 + 10 = 2026-07-20 → D = 2026-09-07 → T = 2026-09-07, E = 49.
4. DS-23, tek geçiş: H = 2026-07-08 + 10 = 2026-07-18 (cumartesi), 20 Temmuz'dan önce → adli tatil uygulanmaz → hafta sonu: 19 pazar → 20 pazartesi; T = 2026-07-20, E = 2. 20 Temmuz adli tatil içinde olsa da kural yeniden uygulanmaz.
5. DS-24, adli tatilin hemen dışı: H = 2026-08-22 + 10 = 2026-09-01 (salı) → T = 2026-09-01, E = 0.
6. DS-25, ay birimiyle adli tatile ve hafta sonuna düşen: H = 2026-06-30 + 2 ay = 2026-08-30 (pazar), adli tatil içinde → D = 2026-09-07 (pazartesi) → T = 2026-09-07, E = 8.
7. DS-11, adli tatil dışı satır kural açıkken değişmez: T = 2026-03-12, E = 0.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["dosya","teblig","sure","birim","son_gun","uzatma_gun"],"rows":[["DS-19","2026-07-27","10","gun","2026-09-07","32"],["DS-20","2024-08-21","10","gun","2024-09-09","9"],["DS-22","2026-07-10","10","gun","2026-09-07","49"],["DS-23","2026-07-08","10","gun","2026-07-20","2"],["DS-24","2026-08-22","10","gun","2026-09-01","0"],["DS-25","2026-06-30","2","ay","2026-09-07","8"],["DS-11","2026-03-02","10","gun","2026-03-12","0"]]}}}
```

Örnek 3 (üst aralık sınırı):

Girdi:

```json
{"table":{"columns":["dosya","teblig","sure","birim"],"rows":[["DS-31","9999-12-21","10","gun"],["DS-32","9999-11-30","1","ay"]]},"start_column":"teblig","amount_column":"sure","unit_column":"birim","holidays":[],"judicial_recess":true,"deadline_column":"son_gun","extension_column":"uzatma_gun"}
```

Elle hesap: DS-31: H = 9999-12-31 (cuma) → T = 9999-12-31, E = 0 (son geçerli gün). DS-32: aralık 9999'da 30 var → H = 9999-12-30 (perşembe) → T = 9999-12-30, E = 0.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["dosya","teblig","sure","birim","son_gun","uzatma_gun"],"rows":[["DS-31","9999-12-21","10","gun","9999-12-31","0"],["DS-32","9999-11-30","1","ay","9999-12-30","0"]]}}}
```

Örnek 4 (satırsız tablo):

Girdi:

```json
{"table":{"columns":["dosya","teblig","sure","birim"],"rows":[]},"start_column":"teblig","amount_column":"sure","unit_column":"birim","holidays":[],"judicial_recess":false,"deadline_column":"son_gun","extension_column":"uzatma_gun"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["dosya","teblig","sure","birim","son_gun","uzatma_gun"],"rows":[]}}}
```

Örnek 5 (geçersiz istek; hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2):

- Örnek 3'te DS-31 başlangıcı `9999-12-22` (H = 10000-01-01, yıl 9999'u aşar) ya da `holidays` `["9999-12-31"]` (kaydırma 9999-12-31'i aşar) ya da DS-32 başlangıcı `9999-12-01` (1 ay → 10000-01-01).
- Miktar hücresi `0`, `010`, `+3`, `1.0` ya da boş.
- Birim hücresi `gün`, `Gun`, `yıl`, `ay ` ya da `ay_`.
- Başlangıç hücresi `2026-02-29`, `2026-04-31`, `2026-3-2` ya da `02.03.2026`.
- `holidays` `["2026-03-21","2026-03-21"]` (yinelenen tarih; satırsız tabloda da), `["2026-13-01"]`, `[20260321]` (dizgi değil) ya da alan yok.
- `judicial_recess` `"true"`, `1` ya da alan yok.
- `start_column` `"Teblig"` ama tablodaki ad `"teblig"` (harf duyarlı); `amount_column` ile `unit_column` aynı ad; `deadline_column` `"dosya"` (tabloda var); `deadline_column` ile `extension_column` aynı ad; `extension_column` `" "` (yalnız boşluk).
- Bir hücre JSON dizgisi değil (ör. `["DS-11","2026-03-02",10,"gun"]`) ya da satır başlık genişliğinde değil.
- Fazladan alan (ör. `"mode"`).
