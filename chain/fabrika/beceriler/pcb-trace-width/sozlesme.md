# pcb-trace-width 0.1.0 sözleşmesi

Görev: her satırda akım, izin verilen sıcaklık artışı, bakır kalınlığı ve katman türünden IPC-2221 eğri uydurma formülüyle gereken iletken iz genişliğini mil ve mm olarak hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: yaygın yayımlanmış IPC-2221 akım taşıma eğrisi uydurması I = k·ΔT^0.44·A^0.725 (I amper, ΔT °C, A mil² kesit alanı; dış katman k = 0.048, iç katman k = 0.024). Eğrilerin kamu malı kökeni ABD hükümeti belgeleridir: ABD Ulusal Standartlar Bürosu (NBS) 1950'lerdeki iletken ısınma ölçümleri ve bunları taşıyan MIL-STD-275 "Printed Wiring for Electronic Equipment" (ABD Savunma Bakanlığı) iletken akım grafikleri. Yalnız formül ve sabitler alınmıştır; IPC standart metni, grafiği ya da tablosu kopyalanmamış, uygulama bağlamındaki depolardan kod alınmamıştır.

Girdi: `{"table": ortak tablo, "current": P, "temp_rise": P, "copper_thickness_um": P, "layer": L, "decimals": 0–8 tam sayı}`; burada P = `{"column": ad} | {"constant": ondalık metin}`, L = `{"column": ad} | {"constant": "external" | "internal"}`; hepsi zorunludur; her P ve L nesnesinde tam olarak bir alan (`column` ya da `constant`); başka alan yok.

## Kapsam

- Tek işlev: bir satırın parametrelerinden tek gereken iz genişliği (aynı değerin iki birimde yazımı). Kesit alanı, direnç, gerilim düşümü, akım ya da sıcaklık artışının ters yönden hesabı, IPC-2152 yöntemi, kaplama ve lehim maskesi etkisi kapsam dışıdır.
- Bakır kalınlığı birimi bağlayıcı olarak mikrometredir (µm). oz/ft² birimi kabul edilmez; bakır ağırlığı oz/ft² olarak tutuluyorsa önce zincirde µm'ye çevrilir (ör. table-column-multiply ile; 1 oz/ft² için yaygın anma değeri 35 µm'dir, bu katsayı becerinin parçası değildir). µm → mil dönüşümü kesindir: 1 mil = 25.4 µm, 1 mil = 0.0254 mm.

## Girdi değerleri, birimler ve geçerlilik aralığı

- `current` I: amper.
- `temp_rise` ΔT: iletkenin ortam üzerindeki izin verilen sıcaklık artışı, °C.
- `copper_thickness_um` t: bakır kalınlığı, µm.
- `layer`: tam olarak `external` (dış katman, k = 0.048) ya da `internal` (iç katman, k = 0.024) metni; birebir, harf duyarlı, kırpma yok (`External`, `EXTERNAL`, `ext`, `outer`, `inner`, `" external"`, `""` geçersiz). `column` verilirse o sütunun her hücresi bu iki metinden biridir.
- Formülün yaygın verilen geçerlilik aralığı bağlayıcıdır; aralık dışı satır INVALID_INPUT'tur (kırpma ya da uyarıyla hesap yapılmaz). Sınırlar dahildir:
  - 0 < I ≤ 35 (I = 0 ya da eksi geçersiz),
  - 10 ≤ ΔT ≤ 100,
  - 17.5 ≤ t ≤ 105 (yaygın verilen 0.5–3 oz/ft² aralığının 35 µm/oz anma değeriyle karşılığı),
  - hesaplanan genişlik W50 ≤ 400 mil (aşağıdaki hesap yolunun adım 10 değeri; W50 = 400 kabul edilir, W50 > 400 geçersizdir). Bu denetim yuvarlanmamış W50 ile yapılır.
- `constant` değerleri satır olmasa da doğrulanır (desen, aralık ve `layer` metni). Dört parametrenin dördü de sabitse genişlik sınırı denetimi de satır olmasa da yapılır (hesap yolu adım 1–10 bir kez çalıştırılır). `column` değerleri her satırda ayrı doğrulanır ve satırdan satıra farklı olabilir.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz); satır olmasa da doğrulanır. İki çıkış sütunu aynı `decimals` değerini kullanır.
- Denetim sırası: önce desen ve aralıklar (I, ΔT, t, `layer`); geçmeyen satır için ln/exp hiç çalıştırılmaz. Sonra hesap ve W50 sınırı.

## Hesap yolu (bağlayıcıdır)

Formül A için çözülür: A = (I / (k·ΔT^0.44))^(1/0.725), yani ln A = (ln I − ln k − 0.44·ln ΔT) / 0.725; genişlik W = A / (t/25.4) mil. Kayan nokta ve `**` kesirli üs kullanılmaz. I, ΔT, t metinden kesin Decimal'e çevrilir; k = `Decimal("0.048")` ya da `Decimal("0.024")`.

Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Her adım tam olarak bu sırayla, bu bağlamda yapılır:

