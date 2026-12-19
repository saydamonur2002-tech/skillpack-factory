# cii-rating 0.1.0 sözleşmesi

Görev: her satırda (bir gemi-yıl) yakıt tüketimi, kapasite ve mesafeden elde edilen karbon yoğunluğu göstergesini (CII), istekte verilen katsayılarla gerekli CII'yi, ikisinin oranını ve A–E derecesini hesaplar ve dört yeni sütun olarak en sona ekler. Kaynak: IMO MARPOL Ek VI Kural 28 ve kamuya açık MEPC.352(78) (CII hesap yöntemi), MEPC.353(78) (referans çizgisi), MEPC.338(76) (azaltım faktörü), MEPC.354(78) (derece sınırları) kararlarındaki yöntemin genel yapısı; yöntem burada kendi sözlerimizle özetlenir, IMO yayınlarından metin ya da tablo alınmaz ve hiçbir katsayı sabit değildir, hepsi istekte verilir.

Girdi: `{"table": ortak tablo, "ship_column": ad, "fuel_columns": [{"column": ad, "cf": ondalık metin}, ...], "capacity_column": ad, "distance_column": ad, "a": ondalık metin, "c": ondalık metin, "z": ondalık metin, "d1": ondalık metin, "d2": ondalık metin, "d3": ondalık metin, "d4": ondalık metin, "attained_column": ad, "required_column": ad, "ratio_column": ad, "rating_column": ad, "decimals": 0–8 tam sayı}`; bütün alanlar zorunludur, başka alan yok. `fuel_columns` öğelerinde tam olarak `column` ve `cf` alanları bulunur.

## Birimler ve anlam

- Bir satır bir gemi-yıldır. Yakıt hücreleri o dönemde tüketilen yakıt tonudur (her `fuel_columns` öğesi bir yakıt türü). `cf` o yakıtın dönüşüm katsayısıdır: ton yakıt × Cf = ton CO2.
- Kapasite DWT ya da GT'dir; hangisinin kullanılacağı ve buna uygun `a`, `c`, `d1`–`d4` değerleri kullanıcının kararıdır, beceri gemi tipine göre seçim yapmaz. Mesafe deniz milidir.
- Elde edilen CII birimi gram CO2 / (kapasite birimi · deniz mili)'dir; gerekli CII aynı birimdedir; oran birimsizdir.
- `d1`–`d4` doğrudan oran sınırlarıdır (kılavuzlardaki exp(d) değerleri); beceri üstel alma yapmaz.

## Alan kuralları

