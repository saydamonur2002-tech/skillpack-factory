from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "erlang-c-staffing"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute per interval the traffic intensity, the fewest agents that meet a target service level with the "
            "Erlang C waiting probability, and that service level, appended as three columns of the shared table.")
GOVDE = (
    "Her satırda (bir zaman aralığı) gelen iş sayısı ve ortalama işlem süresinden trafik yoğunluğunu A, istenen "
    "hizmet düzeyini sağlayan en az temsilci sayısını N (Erlang C bekleme olasılığıyla, M/M/N, sonsuz kuyruk, ilk "
    "gelen ilk hizmet) ve o N'deki hizmet düzeyini SL hesaplar; üç yeni sütunu sırasıyla `traffic_column`, "
    "`agents_column`, `service_level_column` adlarıyla tablonun en sonuna ekler. Kaynak: A. K. Erlang, "
    "Elektroteknikeren 13, 1917.\n\n"
    "Girdi: `table`, `calls_column`, `aht_column`, `interval_seconds` (1–86400 JSON tam sayısı), "
    "`target_service_level` (ondalık metin, 0 < hedef < 1), `target_answer_seconds` (ondalık metin, T ≥ 0), "
    "`traffic_column`, `agents_column`, `service_level_column`, `max_agents` (1–1000 JSON tam sayısı), `decimals` "
    "(0–8 JSON tam sayısı). On bir alanın hepsi zorunludur; başka alan yoktur. Birim dönüşümü yapılmaz: aht ve T "
    "saniyedir.\n\n"
    "- calls ≥ 0 ve aht > 0 ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`; `-0` sıfırdır); aht, calls = 0 "
    "olan satırda da denetlenir.\n"
    "- A = calls × aht / `interval_seconds` (kesin kesir). A = 0 ise N = 0, SL = 1.\n"
    "- Arama N0 = ⌊A⌋ + 1'den başlar; N0 > `max_agents` ise girdi geçersizdir. Her N için "
    "Pw(N) = Y / (S + Y), S = Σ_{k=0}^{N−1} A^k/k!, Y = (A^N/N!) · N/(N − A), kesin kesir.\n"
    "- x = (N − A) · T / aht; 50 basamaklı `decimal` bağlamında (ROUND_HALF_EVEN, Emin −999999, Emax 999999) "
    "f = exp(−x), Pw50 = Pw, SL50 = 1 − Pw50 · f. SL50 ≥ hedef (kesin Decimal karşılaştırması, yuvarlanmamış "
    "SL50 ile) olan ilk N alınır; N `max_agents`'ı aşarsa girdi geçersizdir. Üstel alt taşma hata değildir.\n"
    "- Yazım: A, `decimals` kesir basamağına tam yarıda sıfırdan uzağa yuvarlanır; N ondalıksız tam sayı; SL50 "
    "`decimals` basamağına `half_up` ile tek adımda yuvarlanır. A ve SL her zaman tam `decimals` kesir "
    "basamağıyla, üssüz ve `-0`'sız yazılır (`decimals` 0 ise noktasız).\n"
    "- Girdi sütunları ve hücreleri değişmeden kalır; satırlar bağımsızdır (aynı satır yine ayrı hesaplanır). "
    "Satırsız tablo: yalnız üç sütun adı eklenir; istek alanları ve adlar yine denetlenir.\n\n"
    "Önkoşullar: `calls_column` ve `aht_column` tabloda var ve farklı; üç yeni ad tabloda yok ve birbirinden "
    "farklı; adlar boş değildir ve birebir (harf duyarlı, kırpmasız) eşlenir. Her satır başlık genişliğindedir. "
    "Kurala uymayan tek bir hücre ya da N'si bulunamayan tek bir satır bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "calls_column", "aht_column", "interval_seconds", "target_service_level",
                 "target_answer_seconds", "traffic_column", "agents_column", "service_level_column", "max_agents",
                 "decimals"],
    "description": "Aralık tablosu, iş sayısı ve işlem süresi sütunları, aralık uzunluğu, hizmet düzeyi hedefi, "
                   "üç yeni sütun adı, temsilci üst sınırı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "calls_column": SUTUN_ADI, "aht_column": SUTUN_ADI,
        "interval_seconds": {"type": "integer", "minimum": 1, "maximum": 86400},
        "target_service_level": {"type": "string", "pattern": ONDALIK},
        "target_answer_seconds": {"type": "string", "pattern": ONDALIK},
        "traffic_column": SUTUN_ADI, "agents_column": SUTUN_ADI, "service_level_column": SUTUN_ADI,
        "max_agents": {"type": "integer", "minimum": 1, "maximum": 1000},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["fractional-traffic", "integer-traffic"]
