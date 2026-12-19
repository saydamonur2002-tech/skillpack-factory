# attribution-model 0.1.0 sözleşmesi

Görev: her satırı bir dönüşüm yolu ve dönüşüm değeri olan ortak tablodan, her kanalın ilk temas, son temas, doğrusal ve zamanla azalan atıf paylarını kanal başına bir satırlık yeni bir tablo olarak hesaplar. Kaynak: kural tabanlı (sezgisel) çok temaslı atıf modellerinin kamuya açık genel tanımları; pazarlama analitiği literatüründe ve analitik ürünlerinin kamuya açık yardım belgelerinde ilk temas, son temas, doğrusal ve zamanla azalan modeller olarak geçer (belirli bir standart kuruluşu yoktur; atıf bellekten, doğrulanmadı). Tanımlar burada kendi sözlerimizle formül olarak sabitlenmiştir; hiçbir belgeden, yayından ya da yazılımdan metin, tablo veya kod alınmamıştır.

Kaynaktan sapma: zamanla azalan model yaygın belgelerde gün cinsinden yarı ömürlü üstel ağırlıkla (2^(−gün/yarı ömür)) tanımlanır; bu aşkın bir hesap gerektirdiği ve tabloda temas zamanı bulunmadığı için bu beceri temasın dönüşüme sıra uzaklığına göre geometrik ağırlık (oran^k) kullanır. Konuma dayalı (U biçimli) ve veriye dayalı modeller kapsam dışıdır.

Girdi: `{"table": ortak tablo, "path_column": ad, "value_column": ad, "separator": metin, "decay_ratio": ondalık metin, "decimals": 0–8 tam sayı, "channel_column": ad, "first_touch_column": ad, "last_touch_column": ad, "linear_column": ad, "time_decay_column": ad}`; on bir alanın hepsi zorunludur; başka alan yok. Kip alanı YOKTUR: tek çağrı dört modeli birlikte hesaplar. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`, çıkış 0.

- Zincir yeri: 095-02'de `csv-table-read` → bu beceri → `table-xlsx-write`. Tek adım: yolları oturum ya da kullanıcı kayıtlarından kurmak, temasları zamana göre sıralamak, dönüşmeyen yollar ve bütçe dağıtımı kapsam dışıdır.

## Tablo ve hücreler

- Ortak tablo `{"columns": [...], "rows": [[...], ...]}`, yalnız bu iki alan; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinler; her satır başlık genişliğinde; her hücre JSON metnidir (sayı, `null`, mantıksal değer, dizi ya da nesne olan hücre hangi sütunda olursa olsun geçersizdir).
- Adlar: sütun adları ve kanal adları birebir dizgi eşitliğiyle eşleşir; harf duyarlı (`Arama` ≠ `arama`, ikisi ayrı kanaldır), kırpma ve Unicode normalleştirmesi yok. Yalnız boşluktan oluşan ad (`" "`) boş sayılmaz ve geçerli bir addır. Boş ad (`""`) geçersizdir.
- `path_column` ve `value_column` tabloda vardır ve birbirinden farklıdır. Adı geçmeyen sütunlar (ör. kampanya kodu) denetlenmez ve çıkışa taşınmaz.
- Bir satır = bir dönüşüm yolu. Yol hücresi `separator` ile bölünür (soldan sağa, örtüşmesiz alt dizgi eşleşmesi; Python `str.split(separator)` ile aynı): ilk parça ilk temas (en solda), son parça dönüşüme en yakın temastır (en sağda). Parçalar kırpılmaz (`"arama > eposta"` ile `">"` ayırıcısı `"arama "` ve `" eposta"` kanallarını verir). Boş parça geçersizdir: boş yol hücresi (`""`), baştaki ya da sondaki ayırıcı ve art arda iki ayırıcı girdiyi geçersiz yapar. Ayırıcı geçmeyen yol tek temaslıdır.
- Değer hücresi: ondalık metin ve ≥ 0 (`-0` = 0; `""`, `"-1"`, `" 10"` geçersiz). Değeri 0 olan yol geçerlidir: kanalları çıkışta yer alır, paylarına 0 ekler.
- Aynı yol metni birden çok satırda geçebilir; her satır ayrı bir yoldur ve katkıları toplanır (birleştirme gerekmez).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.

## Parametreler

- `separator`: boş olmayan metin, bir ya da daha çok karakter (ör. `">"`, `" > "`, `"|"`); birebir eşleşir.
- `decay_ratio` (oran ρ): ondalık metin, 0 < ρ ≤ 1 (`"0"`, `"1.2"`, `"-0.8"` geçersiz; JSON sayısı geçersiz, metin olmalıdır).
- `decimals`: JSON tam sayı yazımı 0–8 (`2.0`, `"2"`, `true` geçersiz); dört pay sütununa da uygulanır.
- Çıkış sütun adları (`channel_column`, `first_touch_column`, `last_touch_column`, `linear_column`, `time_decay_column`): boş olmayan, birbirinden farklı metinler. Çıkış yeni tablo olduğundan girdi tablosundaki adlarla aynı olmaları sorun değildir.
- Bütün parametreler satır olmasa da doğrulanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).

## Hesap (kesin kesir, kayan nokta yok)

Bir yolun kanalları soldan sağa c1, …, cm (m ≥ 1), değeri v olsun. Her model yolun değerini v'nin tamamını dağıtacak biçimde temaslara böler; bir kanalın payı, bütün yollarda o kanala düşen temas paylarının toplamıdır.

- İlk temas: c1'e v.
- Son temas: cm'e v.
- Doğrusal: her temasa v/m. Aynı kanal yolda iki kez geçerse iki pay alır (`eposta>arama>eposta` → eposta 2v/3, arama v/3).
- Zamanla azalan: cj temasının dönüşüme uzaklığı k = m − j (en sağdaki temas k = 0). Ağırlık wj = ρ^k; temas payı v·wj/Σw (Σw = w1 + … + wm). ρ = 1 ise bütün ağırlıklar 1'dir ve sonuç doğrusalla aynıdır. Üstel yarı ömür ya da gün cinsinden zaman kullanılmaz.
- Hesap yolu (bağlayıcı değil, aynı sonucu verir): ρ = a/b en sade kesir ise wj·b^(m−1) = a^k·b^(m−1−k) tam sayıdır; payda Σ a^k·b^(m−1−k) ile tam sayı aritmetiği kullanılabilir.
- Yazım: her pay kesin kesir olarak toplanır, yalnız çıktıda `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `2.125`→`2.13`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). Ara yuvarlama yoktur. Bir modelin kanal paylarının yazılmış toplamı, yuvarlama yüzünden toplam dönüşüm değerinden sapabilir (örnek 3: doğrusal `33.33` × 3 = `99.99`); düzeltme yapılmaz.
- Sonuç 32 tam basamağı aşarsa (ör. çok sayıda büyük değerin toplamı) girdi geçersizdir.

