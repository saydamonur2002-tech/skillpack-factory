# weibull-fit 0.1.0 sözleşmesi

Görev: tamamı arızayla biten (sansürsüz) arıza sürelerinden, grup başına iki parametreli Weibull dağılımının şekil β ve ölçek η parametrelerini medyan sıra regresyonuyla (Benard yaklaşımı, y'nin x üzerine en küçük kareler regresyonu) hesaplar. Kaynak: NIST/SEMATECH e-Handbook of Statistical Methods (ABD hükümeti, NIST yayını, kamu malı), Bölüm 8 "Assessing Product Reliability": Weibull dağılımı F(t) = 1 − exp(−(t/η)^β) ve olasılık çizimi (probability plotting) ile medyan sıra kestirimi F_i ≈ (i − 0.3)/(n + 0.4) (Benard yaklaşımı; "Bernard" diye de yazılır). Weibull çiziminde y = ln(−ln(1 − F)), x = ln t doğrusallaştırması y = βx − β ln η verir. Regresyon yönünün (y üzerine x; "rank regression on Y") ve aşağıdaki işlem sırasının seçimi bu sözleşmenin kararıdır. Kod kopyalanmamıştır; yalnız tanım ve formül kullanılır.

Girdi: `{"table": ortak tablo, "time_column": ad, "group_column": ad, "include_r_squared": JSON boolean, "decimals": 0–8 tam sayı}`; `time_column` ve `decimals` zorunludur; `group_column` isteğe bağlıdır (yoksa bütün tablo tek gruptur); `include_r_squared` isteğe bağlıdır (yoksa `false`); başka alan yok. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

- Bir satır = bir birimin arıza süresi (birim: girdideki birim, ör. saat ya da çevrim; beceri birim dönüşümü yapmaz, η aynı birimde çıkar). Bütün satırlar arızadır: sansürlü (askıya alınmış, hâlâ çalışan) birim kavramı ve sütunu yoktur, kapsam dışıdır. Birim kimliği sütunu yoktur; aynı sürenin birden çok satırda geçmesi olağandır ve her satır ayrı birimdir.
- Süre t: ondalık metin ve t > 0. `0`, `-0` ve negatif süre geçersizdir (ln tanımsız).
- Grup başına nokta sayısı n ≥ 2 ve grupta sayısal değerce en az iki farklı süre bulunmalıdır (`200` ile `200.0` aynı süredir). n = 1 olan ya da bütün süreleri eşit olan tek bir grup bütün girdiyi geçersiz yapar (eğim tanımsız).
- Eşit süreler (bağlar) geçerlidir: sıralamada ardışık sıra numaralarını alırlar (her biri ayrı nokta; ortalama sıra kullanılmaz). Eşit sürelerin x değerleri aynı olduğundan aralarındaki sıra sonucu değiştirmez.
- `include_r_squared` JSON `true` ya da `false`tır (`"true"`, `1`, `null` geçersiz). `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ `decimals` ≤ 8. İkisi de satır olmasa da doğrulanır.

Hesap (grup başına; her uyumlu uygulama bayt bayt aynı sonucu vermelidir):

1. Grubun süreleri sayısal değerce artan sıralanır; i = 1 … n sıra numarasıdır. (Eşit değerlerde sıra önemsizdir.)
2. Bağlam: Python `decimal` bağlamı C = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Girdi metinleri `Decimal(metin)` kurucusuyla kesin çevrilir (kurucu yuvarlamaz); tam sayılar `Decimal(tam sayı)` ile kesindir. Aşağıdaki her işlem C'nin doğru yuvarlanmış (correctly rounded) işlemidir: `C.add`, `C.subtract`, `C.multiply`, `C.divide`, `C.minus`, `C.ln`, `C.exp`. `power`/`**`, `math` modülü, `sqrt` ve kayan nokta YASAKTIR. Adımların sırası ve işlenenleri değiştirilemez (toplama sırası dahil).
3. Her i için, sırasıyla:
   - `x_i = C.ln(Decimal(t_i))`
   - `q_i = C.divide(Decimal(10n − 10i + 7), Decimal(10n + 4))` (q_i = 1 − F_i, F_i = (i − 0.3)/(n + 0.4) = (10i − 3)/(10n + 4); pay ve payda kesin tam sayılardır)
   - `L_i = C.ln(q_i)` (0 < q_i < 1 olduğundan L_i < 0)
   - `y_i = C.ln(C.minus(L_i))`
4. Toplamlar, `Decimal(0)`dan başlayarak i = 1, 2, …, n sırasıyla: `Sx = C.add(Sx, x_i)`; `Sy = C.add(Sy, y_i)`.
5. `xbar = C.divide(Sx, Decimal(n))`; `ybar = C.divide(Sy, Decimal(n))`.
6. `Decimal(0)`dan başlayarak i = 1 … n sırasıyla: `dx = C.subtract(x_i, xbar)`; `dy = C.subtract(y_i, ybar)`; `Sxx = C.add(Sxx, C.multiply(dx, dx))`; `Sxy = C.add(Sxy, C.multiply(dx, dy))`; `Syy = C.add(Syy, C.multiply(dy, dy))` (Syy yalnız R² için gerekir, hesaplanması sonucu değiştirmez).
7. `beta = C.divide(Sxy, Sxx)`.
8. `a = C.subtract(ybar, C.multiply(beta, xbar))` (kesişim, a = −β ln η).
9. `k = C.divide(C.minus(a), beta)`; `eta = C.exp(k)`.
10. `include_r_squared` true ise: `r2 = C.divide(C.multiply(Sxy, Sxy), C.multiply(Sxx, Syy))`.

- y_i, i'ye göre kesin artan olduğundan ve x_i'ler azalmayan ve hepsi eşit olmadığından Sxx > 0, Syy > 0, Sxy > 0 ve β > 0'dır. n = 2'de doğru iki noktadan geçer, R² matematiksel olarak 1'dir (50 basamaklı değer 1'den son basamakta sapabilir; yuvarlanmış yazımda `1.000…`).
- Bağlam tuzaklarından biri (InvalidOperation, DivisionByZero, Overflow) oluşursa girdi geçersizdir (INVALID_INPUT).
- Yazım (yalnız son adım): `beta`, `eta` ve `r_squared`, 50 basamaklı değerlerden ayrı ayrı `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) tek adımda yuvarlanır; yuvarlama en az 100 basamaklı bir bağlamda `quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP)` ile yapılır. Ara adımlarda C'nin bağlam yuvarlaması dışında yuvarlama yoktur. Her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz); üs gösterimi yazılmaz; negatif sıfır yazılmaz. Çok küçük η yuvarlanınca `0.0000` yazılabilir (geçerlidir). Yuvarlanmış değerlerden biri 32 tam basamağı aşarsa girdi geçersizdir (INVALID_INPUT). `n` ondalıksız tam sayı metnidir.
- Çıkış yeni tablodur. Sütunlar: `group_column` (verilmişse), `n`, `beta`, `eta`, `r_squared` (yalnız `include_r_squared` true ise). Satırlar: grup başına bir satır, gruplar ilk görüldükleri sırayla; `group_column` yoksa tek satır. Girdi tablosundaki diğer sütunlar çıkışa geçmez ve hücreleri denetlenmez (yalnız ortak tablo gereği JSON metnidir). Sabit adların (`n`, `beta`, `eta`, `r_squared`) girdi tablosunda bulunması sorun değildir, ama `group_column` bu dört addan biriyse (`include_r_squared` ne olursa olsun) girdi geçersizdir.
- Grup anahtarı birebir dizgi eşitliğidir (harf duyarlı, kırpmasız: `A`, `a`, `A ` üç ayrı gruptur); boş hücre (`""`) ve yalnız boşluk (`" "`) geçerli ve birbirinden farklı grup adlarıdır. Aynı anahtarın tabloda dağınık satırlarda geçmesi olağandır; satırlar o grupta toplanır.
- `time_column` ile `group_column` farklıdır ve ikisi de tabloda vardır (satır olmasa da denetlenir).
- Satırsız tablo: satırsız sonuç (yalnız başlık), `group_column` verilmiş olsun olmasın.
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır (`T` ile `t` farklı sütundur), kırpma yoktur. Boş ad (`""`) geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli ve kendisinden başka hiçbir adla eşleşmeyen bir addır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `0016` = 16). Süre hücresinde boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 16"`), `+16`, `.5`, `16.`, `16,5`, `1e2`, `16h` desene uymaz ve geçersizdir; varsayılan değer yoktur.
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir; her hücre JSON metnidir.
- Kurala uymayan tek bir hücre ya da tek bir geçersiz grup bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Değerler yukarıdaki adımlarla, C bağlamında 50 anlamlı basamakla hesaplanmıştır.