SINIRLAR = ["aht-min", "calls-min", "decimal-digit-limits", "decimals-range", "interval-range", "max-agents-range",
            "max-agents-search", "no-rows", "sl-equals-target", "target-answer-min", "target-level-range"]
UCLAR = ["decimal-forms", "exp-underflow", "independent-rows", "name-matching", "rounded-sl-below-target",
         "sl-half-up", "traffic-half-up"]
KAPSAM = {
    "integer-traffic": "Tam sayı trafik (A = 2, 10, 100): arama A + 1'den başlar.",
    "fractional-traffic": "Kesirli trafik (A = 3.75, 7/9, 2/3, 50.5): arama ⌊A⌋ + 1'den başlar.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "interval-range": "`interval_seconds` 1 ve 86400 geçerli; 0 ve 86401 INVALID_INPUT.",
    "max-agents-range": "`max_agents` 1 ve 1000 geçerli; 0 ve 1001 INVALID_INPUT.",
    "max-agents-search": "Bulunan N = `max_agents` geçerli; `max_agents` = N − 1 ise arama tükenir ve INVALID_INPUT; "
                         "A = `max_agents` (N0 sınırı aşar) INVALID_INPUT, A = 0.99999999 ve `max_agents` 1 geçerli.",
    "target-level-range": "Hedef 0.00000001 ve 0.99999999 geçerli; `0` ve `1` INVALID_INPUT.",
    "target-answer-min": "T = `0` ve `-0` geçerli (f = 1, SL = 1 − Pw); -0.00000001 INVALID_INPUT.",
    "aht-min": "aht 0.00000001 geçerli; calls = 0 satırında `-0` aht INVALID_INPUT.",
    "calls-min": "calls `0`, `-0`, `-0.00`, `0.00000000` sıfırdır (A = 0, N = 0, SL = 1); -0.00000001 INVALID_INPUT.",
    "no-rows": "Satırsız tablo: üç sütun adı eklenir; adı geçen sütunun tabloda olmaması yine INVALID_INPUT.",
    "decimal-digit-limits": "32 tam basamaklı ve 8 kesir basamaklı hücre ve T geçerli; 33 tam basamak ya da 9 kesir "
                            "basamağı INVALID_INPUT.",
    "sl-equals-target": "SL50 hedefe tam eşitse (0.8, 0.125, 0.3, 0.99999999, 0.00000001) N yeter; hedefin hemen "
                        "altındaki SL50 yetmez.",
    "rounded-sl-below-target": "Yuvarlanmış SL hedefe eşit olsa da 50 basamaklı SL50 hedefin altındaysa N yetmez.",
    "sl-half-up": "SL50 = 0.125, `decimals` 2: tam yarıda yukarı `0.13`.",
    "traffic-half-up": "A tam yarıda sıfırdan uzağa: 0.875 → `0.88`; `decimals` 0'da 2.5 → `3`, 0.5 → `1`.",
    "exp-underflow": "32 basamaklı T ile exp(−x) alt taşar (`0E-1000048`); hata değildir, SL50 = 1.",
    "decimal-forms": "`007`, `0180.00`, `00.30000000`, `-0` gibi yazımlar değeriyle hesaplanır; hücreler aynen kalır.",
    "name-matching": "Yalnız boşluklu yeni sütun adları (` `, iki boşluk) geçerli; `Trafik` varken `trafik` çakışmaz.",
    "independent-rows": "Birebir aynı satırlar ayrı ve aynı hesaplanır; adı geçmeyen sütunlardaki boş ya da sayı "
                        "olmayan hücreler denetlenmez.",
}
ORNEK_GECERLI = "fractional-traffic"
ORNEK_GECERSIZ = "max-agents-short"
OGRETI = ("Trafik A, aralıkta gelen işin işlem süresi toplamının aralık uzunluğuna oranıdır. Temsilci sayısı A'dan "
          "kesin büyük ilk tam sayıdan başlayarak birer artırılır; her N için Erlang C bekleme olasılığı kesin kesirle, "
          "hizmet düzeyi 1 − Pw · e^(−(N − A)·T/aht) 50 basamaklı ondalıkla hesaplanır ve yuvarlanmamış değer hedefle "
          "karşılaştırılır. Hedefi sağlayan N `max_agents` içinde yoksa bütün girdi geçersizdir. Yuvarlama yalnız "
          "yazımda, tam yarıda yukarı yapılır.")
