from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "pcb-impedance"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the characteristic impedance in ohms of a surface microstrip per row with the IPC-2141 "
            "approximation from trace width, dielectric height, copper thickness and relative permittivity.")
GOVDE = (
    "Her satırda yüzey mikroşerit hattın genişliği w, dielektrik kalınlığı h, bakır kalınlığı t (üçü de mm) ve "
    "bağıl dielektrik sabiti εr'den karakteristik empedansı IPC-2141 yaklaşık formülüyle "
    "(Z0 = 87/√(εr + 1.41)·ln(5.98·h/(0.8·w + t)), Ω) hesaplar ve `output_column` adıyla tablonun sonuna ekler. "
    "Diğer sütunlar ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `width`, `height`, `thickness`, `er`, `output_column` ve `decimals` (0–8); her parametre "
    "`{\"column\": ad}` ya da `{\"constant\": değer}` nesnesidir (tam olarak bir alan); başka alan yoktur. Değerler "
    "ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır).\n\n"
    "Geçerlilik (sınırlar dahil): w > 0, h > 0, t > 0; 1 ≤ εr ≤ 15; 0.1·h ≤ w ≤ 2·h (bölmesiz, kesin "
    "karşılaştırma); 5.98·h > 0.8·w + t (ln içi q > 1; q = 1 de geçersiz). Aralık dışı satır INVALID_INPUT'tur. "
    "Sabitler satır olmasa da doğrulanır; w ve h ikisi de sabitse oran, w, h, t üçü de sabitse q > 1 satırsız da "
    "denetlenir; bir tarafı sütun olan ilişki yalnız satırlarda denetlenir.\n\n"
    "Hesap yolu: prec=50, ROUND_HALF_EVEN bağlamında sırasıyla a = εr + 1.41, √a, 87/√a, 5.98·h, 0.8·w, + t, "
    "bölüm q, ln q, çarpım Z50. Z50 `decimals` kesir basamağına yarımda sıfırdan uzağa yuvarlanır ve tam o kadar "
    "kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). Yuvarlanmış sonucun sıfır olması geçerlidir.\n\n"
    "Önkoşullar: `column` adları tabloda var ve birbirinden farklı; `output_column` tabloda yok (satır olmasa da); "
    "her satır başlık genişliğinde. Adı geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir hücre bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız `output_column` adı eklenir.")
SAYI = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "width", "height", "thickness", "er", "output_column", "decimals"],
    "description": "Tablo; iz genişliği, dielektrik kalınlığı, bakır kalınlığı (mm) ve εr, her biri sütun ya da "
                   "sabit; yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "width": SAYI, "height": SAYI, "thickness": SAYI, "er": SAYI, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-column", "all-constant", "mixed-column-constant"]
SINIRLAR = ["decimals-range", "er-range", "fraction-digits-max", "no-rows", "positive-dimensions", "q-above-one",
            "width-height-ratio"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "exact-large-values", "name-rules", "partial-constant-relations",
         "q-near-one", "unreferenced-cells"]
