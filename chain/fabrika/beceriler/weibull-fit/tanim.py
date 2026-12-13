from fabrika.sema import TABLO, TABLO_SONUC, SUTUN_ADI

AD = "weibull-fit"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Fit the two-parameter Weibull shape beta and scale eta per group from complete failure times by median "
            "rank regression (Benard), with fixed 50-digit decimal arithmetic. Use it for reliability reports.")
GOVDE = (
    "Tamamı arızayla biten (sansürsüz) arıza sürelerinden grup başına iki parametreli Weibull dağılımının şekil β "
    "ve ölçek η parametrelerini medyan sıra regresyonuyla hesaplar. Kaynak: NIST/SEMATECH e-Handbook of "
    "Statistical Methods, Bölüm 8: F(t) = 1 − exp(−(t/η)^β), Benard medyan sırası F_i ≈ (i − 0.3)/(n + 0.4), "
    "y = ln(−ln(1 − F)), x = ln t, y = βx − β ln η; y'nin x üzerine en küçük kareler regresyonu.\n\n"
    "Girdi: `table`, `time_column` (zorunlu), `group_column` (isteğe bağlı; yoksa bütün tablo tek grup), "
    "`include_r_squared` (isteğe bağlı JSON boolean, yoksa `false`), `decimals` (zorunlu, 0–8 JSON tam sayısı); "
    "başka alan yoktur.\n\n"
    "- Bir satır = bir birimin arıza süresi; sansürlü birim kavramı yoktur. Süre t ondalık metin ve t > 0 "
    "(`0`, `-0`, negatif geçersiz). Birim dönüşümü yoktur; η girdinin biriminde çıkar.\n"
    "- Grup başına n ≥ 2 ve sayısal değerce en az iki farklı süre; aksi tek grup bütün girdiyi geçersiz yapar. "
    "Eşit süreler ardışık sıra numaralarını alır.\n"
    "- Hesap (grup başına, sabit sıra): süreler artan sıralanır; Python `decimal` bağlamı prec=50, "
    "ROUND_HALF_EVEN, Emin=-999999, Emax=999999, tuzaklar InvalidOperation, DivisionByZero, Overflow. "
    "x_i = ln t_i; q_i = (10n − 10i + 7)/(10n + 4); y_i = ln(−ln q_i); Sx, Sy toplamları; xbar, ybar; dx, dy ile "
    "Sxx, Sxy, Syy; β = Sxy/Sxx; a = ybar − β·xbar; η = exp(−a/β); R² = Sxy²/(Sxx·Syy). Her işlem bağlamın doğru "
    "yuvarlanmış işlemidir; `power`, `sqrt`, `math` ve kayan nokta yoktur. Tuzak oluşursa girdi geçersizdir.\n"
    "- Yazım: `beta`, `eta`, `r_squared` 50 basamaklı değerlerden `decimals` kesir basamağına `half_up` ile tek "
    "adımda yuvarlanır, tam `decimals` basamakla yazılır (`decimals` 0 ise nokta yok); üs gösterimi ve negatif "
    "sıfır yok; küçük η `0.0000` olabilir. Yuvarlanmış değerlerden biri 32 tam basamağı aşarsa girdi geçersizdir. "
    "`n` ondalıksız tam sayı metnidir.\n"
    "- Çıkış yeni tablodur: `group_column` (verilmişse), `n`, `beta`, `eta`, `r_squared` (yalnız "
    "`include_r_squared` true ise); grup başına bir satır, ilk görülme sırasıyla. `group_column` bu dört sabit "
    "addan biriyse girdi geçersizdir; sabit adların girdi tablosunda bulunması sorun değildir. Satırsız tablo: "
    "satırsız sonuç.\n"
    "- Grup anahtarı birebir dizgi eşitliğidir (`A`, `a`, `A ` ayrı; `\"\"` ve `\" \"` geçerli gruplar). "
    "`time_column` ile `group_column` farklıdır ve tabloda vardır (satır olmasa da). Ondalık metin deseni "
    "`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir; her hücre JSON "
    "metnidir. Kurala uymayan tek bir hücre ya da tek bir geçersiz grup bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "time_column", "decimals"],
    "description": "Arıza süresi tablosu, süre sütunu, isteğe bağlı grup sütunu, isteğe bağlı R² bayrağı ve kesir "
                   "basamağı.",
    "properties": {
        "table": TABLO, "time_column": SUTUN_ADI, "group_column": SUTUN_ADI,
        "include_r_squared": {"type": "boolean"}, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["grouped", "ungrouped"]
SINIRLAR = ["decimals-range", "distinct-times", "integer-digits-max", "n-min", "no-rows", "time-digits",
            "time-positive"]
UCLAR = ["decimal-forms", "exact-group-equality", "first-seen-order", "input-fixed-names", "r-squared-flag",
         "r-squared-near-one", "ties", "tiny-eta", "unsorted-input"]
KAPSAM = {
    "ungrouped": "`group_column` yok: bütün tablo tek grup; çıkışta grup sütunu yok (n = 6 ve n = 10).",
    "grouped": "Gruplar araya karışık; her grup ayrı regresyon (n = 2, 3, 4).",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9, -1, `\"2\"` ve `true` INVALID_INPUT.",
    "n-min": "n = 2 grup geçerli; tek satırlık grup ya da tek satırlık tablo INVALID_INPUT.",
    "distinct-times": "`100` ve `100.00000001` (en küçük fark) geçerli, β ≈ 1.27·10^10; `100`, `100.0`, `100` "
                      "(hepsi eşit) INVALID_INPUT.",
    "time-positive": "En küçük pozitif süre 0.00000001 geçerli; `0`, `-0`, `-0.00000001` INVALID_INPUT.",
    "time-digits": "32 tam basamaklı süre (10^31) geçerli; 33 tam basamak ve 9 kesir basamağı INVALID_INPUT.",
    "integer-digits-max": "Yazılan η 32 tam basamaklı geçerli; η 33 tam basamak (≈1.87·10^32) ya da β 40 tam basamak "
                          "(≈1.27·10^39) INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız başlık (grupsuz R²'li dört sütun, gruplu R²'siz dört sütun); süre sütunu "
               "tabloda yoksa satırsız da INVALID_INPUT.",
    "ties": "`200` ve `200.0` bağdır, ardışık sıra 2 ve 3'ü alır.",
    "unsorted-input": "Girdi sırası karışık; süreler sayısal artan sıralanır (`37` < `62` < `105`).",
    "first-seen-order": "Gruplar ilk görüldükleri sırayla (`Z-9`, `M-2`, `A-1`), ada göre sıralanmaz.",
    "exact-group-equality": "`a`, `\" \"`, `A `, `\"\"`, `A` beş ayrı grup; dağınık satırlar grubunda toplanır.",
    "r-squared-flag": "`include_r_squared` false açıkça verilince ve hiç verilmeyince `r_squared` sütunu yok.",
    "r-squared-near-one": "n = 2'de 50 basamaklı R² tam 1, 0.99…95 ya da 1.00…01 olabilir; yazım `1.000…`.",
    "tiny-eta": "η ≈ 2.37·10^-8, `decimals` 4 ile `0.0000` yazılır (geçerli).",
    "decimal-forms": "`0016`, `34.000`, `053`, `75.0`, `093.00`, `120.00000000` sayısal değerleriyle; sonuç `16` … "
                     "`120` ile aynı.",
    "input-fixed-names": "Girdi tablosunda `n`, `beta`, `r_squared` sütunları ve `eta` adlı süre sütunu sorun "
                         "değildir; hücreleri denetlenmez.",
}
ORNEK_GECERLI = "grouped-three"
ORNEK_GECERSIZ = "n-one-group"
OGRETI = ("Weibull çiziminde x = ln t, y = ln(−ln(1 − F)) doğrusaldır; eğim β, y = 0 kesişimi ln η'dır. F, "
          "Benard medyan sırasıyla (i − 0.3)/(n + 0.4) kestirilir ve y x üzerine en küçük karelerle regresyonlanır. "
          "Hesap 50 basamaklı decimal bağlamında sabit işlem sırasıyla yapılır; yuvarlama yalnız yazımda, tam "
          "yarıda sıfırdan uzağadır. Her grupta en az iki farklı pozitif süre gerekir.")
KAYNAK = ("Tanımlar: NIST/SEMATECH e-Handbook of Statistical Methods (ABD hükümeti yayını, kamu malı), Bölüm 8 "
          "\"Assessing Product Reliability\": Weibull dağılımı, olasılık çizimi ve Benard medyan sırası. Beklenen "
          "değerler beceri koşusundan önce hesaplandı: ln, exp içeren 50 basamaklı değerler elle bulunamayacağı için "
          "yalnız aritmetik denetimi amacıyla sözleşmedeki adım dizisi ayrı bir küçük `decimal` hesabıyla izlendi ve "
          "120 basamakta ders kitabı formülüyle β = (nΣxy − ΣxΣy)/(nΣx² − (Σx)²) ikinci kez hesaplanıp yuvarlanmış "
          "yazımların aynı olduğu doğrulandı (beceri kodu değil); bu hesap sözleşmenin iki elle hesaplanmış örneğini "
          "50 basamağın tamamında yeniden üretti. n = 2 değerleri ayrıca β = (y2 − y1)/(x2 − x1) ile elle "
          "karşılaştırıldı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Hesap yolu (grup başına): süreler artan; x_i = ln t_i; q_i = (10n − 10i + 7)/(10n + 4); y_i = ln(−ln q_i);
xbar, ybar; Sxx = Σ dx², Sxy = Σ dx·dy, Syy = Σ dy²; β = Sxy/Sxx; a = ybar − β·xbar; η = exp(−a/β);
R² = Sxy²/(Sxx·Syy). 50 anlamlı basamak, ROUND_HALF_EVEN; yazımda `decimals` basamağa half_up.
n = 2 için doğru iki noktadan geçer: β = (y2 − y1)/(x2 − x1), η = exp(xbar − ybar/β).
Değerler 50 basamakla verilmiştir; uzun x, y listeleri ilk 20 basamakla kısaltılmıştır.
Aritmetik denetimi: aynı değerler 120 basamakta ders kitabı formülüyle yeniden hesaplandı; bütün yuvarlanmış
yazımlar aynı, hiçbiri yuvarlama yarısına 10^-30'dan yakın değil.

Sabit y değerleri (yalnız n'ye bağlı):
- n = 2 (payda 24; q 17/24, 7/24): y = −1.0646733274461584806684056419920791175473064642159,
  0.20875548273706630142461845879024227202776384051932; ybar = −0.42795892235454608962189359160091842275977131184829;
  Syy = 0.81081046730233176624001465034706967875504179154732.
- n = 3 (payda 34; q 27/34, 17/34, 7/34): y ≈ −1.46740178141419428, −0.36651292058166433, 0.45770985424378483;
  ybar = −0.45873494925069126077117727279427988330470526137023;
  Syy = 1.8657847587306160935056680468740297921511270976944.
- n = 4 (payda 44): y ≈ −1.75289427345183764, −0.71671724921501939, −0.05026614854350594, 0.60883007160268753;
  ybar = −0.47776189990191885993553819304450812558763025370148;
  Syy = 3.0464969590081568484230653386388258916137589649665.

Varsayımlar ve sözleşmenin sessiz olduğu noktalar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `decimals` için `2.0` geçersizliği vektörle sınanmadı: JCS yazımında `2.0` `2` olur, vektör ifade edilemez.
- Tam yarı yuvarlaması (half_up) β, η, R² aşkın sayılar olduğundan kurulamadı; sınanmadı.
- Bağlam tuzakları (Overflow, InvalidOperation, DivisionByZero) desene uyan geçerli gruplarla tetiklenemedi.

## ungrouped
Sözleşme Örnek 1 verisi: 16, 34, 53, 75, 93, 120; n = 6, payda 64. xbar = 3.9844700849799461389415064605926823489202327511888;
ybar = −0.50057706356682719646713880523878269895714356117155; Sxx = 2.7349124655459191456414161805368187624541573812848;
Sxy = 3.9026301387154500436534042663676620376138990068396; Syy = 5.6184732936183271837792511570767857383248587801738.
beta = 1.4269671106041930953625468025708951809339769735593; eta = 76.345415455443332341632876120213323472552955394959;
r2 = 0.99118115576432852006231023728077331234465006276923.
`decimals` 4, R² yok → n 6, beta 1.4270, eta 76.3454 (sözleşmedeki sonuçla aynı).

## ungrouped-r2
Girdi sırası 105, 83, 211, 160, 37, 128, 190, 62, 145, 240; artan: 37, 62, 83, 105, 128, 145, 160, 190, 211, 240
(n = 10, payda 104; q 97/104 … 7/104). x ≈ 3.6109179126, 4.1271343850, 4.4188406078, 4.6539603502, 4.8520302639,
4.9767337424, 5.0751738152, 5.2470240722, 5.3518581335, 5.4806389233.
xbar = 4.779431220619599972711680601823556765007145495817; ybar = −0.52311326645807220853218465156682201558309831697415;
Sxx = 3.1063535182046436734359100963668556057289409146464; Sxy = 5.8766260810492894424628605627912219760349618863132;
Syy = 11.189698909653001719472832814509700263450608862537.
beta = 1.8918085293929326673534470274503420902673298564435 → 1.89181;
eta = 156.95295821744105881645073942180356865142045478469 → 156.95296;
r2 = 0.99354338610410092297234906109058941333718113108591 → 0.99354 (`decimals` 5).

## grouped
Sözleşme Örnek 2 verisi ve sonucu: A (100, 200, 200.0, 400; `200` ile `200.0` bağ, sıra 2 ve 3) → 4, 1.704,
264.742, 0.915; B (50, 150) → 2, 1.159, 125.278, 1.000. A ilk görülür. Bu hesapla yeniden üretildi:
A beta 1.7036240002784492560430242869513875596920394484949, eta 264.74204826184643034328378195059704232394988297876,
r2 0.91543532737337154343393021581571482947264600647871; B r2 = 1.0000000000000000000000000000000000000000000000000.

## grouped-three
`decimals` 2, `include_r_squared` false. Sıra Z-9, M-2, A-1 (ilk görülme).
- Z-9: 1250, 980, 1730, 2100 → artan 980, 1250, 1730, 2100 (n = 4). xbar = 7.281005178291075851738567812562904221850602323648;
  Sxx = 0.34384734651026558522618977972121099361921980172337; Sxy = 1.0129425163915374795864932950756742251078932918353.
  beta = 2.9459076147365180085777806704647557284540572216294 → 2.95;
  eta = 1708.1793013996513683734528582722742083631766259052 → 1708.18.
- M-2: 410, 655, 300 → artan 300, 410, 655 (n = 3). Sxx = 0.30892689527244301101409193173772603316489652578132;
  Sxy = 0.74441628225300101110628808210004725265124651105239.
  beta = 2.4096842769112070061471467525069924303499076165291 → 2.41;
  eta = 522.46762227827084085694661849376771853109996030408 → 522.47.
- A-1: 75, 140, 95.5 → artan 75, 95.5, 140 (n = 3). Sxx = 0.19809207118128132644967703425865683481947652335337;
  Sxy = 0.59428733204533192302709108752381428000445726305443.
  beta = 3.0000561279480881833436920363013058273082005296553 → 3.00;
  eta = 116.62858327746317149808159161271002719419986450450 → 116.63.
`seri` sütunu çıkışa geçmez ve denetlenmez.

## decimals-range
Örnek 1 verisi, R² var. `decimals` 0: beta 1.42… → `1`; eta 76.34… → `76`; r2 0.99… → `1` (nokta yok).
`decimals` 8: beta 1.42696711|06… → 1.42696711; eta 76.34541545|54… → 76.34541546; r2 0.99118115|576… → 0.99118116.
`decimals` 9, -1, `"2"`, `true` → INVALID_INPUT.

## n-min
Grup K: 1200, 3000 (n = 2). x = 7.0900768357760916782…, 8.0063675676502467434…; x2 − x1 = ln 2.5 =
0.91629073187415506518… . beta = (0.20875548273706630142 + 1.06467332744615848067)/0.91629073187415506518 =
1.3897650231369137877953597077297613026507803174334 → 1.38976502.
xbar = 7.548222201713169210857455995091612791725744413755; eta = exp(xbar − ybar/β) =
2581.5838232367454907670664086227680783515365534316 → 2581.58382324. r2 (50 basamak) = 1 → 1.00000000.
Geçersiz: aynı tabloya tek satırlık L (500) grubu eklenince; grupsuz tek satırlık tablo.

## distinct-times
100 ve 100.00000001 (n = 2). x2 − x1 = ln(1.0000000001) = 9.9999999995000000000333…·10^-11;
y2 − y1 = 1.27342881018322478209… → beta = 12734288102.468962226011241492118729668287063107614 → 12734288102.46896223.
eta = 100.00000000836068195507720118837382591059525137986 → 100.00000001.
r2 (50 basamak) = 0.99999999999999999999999999999999999999999999999995 → 1.00000000 (`decimals` 8).
Geçersiz: grup `100`, `100.0`, `100` (sayıca hepsi eşit), yanında geçerli bir grup olsa da.

## time-positive
0.00000001 ve 5 (n = 2, `decimals` 6). x1 = ln 10^-8 = −18.420680743952365472…, x2 = ln 5 = 1.6094379124341003746….
beta = 0.063575699776356579235162379809472934840473479880926 → 0.063576;
eta = 0.18747016186325913874200457365536325935772912218092 → 0.187470;
r2 (50 basamak) = 1.0000000000000000000000000000000000000000000000001 → 1.000000.
Geçersiz: süre `0`, `-0`, `-0.00000001`.

## integer-digits-max
Süreler 1, T, T, T; T = 10^31 (32 tam basamak). n = 4; x = 0, 71.380137882815416204…(üç kez). İki küme olduğundan
doğru (0, y1) ve (X, ortalama y2..y4) noktalarından geçer: a = y1 = −1.7528942734518376402082164697183417732756700147198;
beta = 4(ybar − y1)/(3X) = 0.023818621657158096824806968967572836579469576000062 → 0.02;
eta = exp(−a/β) = exp(73.593438725496052377179304500362160292881240642312) =
91458556538889696083450384590590.230231508987605054 → 91458556538889696083450384590590.23 (32 tam basamak);
r2 = 0.71162063268207414462896769062338131868783045858665 → 0.71 (`decimals` 2).
Geçersiz: T = 2·10^31 → eta = 186891025386253268639992028051177.22400439439093380 (33 tam basamak).
Geçersiz: 10^31 ve 10^31 + 0.00000001 → x farkı ≈ 10^-39, beta = 1273428810183224761718163137850725202084.46… (40 tam
basamak).
Geçersiz: 33 tam basamaklı süre (desen); 9 kesir basamaklı süre 0.000000001 (desen).

## no-rows
Grupsuz, R² var: columns [n, beta, eta, r_squared], rows []. Gruplu (g), R² yok: columns [g, n, beta, eta], rows [].
Geçersiz: satırsız tabloda `time_column` yok.

## tiny-eta
0.00000001, 0.00000002, 0.00000003 (n = 3, `decimals` 4). x ≈ −18.42068074, −17.72753356, −17.32206846.
beta = 1.7346452487950553668003917167611919653168642620294 → 1.7346;
eta = 2.3671998906662491669063257810220322830244832759946·10^-8 → 0.0000;
r2 = 0.99548231060109275469475155592761008139573973952459 → 0.9955.

## exact-group-equality
`decimals` 3, R² var. İlk görülme: `a`, `" "`, `A `, `""`, `A`.
- `a`: 20, 50 (x2 − x1 = ln 2.5): beta 1.3897650231369137877953597077297613026507803174334 → 1.390;
  eta 43.026397053945758179451106810379467972525609223872 → 43.026; r2 1 → 1.000.
- `" "`: 7, 70 (x2 − x1 = ln 10): beta 0.55304310535919802182702830923881271831643526629558 → 0.553;
  eta 47.991711205304345564547805978517072454249469485789 → 47.992; r2 → 1.000.
- `A `: 5, 15, 40 (n = 3): beta 0.92730334600811618984642489469252472724436470510069 → 0.927;
  eta 23.652930421547444040598068474131865363383606607007 → 23.653;
  r2 0.99749274631088856753233097356128294953731974963345 → 0.997.
- `""`: 100, 300 (x2 − x1 = ln 3): beta 1.1591248553455122401649085156557080592932156825586 → 1.159;
  eta 250.55663423572781314558170465454148510345855576787 → 250.557; r2 → 1.000.
- `A`: 10, 30: beta 1.1591248553455122401649085156557080592932156825587 → 1.159;
  eta 25.055663423572781314558170465454148510345855576786 → 25.056; r2 → 1.000.

## decimal-forms
`0016`, `34.000`, `053`, `75.0`, `093.00`, `120.00000000` = 16, 34, 53, 75, 93, 120 → ungrouped ile aynı:
6, 1.4270, 76.3454.

## input-fixed-names
Süre sütunu `eta`; tabloda `n` (`x`), `beta` (`""`), `r_squared` (`abc`) sütunları denetlenmez. Grup `grup` = G.
310, 95, 188, 240.5, 52 → artan 52, 95, 188, 240.5, 310 (n = 5, payda 54; q 47/54 … 7/54).
Sxx = 2.1300713348839405756990491096692652243430613007752; Sxy = 2.9949191478418560487152373050150676417479678602535.
beta = 1.4060182392929285235060971315605327706654444201701 → 1.406;
eta = 208.78472845625896369651719364111314397296806217083 → 208.785;
r2 = 0.97803261853576320744980428764168216714420841835873 → 0.978 (`decimals` 3).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
BS = ["birim", "saat"]


def WB(satirlar, sutunlar=BS, zaman="saat", ondalik=4, grup=None, r2=None):
    g = {"table": T(sutunlar, satirlar), "time_column": zaman, "decimals": ondalik}
    if grup is not None:
        g["group_column"] = grup
    if r2 is not None:
        g["include_r_squared"] = r2
    return g


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


def BIRIM(sureler):
    return [[f"U{i}", s] for i, s in enumerate(sureler, 1)]


def HS(pairs):
    return [list(p) for p in pairs]


NBE = ["n", "beta", "eta"]
NBER = NBE + ["r_squared"]
E1 = ["16", "34", "53", "75", "93", "120"]
U = ["105", "83", "211", "160", "37", "128", "190", "62", "145", "240"]
GS = ["hat", "sure", "not"]
ORNEK2 = [["A", "400", ""], ["B", "150", "x"], ["A", "100", ""], ["A", "200", ""], ["B", "50", ""],
          ["A", "200.0", ""]]
UC_GRUP = [["s1", "Z-9", "1250"], ["s2", "M-2", "410"], ["", "Z-9", "980"], ["x", "A-1", "75"],
           ["s5", "M-2", "655"], ["s6", "Z-9", "1730"], ["s7", "A-1", "140"], ["s8", "M-2", "300"],
           ["s9", "A-1", "95.5"], ["s10", "Z-9", "2100"]]
ESIT = [["a", "20"], [" ", "7"], ["A ", "5"], ["", "100"], ["A", "10"], ["A ", "15"], ["a", "50"],
        ["", "300"], [" ", "70"], ["A", "30"], ["A ", "40"]]
K2 = [["K", "1200"], ["K", "3000"]]
GT = ["grup", "t"]
T31 = "1" + "0" * 31
T31B = "2" + "0" * 31
SABIT = [["x", "", "G", s, "abc"] for s in ["310", "95", "188", "240.5", "52"]]

VEKTORLER = [
    # tipik
    {"id": "ungrouped", "case": "typical", "covers": ["ungrouped"], "oracle": "ungrouped",
     "input": WB(BIRIM(E1)), "expected": SONUC(NBE, [["6", "1.4270", "76.3454"]])},
    {"id": "ungrouped-unsorted-r2", "case": "typical", "covers": ["ungrouped", "unsorted-input"],
     "oracle": "ungrouped-r2", "input": WB(BIRIM(U), ondalik=5, r2=True),
     "expected": SONUC(NBER, [["10", "1.89181", "156.95296", "0.99354"]])},
    {"id": "grouped", "case": "typical", "covers": ["first-seen-order", "grouped", "r-squared-near-one", "ties"],
     "oracle": "grouped", "input": WB(ORNEK2, GS, "sure", 3, "hat", True),
     "expected": SONUC(["hat"] + NBER, [["A", "4", "1.704", "264.742", "0.915"], ["B", "2", "1.159", "125.278",
                                                                                 "1.000"]])},
    {"id": "grouped-three", "case": "typical", "covers": ["first-seen-order", "grouped", "r-squared-flag"],
     "oracle": "grouped-three", "input": WB(UC_GRUP, ["seri", "hat", "saat"], "saat", 2, "hat", False),
     "expected": SONUC(["hat"] + NBE, [["Z-9", "4", "2.95", "1708.18"], ["M-2", "3", "2.41", "522.47"],
                                       ["A-1", "3", "3.00", "116.63"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": WB(BIRIM(E1), ondalik=0, r2=True), "expected": SONUC(NBER, [["6", "1", "76", "1"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": WB(BIRIM(E1), ondalik=8, r2=True),
     "expected": SONUC(NBER, [["6", "1.42696711", "76.34541546", "0.99118116"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": WB(BIRIM(E1), ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": WB(BIRIM(E1), ondalik=-1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": WB(BIRIM(E1), ondalik="2")},
    {"id": "decimals-boolean", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": WB(BIRIM(E1), ondalik=True)},
    {"id": "n-two", "case": "boundary", "covers": ["n-min", "r-squared-near-one"], "oracle": "n-min",
     "input": WB(K2, GT, "t", 8, "grup", True),
     "expected": SONUC(["grup"] + NBER, [["K", "2", "1.38976502", "2581.58382324", "1.00000000"]])},
    {"id": "n-one-group", "case": "invalid", "covers": ["n-min"], "oracle": "sozlesme",
     "input": WB(K2 + [["L", "500"]], GT, "t", 8, "grup")},
    {"id": "n-one-ungrouped", "case": "invalid", "covers": ["n-min"], "oracle": "sozlesme",
     "input": WB(BIRIM(["500"]))},
    {"id": "distinct-times-min", "case": "boundary", "covers": ["distinct-times", "r-squared-near-one"],
     "oracle": "distinct-times", "input": WB(BIRIM(["100", "100.00000001"]), ondalik=8, r2=True),
     "expected": SONUC(NBER, [["2", "12734288102.46896223", "100.00000001", "1.00000000"]])},
    {"id": "all-times-equal", "case": "invalid", "covers": ["distinct-times"], "oracle": "sozlesme",
     "input": WB(K2 + [["L", "100"], ["L", "100.0"], ["L", "100"]], GT, "t", 4, "grup")},
    {"id": "time-min", "case": "boundary", "covers": ["r-squared-near-one", "time-positive"],
     "oracle": "time-positive", "input": WB(BIRIM(["0.00000001", "5"]), ondalik=6, r2=True),
     "expected": SONUC(NBER, [["2", "0.063576", "0.187470", "1.000000"]])},
    {"id": "time-zero", "case": "invalid", "covers": ["time-positive"], "oracle": "sozlesme",
     "input": WB(BIRIM(["0", "5", "9"]))},
    {"id": "time-negative-zero", "case": "invalid", "covers": ["time-positive"], "oracle": "sozlesme",
     "input": WB(BIRIM(["5", "-0", "9"]))},
    {"id": "time-negative", "case": "invalid", "covers": ["time-positive"], "oracle": "sozlesme",
     "input": WB(BIRIM(["5", "9", "-0.00000001"]))},
    {"id": "eta-max-digits", "case": "boundary", "covers": ["integer-digits-max", "time-digits"],
     "oracle": "integer-digits-max", "input": WB(BIRIM(["1", T31, T31, T31]), ondalik=2, r2=True),
     "expected": SONUC(NBER, [["4", "0.02", "91458556538889696083450384590590.23", "0.71"]])},
    {"id": "eta-over-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": WB(BIRIM(["1", T31B, T31B, T31B]), ondalik=2)},
    {"id": "beta-over-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": WB(BIRIM([T31, T31 + ".00000001"]), ondalik=0)},
    {"id": "time-over-digits", "case": "invalid", "covers": ["time-digits"], "oracle": "sozlesme",
     "input": WB(BIRIM(["1", "1" + "0" * 32]))},
    {"id": "time-fraction-over", "case": "invalid", "covers": ["time-digits"], "oracle": "sozlesme",
     "input": WB(BIRIM(["0.000000001", "5"]))},
    {"id": "no-rows-ungrouped", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": WB([], ondalik=2, r2=True), "expected": SONUC(NBER, [])},
    {"id": "no-rows-grouped", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": WB([], ["g", "t"], "t", 2, "g"), "expected": SONUC(["g"] + NBE, [])},
    {"id": "no-rows-time-missing", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": WB([], ["g", "t"], "sure", 2, "g")},
    # uçlar
    {"id": "tiny-eta", "case": "edge", "covers": ["tiny-eta"], "oracle": "tiny-eta",
     "input": WB(BIRIM(["0.00000003", "0.00000001", "0.00000002"]), ondalik=4, r2=True),
     "expected": SONUC(NBER, [["3", "1.7346", "0.0000", "0.9955"]])},
    {"id": "exact-group-equality", "case": "edge", "covers": ["exact-group-equality", "first-seen-order"],
     "oracle": "exact-group-equality", "input": WB(ESIT, GT, "t", 3, "grup", True),
     "expected": SONUC(["grup"] + NBER, [["a", "2", "1.390", "43.026", "1.000"],
                                         [" ", "2", "0.553", "47.992", "1.000"],
                                         ["A ", "3", "0.927", "23.653", "0.997"],
                                         ["", "2", "1.159", "250.557", "1.000"],
                                         ["A", "2", "1.159", "25.056", "1.000"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": WB(BIRIM(["0016", "34.000", "053", "75.0", "093.00", "120.00000000"])),
     "expected": SONUC(NBE, [["6", "1.4270", "76.3454"]])},
    {"id": "input-fixed-names", "case": "edge", "covers": ["input-fixed-names"], "oracle": "input-fixed-names",
     "input": WB(SABIT, ["n", "beta", "grup", "eta", "r_squared"], "eta", 3, "grup", True),
     "expected": SONUC(["grup"] + NBER, [["G", "5", "1.406", "208.785", "0.978"]])},
    # önkoşullar ve şema
    {"id": "group-column-fixed-name", "case": "invalid", "oracle": "sozlesme",
     "input": WB([["G", "10"], ["G", "30"]], ["r_squared", "t"], "t", 2, "r_squared", False)},
    {"id": "time-equals-group", "case": "invalid", "oracle": "sozlesme",
     "input": WB(BIRIM(["10", "30"]), grup="saat")},
    {"id": "group-column-missing", "case": "invalid", "oracle": "sozlesme",
     "input": WB(BIRIM(["10", "30"]), grup="hat")},
    {"id": "r-squared-string", "case": "invalid", "oracle": "sozlesme", "input": WB(BIRIM(E1), r2="true")},
    {"id": "r-squared-number", "case": "invalid", "oracle": "sozlesme", "input": WB(BIRIM(E1), r2=1)},
    {"id": "time-cell-unit", "case": "invalid", "oracle": "sozlesme", "input": WB(BIRIM(["16h", "34", "53"]))},
    {"id": "time-cell-space", "case": "invalid", "oracle": "sozlesme", "input": WB(BIRIM(["34", " 16", "53"]))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**WB(BIRIM(E1)), "censored_column": "durum"}},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {k: w for k, w in WB(BIRIM(E1)).items() if k != "decimals"}},
]