KAYNAK = ("Erlang C: A. K. Erlang, \"Løsning af nogle Problemer fra Sandsynlighedsregningen af Betydning for de "
          "automatiske Telefoncentraler\", Elektroteknikeren 13, 1917 (kamu malı). Hizmet düzeyi formülü genel kuyruk "
          "teorisi sonucudur (bekleyen işin bekleme süresi (N − A)/aht hızlı üstel). Beklenen sonuçlar beceri "
          "koşusundan önce elle hesaplandı: Pw kesirleri S ve Y terimleriyle elle kuruldu; 50 basamaklı exp, bölme ve "
          "çıkarma değerleri yalnız aritmetik denetimi için `fractions` ve `decimal` ile sözleşmedeki bağlamda ayrıca "
          "hesaplandı (beceri kodu değil; A = 100 ve A = 50.5 satırlarının Pw kesirleri bu kesin kesir hesabından). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda A = calls × aht / interval (kesin kesir); N0 = ⌊A⌋ + 1; her N için S = Σ_{k<N} A^k/k!,
Y = (A^N/N!) · N/(N − A), Pw = Y/(S + Y); x = (N − A) · T / aht; f = exp(−x), Pw50, prod = Pw50 · f ve
SL50 = 1 − prod sözleşmedeki 50 basamaklı bağlamda (ROUND_HALF_EVEN). SL50 ≥ hedef olan ilk N alınır. A ve SL
`decimals` basamağına tam yarıda yukarı yuvarlanır. Aşağıda yalnız kararı belirleyen N'ler için SL50 verildi.

Yararlı özdeşlik: N = 1 iken S = 1, Y = A/(1 − A), Pw(1) = A (A < 1). N = 2 iken Pw(2) = A²/(2 + A).
T = 0 ise f = 1 ve SL50 = 1 − Pw50.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle ifade edilemiyor):
- Sonuç `{"table": {...}}` biçimindedir.
- Sözleşme `1800.0`, `2.0` gibi kesirli JSON sayısını tam sayı alanında geçersiz sayar; ama vectors.json JCS ile
  yazıldığından `2.0` → `2` olur ve girdi geçerli hâle gelir. Bu yüzden `interval_seconds`, `max_agents` ve
  `decimals` için kesirli sayı yazımıyla geçersiz vektör yazılmadı (yalnız buraya not).
- A 1000'e yakın satırlar (sözleşmede yalnız süre uyarısı var) sınanmadı; sonuç yönteme bağlı değildir ama
  süre davranışı sözleşmede bağlayıcı değildir.
- Hata yanıtı her geçersiz vektörde `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları
  karşılanmadı."}}`, çıkış 2.

## integer-traffic
Vektör ornek-kasa: sözleşmenin Örnek 1 girdisi (decimals 2, hedef 0.80, T 20, interval 1800, max 50).
09:30: A = 30 × 120 / 1800 = 2 → 2.00. N = 3: S = 1 + 2 + 2 = 5, Y = (8/6) · 3/1 = 4, Pw = 4/9, x = 1/6,
SL50 = 0.62378590004861596709114782231166463249409261136576 < 0.80. N = 4: S = 19/3, Y = (16/24) · 4/2 = 4/3,
Pw = 4/23, x = 1/3, SL50 = 0.87538585903064534775206885270862962305163268524844 ≥ 0.80 → N 4, SL 0.88.
09:00: A = 100 × 180 / 1800 = 10 → 10.00; N = 13: Pw = 390625000/1369314613, x = 1/3,
SL50 = 0.79559478841778311910302997667528986444923603662165 < 0.80; N = 14: Pw = 976562500/5608175823, x = 4/9,
SL50 = 0.88835001917946688424821868001880459632245863094876 → N 14, SL 0.89.
10:00: calls 0 → 0.00, 0, 1.00. `not` sütunundaki boş hücre denetlenmez.

Vektör large-traffic (decimals 3, hedef 0.80, T 20, interval 1800, max 200):
- r1: A = 1000 × 180 / 1800 = 100 → 100.000. N0 = 101. x = (N − 100) · 20/180 = (N − 100)/9.
  N = 106: x = 2/3, Pw50 = 0.44578262621327374506494760978215423599729816287318,
  SL50 = 0.77112756833479815491780643179439560874192617810037 < 0.80.
  N = 107: x = 7/9, f = 0.45942582403592661452600603587186783080154110084545,
  Pw50 = 0.38351195753271849508169311574061461070025636170861,
  SL50 = 0.82380470288289951217266121875103449830733269693596 → N 107, SL 0.824.