1. lI = K.ln(I)
2. lk = K.ln(k)
3. lT = K.ln(ΔT)
4. u = K.multiply(Decimal("0.44"), lT)
5. v = K.subtract(lI, lk)
6. w = K.subtract(v, u)
7. x = K.divide(w, Decimal("0.725"))
8. A = K.exp(x)  (kesit alanı, mil²)
9. m = K.multiply(A, Decimal("25.4"))
10. W50 = K.divide(m, t)  (genişlik, mil)
11. M50 = K.multiply(W50, Decimal("0.0254"))  (genişlik, mm)
12. `width_mil` = W50, `width_mm` = M50; her biri `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır. Yuvarlama yeterli duyarlıklı bir bağlamda (ör. prec=100) `quantize` ile yapılır; `half_up` yalnız bu son adımda kullanılır.

`ln` ve `exp` Python `decimal`'de doğru yuvarlanır (ROUND_HALF_EVEN); öteki adımlar da bağlamın tanımlı yuvarlamasıyla yapıldığından W50 ve M50 her platformda bayt bayt aynıdır. `half_up` matematiksel kesin değere değil W50'ye ve M50'ye uygulanır. `width_mm` yuvarlanmış `width_mil`'den değil M50'den türetilir. Başka işlem sırası (ör. önce t/25.4 bölmesi, ya da `exp(x)` yerine `**`) son basamakta farklı sonuç verebilir ve bu sözleşmeye aykırıdır.

- 32 tam basamak sınırı: yuvarlanmış sonuç 32 tam basamağı aşarsa (≥ 10^32) girdi geçersizdir. Geçerlilik aralığı içinde W50 ≤ 400 olduğundan bu hiç oluşmaz; kural yine de bağlayıcıdır. Alt taşma tuzak değildir.
- Yuvarlanmış sonucun sıfır olması geçerlidir: çok küçük akımda (ör. I = `0.00000001`) W50 > 0 ama yarım birimden küçükse `0.00` gibi yazılır. `-0` yazılmaz.
- Yazım: her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz).

## Çıkış

- `{"table": ortak tablo}`; sütunlar: girdi sütunları aynı sırayla, sonra sabit adlarla `width_mil`, `width_mm` (bu sırada, harf duyarlı). Satırlar girdi sırasıyla; diğer hücreler birebir korunur.
- Bu iki addan biri girdi tablosunda varsa girdi geçersizdir (satır olmasa da). `Width_mil`, `width_MM` gibi harf farkı olan adlar çakışma sayılmaz.
- Satırsız tablo: yalnız iki sütun adı eklenir, satır yoktur.

## Adlar, hücreler ve ortak kurallar

- Adlar boş olmayan JSON dizgileridir; kırpma yapılmaz, harf duyarlıdır (`I` ile `i` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve tabloda birebir aranır.
- `column` olarak verilen adlar tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Boş hücre (`""`) ya da boşluk içeren hücre adı geçen sütunlarda geçersizdir (sayısal sütunlarda ondalık desene, `layer` sütununda iki izinli metne uymaz); varsayılan değer yoktur.
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız ortak tablo şemasındaki "her hücre JSON dizgisi" kuralı uygulanır) ve aynen taşınır.
- Anahtar teklik denetimi yoktur: aynı ağ ya da iz adının birden çok satırda geçmesi serbesttir; satırlar bağımsız hesaplanır, birleştirme yapılmaz. Girdi JSON'unda yinelenen anahtar standart gereği `INVALID_JSON` hatasıdır (bu becerinin kuralı değildir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; başta/sonda boşluk, `+`, üs gösterimi, virgül geçersiz; `-0` sıfırdır ve I > 0 kuralıyla geçersizdir); sayısal hücreler ve sayısal `constant` değerleri buna uyar.
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Örnekler (elle hesaplı; ara değerler adımların 50 basamaklı sonuçlarıdır)

1. Bütün parametreler sabit, dış katman, `decimals` 2. Girdi: `{"table":{"columns":["net"],"rows":[["VCC"]]},"current":{"constant":"1"},"temp_rise":{"constant":"10"},"copper_thickness_um":{"constant":"35"},"layer":{"constant":"external"},"decimals":2}`.
   Hesap: lI = 0; lk = ln 0.048 = `-3.0365542680742461229898006412978606458538133706225`; lT = ln 10 = `2.3025850929940456840179914546843642076011014886288`; u = `1.0131374409173801009679162400611202513444846549967`; w = `2.0234168271568660220218844012367403945093287156258`; x = `2.7909197615956772717543233120506764062197637456908`; A = `16.296001347209484001495642034603847958720144086305` mil²; W50 = A·25.4/35 = `11.826240977689168389656837362255363947185475994061` → `11.83`; M50 = `0.30038652083330487709728366900128624425851109024915` → `0.30`. (Kaba denetim: 1 A, 10 °C, 1 oz dış katman için yaygın hesaplayıcılar ≈ 11.8 mil verir.)
   Çıktı: `{"ok":true,"result":{"table":{"columns":["net","width_mil","width_mm"],"rows":[["VCC","11.83","0.30"]]}}}`, çıkış 0.
2. Akım, sıcaklık, kalınlık ve katman sütundan, `decimals` 3. Girdi: `{"table":{"columns":["net","I","dT","t","layer"],"rows":[["N1","1","10","35","internal"],["N2","2","30","35","internal"],["N3","0.5","10","17.5","external"],["N4","3","45","105","external"]]},"current":{"column":"I"},"temp_rise":{"column":"dT"},"copper_thickness_um":{"column":"t"},"layer":{"column":"layer"},"decimals":3}`.
   Hesap:
   - N1: lk = ln 0.024 = `-3.7297014486341914324070327627560372139293135049828`; x = `3.7469848382300845950884365830274716725307984137739`; A = `42.393067148927360004657753081392564936953280319183`; W50 = `30.765254445221569831951626521924889982817523431634` → `30.765`; M50 = `0.78143746290862787373157131365689220556356509516350` → `0.781`.
   - N2: lI = ln 2 = `0.69314718055994530941723212145817656807550013436026`; lT = ln 30 = `3.4011973816621553754132366916068899122485920464515`; x = `4.0363059051900529332999182619409409939523215709026`; A = `56.616808166136525854861541325757605698847993441526`; W50 = `41.087626497710507334670947133549805278592543811851` → `41.088`; M50 = `1.0436257130418468863006420571921650540762506128210` → `1.044`.
   - N3: lI = `-0.69314718055994530941723212145817656807550013436026`; x = `1.8348546849612699484202100410738811399087290776076`; A = `6.2642237933702462604356099778131209414600550549170`; W50 = A·25.4/17.5 = `9.0920733915202431437179710535116155378905941939937` → `9.092`; M50 = `0.23093866414461417585043646475919503466242109252744` → `0.231`.
   - N4: lI = ln 3 = `1.0986122886681096913952452369225257046474905578227`; lT = ln 45 = `3.8066624897703197573912498070712390488205824699140`; x = `3.3934276706805725808729599491159188538210312299076`; A = `29.767811856006495799473955764359665113649854068443`; W50 = A·25.4/105 = `7.2009754394529999362536997753784332751114885079852` → `7.201`; M50 = `0.18290477616210619838084397429461220518783180810282` → `0.183`.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["net","I","dT","t","layer","width_mil","width_mm"],"rows":[["N1","1","10","35","internal","30.765","0.781"],["N2","2","30","35","internal","41.088","1.044"],["N3","0.5","10","17.5","external","9.092","0.231"],["N4","3","45","105","external","7.201","0.183"]]}}}`, çıkış 0.