Örnek 1 (grup yok, R² yok, `decimals` 4; n = 6, payda 10n + 4 = 64):

Girdi: `{"table":{"columns":["birim","saat"],"rows":[["U1","16"],["U2","34"],["U3","53"],["U4","75"],["U5","93"],["U6","120"]]},"time_column":"saat","decimals":4}`

| i | t | q_i | x_i = ln t | y_i |
| --- | --- | --- | --- | --- |
| 1 | 16 | 57/64 = 0.890625 | 2.7725887222397812376689284858327062723020005374410 | −2.1556160061114942304667557005313521615509510810962 |
| 2 | 34 | 47/64 = 0.734375 | 3.5263605246161613896667667393313031036637031469460 | −1.1752704151427698777970498314908473914302999584006 |
| 3 | 53 | 37/64 = 0.578125 | 3.9702919135521218341444691390290577703599777529112 | −0.60154355114255847019942762405036925512598787686270 |
| 4 | 75 | 27/64 = 0.421875 | 4.3174881135363104405967639033749009836986932663598 | −0.14728703503912850698553556597711335930874961904514 |
| 5 | 93 | 17/64 = 0.265625 | 4.5325994931532559373244095614648829150974294883033 | 0.28191779535972818880414780602615651386602636601578 |
| 6 | 120 | 7/64 = 0.109375 | 4.7874917427820459942477009345232430483995923151720 | 0.79433683067525971784178808459082945980710080235948 |