- r2: A = 505 × 180 / 1800 = 50.5 → 50.500. N0 = 51. x = (N − 50.5) · 20/180 = (2N − 101)/18.
  N = 55: x = 1/2, Pw50 = 0.42915514456856012993549487642606192491073908175535,
  SL50 = 0.73970424704576065377802212480335118462618577569164 < 0.80.
  N = 56: x = 11/18, f = 0.54274748116422188596327132678051176263706950157202,
  Pw50 = 0.34727884282339805451888861804282511306849816896991,
  SL50 = 0.81151528279597499152597163332996541325761232673268 → N 56, SL 0.812.

## fractional-traffic
Vektör fractional-traffic (decimals 2, hedef 0.80, T 30, interval 1800, max 20).
- 08:00: A = 45 × 150 / 1800 = 3.75 = 15/4 → 3.75. N0 = 4. x = (N − 3.75) · 30/150 = (N − 3.75)/5.
  N = 4: S = 1 + 15/4 + 225/32 + 3375/384 = 7899/384, Y = (50625/256)/24 · 4/(1/4) = 50625/384,
  Pw = 50625/58524 = 16875/19508, x = 1/20, SL50 = 0.17715826643174344354019877633372820324541979148971.
  N = 5: S = 177009/6144, Y = A^5/30 = 151875/6144, Pw = 50625/109628, x = 1/4,
  SL50 = 0.64035839709754924421761096831304518216697287916569 < 0.80.
  N = 6: S = 4299555/122880, Y = A^6/270, Pw = 11390625/50086620 = 84375/371012, x = 9/20,
  f = 0.63762815162177329314374343831222288430610306465487,
  Pw50 = 0.22741852015568229599042618567593501018834970297457,
  SL50 = 0.85499154934857330326511446366264755354725063857704 → N 6, SL 0.85.
- 08:30: A = 7 × 200 / 1800 = 7/9 = 0.777… → 0.78. N = 1: Pw = 7/9, x = (2/9) · 30/200 = 1/30,
  SL50 = 0.24772081073621763174590980384540133057495790276102. N = 2: S = 16/9, Y = A²/(2 − A) = 49/99,
  Pw = 49/225, x = (11/9) · 30/200 = 11/60, SL50 = 0.81870204436458430542885029304256696994069204943988
  → N 2, SL 0.82.
- 09:00: A = 12.5 × 96 / 1800 = 2/3 → 0.67. N = 1: Pw = 2/3, x = 5/48,
  SL50 = 0.39928326285247295254563321402917455004482533545973. N = 2: S = 5/3, Y = (4/9)/(4/3) = 1/3,
  Pw = 1/6, x = 5/12, SL50 = 0.89012656163325937562420659816443085293903691698891 → N 2, SL 0.89.
large-traffic r2 (A = 50.5) da bu bölümdedir (yukarıda).

## decimals-range
decimals-zero (decimals 0, hedef 0.8, T 20, interval 1800, max 20; x = (N − A) · 20/900 = (N − A)/45):
- A = 5 × 900 / 1800 = 2.5 → ⌊(2 · 5 + 2)/4⌋ = 3 (yarımda çift 2 verirdi). N = 3: Pw = 125/178, x = 1/90,
  SL50 0.305…; N = 4: Pw = 625/1954, x = 1/30, SL50 = 0.69062944585401551239733459911027800003539539428504;
  N = 5: Pw = 625/4794, x = 1/18, SL50 = 0.87667403669863821145004111617600803920804211168703 → N 5, SL `1`.
- A = 1 × 900 / 1800 = 0.5 → `1`. N = 1: Pw = 1/2, x = 1/90,
  SL50 = 0.50552480535303882586461949739421540720685206832920; N = 2: S = 1.5, Y = 1/6, Pw = 1/10, x = 1/30,
  SL50 = 0.90327838995179940979590268906583731393106601606927 → N 2, SL `1`.
- A = 3 × 900 / 1800 = 1.5 → `2`. N = 2: Pw = 9/14; N = 3: S = 3.625, Y = 1.125, Pw = 9/38, x = 1/30,
  SL50 = 0.77092250251741965477976952673487784878410372226933; N = 4: Pw = 27/362, x = 1/18,
  SL50 = 0.92944501198761694061290794252194531968623449658584 → N 4, SL `1`.
decimals 8: traffic-below-max (aşağıda). decimals 9 ve -1 şema aralığı dışında → INVALID_INPUT.