KAPSAM = {
    "all-constant": "Dört parametre sabit: w 0.3, h 0.2, t 0.035, εr 4.3 → 53.52 Ω.",
    "mixed-column-constant": "w, h, εr sütundan, t sabit; w/h = 2.0 ve 0.1 ile εr = 15 satırları.",
    "all-column": "Dört parametre sütundan, satırdan satıra farklı; aynı hat adı iki satırda.",
    "width-height-ratio": "w = 2·h ve w = 0.1·h geçerli; 0.40000001/0.2 ve 0.01999999/0.2 INVALID_INPUT; satırsız "
                          "sabit 0.5/0.2 de INVALID_INPUT.",
    "er-range": "εr = 1 ve 15 geçerli; 0.99999999, 15.00000001 ve satırsız 16 INVALID_INPUT.",
    "q-above-one": "5.98·h = 0.8·w + t (q = 1) ve q < 1 INVALID_INPUT; satırsız üç sabitle q = 1 de; q = 1 + 1.7·10⁻⁸ "
                   "geçerli.",
    "positive-dimensions": "t = 0.00000001 geçerli; t `0`, w `0`, h `-0.1` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı w, h, t, εr kesin işlenir; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` eklenir; sabitler yine doğrulanır; `output_column` tabloda "
               "varsa satırsızken de INVALID_INPUT.",
    "q-near-one": "q 1'e çok yakın ama büyük: küçük pozitif empedans, `0.06` ve `0.00` yazılır, `-0` değil.",
    "exact-large-values": "32 tam basamaklı w, h ile oran sınırı kesin: 0.1·h ve 2·h'ye eşit w geçerli, 0.00000001 "
                          "ötesi INVALID_INPUT; q ≈ 74.75 ve εr = 1 ile Z ≈ 241.77 Ω.",
    "partial-constant-relations": "w sabit, h sütun: satırsızken oran ve q denetlenmez (geçerli); satırda w/h = 2.5 "
                                  "INVALID_INPUT.",
    "equal-decimal-forms": "`0.30`, `00.2`, `0.0350`, `4.30000000`, 29 baştaki sıfır değerleriyle hesaplanır; "
                           "hücreler olduğu gibi kalır.",
    "name-rules": "Yalnız boşluktan oluşan ad (`\" \"`) geçerli sütundur; `W` ile `w` ayrı; `output_column` `Net`, "
                  "tablodaki `net` ile çakışmaz.",
    "unreferenced-cells": "Adı geçmeyen sütundaki boş ve harfli hücreler denetlenmez, aynen taşınır.",
    "duplicate-rows": "Aynı hat adı iki satırda: satırlar bağımsız hesaplanır, birleştirilmez.",
}
ORNEK_GECERLI = "all-constant"
ORNEK_GECERSIZ = "q-equal-one"
OGRETI = ("Yüzey mikroşerit empedansı, 87/√(εr + 1.41) katsayısının 5.98·h/(0.8·w + t) oranının doğal "
          "logaritmasıyla çarpımıdır. Oran ve ln içi sınırları bölmeden, kesin çarpım ve toplamla karşılaştırılır; "
          "ln içi 1'i aşmayan satır sıfır ya da eksi empedans vereceği için reddedilir. Hesap 50 basamaklı ondalık "
          "bağlamda sözleşmedeki sırayla yapılır ve yalnız sonda yarımda sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Formül: yaygın yayımlanmış yüzey mikroşerit yaklaşık formülü Z0 = 87/√(εr + 1.41)·ln(5.98·h/(0.8·w + t)) "
          "(IPC-2141; W. R. Blood, MECL System Design Handbook, Motorola, 1988). Geçerlilik aralığı ve hesap yolu "
          "sözleşmeden (0.1.0). Beklenen değerler beceri koşusundan önce, sözleşmenin hesap yolu adım adım "
          "izlenerek elle bulundu; aritmetik yalnız `decimal` ile ayrı bir küçük denetim hesabıyla (prec=50, ayrıca "
          "yuvarlamanın yarıya yakın olmadığını görmek için prec=90) denetlendi (beceri kodu değil). Sözleşmedeki "
          "örnek değerler bu denetimde basamak basamak doğrulandı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: sözleşmenin hesap yolu (prec=50, ROUND_HALF_EVEN) adım adım izlendi: a = εr + 1.41, r = √a,
c = 87/r, n = 5.98·h, m = 0.8·w + t, q = n/m, L = ln q, Z50 = c·L; Z50 `decimals` basamağına yarımda sıfırdan
uzağa yuvarlandı. Geçerlilik önce kesin karşılaştırmayla: 0.1·h ≤ w ≤ 2·h, 1 ≤ εr ≤ 15, n > m. Değerler en çok
50 anlamlı basamakla yazıldı. Hiçbir beklenen değer yuvarlama yarısına yakın değildir; prec=90 ile yapılan ayrı
hesap aynı yuvarlanmış sonuçları verdi.

Sık kullanılan katsayılar: εr 4.3 → c = 36.408366852725789305624170044771922416574014198487; εr 1 → c =
56.041626496872284830333368205147274736799202374648; εr 15 → c = 21.476571989592091953696060307286579704367449945679;
εr 4.5 → c = 35.787018035853129144134881843809175866063458192427.

Varsayımlar (sözleşme açıkça söylemiyor):
- `decimals` için `2.0` sözleşmede geçersiz yazılıdır; ama JCS (RFC 8785) `2.0` sayısını `2` olarak yazdığından
  `tests/vectors.json` içinde bu girdi ifade edilemez; vektör yazılmadı.
- 32 tam basamak sınırı aralık içinde oluşamaz (Z < 242); sınanmadı.
- Yarımda yuvarlamanın tam yarı durumu (Z50'nin `decimals`+1. basamağı 5 ve sonrası sıfır) bulunamadı; sınanmadı.
- Geçersiz vektörlerde yalnız tek bir koşul bozuldu; denetim sırası (desen → oran → q) çıktıyı değiştirmez.

## all-constant
Sözleşme örnek 1: w 0.3, h 0.2, t 0.035, εr 4.3. w/h = 1.5; a = 5.71; r = 2.3895606290697041027024598960419273218234209318777;
c = 36.408366852725789305624170044771922416574014198487; n = 1.196; m = 0.275; q = 4.3490909090909090909090909090909090909090909090909;
L = 1.4699668368440057524312422718743632805257389658467; Z50 = 53.519091857157477541518528135330977604701153036627 → 53.52.

## mixed-column-constant
Sözleşme örnek 2, t = 0.035 sabit, `decimals` 2.
A (0.15, 0.1, 4.5): q = 3.8580645161290322580645161290322580645161290322581, L = 1.3501656370313851157475487370651464413476081092118,
Z50 = 48.318402003831308652649002275894499562502380051622 → 48.32.
B (0.4, 0.2, 3.66; w = 2·h tam sınır): c = 38.638056476536493470996879925900229724108732585001, q = 3.3690140845070422535211267605633802816901408450704,
Z50 = 46.930561761407507151719778826502387615088318042365 → 46.93.
C (0.02, 0.2, 15; w = 0.1·h ve εr = 15 sınırları): q = 23.450980392156862745098039215686274509803921568627,
L = 3.1549123017862512740499246614962156191629549579126, Z50 = 67.756701170162116966080530704294437853293034892142 → 67.76.

## all-column
Dördü de sütundan, `decimals` 2; `not` sütunu (boş, `x y`, `-`, `?`, `abc`) denetlenmez; CLK adı iki satırda.
CLK (0.3, 0.2, 0.035, 4.3): örnek 1 → 53.52.
A (0.15, 0.1, 0.018, 4.5; sözleşme örnek 3): m = 0.138, q = 4.3333333333333333333333333333333333333333333333333,
L = 1.4663370687934270446582422046427929001577773869374, Z50 = 52.475831127550384225154251963870125988959333442071 → 52.48.
D (0.1, 0.1, 0.035, 4.3): n = 0.598, m = 0.115, q = 5.2 (kesin), L = 1.6486586255873816708699602297973075333551667248519,
Z50 = 60.024968055296084654250598320927533550541065786485 → 60.02.
E (0.2, 0.1, 0.035, 2.2): a = 3.61, r = 1.9 (kesin), c = 87/1.9 = 45.789473684210526315789473684210526315789473684211;
q = 0.598/0.195 = 3.0666666666666666666666666666666666666666666666667, L = 1.1205911953868849342279803831196593423447885371094,
Z50 = 51.311281051925783830439101753373875149471896172905 → 51.31.
CLK (0.25, 0.15, 0.035, 3.5): c = 39.262550369367605684550204922051033402590325038624, q = 0.897/0.235 =
3.8170212765957446808510638297872340425531914893617, L = 1.3394703479146371568337755072996790794734869611346,
Z50 = 52.591022003272792396724924759805915884083640977139 → 52.59.

## exact-large-values
H1 = 10000000000000000000000000000000.0000001, 0.1·H1 = 1000000000000000000000000000000.00000001 = W1 (alt sınıra
eşit, geçerli); t 0.00000001, εr 1: n = 59800000000000000000000000000000.000000598,
m = 0.8·W1 + t = 800000000000000000000000000000.000000018, q = 74.749999999999999999999999999999999999065625000000,
L = 4.3141492122707958080257760304591615870841479908801, Z50 = 241.77193880585572559572152465454257408722028927140 → 241.77.
H2 = 10000000000000000000000000000000.00000001, 2·H2 = 20000000000000000000000000000000.00000002 = W2 (üst sınıra eşit,
geçerli); t 0.00000001, εr 15: q = 3.7374999999999999999999999999999999999976640625000,
L = 1.3184169387168048145905524543166208114194213678911, Z50 = 28.315076296649083945646609320497314635523545893588 → 28.32.
Geçersiz: w = 20000000000000000000000000000000.00000003 > 2·H2; w = 1000000000000000000000000000000 < 0.1·H1
(fark 0.00000001; kayan noktayla ayırt edilemez).

## width-height-ratio
Sınırdaki değerler mixed-column-constant (B, C) ve exact-large-values bölümlerinde. Geçersiz: 0.40000001/0.2
(0.40000001 > 0.4), 0.01999999/0.2 (< 0.02), satırsız sabit 0.5/0.2 (w/h = 2.5).

## er-range
w 0.3, h 0.2, t 0.035 (q = 4.3490909…, L örnek 1 ile aynı), εr sütundan, `decimals` 2.
εr = 1: a = 2.41, c = 56.041626496872284830333368205147274736799202374648, Z50 = 82.379332433200571567099274821972764098548911023012 → 82.38.
εr = 15: a = 16.41, c = 21.476571989592091953696060307286579704367449945679, Z50 = 31.569848593793262641515071715064641909399250582034 → 31.57.
Geçersiz: 0.99999999 (sabit), 15.00000001 (hücre), satırsız sabit 16.

## q-near-one
w 0.2, h 0.1, εr 4.3 sabit, t sütundan, `decimals` 2. n = 0.598.
t = 0.437 (sözleşme örnek 4): m = 0.597, q = 1.0016750418760469011725293132328308207705192629816,
L = 0.0016736405580296494721058660426283847845525555687016, Z50 = 0.060934519416344182691875299622974508474046205429556 → 0.06.
t = 0.43799999: m = 0.59799999 < 0.598, q = 1.0000000167224083063947877323543099055904666486700,
L = 1.6722408166575319508209102478817659434515108107878E-8, Z50 = 6.0883557118969190215557188020449760842023255764743E-7 → 0.00.
Geçersiz: t = 0.438 (m = 0.598 = n, q = 1), t = 0.5 (q < 1), satırsız üç sabit 0.2, 0.1, 0.438.

## positive-dimensions
w 0.3, h 0.2, εr 4.3, t = 0.00000001 (en küçük pozitif): m = 0.24000001, q = 4.9833331256944530960644543306477362230109907078754,
L = 1.6060989695019199434186362365457696645805374968421, Z50 = 58.475440483410750474159284651300634381874613312131 → 58.48.
Geçersiz: t `0` (sabit; oran ve q kendi başına geçerli, yalnız t > 0 bozuk), w `0` (hücre), h `-0.1` (sabit).
w ve h için pozitiflik oran koşulundan ayrı sınanamaz: w = 0 ya da h < 0 aynı anda 0.1·h ≤ w ≤ 2·h'yi de bozar.

## decimals-range
`decimals` 0: w 0.3, h 0.2, t 0.035 sabit; εr 4.3 → 53.519… → 54; εr 1 → 82.379… → 82. Nokta yazılmaz.
`decimals` 8, dördü de sütundan: (0.3, 0.2, 0.035, 4.3) → 53.51909185|7157 → 53.51909186;
(0.15, 0.1, 0.018, 4.5) → 52.47583112|7550 → 52.47583113; (0.2, 0.1, 0.43799999, 4.3) → 0.00000060|88355… → 0.00000061.
`decimals` 9 ve -1 → INVALID_INPUT.

## fraction-digits-max
w 0.12345678, h 0.10000001, t 0.03456789, εr 4.12345678 (her biri 8 kesir basamağı), `decimals` 4.
0.1·h = 0.010000001 ≤ w ≤ 2·h = 0.20000002. a = 5.53345678, c = 36.984605578259818314469827278209126418578033452792;
n = 0.5980000598, m = 0.098765424 + 0.03456789 = 0.133333314, q = 4.4850010988251593296481027989749058513613484473955,
L = 1.5007387405107649533036200212233147823535718798249, Z50 = 55.504230393805051471019053011303086712827418242196 → 55.5042.
εr = 4.300000001 (9 kesir) → INVALID_INPUT.

## no-rows
Örnek 1 girdisi `rows` [] → sütunlar net, Z0; satır yok (sözleşme örnek 5).
Satırsızken INVALID_INPUT: sabit εr 16; tabloda `Z0` adı varken `output_column` Z0.

## partial-constant-relations
w sabit 0.5, h sütun `h`, t sabit 10, εr 4.3, satırsız: oran ve q denetimi yalnız satırlarda → geçerli, sütunlar net, h, Z0.
`h` = 0.2 olan bir satır ve t = 0.035 ile: 2·h = 0.4 < 0.5 → INVALID_INPUT (q = 1.196/0.435 > 1, yalnız oran bozuk).
Satırsız girdide t = 10 bilerek seçildi: üç boyut sabit olmadığı için q denetimi de satırsız yapılmaz.

## equal-decimal-forms
`0.30`, `00.2`, `0.0350`, `4.30000000` ve `00000000000000000000000000000.3`, `0.20000000`, `0.035`, `04.3`: değerler
0.3, 0.2, 0.035, 4.3 → örnek 1: 53.52 (her iki satır). Hücreler olduğu gibi kalır.

## name-rules
Sütunlar `" "` (0.2), `W` (0.3), `w` (bad), `net` (x). height = `" "`, width = `W`, t 0.035, εr 4.3 sabit,
output_column `Net` → örnek 1: 53.52. `w` denetlenmez; `Net` ile `net` farklı ad.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
B = lambda tablo, w, h, t, er, d=2, cikis="Z0": {  # noqa: E731
    "table": tablo, "width": w, "height": h, "thickness": t, "er": er, "output_column": cikis, "decimals": d}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
TEK = T(["net"], [["CLK"]])
SABIT = lambda tablo=TEK, w="0.3", h="0.2", t="0.035", er="4.3", d=2, cikis="Z0": B(  # noqa: E731
    tablo, SAB(w), SAB(h), SAB(t), SAB(er), d, cikis)
SUT4 = ["net", "w", "h", "t", "er"]
DORT = lambda satirlar, d=2: B(T(SUT4, satirlar), SUT("w"), SUT("h"), SUT("t"), SUT("er"), d)  # noqa: E731
ORN2 = [["A", "0.15", "0.1", "4.5"], ["B", "0.4", "0.2", "3.66"], ["C", "0.02", "0.2", "15"]]
UCLU = lambda satirlar, t=SAB("0.035"): B(T(["net", "w", "h", "er"], satirlar), SUT("w"), SUT("h"), t,  # noqa: E731
                                          SUT("er"))
HEPSI = [["CLK", "0.3", "0.2", "0.035", "4.3", ""], ["A", "0.15", "0.1", "0.018", "4.5", "x y"],
         ["D", "0.1", "0.1", "0.035", "4.3", "-"], ["E", "0.2", "0.1", "0.035", "2.2", "?"],
         ["CLK", "0.25", "0.15", "0.035", "3.5", "abc"]]
H1, W1 = "1" + "0" * 31 + ".0000001", "1" + "0" * 30 + ".00000001"
H2, W2 = "1" + "0" * 31 + ".00000001", "2" + "0" * 31 + ".00000002"
BUYUK = [["L1", W1, H1, "0.00000001", "1"], ["L2", W2, H2, "0.00000001", "15"]]
ER = [["a", "1"], ["b", "15"]]
ERSUT = lambda satirlar, d=2: B(T(["net", "er"], satirlar), SAB("0.3"), SAB("0.2"), SAB("0.035"),  # noqa: E731
                                SUT("er"), d)
TSUT = lambda satirlar: B(T(["net", "t"], satirlar), SAB("0.2"), SAB("0.1"), SUT("t"), SAB("4.3"))  # noqa: E731
YAKIN = [["a", "0.437"], ["b", "0.43799999"]]
SEKIZ = [["a", "0.3", "0.2", "0.035", "4.3"], ["b", "0.15", "0.1", "0.018", "4.5"],
         ["c", "0.2", "0.1", "0.43799999", "4.3"]]
KISMI = lambda satirlar, t="10": B(T(["net", "h"], satirlar), SAB("0.5"), SUT("h"), SAB(t), SAB("4.3"))  # noqa: E731
ESIT = [["0.30", "00.2", "0.0350", "4.30000000"], ["0" * 29 + ".3", "0.20000000", "0.035", "04.3"]]
ADLAR = [" ", "W", "w", "net"]
VEKTORLER = [
    {"id": "all-constant", "case": "typical", "covers": ["all-constant"], "oracle": "all-constant",
     "input": SABIT(), "expected": SONUC(["net", "Z0"], [["CLK", "53.52"]])},
    {"id": "mixed-column-constant", "case": "typical",
     "covers": ["er-range", "mixed-column-constant", "width-height-ratio"], "oracle": "mixed-column-constant",
     "input": UCLU(ORN2), "expected": SONUC(["net", "w", "h", "er", "Z0"], EK(ORN2, ["48.32", "46.93", "67.76"]))},
    {"id": "all-column", "case": "typical", "covers": ["all-column", "duplicate-rows", "unreferenced-cells"],
     "oracle": "all-column",
     "input": B(T(SUT4 + ["not"], HEPSI), SUT("w"), SUT("h"), SUT("t"), SUT("er")),
     "expected": SONUC(SUT4 + ["not", "Z0"], EK(HEPSI, ["53.52", "52.48", "60.02", "51.31", "52.59"]))},
    # w/h oranı
    {"id": "ratio-limits-exact-large", "case": "boundary",
     "covers": ["er-range", "exact-large-values", "width-height-ratio"], "oracle": "exact-large-values",
     "input": DORT(BUYUK), "expected": SONUC(SUT4 + ["Z0"], EK(BUYUK, ["241.77", "28.32"]))},
    {"id": "ratio-above", "case": "invalid", "covers": ["width-height-ratio"], "oracle": "sozlesme",
     "input": UCLU([["A", "0.15", "0.1", "4.5"], ["B", "0.40000001", "0.2", "3.66"]])},
    {"id": "ratio-below", "case": "invalid", "covers": ["width-height-ratio"], "oracle": "sozlesme",
     "input": UCLU([["A", "0.15", "0.1", "4.5"], ["C", "0.01999999", "0.2", "15"]])},
    {"id": "ratio-above-exact-large", "case": "invalid", "covers": ["exact-large-values", "width-height-ratio"],
     "oracle": "sozlesme", "input": DORT([["L2", "2" + "0" * 31 + ".00000003", H2, "0.00000001", "15"]])},
    {"id": "ratio-below-exact-large", "case": "invalid", "covers": ["exact-large-values", "width-height-ratio"],
     "oracle": "sozlesme", "input": DORT([["L1", "1" + "0" * 30, H1, "0.00000001", "1"]])},
    {"id": "ratio-constants-no-rows", "case": "invalid", "covers": ["no-rows", "width-height-ratio"],
     "oracle": "sozlesme", "input": SABIT(T(["net"], []), w="0.5", h="0.2")},
    # εr
    {"id": "er-min-max", "case": "boundary", "covers": ["er-range"], "oracle": "er-range",
     "input": ERSUT(ER), "expected": SONUC(["net", "er", "Z0"], EK(ER, ["82.38", "31.57"]))},
    {"id": "er-below", "case": "invalid", "covers": ["er-range"], "oracle": "sozlesme",
     "input": SABIT(er="0.99999999")},
    {"id": "er-above-cell", "case": "invalid", "covers": ["er-range"], "oracle": "sozlesme",
     "input": ERSUT([["a", "4.3"], ["b", "15.00000001"]])},
    # ln içi
    {"id": "q-near-one", "case": "edge", "covers": ["q-above-one", "q-near-one"], "oracle": "q-near-one",
     "input": TSUT(YAKIN), "expected": SONUC(["net", "t", "Z0"], EK(YAKIN, ["0.06", "0.00"]))},
    {"id": "q-equal-one", "case": "invalid", "covers": ["q-above-one"], "oracle": "sozlesme",
     "input": DORT([["a", "0.2", "0.1", "0.438", "4.3"]])},
    {"id": "q-below-one", "case": "invalid", "covers": ["q-above-one"], "oracle": "sozlesme",
     "input": TSUT([["a", "0.437"], ["b", "0.5"]])},
    {"id": "q-equal-one-no-rows", "case": "invalid", "covers": ["no-rows", "q-above-one"], "oracle": "sozlesme",
     "input": SABIT(T(["net"], []), w="0.2", h="0.1", t="0.438")},
    # pozitif boyutlar
    {"id": "thickness-min", "case": "boundary", "covers": ["positive-dimensions"], "oracle": "positive-dimensions",
     "input": SABIT(t="0.00000001"), "expected": SONUC(["net", "Z0"], [["CLK", "58.48"]])},
    {"id": "thickness-zero", "case": "invalid", "covers": ["positive-dimensions"], "oracle": "sozlesme",
     "input": SABIT(t="0")},
    {"id": "width-zero-cell", "case": "invalid", "covers": ["positive-dimensions"], "oracle": "sozlesme",
     "input": DORT([["a", "0.3", "0.2", "0.035", "4.3"], ["b", "0", "0.2", "0.035", "4.3"]])},
    {"id": "height-negative", "case": "invalid", "covers": ["positive-dimensions"], "oracle": "sozlesme",
     "input": B(T(["net", "w"], [["a", "0.3"]]), SUT("w"), SAB("-0.1"), SAB("0.035"), SAB("4.3"))},
    # decimals
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": ERSUT([["a", "4.3"], ["b", "1"]], 0),
     "expected": SONUC(["net", "er", "Z0"], [["a", "4.3", "54"], ["b", "1", "82"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "q-near-one"],
     "oracle": "decimals-range", "input": DORT(SEKIZ, 8),
     "expected": SONUC(SUT4 + ["Z0"], EK(SEKIZ, ["53.51909186", "52.47583113", "0.00000061"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SABIT(d=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SABIT(d=-1)},
    # kesir basamağı
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": SABIT(w="0.12345678", h="0.10000001", t="0.03456789", er="4.12345678", d=4),
     "expected": SONUC(["net", "Z0"], [["CLK", "55.5042"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": SABIT(er="4.300000001")},
    # satırsız
    {"id": "no-rows-constant", "case": "boundary", "covers": ["all-constant", "no-rows"], "oracle": "no-rows",
     "input": SABIT(T(["net"], [])), "expected": SONUC(["net", "Z0"], [])},
    {"id": "no-rows-partial-relations", "case": "boundary", "covers": ["no-rows", "partial-constant-relations"],
     "oracle": "partial-constant-relations", "input": KISMI([]), "expected": SONUC(["net", "h", "Z0"], [])},
    {"id": "no-rows-er-above", "case": "invalid", "covers": ["er-range", "no-rows"], "oracle": "sozlesme",
     "input": SABIT(T(["net"], []), er="16")},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SABIT(T(["net", "Z0"], []))},
    # uçlar
    {"id": "partial-relation-row", "case": "invalid", "covers": ["partial-constant-relations", "width-height-ratio"],
     "oracle": "sozlesme", "input": KISMI([["a", "0.2"]], "0.035")},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(["w", "h", "t", "er"], ESIT), SUT("w"), SUT("h"), SUT("t"), SUT("er")),
     "expected": SONUC(["w", "h", "t", "er", "Z0"], EK(ESIT, ["53.52", "53.52"]))},
    {"id": "name-rules", "case": "edge", "covers": ["name-rules", "unreferenced-cells"], "oracle": "name-rules",
     "input": B(T(ADLAR, [["0.2", "0.3", "bad", "x"]]), SUT("W"), SUT(" "), SAB("0.035"), SAB("4.3"), 2, "Net"),
     "expected": SONUC(ADLAR + ["Net"], [["0.2", "0.3", "bad", "x", "53.52"]])},
    # önkoşullar ve şema
    {"id": "height-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": DORT([["a", "0.3", "0.2", "0.035", "4.3"], ["b", "0.3", "", "0.035", "4.3"]])},
    {"id": "width-cell-exponent", "case": "invalid", "oracle": "sozlesme",
     "input": DORT([["a", "3e-1", "0.2", "0.035", "4.3"]])},
    {"id": "parameter-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["net", "w"], [["a", "0.3"]]), {"column": "w", "constant": "0.3"}, SAB("0.2"), SAB("0.035"),
                SAB("4.3"))},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["net", "w"], [["a", "0.2"]]), SUT("w"), SUT("w"), SAB("0.035"), SAB("4.3"))},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": SABIT(T(["net", "Z0"], [["CLK", "1"]]))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**SABIT(), "unit": "mm"}},
]