- `fuel_columns` 1–6 öğedir. Her `cf` ondalık metin ve > 0.
- `a` > 0; `c` 0 ≤ c ≤ 2; `z` 0 ≤ z < 100 (azaltım yüzdesi); `d1` < `d2` < `d3` < `d4`, her biri > 0 (sayısal değerce; `0.94` ile `0.940` eşittir, kesin artanlık bozulur → geçersiz).
- İstek düzeyindeki bütün alanlar (`a`, `c`, `z`, `d1`–`d4`, `cf`'ler, `decimals`, sütun adları) satır olmasa da doğrulanır.
- Girdi sütunları (`ship_column`, `capacity_column`, `distance_column` ve her `fuel_columns[].column`) tabloda vardır ve hepsi birbirinden farklıdır (aynı yakıt sütunu iki kez yazılamaz).
- Yeni sütunlar (`attained_column`, `required_column`, `ratio_column`, `rating_column`) tabloda yoktur ve birbirinden farklıdır.
- Hücreler: gemi kimliği hücresi boş olmayan metindir (`""` geçersiz; yalnız boşluktan oluşan değer geçerlidir ve aynen taşınır). Yinelenen gemi kimliği serbesttir (aynı gemi farklı yıllarda bulunabilir); satırlar birleştirilmez, her satır bağımsız hesaplanır. Yakıt hücreleri ondalık metin ve ≥ 0. Kapasite ve mesafe ondalık metin ve > 0. Boş hücre (`""`) ondalık değildir → geçersiz.
- Bütün yakıt hücreleri 0 ise toplam CO2 0'dır: elde edilen CII 0, oran 0, derece `A` olur (geçersiz sayılmaz).

## Hesap

- Toplam CO2 = Σ (yakıt_ton × Cf), kesin (Fraction).
- Elde edilen CII: E = toplam CO2 × 10^6 / (kapasite × mesafe), kesin kesir.
- Gerekli CII: G = (1 − z/100) × a × kapasite^(−c).
- Ara değer yolu: Python `decimal` bağlamı prec=50, rounding=ROUND_HALF_EVEN (üs sınırları geniş; taşma olmaz). K = (100 − z) × a / 100 kesin kesirdir ve pay/payda bağlam bölmesiyle Decimal'e çevrilir. P = kapasite^(−c) bağlamda üs alma ile hesaplanır (`Context.power(Decimal(kapasite), -Decimal(c))`; `c` = 0 ise P = 1). G = K × P bağlamda çarpılır. E, pay/payda bağlam bölmesiyle Decimal'e çevrilir (E₅₀); oran O = E₅₀ / G bağlamda bölünür.
- Derece O ile (50 basamaklı, yuvarlanmamış değer) belirlenir: O < d1 → `A`; d1 ≤ O < d2 → `B`; d2 ≤ O < d3 → `C`; d3 ≤ O < d4 → `D`; O ≥ d4 → `E`. Sınıra tam eşit oran üst dereceye girer (O = d3 → `D`). Karşılaştırma yazılmış (yuvarlanmış) oranla yapılmaz: yazılmış oran `0.86` iken derece `A` olabilir (Örnek 1).
- Yazım: `attained_column` kesin E'den, `required_column` G'den, `ratio_column` O'dan `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif değer oluşmaz. `rating_column` büyük harf `A`, `B`, `C`, `D` ya da `E`'dir.
- Yazılacak bir değer 32 tam basamağı aşarsa (ondalık metin desenine sığmazsa) bütün girdi geçersizdir.

## Çıkış

- `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`. Sütunlar: girdi sütunları aynı sırada, ardından `attained_column`, `required_column`, `ratio_column`, `rating_column`. Satırlar girdi sırasıyla; girdi hücreleri birebir korunur.
- Satırsız tablo: dört yeni sütun adı eklenir, `rows` boş dizidir (istek alanları yine doğrulanır).

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `+`, üs gösterimi, virgül, boşluk, `.5`, `5.` geçersiz; baştaki sıfırlar serbesttir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz). JSON sayısı ondalık metin yerine geçmez (`"a": 4745` geçersiz).
- `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz).
- Sütun adları boş olmayan JSON metnidir ve birebir dizgi eşitliğiyle eşleşir: harf duyarlı, kırpma ve Unicode normalleştirme yok. Yalnız boşluktan oluşan ad (`" "`) geçerli bir addır, ancak tabloda birebir varsa bulunur.
- Ortak tablo: başlık boş olmayan, benzersiz adlardır; her satır başlık genişliğindedir; her hücre JSON metnidir. Adı geçmeyen sütunların içeriği denetlenmez ve aynen taşınır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez.
- JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur; bu beceriye gelmez.
- Belirlenimli: kayan nokta kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Kapsam dışı

Düzeltme faktörleri (buz sınıfı, mekik tanker, yük ısıtma vb.), gemi tipine ve kapasiteye göre katsayı seçimi, yıllık Z takvimi, IMO DCS veri toplama ve raporlaması, resmi derece kararı ve düzeltici eylem planı bu becerinin işi değildir. Beceri yorum ya da hukuki/uyum görüşü vermez; yalnız verilen katsayılarla aritmetiği yapar.

## Örnekler (elle hesaplanmış)

Örnek 1 — yazılmış oran sınırda, derece yuvarlanmamış değerle. Örnek değerler: a = 4745, d1..d4 = 0.86, 0.94, 1.06, 1.18 (dökme yük gemisi için kamuya açık örnek), Cf ağır fuel oil 3.114, dizel/gaz yağı 3.206; hesap kolaylığı için c = 0.5; z = 5.

Girdi:
```json
{"table":{"columns":["ship","hfo_t","mdo_t","dwt","nm"],"rows":[["S1","6000","200","10000","50000"],["S2","477.8215","0","10000","3114"]]},"ship_column":"ship","fuel_columns":[{"column":"hfo_t","cf":"3.114"},{"column":"mdo_t","cf":"3.206"}],"capacity_column":"dwt","distance_column":"nm","a":"4745","c":"0.5","z":"5","d1":"0.86","d2":"0.94","d3":"1.06","d4":"1.18","attained_column":"cii_attained","required_column":"cii_required","ratio_column":"cii_ratio","rating_column":"cii_rating","decimals":2}
```

Hesap: P = 10000^(−0.5) = 0.01; G = 0.95 × 4745 × 0.01 = 45.0775 → `45.08`.
- S1: CO2 = 6000 × 3.114 + 200 × 3.206 = 18684 + 641.2 = 19325.2; E = 19325.2 × 10^6 / (10000 × 50000) = 38.6504 → `38.65`; O = 38.6504 / 45.0775 = 0.857421108… → yazılmış `0.86`, ama O < 0.86 olduğundan derece `A`.
- S2: CO2 = 477.8215 × 3.114 = 1487.936151; E = 1487.936151 × 10^6 / (10000 × 3114) = 47.78215 → `47.78`; O = 47.78215 / 45.0775 = 1.06 tam → d3 ≤ O < d4 → `D` (sınıra eşit oran üst derece).

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["ship","hfo_t","mdo_t","dwt","nm","cii_attained","cii_required","cii_ratio","cii_rating"],"rows":[["S1","6000","200","10000","50000","38.65","45.08","0.86","A"],["S2","477.8215","0","10000","3114","47.78","45.08","1.06","D"]]}}}
```

