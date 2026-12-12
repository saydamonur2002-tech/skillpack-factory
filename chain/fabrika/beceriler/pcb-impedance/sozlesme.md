# pcb-impedance 0.1.0 sözleşmesi

Görev: her satırda yüzey mikroşerit hattın genişliği, dielektrik kalınlığı, bakır kalınlığı ve bağıl dielektrik sabitinden karakteristik empedansı (Ω) IPC-2141 yaklaşık formülüyle hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: yaygın yayımlanmış yüzey mikroşerit yaklaşık formülü Z0 = 87/√(εr + 1.41)·ln(5.98·h/(0.8·w + t)) (IPC-2141'de ve W. R. Blood, "MECL System Design Handbook", Motorola, 1988'de yayımlanmıştır). Yalnız formül ve sabitleri (matematiksel ilişki) alınmıştır; standart metni, grafiği ya da tablosu kopyalanmamış, uygulama bağlamındaki depolardan kod alınmamıştır.

Girdi: `{"table": ortak tablo, "width": P, "height": P, "thickness": P, "er": P, "output_column": ad, "decimals": 0–8 tam sayı}`; burada P = `{"column": ad} | {"constant": ondalık metin}`; hepsi zorunludur; her P nesnesinde tam olarak bir alan (`column` ya da `constant`); başka alan yok.

## Kapsam

- Tek işlev: bir satırın geometri ve malzeme değerlerinden tek empedans değeri. Model: tek uçlu yüzey (dış katman) mikroşerit, altında tek referans düzlemi. Gömülü mikroşerit, şerit hat (stripline), diferansiyel çift, eş düzlemli dalga kılavuzu, lehim maskesi etkisi, frekansa bağlı dağılım, etkin εr ve yayılma gecikmesi kapsam dışıdır. Hedef empedans için genişlik bulma (ters hesap) kapsam dışıdır.
- Malzeme verisi (εr) sağlanmaz; gerekirse önce table-join ile satıra eklenir. Birim dönüşümü yoktur.

## Girdi değerleri, birimler ve geçerlilik aralığı

- `width` w: iz genişliği, mm; > 0.
- `height` h: izle referans düzlemi arasındaki dielektrik kalınlığı, mm; > 0.
- `thickness` t: bakır (iz) kalınlığı, mm; > 0 (`0` geçersiz).
- `er` εr: dielektrik malzemenin bağıl dielektrik sabiti, birimsiz.
- w, h, t aynı birimdedir (mm); formül yalnız oranlarını kullandığı için sonuç Ω'dur.
- Formülün yaygın verilen geçerlilik aralığı bağlayıcıdır; aralık dışı satır INVALID_INPUT'tur (kırpma ya da uyarıyla hesap yapılmaz). Sınırlar dahildir (kapalı aralık; uçlar sınanabilir olsun diye seçilmiştir):
  - 0.1 ≤ w/h ≤ 2.0; kesin olarak 0.1·h ≤ w ≤ 2·h karşılaştırmasıyla sınanır (bölme yapılmaz),
  - 1 ≤ εr ≤ 15.
  - t/h ve t/w için ayrı sınır uygulanmaz.
- ln içi: q = 5.98·h/(0.8·w + t). q ≤ 1 olan satır (formül sıfır ya da eksi empedans verirdi) INVALID_INPUT'tur. Bu, kesin olarak 5.98·h ≤ 0.8·w + t karşılaştırmasıyla, ln'den önce sınanır; q = 1 de geçersizdir. w/h ≤ 2 iken bu ancak t ≥ 4.38·h gibi kalın bakırda olur. Sıfır ya da eksi empedans hiçbir zaman hesaplanmaz, kırpılıp `0` yapılmaz. q > 1 olan her satır geçerlidir; q 1'e çok yakınsa küçük ama pozitif empedans çıkar.
- Kesin karşılaştırmalar: 0.1·h, 2·h, 5.98·h, 0.8·w + t desen gereği en çok 43 anlamlı basamaklıdır ve prec=50 bağlamında (ya da Fraction ile) kesin hesaplanır; karşılaştırmada yuvarlama yoktur.
- `constant` değerleri satır olmasa da doğrulanır: desen, w > 0, h > 0, t > 0, 1 ≤ εr ≤ 15; `width` ve `height` ikisi de sabitse w/h aralığı; `width`, `height`, `thickness` üçü de sabitse q > 1 koşulu. Bir tarafı sütun olan ilişki yalnız satırlarda denetlenir. `column` değerleri her satırda ayrı doğrulanır ve satırdan satıra farklı olabilir.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz); satır olmasa da doğrulanır.
- Denetim sırası: önce desen ve tek değer koşulları, sonra w/h aralığı, sonra q > 1; geçmeyen satır için karekök, bölme ya da ln hiç çalıştırılmaz.