## interval-range
interval-min: interval 1, calls 0.2, aht 1 → A = 0.2 → 0.20. max 1, T 0, hedef 0.80, decimals 2.
N = 1: Pw = A = 0.2, f = 1, SL50 = 1 − 0.2 = 0.8 ≥ 0.80 (tam eşit) → N 1, SL 0.80.
interval-max: interval 86400, calls 864, aht 300 → A = 259200/86400 = 3 → 3.00. Hedef 0.9, T 60, max 10, decimals 2;
x = (N − 3) · 60/300 = (N − 3)/5. N = 4: S = 13, Y = 81/24 · 4 = 13.5, Pw = 27/53, x = 1/5,
SL50 0.5829…; N = 5: S = 16.375, Y = 243/48, Pw = 81/343, x = 2/5,
SL50 = 0.84170284627146710390583362409045506756007155993564 < 0.9; N = 6: S = 18.4, Y = 729/360, Pw = 81/817,
x = 3/5, SL50 = 0.94558905443865833409681129461953733426937910833300 → N 6, SL 0.95.
interval 0 ve 86401 → INVALID_INPUT.

## max-agents-range
`max_agents` 1: interval-min (N = 1). `max_agents` 1000: exp-underflow. 0 ve 1001 → INVALID_INPUT.

## max-agents-search
fractional-traffic girdisi `max_agents` 6 ile: 08:00 satırında N = 6 = sınır → fractional-traffic ile aynı çıktı.
`max_agents` 5: 08:00 satırında N = 5'te SL50 0.6403… < 0.80 ve N = 6 sınırı aşar → bütün girdi INVALID_INPUT
(öteki satırların sonuçları da yazılmaz).
traffic-at-max: calls 1, aht 60, interval 60 → A = 1; `max_agents` 1 → N0 = 2 > 1 → INVALID_INPUT.
traffic-below-max: calls 0.99999999, aht 1, interval 1 → A = 0.99999999; `max_agents` 1, N0 = 1. T 0, hedef
0.00000001, decimals 8: Pw = A = 0.99999999, SL50 = 1 − 0.99999999 = 0.00000001 ≥ hedef (tam eşit) → A `0.99999999`,
N 1, SL `0.00000001` (üssüz yazım).

## target-level-range
Hedef 0.00000001: traffic-below-max. Hedef 0.99999999: aht-min ve exp-underflow. Hedef `0` ve `1` → INVALID_INPUT.

## target-answer-min
T = `0`: interval-min (f = 1). T = `-0`: decimal-forms. T = `-0.00000001` → INVALID_INPUT.

## aht-min
aht-min: calls 1800, aht 0.00000001, interval 1800 → A = 0.00000001 → decimals 8 `0.00000001`. T 0, hedef
0.99999999, max 1: Pw = A, SL50 = 1 − 0.00000001 = 0.99999999 ≥ hedef (tam eşit) → N 1, SL `0.99999999`.
aht-negative-zero: calls `0` satırında aht `-0` → INVALID_INPUT (aht > 0, calls = 0 satırında da denetlenir).

## calls-min
calls-zero: calls `0`, `-0`, `-0.00`, `0.00000000` → hepsi A = 0 → `0.00`, `0`, `1.00` (decimals 2). Hücreler aynen.
calls-negative: calls `-0.00000001` → INVALID_INPUT.

## no-rows
no-rows: columns [saat, gelen, sure], rows [] → columns [saat, gelen, sure, A, N, SL], rows [].
no-rows-unknown-column: satırsız ama `aht_column` `sure2` tabloda yok → INVALID_INPUT.

## decimal-digit-limits
digit-limits (hedef 0.8, T 20, interval 1800, max 5, decimals 4):
- calls 32 sıfır, aht 3 ve 31 sıfır (32 tam basamak, 3·10^31) → A = 0 → `0.0000`, `0`, `1.0000`.
- calls 36, aht 4.99999999 (8 kesir basamağı) → A = 179.99999964 / 1800 = 0.0999999998 → `0.1000`. N0 = 1,
  Pw = A, x = (1 − A) · 20 / aht = 9000000002/2499999995, f = 0.027323722228702781660402135471182540297097862477119,
  SL50 = 0.99726762778259446627970034278496217306452672181171 ≥ 0.8 → N 1, SL `0.9973`.
T 32 basamak: exp-underflow. aht 33 tam basamak (3·10^32) ya da `4.999999999` (9 kesir) → INVALID_INPUT.

## sl-equals-target
SL50 tam hedefe eşit olduğunda N yeter: interval-min (0.8), traffic-below-max (0.00000001), aht-min (0.99999999),
sl-half-up (0.125), decimal-forms (0.3). Hemen altı: rounded-sl-below-target (0.79999999 < 0.8).

