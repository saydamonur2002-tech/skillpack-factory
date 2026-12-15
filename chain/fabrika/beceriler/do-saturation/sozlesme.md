# do-saturation 0.1.0 sözleşmesi

Görev: her satırda su sıcaklığı, tuzluluk ve barometrik basınçtan Benson ve Krause (1984) denklemiyle oksijenin çözünürlüğünü (doygunluk derişimi, mg/L) ve ölçülen çözünmüş oksijenin bu değere göre doygunluk yüzdesini hesaplar ve iki sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: B. B. Benson ve D. Krause Jr., "The concentration and isotopic fractionation of oxygen dissolved in freshwater and seawater in equilibrium with the atmosphere", Limnology and Oceanography 29(3), 1984; denklemin mg/L biçimi, tuzluluk düzeltmesi ve basınç düzeltmesi USGS Office of Water Quality Technical Memorandum 2011.03 ("Change to solubility equations for oxygen in water") ve USGS Techniques of Water-Resources Investigations Book 9, Chapter A6.2 (Dissolved oxygen) ile kamuya açıktır (ABD hükümeti yayınları, kamu malı); APHA Standard Methods 4500-O aynı biçimi kullanır, ama telifli olduğundan ondan tablo ya da metin alınmamıştır. Denklemdeki katsayılar denklemin parçasıdır (tablo değildir) ve aşağıda tam yazılmıştır; USGS DOTABLES tabloları ve uygulama bağlamındaki depolardan (ör. alexiwach/dissolved-oxygen-saturation) kod ya da tablo alınmamıştır. Bu oturumda ağ olmadığı için katsayılar kaynak belgeyle yeniden karşılaştırılamadı; bağlayıcı olan bu sözleşmedeki denklemler ve işlem sırasıdır.

Girdi: `{"table": ortak tablo, "temperature_column": ad, "salinity_column": ad, "pressure_column": ad, "do_column": ad, "decimals": 0–8 tam sayı}`; beş alanın hepsi zorunludur (varsayılan değer yoktur); başka alan yok; dört sütun adı birbirinden farklıdır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: bir satırın (bir ölçümün) t, S ve P değerlerinden doygunluk derişimi Cp ve ölçülen DO'nun Cp'ye oranı olarak doygunluk yüzdesi.
- Su kalitesi sınırları (ör. en düşük kabul edilebilir DO ya da yüzde) beceriye gömülmez; sınır karşılaştırması zincirde table-threshold-flag'in işidir.
- Kapsam dışı: iletkenlikten (özgül iletkenlik) tuzluluk hesabı, rakımdan basınç hesabı, mmHg/kPa/hPa'dan atm'ye dönüşüm, µmol/kg ya da mL/L birimleri, Garcia-Gordon ya da Weiss denklemleri, oksijen tüketimi ya da havalandırma hesabı. Bunlar ayrı becerilerin ya da zincir adımlarının işidir.

## Birimler (bağlayıcı)

- t: su sıcaklığı, °C. S: tuzluluk, ‰ (binde) ya da g/kg; pratik tuzluluk (PSU) aynı sayı olarak verilir, beceri ayırt etmez. P: barometrik basınç, atm (standart atmosfer; 760 mmHg = 1 atm). DO: ölçülen çözünmüş oksijen, mg/L.
- Çıktılar: `do_saturation_mgl` mg/L; `saturation_pct` yüzde (`93.48` = %93.48).
- Beceri birim dönüşümü yapmaz ve birimi denetleyemez: P mmHg ya da kPa verilirse aralık dışı kalır ve girdi geçersiz olur; t °F verilirse aralık içindeyse sonuç yanlış çıkar, beceri bunu sezmez.

## Girdi değerleri