## Hesap yolu (bağlayıcıdır)

Kayan nokta ve `**` kesirli üs kullanılmaz. w, h, t, εr metinden kesin Decimal'e çevrilir.

Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Her adım tam olarak bu sırayla, bu bağlamda yapılır:

1. a = K.add(εr, Decimal("1.41"))
2. r = K.sqrt(a)
3. c = K.divide(Decimal(87), r)
4. n = K.multiply(Decimal("5.98"), h)
5. m1 = K.multiply(Decimal("0.8"), w)
6. m = K.add(m1, t)
7. q = K.divide(n, m)
8. L = K.ln(q)
9. Z50 = K.multiply(c, L)
10. Z = Z50, `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır; yuvarlama yeterli duyarlıklı bir bağlamda (ör. prec=100) `quantize` ile yapılır, yalnız bu son adımda `half_up` kullanılır.

`sqrt` ve `ln` Python `decimal`'de doğru yuvarlanır (ROUND_HALF_EVEN); öteki adımlar da bağlamın tanımlı yuvarlamasıyla yapıldığından Z50 her platformda bayt bayt aynıdır. `half_up` matematiksel kesin değere değil Z50'ye uygulanır. Başka işlem sırası (ör. önce ln sonra bölme, 87/√ yerine 87·(εr+1.41)^-0.5, ya da `**`) son basamakta farklı Z50 verebilir ve bu sözleşmeye aykırıdır.

- 32 tam basamak sınırı: yuvarlanmış Z 32 tam basamağı aşarsa (≥ 10^32) girdi geçersizdir. Geçerlilik aralığı içinde q < 74.75 ve c ≤ 87/√2.41 olduğundan Z < 242 Ω'dur ve bu hiç oluşmaz; kural yine de bağlayıcıdır. Alt taşma tuzak değildir.
- Yuvarlanmış sonucun sıfır olması geçerlidir: q > 1 ama 1'e çok yakınsa Z50 > 0 iken `0.00` gibi yazılabilir. `-0` yazılmaz.
- Yazım: her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz).

## Çıkış

- `{"table": ortak tablo}`; sütunlar: girdi sütunları aynı sırayla, sonra `output_column`. Satırlar girdi sırasıyla; diğer hücreler birebir korunur.
- Satırsız tablo: yalnız `output_column` adı eklenir, satır yoktur.

## Adlar, hücreler ve ortak kurallar

- Adlar boş olmayan JSON dizgileridir; kırpma yapılmaz, harf duyarlıdır (`W` ile `w` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve tabloda birebir aranır.
- `column` olarak verilen adlar tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez); `output_column` tabloda yoktur (satır olmasa da).
- Boş hücre (`""`) ya da boşluk içeren hücre adı geçen sütunlarda ondalık desene uymadığı için geçersizdir; varsayılan değer yoktur.
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız ortak tablo şemasındaki "her hücre JSON dizgisi" kuralı uygulanır) ve aynen taşınır.
- Anahtar teklik denetimi yoktur: aynı hat ya da katman adının birden çok satırda geçmesi serbesttir; satırlar bağımsız hesaplanır, birleştirme yapılmaz. Girdi JSON'unda yinelenen anahtar standart gereği `INVALID_JSON` hatasıdır (bu becerinin kuralı değildir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; başta/sonda boşluk, `+`, üs gösterimi, virgül geçersiz; `-0` sıfırdır ve > 0 kurallarıyla geçersizdir); hücreler ve `constant` değerleri buna uyar.
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Örnekler (elle hesaplı; ara değerler adımların 50 basamaklı sonuçlarıdır)

1. Bütün parametreler sabit, `decimals` 2. Girdi: `{"table":{"columns":["net"],"rows":[["CLK"]]},"width":{"constant":"0.3"},"height":{"constant":"0.2"},"thickness":{"constant":"0.035"},"er":{"constant":"4.3"},"output_column":"Z0","decimals":2}`.
   Hesap: w/h = 1.5; a = 5.71; r = √5.71 = `2.3895606290697041027024598960419273218234209318777`; c = 87/r = `36.408366852725789305624170044771922416574014198487`; n = 1.196; m = 0.24 + 0.035 = 0.275; q = `4.3490909090909090909090909090909090909090909090909`; L = ln q = `1.4699668368440057524312422718743632805257389658467`; Z50 = `53.519091857157477541518528135330977604701153036627` → `53.52`. (Kaba denetim: 87/2.3896 ≈ 36.41; ln 4.349 ≈ 1.470; çarpım ≈ 53.5 Ω.)
   Çıktı: `{"ok":true,"result":{"table":{"columns":["net","Z0"],"rows":[["CLK","53.52"]]}}}`, çıkış 0.
2. Genişlik, dielektrik kalınlığı ve εr sütundan, bakır kalınlığı sabit, `decimals` 2. Girdi: `{"table":{"columns":["net","w","h","er"],"rows":[["A","0.15","0.1","4.5"],["B","0.4","0.2","3.66"],["C","0.02","0.2","15"]]},"width":{"column":"w"},"height":{"column":"h"},"thickness":{"constant":"0.035"},"er":{"column":"er"},"output_column":"Z0","decimals":2}`.
   Hesap:
   - A: w/h = 1.5; a = 5.91, r = `2.4310491562286436004808868011139336709015521599684`, c = `35.787018035853129144134881843809175866063458192427`; n = 0.598, m = 0.12 + 0.035 = 0.155, q = `3.8580645161290322580645161290322580645161290322581`, L = `1.3501656370313851157475487370651464413476081092118`, Z50 = `48.318402003831308652649002275894499562502380051622` → `48.32`.
   - B: w/h = 2.0 (üst sınır, kabul); a = 5.07, r = `2.2516660498395404815856802439576340770256468299535`, c = `38.638056476536493470996879925900229724108732585001`; n = 1.196, m = 0.32 + 0.035 = 0.355, q = `3.3690140845070422535211267605633802816901408450704`, L = `1.2146201450351612497644906505526461231134706473421`, Z50 = `46.930561761407507151719778826502387615088318042365` → `46.93`.
   - C: w/h = 0.1 (alt sınır, kabul), εr = 15 (üst sınır, kabul); a = 16.41, r = `4.0509258201058187236799120648571583097548259035471`, c = `21.476571989592091953696060307286579704367449945679`; n = 1.196, m = 0.016 + 0.035 = 0.051, q = `23.450980392156862745098039215686274509803921568627`, L = `3.1549123017862512740499246614962156191629549579126`, Z50 = `67.756701170162116966080530704294437853293034892142` → `67.76`.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["net","w","h","er","Z0"],"rows":[["A","0.15","0.1","4.5","48.32"],["B","0.4","0.2","3.66","46.93"],["C","0.02","0.2","15","67.76"]]}}}`, çıkış 0.