## rounded-sl-below-target
calls 0.20000001, aht 1, interval 1 → A = 0.20000001 → 0.20. T 0, hedef 0.8, max 2, decimals 2.
N = 1: SL50 = 1 − 0.20000001 = 0.79999999 (2 basamağa yuvarlanmışı 0.80) < 0.8 → yetmez.
N = 2: A = 20000001/10^8, Pw = A²/(2 + A) = 20000001² / (10^8 · 220000001) = 400000040000001/22000000100000000,
SL50 = 0.98181818008264459053343367939348327548416692961742 → N 2, SL 0.98.
Ayrıca ornek-kasa 09:00 satırı: N = 13'te SL50 0.79559… (yuvarlanmışı 0.80) yetmez.

## sl-half-up
calls 0.875, aht 1, interval 1 → A = 0.875 → 2 basamakta tam yarı → `0.88`. T 0, hedef 0.125, max 1, decimals 2:
Pw = 0.875, SL50 = 0.125 ≥ 0.125 → N 1, SL tam yarı → `0.13` (yarımda çift 0.12 verirdi).

## traffic-half-up
sl-half-up (0.875 → 0.88) ve decimals-zero (2.5 → 3, 0.5 → 1, 1.5 → 2).

## exp-underflow
calls 2, aht 1, interval 1 → A = 2 → `2.0000`. T = 3 ve 31 sıfır (32 basamak), hedef 0.99999999, max 1000,
decimals 4. N = 3: Pw = 4/9, x = 1 · T / 1 = 3·10^31, mx = −3·10^31, f = `0E-1000048` (alt taşma, hata değil),
prod = 0E-1000048, SL50 = 1.0000000000000000000000000000000000000000000000000 ≥ hedef → N 3, SL `1.0000`.

## decimal-forms
calls `007`, aht `0180.00`, interval 1800 → A = 7 × 180 / 1800 = 0.7 → `0.70`. T `-0` (= 0), hedef `00.30000000`
(= 0.3), max 3, decimals 2: N = 1, Pw = 0.7, SL50 = 0.3 ≥ 0.3 → N 1, SL `0.30`.
calls `-0`, aht `0180` → `0.00`, `0`, `1.00`. Hücreler (`007`, `0180.00`, `-0`, `0180`) aynen taşınır.

## name-matching
names-and-rows: tabloda `Trafik` sütunu var, `traffic_column` `trafik` (harf duyarlı, çakışma yok); `agents_column`
tek boşluk, `service_level_column` iki boşluk (farklı adlar). A = 30 × 120 / 1800 = 2 → `2.000`, hedef 0.8, T 20,
decimals 3: integer-traffic'teki 09:30 hesabıyla N 4, SL50 0.87538… → `0.875`.

## independent-rows
names-and-rows: ilk iki satır birebir aynı, üçüncü yalnız adı geçmeyen sütunlarda farklı (`abc`, `y`); üçü de
ayrı ve aynı hesaplanır (`2.000`, `4`, `0.875`). Boş ve sayı olmayan hücreler (`bos`, `Trafik`) denetlenmez.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, calls="gelen", aht="sure", aralik=1800, hedef="0.80", cevap="30", trafik="A", ajan="N", hd="SL",
      ust=20, ondalik=2):
    return {"table": tablo, "calls_column": calls, "aht_column": aht, "interval_seconds": aralik,
            "target_service_level": hedef, "target_answer_seconds": cevap, "traffic_column": trafik,
            "agents_column": ajan, "service_level_column": hd, "max_agents": ust, "decimals": ondalik}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
GS = ["saat", "gelen", "sure"]
GS_YENI = GS + ["A", "N", "SL"]
GC = ["gelen", "sure"]
GC_YENI = GC + ["A", "N", "SL"]
KESIRLI = [["08:00", "45", "150"], ["08:30", "7", "200"], ["09:00", "12.5", "96"]]
KESIRLI_SONUC = EK(KESIRLI, [("3.75", "6", "0.85"), ("0.78", "2", "0.82"), ("0.67", "2", "0.89")])
ORNEK1 = [["09:00", "100", "180", ""], ["09:30", "30", "120", "x"], ["10:00", "0", "200", ""]]
SIFIRLAR = [["a", "0", "300"], ["b", "-0", "300"], ["c", "-0.00", "300"], ["d", "0.00000000", "45.5"]]
YARIM = [["5", "900"], ["1", "900"], ["3", "900"]]
BUYUK = [["r1", "1000", "180"], ["r2", "505", "180"]]
UC_KESIR = "3" + "0" * 31
ADLAR = [["x", "30", "120", ""], ["x", "30", "120", ""], ["y", "30", "120", "abc"]]
TEK = lambda calls, aht: T(GC, [[calls, aht]])  # noqa: E731