3. Sınırlar (her biri geçerli, çıkış 0; örnek 1'in parametreleri değiştirilerek): I = `35`, ΔT = `100`, t = `105`, `external` → W50 = `131.3947292703503844207287198213520313432950506332` → `131.39`, `3.34`. I = `12`, ΔT = `10`, t = `35`, `external` → W50 = `364.2273724142689024440911996960044001982993033928` → `364.23`, `9.25`. I = `0.00000001` → W50 = `1.0923554141166746629378665813725324062005852372335E-10` → `0.00`, `0.00`.
4. Satırsız: örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["net","width_mil","width_mm"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `temp_rise` `{"constant":"5"}`, `layer` `{"constant":"inner"}` ya da dört sabitle W50 > 400 veren girdi (aşağıdaki 15 A örneği) INVALID_INPUT verir.
5. Geçersiz (her biri INVALID_INPUT, çıkış 2): I = `15`, ΔT = `10`, t = `35`, `external` (W50 = `495.49761023573016295608308922057397473034022855823` > 400); I = `35`, ΔT = `10`, t = `17.5`, `internal` (W50 ≈ 8295.44 > 400); I = `0`, `-1`, `35.00000001`; ΔT = `9.99999999`, `100.00000001`; t = `17.49999999`, `105.5`, `""`, `" 35"`, `"35,0"`; `layer` hücresi `External` ya da `""`; P nesnesinde iki alan (`{"column":"I","constant":"1"}`) ya da hiç alan yok; aynı sütun hem `current` hem `temp_rise` için verilmiş; tabloda `width_mil` adlı sütun var; `decimals` `9`, `-1` ya da `2.0`; fazladan alan (ör. `"copper_oz"`).