- t (`temperature_column`): ondalık metin, 0 ≤ t ≤ 40 (iki uç dahil). Denklemin geçerlik aralığı 0–40 °C'dir; buz noktası altı aşırı soğumuş su desteklenmez.
- S (`salinity_column`): ondalık metin, 0 ≤ S ≤ 40 (iki uç dahil). Tatlı su için `0` verilir; eksik tuzluluk 0 sayılmaz, boş hücre geçersizdir.
- P (`pressure_column`): ondalık metin, 0.5 ≤ P ≤ 1.1 (iki uç dahil). Bu aralık deniz seviyesinin altından yaklaşık 5000 m rakıma kadar olan makul barometrik basınçları kapsar ve P'nin su buharı basıncından (40 °C'de yaklaşık 0.073 atm) her zaman büyük olmasını güvenceye alır.
- DO (`do_column`): ondalık metin, DO ≥ 0; üst sınır yoktur (yalnız 32 tam basamak kuralı). Aşırı doygunluk (yüzde > 100) geçerlidir.
- `-0` sıfırdır ve sıfırın geçerli olduğu her yerde geçerlidir (t, S, DO için `-0` geçerli ve 0'dır).
- Dört değer de yalnız sütundan verilir; sabit değer alanı yoktur (sabit basınç gerekiyorsa tabloya zincirde sütun olarak eklenir).
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); iki çıkış sütununa aynı değer uygulanır; satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Kayan nokta, `math` modülü, `power` ve `**` ile kesirli üs YASAKTIR. Girdi metinleri kesin Decimal'e çevrilir (çevirme yuvarlamaz). Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Aşağıdaki sabitler kesin Decimal metinleridir: `273.15`, `-139.34411`, `157570.1` (= 1.575701×10^5), `66423080` (= 6.642308×10^7), `12438000000` (= 1.243800×10^10), `862194900000` (= 8.621949×10^11), `0.017674`, `10.754`, `2140.7`, `11.8571`, `3840.70`, `216961`, `0.000975`, `0.00001426` (= 1.426×10^−5), `0.00000006436` (= 6.436×10^−8), `1`, `100`. Her satırda her adım tam olarak bu sırayla ve bu bağlamda (K.add, K.subtract, K.multiply, K.divide, K.ln, K.exp) yapılır; işlenen sırası yazıldığı gibidir.

Mutlak sıcaklık ve kuvvetleri:
1. T = K.add(t, 273.15)  (K)
2. T2 = K.multiply(T, T); T3 = K.multiply(T2, T); T4 = K.multiply(T3, T)

Tatlı su, 1 atm çözünürlüğü (ln C0 = −139.34411 + 1.575701×10^5/T − 6.642308×10^7/T² + 1.243800×10^10/T³ − 8.621949×10^11/T⁴):
3. a1 = K.divide(157570.1, T); a2 = K.divide(66423080, T2); a3 = K.divide(12438000000, T3); a4 = K.divide(862194900000, T4)
4. l1 = K.add(-139.34411, a1); l2 = K.subtract(l1, a2); l3 = K.add(l2, a3); lnC0 = K.subtract(l3, a4)

Tuzluluk düzeltmesi (ln Cs = ln C0 − S × (0.017674 − 10.754/T + 2140.7/T²)):
5. b1 = K.divide(10.754, T); b2 = K.divide(2140.7, T2); f1 = K.subtract(0.017674, b1); f = K.add(f1, b2)
6. g = K.multiply(S, f); lnCs = K.subtract(lnC0, g)
7. Cs = K.exp(lnCs)  (mg/L, 1 atm)

Su buharı basıncı (ln Pwv = 11.8571 − 3840.70/T − 216961/T², atm) ve θ (θ = 0.000975 − 1.426×10^−5·t + 6.436×10^−8·t², t °C):
8. c1 = K.divide(3840.70, T); c2 = K.divide(216961, T2); c3 = K.subtract(11.8571, c1); lnPwv = K.subtract(c3, c2)
9. Pwv = K.exp(lnPwv)
10. h1 = K.multiply(0.00001426, t); h2 = K.multiply(t, t); h3 = K.multiply(0.00000006436, h2); h4 = K.subtract(0.000975, h1); θ = K.add(h4, h3)

Basınç düzeltmesi (Cp = Cs × P × ((1 − Pwv/P)(1 − θ·P)) / ((1 − Pwv)(1 − θ))):
11. u1 = K.divide(Pwv, P); u2 = K.subtract(1, u1); u3 = K.multiply(θ, P); u4 = K.subtract(1, u3); u5 = K.multiply(u2, u4)
12. v1 = K.subtract(1, Pwv); v2 = K.subtract(1, θ); v3 = K.multiply(v1, v2)
13. w1 = K.divide(u5, v3); w2 = K.multiply(P, w1)
14. Cp50 = K.multiply(Cs, w2)  (mg/L)

Doygunluk yüzdesi (Cp'nin 50 basamaklı değerinden; yuvarlanmış Cp'den değil):
15. p1 = K.multiply(DO, 100); pct50 = K.divide(p1, Cp50)