VEKTORLER = [
    {"id": "ornek-kasa", "case": "typical", "oracle": "integer-traffic",
     "covers": ["calls-min", "independent-rows", "integer-traffic", "rounded-sl-below-target"],
     "input": {"table": T(["aralik", "cagri", "sure", "not"], ORNEK1), "calls_column": "cagri", "aht_column": "sure",
               "interval_seconds": 1800, "target_service_level": "0.80", "target_answer_seconds": "20",
               "traffic_column": "trafik", "agents_column": "kasiyer", "service_level_column": "hizmet_duzeyi",
               "max_agents": 50, "decimals": 2},
     "expected": SONUC(["aralik", "cagri", "sure", "not", "trafik", "kasiyer", "hizmet_duzeyi"],
                       EK(ORNEK1, [("10.00", "14", "0.89"), ("2.00", "4", "0.88"), ("0.00", "0", "1.00")]))},
    {"id": "fractional-traffic", "case": "typical", "covers": ["fractional-traffic"], "oracle": "fractional-traffic",
     "input": B(T(GS, KESIRLI)), "expected": SONUC(GS_YENI, KESIRLI_SONUC)},
    {"id": "large-traffic", "case": "typical", "covers": ["fractional-traffic", "integer-traffic"],
     "oracle": "integer-traffic",
     "input": B(T(GS, BUYUK), cevap="20", ust=200, ondalik=3),
     "expected": SONUC(GS_YENI, EK(BUYUK, [("100.000", "107", "0.824"), ("50.500", "56", "0.812")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "traffic-half-up"],
     "oracle": "decimals-range", "input": B(T(GC, YARIM), hedef="0.8", cevap="20", ondalik=0),
     "expected": SONUC(GC_YENI, EK(YARIM, [("3", "5", "1"), ("1", "2", "1"), ("2", "4", "1")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), ondalik=-1)},
    {"id": "interval-min", "case": "boundary", "oracle": "interval-range",
     "covers": ["interval-range", "max-agents-range", "sl-equals-target", "target-answer-min"],
     "input": B(TEK("0.2", "1"), aralik=1, cevap="0", ust=1),
     "expected": SONUC(GC_YENI, [["0.2", "1", "0.20", "1", "0.80"]])},
    {"id": "interval-max", "case": "boundary", "covers": ["integer-traffic", "interval-range"],
     "oracle": "interval-range", "input": B(TEK("864", "300"), aralik=86400, hedef="0.9", cevap="60", ust=10),
     "expected": SONUC(GC_YENI, [["864", "300", "3.00", "6", "0.95"]])},
    {"id": "interval-zero", "case": "invalid", "covers": ["interval-range"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), aralik=0)},
    {"id": "interval-over", "case": "invalid", "covers": ["interval-range"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), aralik=86401)},
    {"id": "max-agents-zero", "case": "invalid", "covers": ["max-agents-range"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), ust=0)},
    {"id": "max-agents-over", "case": "invalid", "covers": ["max-agents-range"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), ust=1001)},
    {"id": "max-agents-exact-n", "case": "boundary", "covers": ["max-agents-search"], "oracle": "max-agents-search",
     "input": B(T(GS, KESIRLI), ust=6), "expected": SONUC(GS_YENI, KESIRLI_SONUC)},
    {"id": "max-agents-short", "case": "invalid", "covers": ["max-agents-search"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), ust=5)},
    {"id": "traffic-at-max", "case": "invalid", "covers": ["max-agents-search"], "oracle": "sozlesme",
     "input": B(TEK("1", "60"), aralik=60, hedef="0.5", cevap="0", ust=1)},
    {"id": "traffic-below-max", "case": "boundary", "oracle": "max-agents-search",
     "covers": ["decimals-range", "max-agents-search", "sl-equals-target", "target-level-range"],
     "input": B(TEK("0.99999999", "1"), aralik=1, hedef="0.00000001", cevap="0", ust=1, ondalik=8),
     "expected": SONUC(GC_YENI, [["0.99999999", "1", "0.99999999", "1", "0.00000001"]])},
    {"id": "target-level-zero", "case": "invalid", "covers": ["target-level-range"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), hedef="0")},
    {"id": "target-level-one", "case": "invalid", "covers": ["target-level-range"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), hedef="1")},
    {"id": "target-answer-negative", "case": "invalid", "covers": ["target-answer-min"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), cevap="-0.00000001")},
    {"id": "aht-min", "case": "boundary", "covers": ["aht-min", "sl-equals-target", "target-level-range"],
     "oracle": "aht-min",
     "input": B(TEK("1800", "0.00000001"), hedef="0.99999999", cevap="0", ust=1, ondalik=8),
     "expected": SONUC(GC_YENI, [["1800", "0.00000001", "0.00000001", "1", "0.99999999"]])},
    {"id": "aht-negative-zero", "case": "invalid", "covers": ["aht-min"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI + [["09:30", "0", "-0"]]))},
    {"id": "calls-zero", "case": "boundary", "covers": ["calls-min", "decimal-forms"], "oracle": "calls-min",
     "input": B(T(GS, SIFIRLAR)), "expected": SONUC(GS_YENI, EK(SIFIRLAR, [("0.00", "0", "1.00")] * 4))},
    {"id": "calls-negative", "case": "invalid", "covers": ["calls-min"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI + [["09:30", "-0.00000001", "150"]]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(GS, [])), "expected": SONUC(GS_YENI, [])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(GS, []), aht="sure2")},
    {"id": "digit-limits", "case": "boundary", "covers": ["calls-min", "decimal-digit-limits"],
     "oracle": "decimal-digit-limits",
     "input": B(T(GC, [["0" * 32, UC_KESIR], ["36", "4.99999999"]]), hedef="0.8", cevap="20", ust=5, ondalik=4),
     "expected": SONUC(GC_YENI, [["0" * 32, UC_KESIR, "0.0000", "0", "1.0000"],
                                 ["36", "4.99999999", "0.1000", "1", "0.9973"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["decimal-digit-limits"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI + [["09:30", "0", UC_KESIR + "0"]]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["decimal-digit-limits"], "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI + [["09:30", "36", "4.999999999"]]))},
    # uçlar
    {"id": "rounded-sl-below-target", "case": "edge", "covers": ["rounded-sl-below-target", "sl-equals-target"],
     "oracle": "rounded-sl-below-target",
     "input": B(TEK("0.20000001", "1"), aralik=1, hedef="0.8", cevap="0", ust=2),
     "expected": SONUC(GC_YENI, [["0.20000001", "1", "0.20", "2", "0.98"]])},
    {"id": "sl-half-up", "case": "edge", "covers": ["sl-equals-target", "sl-half-up", "traffic-half-up"],
     "oracle": "sl-half-up", "input": B(TEK("0.875", "1"), aralik=1, hedef="0.125", cevap="0", ust=1),
     "expected": SONUC(GC_YENI, [["0.875", "1", "0.88", "1", "0.13"]])},
    {"id": "exp-underflow", "case": "edge", "oracle": "exp-underflow",
     "covers": ["decimal-digit-limits", "exp-underflow", "max-agents-range", "target-level-range"],
     "input": B(TEK("2", "1"), aralik=1, hedef="0.99999999", cevap=UC_KESIR, ust=1000, ondalik=4),
     "expected": SONUC(GC_YENI, [["2", "1", "2.0000", "3", "1.0000"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "sl-equals-target", "target-answer-min"],
     "oracle": "decimal-forms",
     "input": B(T(GS, [["k1", "007", "0180.00"], ["k2", "-0", "0180"]]), hedef="00.30000000", cevap="-0", ust=3),
     "expected": SONUC(GS_YENI, [["k1", "007", "0180.00", "0.70", "1", "0.30"],
                                 ["k2", "-0", "0180", "0.00", "0", "1.00"]])},
    {"id": "names-and-rows", "case": "edge", "covers": ["independent-rows", "name-matching"],
     "oracle": "name-matching",
     "input": B(T(["Trafik", "c", "s", "bos"], ADLAR), calls="c", aht="s", hedef="0.8", cevap="20", trafik="trafik",
                ajan=" ", hd="  ", ust=10, ondalik=3),
     "expected": SONUC(["Trafik", "c", "s", "bos", "trafik", " ", "  "], EK(ADLAR, [("2.000", "4", "0.875")] * 3))},
    # önkoşullar ve şema
    {"id": "cell-pattern", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI + [["09:30", " 100", "150"]]))},
    {"id": "interval-string", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), aralik="1800")},
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), aht="gelen")},
    {"id": "new-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), trafik="saat")},
    {"id": "new-names-equal", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GS, KESIRLI), hd="N")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(T(GS, KESIRLI)).items() if k != "max_agents"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(GS, KESIRLI)), "shrinkage": "0.3"}},
]
