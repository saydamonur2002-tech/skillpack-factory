# et0-penman-monteith 0.1.0 sözleşmesi

Görev: her satırda günlük en yüksek ve en düşük sıcaklık, ortalama bağıl nem, 2 m rüzgâr hızı, net radyasyon ve rakımdan FAO-56 Penman-Monteith günlük denklemiyle referans evapotranspirasyonu ET0'ı (mm/gün) hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: FAO Irrigation and Drainage Paper No. 56, "Crop evapotranspiration" (Allen, Pereira, Raes, Smith, 1998), Bölüm 2–3: Eş. 6 (günlük ET0), Eş. 7 (rakımdan atmosfer basıncı), Eş. 8 (psikrometrik sabit), Eş. 11–12 (doygun buhar basıncı), Eş. 13 (doygun buhar basıncı eğrisinin eğimi), Eş. 19 (ortalama bağıl nemden gerçek buhar basıncı) ve günlük adımda toprak ısı akısının sıfır alınması. Penman-Monteith yönteminin aynı denklemlerle anlatımı USDA NRCS National Engineering Handbook Part 623, Chapter 2 (1993; ABD hükümeti belgesi, kamu malı) ile de kamuya açıktır. Yalnız denklemler kendi sözlerimizle alınmıştır; FAO-56'nın yardımcı tabloları (doygun buhar basıncı, Δ, γ, radyasyon tabloları) kopyalanmamış, uygulama bağlamındaki depolardan (ör. remifabbri/ET0-Penman) kod alınmamıştır.

Girdi: `{"table": ortak tablo, "tmax_column": ad, "tmin_column": ad, "rh_mean_column": ad, "wind_speed_column": ad, "net_radiation_column": ad, "altitude": Z, "output_column": ad, "decimals": 0–8 tam sayı}`; burada Z = `{"column": ad} | {"constant": ondalık metin}` ve Z nesnesinde tam olarak bir alan; hepsi zorunludur; başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir satırın (bir günün) iklim değerlerinden o günün ET0'ı. Bitki su tüketimi ETc = ET0 × Kc (crop-water-requirement), dönem toplamı (table-group-sum) kapsam dışıdır.
- Net radyasyon Rn girdidir. Rn'nin enlem, gün sırası, güneşlenme süresi ya da global radyasyondan hesaplanması (FAO-56 Eş. 21–40) kapsam dışıdır.
- Nem yalnız ortalama bağıl nemle verilir (Eş. 19). Çiy noktası, RHmax/RHmin (Eş. 17–18), psikrometre ya da doğrudan gerçek buhar basıncı ea girdisi desteklenmez.
- Toprak ısı akısı G günlük adımda 0 alınır (girdi değildir); saatlik ya da aylık adım (G ≠ 0) kapsam dışıdır.
- Rüzgâr hızı 2 m yüksekliktedir; başka yükseklikten 2 m'ye dönüşüm (Eş. 47) kapsam dışıdır.
- Eksik veri tahmini (ör. yalnız sıcaklıkla Hargreaves) yapılmaz.

## Birimler (bağlayıcı)

- Tmax, Tmin: °C. RHmean: yüzde, 0–100 arası sayı (`73.5` = %73.5; `0.735` %0.735 olarak okunur, kesir olarak değil; beceri bunu sezmez). u2: m/s, 2 m yükseklikte. Rn: MJ/(m²·gün). Rakım z: deniz seviyesinden metre. ET0: mm/gün.
- Beceri birim dönüşümü yapmaz ve birimi denetleyemez (Rn W/m² verilirse sonuç yanlış çıkar).

## Girdi değerleri