## Çıkış

- Çıkış yeni tablodur: kanal başına bir satır; yalnız en az bir yolda geçen kanallar yer alır. Sütunlar sırasıyla `channel_column` (kanal adı, birebir), `first_touch_column`, `last_touch_column`, `linear_column`, `time_decay_column`.
- Satır sırası: kanal adlarının Unicode kod noktası sırası (Python `sorted` dizgi sırası; büyük harf küçükten önce gelir, `Arama` < `arama`). Sonuç tablodaki satır sırasına bağlı değildir.
- Satırsız tablo: beş sütunlu satırsız sonuç (parametreler yine doğrulanır).
- Belirlenimlilik: kayan nokta yok; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Kapsam notu: kural tabanlı atıf payları yalnız tanımlanan dağıtım hesabıdır; nedensel etki ölçüsü değildir. Hiçbir çıktı reklam bütçesi kararı, istatistik danışmanlığı, denetlenmiş kampanya raporu ya da yatırım tavsiyesi değildir.
- Yinelenen JSON anahtarı bu sözleşmenin konusu değildir: ortak çağrı katmanında bozuk JSON olarak reddedilir; beceri ona dayanan bir davranış tanımlamaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (tek temaslı yol ve aynı kanalın iki kez geçtiği yol; ρ = 0.8, `decimals` 2). Yol 1: `arama`, v = 100 (tek temas: dört modelde de arama 100). Yol 2: `eposta>arama>eposta`, v = 90. İlk ve son: eposta 90. Doğrusal: eposta 2·30 = 60, arama 30. Azalan: k = 2, 1, 0 → ağırlıklar 16/25, 4/5, 1; Σw = 61/25; eposta 90·(16/25 + 1)/(61/25) = 90·41/61 = 3690/61 = 60.4918… → `60.49`; arama 90·(4/5)/(61/25) = 1800/61. Toplamlar: arama ilk 100, son 100, doğrusal 130, azalan 100 + 1800/61 = 7900/61 = 129.5081… → `129.51`; eposta ilk 90, son 90, doğrusal 60, azalan `60.49`. Adı geçmeyen `kampanya` sütunu denetlenmez.

