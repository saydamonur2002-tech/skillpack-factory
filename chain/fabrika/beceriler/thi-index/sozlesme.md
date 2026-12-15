# thi-index 0.1.0 sözleşmesi

Görev: her satırda hava (kuru termometre) sıcaklığı T (°C) ve bağıl nem RH'den (%) sıcaklık-nem indeksini THI = (1.8·T + 32) − (0.55 − 0.0055·RH) × (1.8·T − 26) ile hesaplar ve tek sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: hayvan ısı stresi için yaygın kullanılan genel THI denklemi; ABD Ulusal Araştırma Konseyi'nin (NRC) 1971 tarihli "A Guide to Environmental Research on Animals" yayınıyla yaygınlaşmıştır. Denklemin °F biçimi THI = Tf − (0.55 − 0.55·RH/100) × (Tf − 58) (Tf = kuru termometre sıcaklığı, °F) ABD Ulusal Hava Durumu Servisi'nin (NOAA NWS) "Livestock Weather Safety Index" uygulamasında ve USDA yayınlarında kullanılır (ABD hükümeti belgeleri, kamu malı). Bu sözleşmedeki °C girdili biçim onunla cebirsel olarak aynıdır: Tf = 1.8·T + 32 konunca Tf − 58 = 1.8·T − 26 ve 0.55·RH/100 = 0.0055·RH olur. Yalnız denklem alınmıştır; ısı stresi sınıf sınırları, tür/ırk eşik tabloları kopyalanmamış, uygulama bağlamındaki depolardan (ör. Priyankit07/Heat-stress-index) kod alınmamıştır. Bu oturumda ağ olmadığı için kamu malı belgelerdeki sayfa/yer doğrulanamadı; bağlayıcı olan bu sözleşmedeki denklemdir.

Girdi: `{"table": ortak tablo, "temperature_column": ad, "humidity_column": ad, "decimals": 0–8 tam sayı}`; dört alanın hepsi zorunludur; başka alan yok; iki sütun adı birbirinden farklıdır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir satırın T ve RH değerlerinden tek THI değeri.
- Sınıflama (stres yok / hafif / orta / ağır gibi) beceriye girmez ve hiçbir eşik gömülü değildir; zincirde table-threshold-flag ya da table-bucketize ile yapılır.
- Kapsam dışı: yaş termometre sıcaklığına dayalı THI türleri (kanatlılar için kuru ve yaş termometre sıcaklıklarının ağırlıklı toplamı biçimindeki indeksler dahil), çiy noktasına dayalı THI, rüzgâr ve güneş radyasyonu düzeltmeli indeksler, insan konforu için ısı indeksi (heat index), günlük/saatlik ortalama alma ve ısı stresi süresi hesabı. Bunlar ayrı becerilerin ya da zincir adımlarının işidir.

## Birimler (bağlayıcı)

- T: °C (kuru termometre hava sıcaklığı). °F verilirse sonuç yanlış çıkar; beceri birim dönüşümü yapmaz ve birimi sezemez.
- RH: yüzde birimi, 0–100 arası sayı (`65` = %65). Kesir olarak yazılmış nem (`0.65`) %0.65 olarak okunur, %65 olarak değil; beceri bunu sezmez.
- THI: birimsiz indekstir (değeri °F ölçeğine yakındır).

## Girdi değerleri

- T (`temperature_column`): ondalık metin, −60 ≤ T ≤ 60 (iki uç dahil).
- RH (`humidity_column`): ondalık metin, 0 ≤ RH ≤ 100 (iki uç dahil; `100.0` geçerlidir, `100.01` geçersiz).
- `-0` sıfırdır ve geçerlidir (T `-0` = 0 °C; RH `-0` = %0).
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap (bağlayıcıdır)

- Kayan nokta YASAKTIR. Girdi metinleri ve sabitler (`1.8`, `32`, `0.55`, `0.0055`, `26`) kesin kesre (Python `fractions.Fraction` ya da eşdeğeri; çevirme yuvarlamaz) çevrilir ve THI = (1.8·T + 32) − (0.55 − 0.0055·RH) × (1.8·T − 26) kesin hesaplanır. Kesin hesap olduğundan işlem sırası sonucu değiştirmez; ara yuvarlama yoktur.
- Kesin THI, `decimals` kesir basamağına `half_up` ile yuvarlanır: tam yarıda sıfırdan uzağa, eksi değerlerde de mutlak değerce yukarı (`71.88025`, `decimals` 4 → `71.8803`; `-13.05`, `decimals` 1 → `-13.1`).
- Yazım: her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz; `68` → `decimals` 2 ile `68.00`). Soğuk havada THI eksi olabilir ve başında `-` ile yazılır; yuvarlanınca sıfır kalan değer `0`, `0.00` gibi yazılır, `-0` yazılmaz.
- Sınır: verilen aralıklarda THI −76 ile 140 arasındadır (T = −60, RH = 100 → −76; T = 60, RH = 100 → 140); 32 tam basamak sınırı aşılamaz. Yine de yazılacak değer 32 tam basamağı aşarsa girdi geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`30.0` yine `30.0`), ardından sabit adlı `thi` sütunu. Satır sayısı ve sırası değişmez.
- `thi` girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `THI` farklı addır ve sorun değildir).
- Satırlar bağımsızdır: aynı zaman damgası ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; zaman/anahtar sütunu denetlenmez, teklik denetimi yoktur.
- Satırsız tablo: yalnız `thi` adı eklenir, `rows` boş kalır. `decimals`, adı geçen sütunların varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`T` ile `t` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Adı geçen iki sütun tabloda vardır ve birbirinden farklıdır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 30"`), `+30`, `.5`, `30.`, `30,5`, `1e1`, `NaN`, `%65` desene uymaz ve geçersizdir; eksik ölçüme varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin kesir hesabı; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (`decimals` 2):