- Tmax (`tmax_column`), Tmin (`tmin_column`): ondalık metin, −60 ≤ Tmin ≤ Tmax ≤ 60 (eşitlik kabul; `Tmin` > `Tmax` geçersiz; −60 ve 60 dahil).
- RHmean (`rh_mean_column`): ondalık metin, 0 ≤ RHmean ≤ 100 (iki uç dahil).
- u2 (`wind_speed_column`): ondalık metin, u2 ≥ 0; üst sınır yoktur.
- Rn (`net_radiation_column`): ondalık metin, işareti serbesttir (kış gününde negatif olabilir); sınır yoktur.
- z (`altitude`): ondalık metin, −500 ≤ z ≤ 9000 (iki uç dahil). `constant` ise JSON metnidir ve satır olmasa da desene ve aralığa uyar; `column` ise her satırda ayrı doğrulanır ve satırdan satıra farklı olabilir.
- `-0` sıfırdır (u2 `-0` geçerlidir ve 0'dır).
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Kayan nokta, `math` modülü, `power` ve `**` ile kesirli üs YASAKTIR. Girdi metinleri kesin Decimal'e çevrilir (çevirme yuvarlamaz). Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Aşağıdaki sabitler kesin Decimal metinleridir: `0.0065`, `293`, `5.26`, `101.3`, `0.000665`, `0.6108`, `17.27`, `237.3`, `4098`, `0.408`, `900`, `273`, `0.34`, `2`, `100`, `1`. Her adım tam olarak bu sırayla ve bu bağlamda (K.add, K.subtract, K.multiply, K.divide, K.ln, K.exp) yapılır; işlenen sırası yazıldığı gibidir.

Atmosfer basıncı ve psikrometrik sabit (FAO-56 Eş. 7, 8):
1. a1 = K.multiply(0.0065, z)
2. a2 = K.subtract(293, a1)
3. a3 = K.divide(a2, 293)
4. a4 = K.ln(a3)
5. a5 = K.multiply(5.26, a4)
6. a6 = K.exp(a5)
7. P = K.multiply(101.3, a6)  (kPa)
8. γ = K.multiply(0.000665, P)  (kPa/°C)

Doygun buhar basıncı işlevi e°(T) (Eş. 11), T için:
- b1 = K.multiply(17.27, T); b2 = K.add(T, 237.3); b3 = K.divide(b1, b2); b4 = K.exp(b3); e°(T) = K.multiply(0.6108, b4)  (kPa)

Sıcaklık ve buhar basınçları (Eş. 9, 12, 13, 19):
9. Tmean = K.divide(K.add(Tmax, Tmin), 2)
10. ex = e°(Tmax); en = e°(Tmin); em = e°(Tmean)
11. es = K.divide(K.add(ex, en), 2)
12. c1 = K.divide(RHmean, 100); ea = K.multiply(c1, es)
13. d1 = K.multiply(4098, em); d2 = K.add(Tmean, 237.3); d3 = K.multiply(d2, d2); Δ = K.divide(d1, d3)  (kPa/°C)

ET0 (Eş. 6, G = 0, dolayısıyla Rn − G yerine doğrudan Rn):
14. n1 = K.multiply(0.408, Δ); n2 = K.multiply(n1, Rn)
15. n3 = K.add(Tmean, 273); n4 = K.divide(900, n3); n5 = K.multiply(γ, n4); n6 = K.multiply(n5, u2)
16. n7 = K.subtract(es, ea); n8 = K.multiply(n6, n7)
17. N = K.add(n2, n8)
18. m1 = K.multiply(0.34, u2); m2 = K.add(1, m1); m3 = K.multiply(γ, m2); Dn = K.add(Δ, m3)
19. E50 = K.divide(N, Dn)

Negatif ET0 (seçilen kural: sıfıra kırpma):
20. E50 < 0 ise E = 0; değilse E = E50. (Gece/kış günlerinde negatif Rn ile N < 0 çıkabilir; FAO-56 günlük ET0'ı buharlaşma olarak tanımladığından negatif değer yazılmaz, 0 yazılır. Böylece çıktı her zaman ≥ 0 olur ve ET0 ≥ 0 bekleyen crop-water-requirement'e doğrudan verilebilir.)
21. E, `decimals` kesir basamağına `half_up` ile yuvarlanır (`quantize`, ROUND_HALF_UP; yuvarlamayı kendisi bozmayacak yeterli duyarlıklı bir bağlamda, ör. prec=100). `half_up` yalnız bu son adımda kullanılır ve E50'ye (50 basamaklı değere) uygulanır, matematiksel kesin değere değil.

Notlar:
- `ln` ve `exp` Python `decimal`'de doğru yuvarlanır (ROUND_HALF_EVEN); öteki adımlar da K'nin tanımlı yuvarlamasıyla yapıldığından E50 her platformda bayt bayt aynıdır. Başka işlem sırası (ör. P'yi `power` ile, e°'yi önce bölüp sonra çarparak, Eş. 6'yı tek kesir yerine parçalara ayırarak) son basamakta farklı E50 verebilir ve bu sözleşmeye aykırıdır.
- z = 0 ise a3 = 1, a4 = 0, a6 = 1, P = 101.3 ve γ = 0.0673645'tir.
- Seçilen aralıklarda paydalar (a3 > 0, T + 237.3 > 0, Tmean + 273 > 0, Dn > 0) her zaman pozitiftir; sıfıra bölme oluşmaz.
- FAO-56'nın örneklerinde ara değerler (P, γ, e°, Δ) 2–3 basamağa yuvarlanarak tablolardan okunur; bu beceri ara yuvarlama yapmaz, bu yüzden FAO örnek sonuçlarından son basamakta ayrılabilir.

Yazım ve sınır:
- Her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz). Çıktı ≥ 0'dır; `-0` yazılmaz (kırpılan ya da yuvarlanınca sıfır kalan değer `0.00` gibi yazılır).
- 32 tam basamak sınırı: yuvarlanmış E'nin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük u2 ya da Rn) girdi geçersizdir. K'de doğan `InvalidOperation` ya da `Overflow` ve son `quantize` adımında doğan `InvalidOperation` da INVALID_INPUT'tur. Alt taşma tuzak değildir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`21.50` yine `21.50`), ardından `output_column`. Satır sayısı ve sırası değişmez.
- Satırlar bağımsızdır: aynı tarih ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; tarih sütunu (varsa) denetlenmez, anahtar teklik denetimi yoktur.
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır. Sabit `altitude`, adı geçen sütunların varlığı, ad çakışmaları ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Tmax` ile `tmax` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Sütun olarak verilen bütün adlar (beş `*_column` ve verilmişse `altitude.column`) tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez); `output_column` tabloda yoktur.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hücreler ve `altitude.constant` buna uyar. Adı geçen sayı sütunlarında boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 21"`), `+21`, `.5`, `21.`, `21,5`, `1e2`, `NaN` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: sabit bağlam ve sabit işlem sırası; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (ara değerler adımların 50 basamaklı sonuçlarıdır)