Yuvarlama:
16. Cp50 ve pct50 ayrı ayrı `decimals` kesir basamağına `half_up` ile yuvarlanır (`quantize`, ROUND_HALF_UP; yuvarlamayı kendisi bozmayacak yeterli duyarlıklı bir bağlamda, ör. prec=100). `half_up` yalnız bu son adımda kullanılır ve 50 basamaklı değerlere uygulanır, matematiksel kesin değere değil.

Notlar:
- `ln` ve `exp` Python `decimal`'de doğru yuvarlanır (ROUND_HALF_EVEN); öteki adımlar da K'nin tanımlı yuvarlamasıyla yapıldığından Cp50 ve pct50 her platformda bayt bayt aynıdır. Başka işlem sırası (ör. T'nin kuvvetlerini `power` ile almak, ln C0'ı Horner biçiminde 1/T üzerinden toplamak, Cs'yi önce tuzluluksuz exp alıp sonra çarpanla düzeltmek, basınç kesrini tek bölme yerine parçalara ayırmak) son basamakta farklı sonuç verebilir ve bu sözleşmeye aykırıdır.
- S = 0 ise g = 0 ve lnCs = lnC0 olur. P = 1 ise u1 = Pwv, u5 ile v3 aynı adımlarla aynı değeri verir, w1 = 1 kesin çıkar ve Cp50 = Cs olur.
- Seçilen aralıklarda T > 0, Cp50 > 0 ve bütün paydalar pozitiftir; sıfıra bölme oluşmaz. DO = 0 ise pct50 = 0'dır.
- Kaba denetim: t = 20, S = 0, P = 1 için Cp ≈ 9.09 mg/L; t = 0 için ≈ 14.62 mg/L.

Yazım ve sınır:
- İki sütun da her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). İki değer de ≥ 0'dır; `-0` ya da `0E-…` biçimi yazılmaz (DO = 0 ise `0.00` gibi).
- 32 tam basamak sınırı: yuvarlanmış `saturation_pct` ya da `do_saturation_mgl` değerinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük DO) bütün girdi geçersizdir. K'de doğan `InvalidOperation` ya da `Overflow` ve son `quantize` adımında doğan `InvalidOperation` da INVALID_INPUT'tur. Alt taşma tuzak değildir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`20.0` yine `20.0`), ardından sırasıyla `do_saturation_mgl` ve `saturation_pct`. Satır sayısı ve sırası değişmez.
- `do_saturation_mgl` ya da `saturation_pct` girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `Saturation_pct` farklı addır).
- Satırlar bağımsızdır: aynı istasyon, aynı zaman ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar sütunu ve teklik denetimi yoktur.
- Satırsız tablo: yalnız iki sütun adı eklenir, `rows` boş kalır. `decimals`, adı geçen sütunların varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`DO` ile `do` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Adı geçen dört sütun tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez). Sütun adı alanları JSON metnidir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 20"`), `+20`, `.5`, `20.`, `20,5`, `1e2`, `NaN` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: sabit bağlam ve sabit işlem sırası; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (ara değerler adımların 50 basamaklı sonuçlarıdır)

Örnek 1 (`decimals` 2; tatlı su 1 atm, deniz suyu 1 atm, acı su düşük basınç ve aşırı doygunluk):

Girdi: `{"table":{"columns":["nokta","sicaklik","tuzluluk","basinc","do"],"rows":[["H1","20","0","1","8.5"],["H2","25","35","1","6"],["H3","10","5","0.85","11.2"]]},"temperature_column":"sicaklik","salinity_column":"tuzluluk","pressure_column":"basinc","do_column":"do","decimals":2}`