Örnek 2 — kamuya açık örnek katsayılar (a = 4745, c = 0.622, z = 5, d1..d4 = 0.86, 0.94, 1.06, 1.18), `decimals` 4.

Girdi:
```json
{"table":{"columns":["imo","yil","hfo","mgo","dwt","mil"],"rows":[["9000001","2025","5400","0","63000","62000"],["9000002","2025","6000","150","63000","62000"]]},"ship_column":"imo","fuel_columns":[{"column":"hfo","cf":"3.114"},{"column":"mgo","cf":"3.206"}],"capacity_column":"dwt","distance_column":"mil","a":"4745","c":"0.622","z":"5","d1":"0.86","d2":"0.94","d3":"1.06","d4":"1.18","attained_column":"attained","required_column":"required","ratio_column":"ratio","rating_column":"rating","decimals":4}
```

Hesap: P = 63000^(−0.622) = 0.0010346898248215578378313603016098052791927701441407 (prec 50); K = 0.95 × 4745 = 4507.75; G = 4.6641230578393773434843143995815997472812096172502 → `4.6641`. Kapasite × mesafe = 3 906 000 000.
- 9000001: CO2 = 5400 × 3.114 = 16815.6; E = 16815.6 × 10^6 / 3906000000 = 4671/1085 = 4.30506912… → `4.3051`; O = 0.92301791… → `0.9230`; 0.86 ≤ O < 0.94 → `B`.
- 9000002: CO2 = 18684 + 150 × 3.206 = 19164.9; E = 63883/13020 = 4.90652841… → `4.9065`; O = 1.05197233… → `1.0520`; 0.94 ≤ O < 1.06 → `C`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["imo","yil","hfo","mgo","dwt","mil","attained","required","ratio","rating"],"rows":[["9000001","2025","5400","0","63000","62000","4.3051","4.6641","0.9230","B"],["9000002","2025","6000","150","63000","62000","4.9065","4.6641","1.0520","C"]]}}}
```

Örnek 3 — geçersiz girdiler (her biri tek başına `INVALID_INPUT`, çıkış 2): `fuel_columns` boş ya da 7 öğe; `cf` `"0"`; `c` `"2.5"`; `z` `"100"`; `d2` `"0.86"` (d1'e eşit); kapasite hücresi `"0"`; mesafe hücresi `""`; yakıt hücresi `"-1"`; `rating_column` tabloda zaten var; `ratio_column` ile `rating_column` aynı ad; `ship_column` ile bir yakıt sütunu aynı ad; `decimals` 9; gemi kimliği hücresi `""`.
