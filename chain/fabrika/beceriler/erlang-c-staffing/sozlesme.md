# erlang-c-staffing 0.1.0 sözleşmesi

Görev: her satırda (bir zaman aralığı) gelen iş sayısı ve ortalama işlem süresinden trafik yoğunluğunu, istenen hizmet düzeyini sağlayan en az temsilci (kasiyer) sayısını Erlang C bekleme olasılığıyla ve o sayıdaki hizmet düzeyini hesaplar ve üç yeni sütun olarak tablonun en sonuna ekler. Kaynak: A. K. Erlang, "Løsning af nogle Problemer fra Sandsynlighedsregningen af Betydning for de automatiske Telefoncentraler", Elektroteknikeren 13, 1917 (yazar 1929'da öldü; eser kamu malıdır). Erlang'ın bekleyen sistem sonucu, bugünkü adıyla Erlang C: gelişleri Poisson, işlem süreleri üstel, N özdeş sunucu ve sonsuz bekleme kuyruğu olan sistemde (M/M/N) gelen bir işin beklemek zorunda kalma olasılığıdır. Hizmet düzeyi formülü genel kuyruk teorisi sonucudur ve bu sözleşmenin kendi sözleriyle yazılmıştır: sıra ilk gelen ilk hizmet alır biçimindeyse bekleyen bir işin bekleme süresi (N − A)/aht hızlı üstel dağılır, bu yüzden bir işin T saniyeden uzun beklemesi olasılığı Pw · e^(−(N − A)·T/aht)'dir. Hiçbir çağrı merkezi kitabından ya da firma hesaplayıcısından metin, tablo ya da kod alınmamıştır. Bu oturumda ağ olmadığı için künye kaynak belgeyle yeniden karşılaştırılamadı; bağlayıcı olan bu sözleşmedeki formül ve işlem sırasıdır.

Zincirdeki yeri (uygulama 042-06 Kasa personel ihtiyacı): `csv-table-read` → `erlang-c-staffing` → `table-xlsx-write`.

Girdi: `{"table": ortak tablo, "calls_column": ad, "aht_column": ad, "interval_seconds": 1–86400 tam sayı, "target_service_level": ondalık metin, "target_answer_seconds": ondalık metin, "traffic_column": ad, "agents_column": ad, "service_level_column": ad, "max_agents": 1–1000 tam sayı, "decimals": 0–8 tam sayı}`; on bir alanın on biri de zorunludur (varsayılan değer yoktur); başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: bir aralığın gelen iş sayısı ve ortalama işlem süresinden, o aralık için Erlang C ile gereken temsilci sayısı (ve onu bulmak için gereken trafik ile hizmet düzeyi). Satırlar arası işlem yoktur.
- Kapsam dışı (bu becerinin işi değildir): kayıp payı (shrinkage: mola, devamsızlık, eğitim) ve onunla ajan sayısının büyütülmesi; terk eden müşteri (Erlang A) ve sabırsızlık; Erlang B (kayıp sistemi); çok becerili yönlendirme ve öncelikli kuyruklar; aralıklar arası taşma (bir aralıkta bitmeyen kuyruğun sonrakine geçmesi); ortalama bekleme süresi (ASA) ve doluluk (occupancy) sütunları; vardiya ve çizelge üretimi; iş sayısı tahmini (exponential-smoothing gibi ayrı adımların işi); aralıkların toplanması. Gerekirse zincirde ayrı adımlarla yapılır.
- Aralık uzunluğu, hedef hizmet düzeyi, hedef bekleme süresi ve ajan üst sınırı istek düzeyindedir: bütün satırlara aynı değer uygulanır; satır başına farklı hedef ya da aralık uzunluğu alınmaz.

## Anlam ve birimler

- calls (`calls_column`): aralıkta gelen iş (müşteri, çağrı) sayısı. Tahmin ortalaması olabileceği için kesirli değer geçerlidir (ör. `12.5`).
- aht (`aht_column`): bir işin ortalama işlem süresi, saniye.
- `interval_seconds`: aralığın uzunluğu, saniye (ör. yarım saat için `1800`).
- `target_service_level`: hedef hizmet düzeyi, 0 ile 1 arasında oran (ör. `0.80`; yüzde olarak `80` yazılmaz).
- `target_answer_seconds`: hedef bekleme süresi T, saniye (ör. "işlerin %80'i 20 saniye içinde" için `20`).
- A (`traffic_column`): trafik yoğunluğu, Erlang (birimsiz). `agents_column`: gereken temsilci sayısı N. `service_level_column`: N temsilciyle hesaplanan hizmet düzeyi SL(N), 0–1 oranı.
- Beceri birim dönüşümü yapmaz ve birim tutarlılığını denetleyemez: aht dakika verilirse sonuç yanlış çıkar ve beceri bunu sezmez.

## Girdi değerleri

- calls: ondalık metin, calls ≥ 0; `-0` sıfırdır.
- aht: ondalık metin, aht > 0 (`0`, `-0`, `0.0` ve eksi değer geçersizdir). calls = 0 olan satırda da aht denetlenir.
- `interval_seconds`: JSON tam sayısı, 1 ≤ değer ≤ 86400.
- `target_service_level`: ondalık metin, 0 < hedef < 1 (`0`, `1`, `1.0`, `80`, `-0.8` geçersizdir).
- `target_answer_seconds`: ondalık metin, T ≥ 0; `-0` sıfırdır ve geçerlidir. Üst sınır yoktur.
- `max_agents`: JSON tam sayısı, 1 ≤ değer ≤ 1000.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8.
- "JSON tam sayısı": kesir noktası ya da üs içermeyen JSON sayısıdır (Python `json` ile `int`, `bool` değil). `1800.0`, `1.8e3`, `"1800"`, `true`, `null` geçersizdir. Bu üç alan ve iki ondalık metin alanı satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Kayan nokta (float, `math` modülü, `**` ile kesirli üs) hiçbir adımda kullanılmaz. Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Her satırda:

1. calls, aht ve T hücre/alan metinlerinden kesin kesir (`fractions.Fraction`) olarak alınır (`-0` → 0).
2. A = calls × aht / `interval_seconds`, kesin kesir.
3. A = 0 ise (calls = 0): N = 0, SL = 1; 4–9. adımlar yapılmaz.
4. Başlangıç N0 = ⌊A⌋ + 1 (A'dan kesin büyük en küçük tam sayı; A tam sayıysa A + 1). N0 > `max_agents` ise (yani A ≥ `max_agents`) bütün girdi geçersizdir; hesap yapılmaz.
5. N = N0'dan başlayarak her N için Erlang C bekleme olasılığı kesin kesir olarak:
   Pw(N) = Y / (S + Y), burada S = Σ_{k=0}^{N−1} A^k / k! ve Y = (A^N / N!) · N / (N − A).
   N > A olduğundan 0 < Pw(N) < 1'dir. Pw kesin olduğu için hangi kesin yöntemle bulunduğu (ör. A = p/q yazıp paydaları tam sayılarla temizlemek, terimleri artımlı hesaplamak) sonucu değiştirmez.
6. Üs: x = (N − A) · T / aht, kesin kesir, x ≥ 0; x = u/v (v > 0). mx = K.divide(Decimal(−u), Decimal(v)) (x = 0 ise mx = 0).
7. f = K.exp(mx). Python `decimal` `exp` doğru yuvarlanmış (ROUND_HALF_EVEN) sonuç verir. Çok büyük x için sonuç çok küçük ya da `0E-1000048` olur; Underflow, Subnormal, Inexact, Rounded, Clamped tuzak değildir ve hata sayılmaz (bu durumda SL50 = 1 olur).
8. Pw(N) = a/b (b > 0) için Pw50 = K.divide(Decimal(a), Decimal(b)). `Decimal(tam sayı)` kesindir; a ve b on binlerce basamak olabilir, bu yüzden tam sayı `str()` üzerinden değil doğrudan `Decimal(a)` ile çevrilir (Python'un 4300 basamaklı tam sayı–metin sınırı). Kesrin sadeleşmiş olması gerekmez: `divide` doğru yuvarlandığı için aynı değeri verir.
9. prod = K.multiply(Pw50, f); SL50 = K.subtract(Decimal(1), prod).
10. Karşılaştırma: SL50 ≥ Decimal(`target_service_level`) ise bu N gereken temsilci sayısıdır ve arama biter. Karşılaştırma 50 basamaklı SL50 ile, kesin Decimal karşılaştırmasıyla yapılır; `decimals`'a yuvarlanmış SL ile yapılmaz (ör. SL50 = 0.7955…, hedef `0.80`, `decimals` 2: yuvarlanmış değer `0.80` olsa da bu N yetmez). Değilse N bir artırılır; N `max_agents`'ı aşarsa bütün girdi geçersizdir (INVALID_INPUT).

Notlar:
- Başka işlem sırası (ör. Pw'yi Decimal'de terim terim toplamak, e^(−x)'i seriyle ya da `power` ile hesaplamak, 1 − Pw·f yerine (1 − Pw) + Pw·(1 − f) yazmak, ara değerleri 50 basamaktan farklı bir bağlamda tutmak) son basamakta farklı sonuç verebilir ve bu sözleşmeye aykırıdır.
- T = 0 ise x = 0, f = 1 ve SL50 = 1 − Pw50'dir.
- Hiçbir satır kısmi sonuç vermez: bir satırda N bulunamazsa (N0 > `max_agents` ya da `max_agents`'a kadar hedef sağlanmazsa) bütün girdi geçersizdir.
- Uyarı (bağlayıcı değil): A 1000'e yakınken kesin Pw'nin pay ve paydası çok büyür; her N için `Fraction` toplamını baştan kurmak yavaştır. Çağrı süresi sınırı (standart §6, 10.000 ms) içinde kalmak için tam sayı aritmetiği ve artımlı hesap önerilir; sonuç yöntemden bağımsızdır.

Yazım:
- `traffic_column`: kesin A, `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır; A = p/q (p ≥ 0, q > 0) için yuvarlanmış değer ⌊(2·10^d·p + q) / (2q)⌋ / 10^d, d = `decimals` (ör. A = 1.23445, `decimals` 4 → `1.2345`; yarımda çift `1.2344` verirdi; yanlış). A = 2/3, `decimals` 2 → `0.67`.
- `agents_column`: N, ondalıksız tam sayı metni (`14`, `0`); `decimals` uygulanmaz.
- `service_level_column`: SL50 (A = 0 ise 1), `decimals` kesir basamağına `half_up` ile tek adımda yuvarlanır: `SL50.quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP, context=C)`, C en az 100 anlamlı basamaklı bağlam (ortak `tablo.py` `BAGLAM`'ı uygundur). `half_up` yalnız bu son adımda ve 50 basamaklı SL50'ye uygulanır.
- `traffic_column` ve `service_level_column` her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz: `10`, `1`); üs gösterimi ve `-0` yazılmaz (A = 0 → `0.00`).
- 32 tam basamak sınırı: geçerli satırda A < N ≤ `max_agents` ≤ 1000 ve 0 < SL ≤ 1 olduğundan sonuçlar sınırı aşamaz. Ara A ne kadar büyük olursa olsun (ör. calls ve aht 32 basamaklı) 4. adımda girdi zaten geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`100.0` yine `100.0`, `-0` yine `-0`), ardından sırasıyla `traffic_column`, `agents_column`, `service_level_column`. Satır sayısı ve sırası girdiyle aynıdır.
- Satırlar bağımsızdır; anahtar sütunu yoktur: aynı aralık etiketi ya da birebir aynı satır birden çok kez gelirse her biri ayrı ve aynı biçimde hesaplanır; tekilleştirme, birleştirme ya da toplama yapılmaz.
- Satırsız tablo: yalnız üç yeni sütun adı eklenir, `rows` boş kalır. İstek düzeyindeki bütün alanlar, adı geçen sütunların tabloda olması, ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir (sayı, `null`, dizi geçersizdir); her satır başlık genişliğindedir.
- Ad alanları (`calls_column`, `aht_column`, `traffic_column`, `agents_column`, `service_level_column`) boş olmayan JSON metinleridir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Cagri` ile `cagri` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir (yeni sütun adları dahil). Boş ad (`""`) geçersizdir.
- `calls_column` ve `aht_column` tabloda vardır ve birbirinden farklıdır. Üç yeni sütun adı girdi tablosunda yoktur ve birbirinden farklıdır (harf duyarlı: `Trafik` varken `trafik` sorun değildir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hem iki adı geçen sütunun hücreleri hem `target_service_level` ve `target_answer_seconds` buna uyar. Boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu metin (`" 100"`), `+100`, `.5`, `12.`, `1,5`, `1e2`, `NaN`, `%80`, `180 sn` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan, ya da N'si bulunamayan tek bir satır bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri, rastgelelik ve kayan nokta yoktur; kesin kesirler, sabit bağlam ve sabit işlem sırasıyla aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (Pw50, f, SL50 değerleri 7–9. adımların 50 basamaklı sonuçlarıdır)

Örnek 1 (`decimals` 2; yarım saatlik kasa aralıkları; A tam sayı; yuvarlanmış SL hedefe eşitken N'nin reddi; calls = 0; adı geçmeyen sütunda boş hücre):

Girdi: `{"table":{"columns":["aralik","cagri","sure","not"],"rows":[["09:00","100","180",""],["09:30","30","120","x"],["10:00","0","200",""]]},"calls_column":"cagri","aht_column":"sure","interval_seconds":1800,"target_service_level":"0.80","target_answer_seconds":"20","traffic_column":"trafik","agents_column":"kasiyer","service_level_column":"hizmet_duzeyi","max_agents":50,"decimals":2}`

Hesap, 09:30 satırı (adım adım):
- A = 30 × 120 / 1800 = 2 → `2.00`. N0 = ⌊2⌋ + 1 = 3.
- N = 3: S = 1 + 2 + 2²/2 = 5; Y = (2³/3!) · 3/(3 − 2) = (8/6) · 3 = 4; Pw = 4/(5 + 4) = 4/9. x = (3 − 2) · 20/120 = 1/6; mx = `-0.16666666666666666666666666666666666666666666666667`; f = `0.84648172489061407404491739979875457688829162442705`; Pw50 = `0.44444444444444444444444444444444444444444444444444`; prod = `0.37621409995138403290885217768833536750590738863424`; SL50 = `0.62378590004861596709114782231166463249409261136576` < 0.80 → yetmez.
- N = 4: S = 5 + 2³/3! = 19/3; Y = (2⁴/4!) · 4/(4 − 2) = (2/3) · 2 = 4/3; Pw = (4/3)/(19/3 + 4/3) = 4/23. x = 2 · 20/120 = 1/3; mx = `-0.33333333333333333333333333333333333333333333333333`; f = `0.71653131057378925042560409692537966745311205982148`; Pw50 = `0.17391304347826086956521739130434782608695652173913`; prod = `0.12461414096935465224793114729137037694836731475156`; SL50 = `0.87538585903064534775206885270862962305163268524844` ≥ 0.80 → N = 4, SL `0.88`.

Hesap, 09:00 satırı:
- A = 100 × 180 / 1800 = 10 → `10.00`. N0 = 11.
- N = 11: Pw = 15625000/22906587; x = 1/9; f = `0.89483931681436977458143954327040875019483555160120`; SL50 = `0.38961381172915337724319241170235719874836414985049`.
- N = 12: Pw = 78125000/173847457; x = 2/9; f = `0.80073740291680804077825722414271459336316695550068`; SL50 = `0.64015804037400657413239386276355151052628041376245`.
- N = 13: Pw = 390625000/1369314613; x = 1/3; SL50 = `0.79559478841778311910302997667528986444923603662165` < 0.80 → yetmez (`decimals` 2'ye yuvarlanmış hali `0.80` olsa da).
- N = 14: Pw = 976562500/5608175823; Pw50 = `0.17413193359504984264470696856038994410821274281578`; x = 4/9; f = `0.64118038842995458225152047913120448260414750105141`; prod = `0.11164998082053311575178131998119540367754136905124`; SL50 = `0.88835001917946688424821868001880459632245863094876` ≥ 0.80 → N = 14, SL `0.89`.

Hesap, 10:00 satırı: calls = 0 → A = 0, N = 0, SL = 1 → `0.00`, `0`, `1.00` (aht `200` yine denetlenir).

Çıktı: `{"ok":true,"result":{"table":{"columns":["aralik","cagri","sure","not","trafik","kasiyer","hizmet_duzeyi"],"rows":[["09:00","100","180","","10.00","14","0.89"],["09:30","30","120","x","2.00","4","0.88"],["10:00","0","200","","0.00","0","1.00"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 4; T = 0; kesirli calls; trafikte tam yarıda `half_up`; `-0` calls; yalnız boşluklu yeni sütun adı):

Girdi: `{"table":{"columns":["kasa","cagri","sure"],"rows":[["a","246.89","9"],["b","-0","45.5"],["c","12.5","288"]]},"calls_column":"cagri","aht_column":"sure","interval_seconds":1800,"target_service_level":"0.9","target_answer_seconds":"0","traffic_column":"A","agents_column":"N","service_level_column":" ","max_agents":10,"decimals":4}`

Hesap (T = 0 olduğundan her N için x = 0, f = 1, SL50 = 1 − Pw50):
- a: A = 246.89 × 9 / 1800 = 1.23445 = 24689/20000 → `1.2345` (tam yarı, sıfırdan uzağa). N0 = 2. N = 2: Pw = 609546721/1293780000, SL50 = `0.52886370093833572941303776530785759557266304935924`; N = 3: Pw = 15049098994769/99693334420000, SL50 = `0.84904608635750554525388498887366235211936850371425`; N = 4: Pw = 371547205081851841/9159110110295380000, SL50 = `0.95943413709327384683940531544942595497659636296468` ≥ 0.9 → N = 4, SL `0.9594`.
- b: calls `-0` = 0 → `0.0000`, `0`, `1.0000`; girdi hücresi `-0` aynen taşınır.
- c: A = 12.5 × 288 / 1800 = 2 → `2.0000`. N = 3: Pw = 4/9, SL50 = `0.55555555555555555555555555555555555555555555555556`; N = 4: Pw = 4/23, SL50 = `0.82608695652173913043478260869565217391304347826087`; N = 5: S = 19/3 + 2⁴/4! = 7; Y = (2⁵/5!) · 5/3 = 4/9; Pw = (4/9)/(7 + 4/9) = 4/67, SL50 = `0.94029850746268656716417910447761194029850746268657` → N = 5, SL `0.9403`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kasa","cagri","sure","A","N"," "],"rows":[["a","246.89","9","1.2345","4","0.9594"],["b","-0","45.5","0.0000","0","1.0000"],["c","12.5","288","2.0000","5","0.9403"]]}}}`, çıkış 0.

Örnek 3 (`decimals` 0): Örnek 1'de yalnız `"decimals":0` → `{"ok":true,"result":{"table":{"columns":["aralik","cagri","sure","not","trafik","kasiyer","hizmet_duzeyi"],"rows":[["09:00","100","180","","10","14","1"],["09:30","30","120","x","2","4","1"],["10:00","0","200","","0","0","1"]]}}}`, çıkış 0 (N araması `decimals`'tan bağımsızdır; SL50 0.888… ve 0.875… `half_up` ile `1`).

Örnek 4 (üstel alt taşma; çok büyük T):

Girdi: `{"table":{"columns":["c","s"],"rows":[["1","1"]]},"calls_column":"c","aht_column":"s","interval_seconds":1,"target_service_level":"0.99999999","target_answer_seconds":"100000000","traffic_column":"t","agents_column":"n","service_level_column":"sl","max_agents":1000,"decimals":2}`

Hesap: A = 1, N0 = 2, S = 1 + 1 = 2, Y = (1²/2!) · 2/(2 − 1) = 1, Pw = 1/(2 + 1) = 1/3; x = 10^8; f = `0E-1000048`; prod = `0E-1000048`; SL50 = `1.0000000000000000000000000000000000000000000000000` ≥ hedef → N = 2.

Çıktı: `{"ok":true,"result":{"table":{"columns":["c","s","t","n","sl"],"rows":[["1","1","1.00","2","1.00"]]}}}`, çıkış 0.

Örnek 5 (satırsız): Örnek 2'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["kasa","cagri","sure","A","N"," "],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9`, `max_agents` `0`, `interval_seconds` `0`, `target_service_level` `"1"`, adı geçen bir sütunun tabloda olmaması ya da yeni sütun adının tabloda bulunması INVALID_INPUT verir.

Örnek 6 (`max_agents` sınırı): Örnek 1'de `"max_agents":14` → Örnek 1'in çıktısı (09:00 için N = 14 = sınır, geçerli). `"max_agents":13` → 09:00 satırında N = 13'te SL50 < 0.80 ve N = 14 sınırı aşar → bütün girdi INVALID_INPUT, çıkış 2 (öteki satırlar için de sonuç yazılmaz). `"max_agents":10` → 09:00 satırında N0 = 11 > 10 (A = 10 ≥ `max_agents`) → INVALID_INPUT.

Örnek 7 (geçersiz; her biri tek başına `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- Bir `cagri` hücresi `"-1"`, `""`, `" 100"`, `"1,5"` ya da `"1e2"`; bir `sure` hücresi `"0"`, `"-0"`, `"-180"` ya da `"180 sn"` (calls = 0 olan 10:00 satırında da).
- `target_service_level` `"0"`, `"1"`, `"80"`, `".8"` ya da `0.8` (JSON sayısı); `target_answer_seconds` `"-1"` ya da `20` (JSON sayısı).
- `interval_seconds` `0`, `86401`, `1800.0` ya da `"1800"`; `max_agents` `0`, `1001` ya da `true`; `decimals` `9`, `-1`, `2.0` ya da `"2"`.
- `aht_column` `"cagri"` (`calls_column` ile aynı); `calls_column` `"Cagri"` (tabloda yok; harf duyarlı); `traffic_column` `"not"` (tabloda var); `agents_column` `"trafik"` (`traffic_column` ile aynı); `service_level_column` `""`.
- `max_agents` alanı yok; fazladan alan (ör. `"shrinkage":"0.3"`, `"patience_seconds":"60"` ya da `"interval_seconds_column":"t"`).