Hesap:
- H1: T = 293.15; lnC0 = `2.20744176398679883037266536389123766054970924198`; S = 0 → lnCs = lnC0; Cs = `9.0924260428858767873338684286336308619896960986230`; Pwv = `0.023074251459999372689639410658800601300689898163525`; θ = `0.00071554400`; P = 1 → w1 = 1; Cp50 = `9.0924260428858767873338684286336308619896960986230` → `9.09`; pct50 = `93.484400751882886681399317799984049717490300015741` → `93.48`.
- H2: T = 298.15; lnC0 = `2.11184298641066761823066210028619357579389388617`; lnCs = `1.9128135956334703514700083522543861605714684024397`; Cs = `6.7721160145811427986575215944393209893110894285315`; Pwv = `0.031261821447085057180856116167787845791047972347178`; θ = `0.00065872500`; w1 = 1; Cp50 = Cs → `6.77`; pct50 = `88.598600305743604684380856379845880646855553971314` → `88.60`.
- H3: T = 283.15; lnC0 = `2.42373555234099561853596647988194944865118633672`; lnCs = `2.3917613897780375694271680423351274130946748039333`; Cs = `10.932733799184598552252354533196954815944920770794`; Pwv = `0.012116127253103961471601624298719886359136343875503`; θ = `0.00083883600`; w1 = `0.99796129466406709224135698567216801788855072948986`; Cp50 = `9.2738783999840868312971653985242961404659467985992` → `9.27`; pct50 = `120.76932128007218884643307611038029074073465445969` → `120.77`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["nokta","sicaklik","tuzluluk","basinc","do","do_saturation_mgl","saturation_pct"],"rows":[["H1","20","0","1","8.5","9.09","93.48"],["H2","25","35","1","6","6.77","88.60"],["H3","10","5","0.85","11.2","9.27","120.77"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 1; aralık uçları t = 0, t = 40, S = 40, P = 1.1, DO = 0; adı geçmeyen sütunda boş hücre denetlenmez):

Girdi: `{"table":{"columns":["T","S","P","DO","not"],"rows":[["0","0","1","14.6",""],["40","40","1.1","0","x"],["15.5","0","0.95","10.08",""]]},"temperature_column":"T","salinity_column":"S","pressure_column":"P","do_column":"DO","decimals":1}`

Hesap:
- 1. satır: T = 273.15; lnC0 = `2.68244747733451064311006448502423937278379092916`; Cs = `14.620833700218102484925040539388015573714713783520`; θ = `0.00097500000`; w1 = 1; Cp50 = `14.620833700218102484925040539388015573714713783520` → `14.6`; pct50 = `99.857506756144885885547400502395352303016619387950` → `99.9`.
- 2. satır: T = 313.15; lnC0 = `1.858283796443920908620560737198196805770647307193`; lnCs = `1.6517841411781908871641840929063646915482713628090`; Cs = `5.2162781065586002991005506177128201814335090932130`; Pwv = `0.072795832788313348450827771244519554710482682632288`; θ = `0.00050757600`; w1 = `1.0070862282337340726567748875894918416831617178012`; Cp50 = `5.7785660281275352383508730695067373306858960435080` → `5.8`; DO = 0 → pct50 = 0 → `0.0`.
- 3. satır: T = 288.65; lnC0 = `2.30019069914832607631333071568954051429609017943`; Cs = `9.9760847042870151422737117450214372945981653058072`; Pwv = `0.017376804802982015729727149648787724924339531570214`; θ = `0.0007694324900`; w1 = `0.99910772341805807318666091988285414385170243774629`; Cp50 = `9.4688241136496152473505207852910298401388118737211` → `9.5`; pct50 = `106.45461230470375943882273629338284203711808930566` → `106.5`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["T","S","P","DO","not","do_saturation_mgl","saturation_pct"],"rows":[["0","0","1","14.6","","14.6","99.9"],["40","40","1.1","0","x","5.8","0.0"],["15.5","0","0.95","10.08","","9.5","106.5"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 2'nin `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["T","S","P","DO","not","do_saturation_mgl","saturation_pct"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9`, adı geçen bir sütunun tabloda olmaması ya da tabloda `saturation_pct` sütunu bulunması INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): t `"-0.1"` ya da `"40.01"`; S `"-1"` ya da `"40.5"`; P `"0.49"`, `"1.11"`, `"0"` ya da `"760"` (mmHg); DO `"-0.01"`; adı geçen sütunda `""`, `" 20"`, `"20,5"`, `"1e2"`; iki parametreye aynı sütun adı (ör. `salinity_column` ile `pressure_column` aynı); adı geçen sütun tabloda yok; tabloda `do_saturation_mgl` ya da `saturation_pct` adlı sütun var; `decimals` `-1`, `2.0` ya da `"2"`; zorunlu alan eksik (ör. `salinity_column` yok); fazladan alan (ör. `"pressure":"1"` ya da `"output_column":"cs"`); Örnek 1'in H1 satırında DO `"10000000000000000000000000000000"` (10^31; yüzde ≈ 1.1 × 10^32, 32 tam basamağı aşar).