Örnek 1 (rakım sütundan, `decimals` 2; ikinci satırda negatif ET0 sıfıra kırpılır):

Girdi: `{"table":{"columns":["tarih","tmax","tmin","rh","u2","rn","z"],"rows":[["2026-07-06","21.5","12.3","73.5","2.078","13.28","100"],["2026-01-10","2","-5","90","0.5","-3","1000"],["2026-07-20","35.2","18.4","40","3.1","20.5","850"]]},"tmax_column":"tmax","tmin_column":"tmin","rh_mean_column":"rh","wind_speed_column":"u2","net_radiation_column":"rn","altitude":{"column":"z"},"output_column":"et0","decimals":2}`

Hesap:
- 2026-07-06: P = `100.12350828341806793967995066856637487980502425553`; γ = `0.066582133008473015179887167194596639295070341129927`; Tmean = 16.9; e°(Tmax) = `2.5644197206554635005289581620962932077501232279649`; e°(Tmin) = `1.4305514044122081521206685042804214464255091126921`; e°(Tmean) = `1.9254836024660271564180508983593683640727470264170`; es = `1.9974855625338358263248133331883573270878161703285`; ea = `1.4681518884623693323487377998934426354095448851914`; Δ = `0.12211265844598749330679939071554905991568428240736`; N = `0.88900249821388585655636117324248799375765295036327`; Dn = `0.23573640006760686317158043927647211680550772095240`; E50 = `3.7711719444215180638770790104327269929503171078536` → `3.77`. (Kaba denetim: FAO tablolarına göre P ≈ 100.1 kPa, e°(21.5) ≈ 2.564, e°(12.3) ≈ 1.431, Δ(16.9) ≈ 0.122.)
- 2026-01-10: P = `90.024619957036612935965138219081370100812021153103`; γ = `0.059866372271429347602416816915689111117039994066813`; Tmean = −1.5; es = `0.56340896308564996949755079519954557964316421969385`; ea = `0.50706806677708497254779571567959102167884779772446`; Δ = `0.040334043937001506937279354634574440829452541429190`; N = `-0.043778386233285615283591067180548698526515041630092`; Dn = `0.11037769949457384363210703042593070083638933448736`; E50 = `-0.39662347044511247721196275941838044935905040150078` < 0 → E = 0 → `0.00`.
- 2026-07-20: P = `91.647832246133864615516763339272427087729443443703`; γ = `0.060945808443679019969318647620616164013340079890062`; Tmean = 26.8; es = `3.9008042997424276176215167490509618453527769641677`; ea = `1.5603217198969710470486066996203847381411107856671`; Δ = `0.20703153059292459139977178085671887216411578226818`; N = `3.0590729036867949444388708949955009652009334104829`; Dn = `0.33221422113624129841675228306946447304751630636237`; E50 = `9.2081335146464632482082218446420781243512130816357` → `9.21`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["tarih","tmax","tmin","rh","u2","rn","z","et0"],"rows":[["2026-07-06","21.5","12.3","73.5","2.078","13.28","100","3.77"],["2026-01-10","2","-5","90","0.5","-3","1000","0.00"],["2026-07-20","35.2","18.4","40","3.1","20.5","850","9.21"]]}}}`, çıkış 0.

Örnek 2 (rakım sabit `0`, `decimals` 3; rüzgârsız gün ve Tmin = Tmax, RH 100 ile sıfır buhar açığı):

Girdi: `{"table":{"columns":["gun","Tx","Tn","RH","U","Rn"],"rows":[["G1","30","20","50","0","15"],["G2","10","10","100","2","5"]]},"tmax_column":"Tx","tmin_column":"Tn","rh_mean_column":"RH","wind_speed_column":"U","net_radiation_column":"Rn","altitude":{"constant":"0"},"output_column":"ET0","decimals":3}`

Hesap (z = 0 → P = 101.3, γ = 0.0673645):
- G1: Tmean = 25; e°(30) = `4.2430650587590138567335925871060295925259716211205`; e°(20) = `2.3382812709274462440195361075816797331125154752622`; e°(25) = `3.1677777175068474503965725340438177694796934778411`; es = `3.2906731648432300503765643473438546628192435481914`; ea = `1.6453365824216150251882821736719273314096217740957`; Δ = `0.18868182684282606985603255759465505980088140603458`; u2 = 0 olduğundan n8 = 0 ve N = n2 = `1.1547327802780955475189192524792889659813942049316`; Dn = Δ + γ = `0.25604632684282606985603255759465505980088140603458`; E50 = `4.5098587998371395481243465454523316949553935927925` → `4.510`.
- G2: Tmean = 10; e°(10) = es = ea = `1.2279626193393785176879492087795274265674879055390`; es − ea = 0; Δ = `0.082282763249528766979132264650354902810009492521641`; N = `0.16785683702903868463742981988672400173241936474415`; Dn = `0.19545512324952876697913226465035490281000949252164`; E50 = `0.85879988325884611725437974366961414858488803785644` → `0.859`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["gun","Tx","Tn","RH","U","Rn","ET0"],"rows":[["G1","30","20","50","0","15","4.510"],["G2","10","10","100","2","5","0.859"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 2'nin `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["gun","Tx","Tn","RH","U","Rn","ET0"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `altitude` `{"constant":"9000.01"}`, `{"constant":"-500.5"}`, `{}` ya da `decimals` `9` INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri INVALID_INPUT, çıkış 2): Tmin `"25"` ile Tmax `"24.9"` (Tmin > Tmax); Tmax `"60.01"` ya da Tmin `"-60.5"`; RH `"100.01"` ya da `"-1"`; u2 `"-0.1"`; z hücresi `"9001"` ya da `"-501"`; adı geçen sayı sütununda `""`, `" 21"`, `"21,5"`, `"1e2"`; Z nesnesinde iki alan ya da hiç alan yok; `altitude.constant` JSON sayısı (`0`); iki parametreye aynı sütun adı (ör. `tmax_column` ile `tmin_column` aynı); `output_column` tabloda zaten var; `decimals` `9`, `-1`, `2.0` ya da `"2"`; fazladan alan (ör. `"soil_heat_flux":"0"`); eksik alan.