```json
{"table":{"columns":["yol","deger","kampanya"],"rows":[["arama","100","KMP-7"],["eposta>arama>eposta","90","KMP-8"]]},"path_column":"yol","value_column":"deger","separator":">","decay_ratio":"0.8","decimals":2,"channel_column":"kanal","first_touch_column":"ilk","last_touch_column":"son","linear_column":"dogrusal","time_decay_column":"azalan"}
```
```json
{"ok":true,"result":{"table":{"columns":["kanal","ilk","son","dogrusal","azalan"],"rows":[["arama","100.00","100.00","130.00","129.51"],["eposta","90.00","90.00","60.00","60.49"]]}}}
```

Örnek 2 (oran 1, azalan = doğrusal; `decimals` 2). Yol 1: `sosyal>eposta>arama`, v = 120 → doğrusal her temasa 40. Yol 2: `video>arama`, v = 30 → her temasa 15. ρ = 1 olduğundan azalan aynı. İlk: sosyal 120, video 30. Son: arama 150. Kanal sırası arama, eposta, sosyal, video.

```json
{"table":{"columns":["yol","deger"],"rows":[["sosyal>eposta>arama","120"],["video>arama","30"]]},"path_column":"yol","value_column":"deger","separator":">","decay_ratio":"1","decimals":2,"channel_column":"kanal","first_touch_column":"ilk","last_touch_column":"son","linear_column":"dogrusal","time_decay_column":"azalan"}
```
```json
{"ok":true,"result":{"table":{"columns":["kanal","ilk","son","dogrusal","azalan"],"rows":[["arama","0.00","150.00","55.00","55.00"],["eposta","0.00","0.00","40.00","40.00"],["sosyal","120.00","0.00","40.00","40.00"],["video","30.00","0.00","15.00","15.00"]]}}}
```

Örnek 3 (üç kanallı yol, ρ = 0.6, yuvarlama toplamı bozar; `decimals` 2). Yol: `sosyal>eposta>arama`, v = 100. Doğrusal 100/3 = 33.333… → üç kanalda `33.33` (yazılı toplam 99.99). Azalan: ağırlıklar 9/25, 3/5, 1; Σw = 49/25; sosyal 100·(9/25)/(49/25) = 900/49 = 18.367… → `18.37`; eposta 1500/49 = 30.612… → `30.61`; arama 2500/49 = 51.020… → `51.02`.

```json
{"table":{"columns":["yol","deger"],"rows":[["sosyal>eposta>arama","100"]]},"path_column":"yol","value_column":"deger","separator":">","decay_ratio":"0.6","decimals":2,"channel_column":"kanal","first_touch_column":"ilk","last_touch_column":"son","linear_column":"dogrusal","time_decay_column":"azalan"}
```
```json
{"ok":true,"result":{"table":{"columns":["kanal","ilk","son","dogrusal","azalan"],"rows":[["arama","0.00","100.00","33.33","51.02"],["eposta","0.00","0.00","33.33","30.61"],["sosyal","100.00","0.00","33.33","18.37"]]}}}
```

Örnek 4 (çok karakterli ayırıcı, harf duyarlı kanallar, değeri 0 olan yol; ρ = 0.8, `decimals` 0). Ayırıcı `" > "`. Yol 1: `Arama > arama`, v = 10: ilk Arama 10, son arama 10, doğrusal 5 ve 5, azalan ağırlıklar 4/5 ve 1, Σw = 9/5 → Arama 10·(4/5)/(9/5) = 40/9 = 4.44… → `4`, arama 50/9 = 5.55… → `6`. Yol 2: `eposta`, v = 0: eposta satırı dört sütunda `0`. Kod noktası sırası: `Arama`, `arama`, `eposta`.

```json
{"table":{"columns":["yol","deger"],"rows":[["Arama > arama","10"],["eposta","0"]]},"path_column":"yol","value_column":"deger","separator":" > ","decay_ratio":"0.8","decimals":0,"channel_column":"kanal","first_touch_column":"ilk","last_touch_column":"son","linear_column":"dogrusal","time_decay_column":"azalan"}
```
```json
{"ok":true,"result":{"table":{"columns":["kanal","ilk","son","dogrusal","azalan"],"rows":[["Arama","10","0","5","4"],["arama","0","10","5","6"],["eposta","0","0","0","0"]]}}}
```

Geçersiz örnekler: boş yol hücresi; `arama>>eposta` (boş parça); `>arama` ya da `arama>`; değer `"-5"`; değer `""`; `decay_ratio` `"0"` ya da `"1.2"`; `separator` `""`; iki çıkış sütun adı aynı; `path_column` ile `value_column` aynı; `path_column` tabloda yok; `decimals` 9; fazladan bir alan (ör. `"mode":"linear"`).