- xbar = 3.9844700849799461389415064605926823489202327511888; ybar = −0.50057706356682719646713880523878269895714356117155.
- Sxx = 2.7349124655459191456414161805368187624541573812848; Sxy = 3.9026301387154500436534042663676620376138990068396.
- beta = 1.4269671106041930953625468025708951809339769735593 → `1.4270`.
- a = −6.1862848280195046603316622982262828068279837843474; k = 4.3352679834366789842779970874808480141423778214175; eta = 76.345415455443332341632876120213323472552955394959 → `76.3454`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["n","beta","eta"],"rows":[["6","1.4270","76.3454"]]}}}`

Örnek 2 (iki grup, sırasız girdi, eşit süreler, n = 2 grubu, R² var, `decimals` 3):

Girdi: `{"table":{"columns":["hat","sure","not"],"rows":[["A","400",""],["B","150","x"],["A","100",""],["A","200",""],["B","50",""],["A","200.0",""]]},"time_column":"sure","group_column":"hat","include_r_squared":true,"decimals":3}`

- A (ilk görülen): sıralı süreler 100, 200, 200.0, 400 (`200` ile `200.0` bağdır, sıra 2 ve 3; n = 4, payda 44; q = 37/44, 27/44, 17/44, 7/44). x = 4.6051701859880913680359829093687284152022029772575, 5.2983173665480366774532150308269049832777031116178 (iki kez), 5.9914645471079819868704471522850815513532032459781; y = −1.7528942734518376402082164697183417732756700147198, −0.71671724921501939068248376626550105330354524325524, −0.050266148543505937774954573857725916830547828469317, 0.60883007160268752892350203766353624105924207163844. Sxx = 0.96090602783640284933420505265332994346110590318922; Sxy = 1.6370225710343275363724397084098174621793596153901; Syy = 3.0464969590081568484230653386388258916137589649665. beta = 1.7036240002784492560430242869513875596920394484949 → `1.704`; eta = 264.74204826184643034328378195059704232394988297876 → `264.742`; r2 = 0.91543532737337154343393021581571482947264600647871 → `0.915`.
- B: sıralı 50, 150 (n = 2, payda 24; q = 17/24, 7/24). x = 3.9120230054281460586187507879105518471267028428973, 5.0106352940962557500139960248330775517741934007200; y = −1.0646733274461584806684056419920791175473064642159, 0.20875548273706630142461845879024227202776384051932. beta = 1.1591248553455122401649085156557080592932156825587 → `1.159`; eta = 125.27831711786390657279085232727074255172927788392 → `125.278`; r2 = 1.0000000000000000000000000000000000000000000000000 → `1.000`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["hat","n","beta","eta","r_squared"],"rows":[["A","4","1.704","264.742","0.915"],["B","2","1.159","125.278","1.000"]]}}}`

Örnek 3 (satırsız tablo, grup var, R² var): `{"table":{"columns":["g","t"],"rows":[]},"time_column":"t","group_column":"g","include_r_squared":true,"decimals":2}` → `{"ok":true,"result":{"table":{"columns":["g","n","beta","eta","r_squared"],"rows":[]}}}`.

Örnek 4 (geçersiz, her biri tek başına INVALID_INPUT, çıkış 2): süre `"0"`, `"-0"`, `"-5"`, `""` ya da `" 16"`; tek satırlık grup (n = 1); bir grubun süreleri `"100"`, `"100.0"`, `"100"` (hepsi eşit); `group_column` `"beta"` ya da `"n"`; `time_column` ile `group_column` aynı ad; `include_r_squared` `"true"`; `decimals` `9` ya da `"2"`; `time_column` tabloda yok (satırsız tabloda da); fazla alan (ör. `"censored_column"`).