Girdi: `{"table":{"columns":["zaman","T","RH"],"rows":[["12:00","30","60"],["13:00","35","80"],["06:00","20","100"],["03:00","-10","50"],["14:00","40","0"],["07:00","14.4444","0"]]},"temperature_column":"T","humidity_column":"RH","decimals":2}`

Hesap:
- 30/60: 1.8·30 + 32 = 86; 0.55 − 0.0055·60 = 0.22; 1.8·30 − 26 = 28; 0.22 × 28 = 6.16; THI = 86 − 6.16 = 79.84 → `79.84`.
- 35/80: 95 − (0.55 − 0.44) × 37 = 95 − 4.07 = 90.93 → `90.93`.
- 20/100: 68 − (0.55 − 0.55) × 10 = 68 → `68.00`.
- −10/50: 14 − (0.55 − 0.275) × (−44) = 14 + 12.1 = 26.1 → `26.10`.
- 40/0: 104 − 0.55 × 46 = 104 − 25.3 = 78.7 → `78.70`.
- 14.4444/0: 1.8·14.4444 = 25.99992; 57.99992 − 0.55 × (−0.00008) = 57.99992 + 0.000044 = 57.999964 → `58.00` (yuvarlamada elde tam kısma geçer).

Çıktı: `{"ok":true,"result":{"table":{"columns":["zaman","T","RH","thi"],"rows":[["12:00","30","60","79.84"],["13:00","35","80","90.93"],["06:00","20","100","68.00"],["03:00","-10","50","26.10"],["14:00","40","0","78.70"],["07:00","14.4444","0","58.00"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 1; eksi THI'de tam yarı sıfırdan uzağa; adı geçmeyen boş hücre aynen taşınır):

Girdi: `{"table":{"columns":["kumes","sicaklik","nem","not"],"rows":[["K1","-40","50",""],["K2","26","55","a"],["K3","33.3","62.5",""],["K4","25.5","45","b"]]},"temperature_column":"sicaklik","humidity_column":"nem","decimals":1}`

Hesap:
- K1: 1.8·(−40) + 32 = −40; 0.55 − 0.275 = 0.275; 1.8·(−40) − 26 = −98; 0.275 × (−98) = −26.95; THI = −40 + 26.95 = −13.05 → `-13.1` (tam yarı, sıfırdan uzağa; `half_even` olsaydı `-13.0`).
- K2: 78.8 − (0.55 − 0.3025) × 20.8 = 78.8 − 5.148 = 73.652 → `73.7`.
- K3: 1.8·33.3 = 59.94; 91.94 − (0.55 − 0.34375) × 33.94 = 91.94 − 7.000125 = 84.939875 → `84.9`.
- K4: 1.8·25.5 = 45.9; 77.9 − (0.55 − 0.2475) × 19.9 = 77.9 − 6.01975 = 71.88025 → `71.9`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kumes","sicaklik","nem","not","thi"],"rows":[["K1","-40","50","","-13.1"],["K2","26","55","a","73.7"],["K3","33.3","62.5","","84.9"],["K4","25.5","45","b","71.9"]]}}}`, çıkış 0. Aynı girdide `decimals` 4 verilirse K4 `71.8803` (tam yarı, yukarı) olur.

Örnek 3 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["zaman","T","RH","thi"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9` ya da tabloda `thi` adlı sütun bulunması INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): T `"60.01"` ya da `"-61"`; RH `"100.01"` ya da `"-1"`; adı geçen sütunda `""`, `" 30"`, `"30,5"`, `"1e1"`, `"65%"`; `temperature_column` ile `humidity_column` aynı ad; adı geçen sütun tabloda yok; tabloda `thi` adlı sütun var; `decimals` `-1`, `2.0` ya da `"2"`; `decimals` eksik; fazladan alan (ör. `"output_column":"THI"` ya da `"wet_bulb_column":"Tw"`).