3. Ayrı bakır kalınlığıyla: örnek 2'nin A satırı `thickness` `{"constant":"0.018"}` ile: m = 0.12 + 0.018 = 0.138, q = `4.3333333333333333333333333333333333333333333333333`, L = `1.4663370687934270446582422046427929001577773869374`, Z50 = `52.475831127550384225154251963870125988959333442071` → `52.48`.
4. ln içi 1'e yakın (geçerli): w = `0.2`, h = `0.1`, t = `0.437`, εr = `4.3`, `decimals` 2: w/h = 2.0; 5.98·h = 0.598 > 0.8·w + t = 0.597; q = `1.0016750418760469011725293132328308207705192629816`, L = `0.0016736405580296494721058660426283847845525555687016`, Z50 = `0.060934519416344182691875299622974508474046205429556` → `0.06`, çıkış 0.
5. Satırsız: örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["net","Z0"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `er` `{"constant":"16"}`, `width` `{"constant":"0.5"}` ile `height` `{"constant":"0.2"}` (w/h = 2.5) ya da aşağıdaki q = 1 girdisi (üçü de sabit) INVALID_INPUT verir.
6. Geçersiz (her biri INVALID_INPUT, çıkış 2): w = `0.2`, h = `0.1`, t = `0.438` (5.98·h = 0.598 = 0.8·w + t, q = 1, Z0 = 0 olurdu); t = `0.5` aynı w, h ile (q < 1); w = `0.41`, h = `0.2` (w/h = 2.05); w = `0.019`, h = `0.2` (w/h = 0.095); εr = `0.99999999`, `15.00000001`; w, h ya da t hücresi `"0"`, `"-0.1"`, `""`, `" 0.3"`, `"0,3"`, `"3e-1"`; P nesnesinde iki alan ya da hiç alan yok; aynı sütun hem `width` hem `height` için verilmiş; `output_column` tabloda zaten var; `decimals` `9`, `-1` ya da `2.0`; fazladan alan (ör. `"unit"`).
