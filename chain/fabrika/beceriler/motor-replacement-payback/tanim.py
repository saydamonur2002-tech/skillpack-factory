from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "motor-replacement-payback"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute annual energy savings (kWh), money savings and simple payback (years) per row for replacing a "
            "motor with a more efficient one, exactly, as three new columns. Use it for motor replacement studies.")
GOVDE = (
    "Her satırda mevcut bir motorun daha verimli bir motorla değiştirilmesi için yıllık enerji tasarrufunu (kWh), "
    "yıllık parasal tasarrufu ve basit geri ödeme süresini (yıl) hesaplar; üç yeni sütunu `energy_output`, "
    "`money_output`, `payback_output` sırasıyla tablonun sonuna ekler. Diğer sütunlar, hücreleri ve satır sırası "
    "değişmez; satırlar bağımsızdır (aynı motor kodu birden çok satırda gelebilir, yinelenme denetimi yok).\n\n"
    "Girdi: `table`, `power_column`, `load_column`, `hours_column`, `old_efficiency_column`, "
    "`new_efficiency_column`, `price` (`{\"column\": ad}` ya da `{\"constant\": ondalık metin}`, tam olarak bir "
    "alan), `investment_column` ve üç çıkış nesnesi (`{\"column\": ad, \"decimals\": 0–8 JSON tam sayısı}`, başka "
    "alan yok); on bir alanın hepsi zorunludur, başka alan yoktur, `null` geçersizdir.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). Güç P (kW, "
    "mil gücü) > 0; yük L (%) 0 ≤ L ≤ 100; saat h 0 ≤ h ≤ 8784; verimler (%) 0 < η ≤ 100 (η_yeni < η_eski "
    "geçerlidir); birim fiyat c ≥ 0; yatırım I ≥ 0. `price.constant` JSON metnidir ve satır olmasa da denetlenir; "
    "üç `decimals` da.\n"
    "- kWh = P × L/100 × h × (100/η_eski − 100/η_yeni); S = kWh × c (kesin kWh'den); geri ödeme = I / S (kesin "
    "S'den), yalnız kesin S > 0 ise. Kesin S ≤ 0 ise geri ödeme hücresi boş metin `\"\"` olur; enerji ve para yine "
    "yazılır ve eksi olabilir. I = 0 ve S > 0 ise geri ödeme 0'dır.\n"
    "- Ara adımlar kesin kesirdir; her değer kendi `decimals` basamağına bir kez `half_up` (tam yarıda sıfırdan "
    "uzağa) yuvarlanır ve tam o sayıda kesir basamağıyla yazılır (0 ise nokta yok); `-0` yazılmaz. Yuvarlanmış "
    "üç değerden birinin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; girdi sütunları (fiyat sütunu dahil) birbirinden farklıdır ve "
    "tabloda vardır; üç çıkış sütunu birbirinden farklıdır ve tabloda yoktur. Adı geçen sütunlarda kurala uymayan "
    "tek bir hücre bütün girdiyi INVALID_INPUT yapar; adı geçmeyen sütunlar denetlenmez. Satırsız tablo: yalnız üç "
    "sütun adı eklenir. Verimin yükle değişimi, güç faktörü, talep bedeli, tarife dilimleri, faiz, enflasyon, bakım "
    "ve hurda değeri modellenmez; geri ödeme indirgenmemiş basit geri ödemedir.")
CIKIS = {"type": "object", "additionalProperties": False, "required": ["column", "decimals"],
         "properties": {"column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8}}}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "power_column", "load_column", "hours_column", "old_efficiency_column",
                 "new_efficiency_column", "price", "investment_column", "energy_output", "money_output",
                 "payback_output"],
    "description": "Motor tablosu; güç (kW), yük (%), saat (h/yıl), eski ve yeni verim (%), yatırım sütunları; "
                   "birim fiyat (sütun ya da sabit); enerji, para ve geri ödeme çıkış sütunları ve kesir basamakları.",
    "properties": {
        "table": TABLO, "power_column": SUTUN_ADI, "load_column": SUTUN_ADI, "hours_column": SUTUN_ADI,
        "old_efficiency_column": SUTUN_ADI, "new_efficiency_column": SUTUN_ADI, "investment_column": SUTUN_ADI,
        "price": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
            {"type": "object", "additionalProperties": False, "required": ["constant"],
             "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]},
        "energy_output": CIKIS, "money_output": CIKIS, "payback_output": CIKIS,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["price-column", "price-constant"]
SINIRLAR = ["decimals-range", "efficiency-range", "fraction-digits-max", "hours-range", "integer-digits-max",
            "investment-nonnegative", "load-range", "no-rows", "power-positive", "price-nonnegative"]
UCLAR = ["decimal-forms", "exact-names", "half-up-tie", "independent-rows", "negative-savings", "negative-zero",
         "not-a-tie", "payback-from-exact", "zero-investment", "zero-savings"]
KAPSAM = {
    "price-column": "Sözleşme Örnek 1: fiyat sütundan; artı tasarruf, tam yarı geri ödeme ve eksi tasarruf.",
    "price-constant": "Sözleşme Örnek 2: sabit fiyat 0.2; eşit verim, sıfır yatırım, sıfıra yuvarlanan eksi "
                      "tasarruf, denetlenmeyen boş hücre.",
    "power-positive": "Güç `0.00000001` geçerli; `0` INVALID_INPUT.",
    "load-range": "Yük `0`, `-0` ve `100` geçerli; `100.00000001` ve `-0.00000001` INVALID_INPUT.",
    "hours-range": "Saat `0` ve `8784` geçerli; `8784.00000001` ve `-0.00000001` INVALID_INPUT.",
    "efficiency-range": "Verim `0.00000001` ve `100` geçerli (iki verim de 100 olabilir); eski verim `0` ve yeni "
                        "verim `100.00000001` INVALID_INPUT.",
    "price-nonnegative": "Fiyat hücresi `0`, sabit `-0` geçerli (para 0, geri ödeme boş); hücrede ve satırsız "
                         "tabloda sabitte `-0.00000001` ve JSON sayısı sabit INVALID_INPUT.",
    "investment-nonnegative": "Yatırım `0` geçerli; `-0.00000001` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1, `\"2\"` ve `true` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı enerji, para ve geri ödeme geçerli; enerjide ya da geri ödemede 33 "
                          "basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç sütun adı eklenir; sabit fiyat ve sütun adları yine denetlenir.",
    "zero-savings": "Yük 0, saat 0, fiyat 0 ya da eşit verim: kesin S = 0, geri ödeme `\"\"`.",
    "negative-savings": "Yeni verim eskiden düşük: enerji ve para eksi yazılır, geri ödeme `\"\"`.",
    "zero-investment": "I = 0 ve S > 0: geri ödeme 0 yazılır, boş değil.",
    "payback-from-exact": "Geri ödeme yuvarlanmamış S'den: 3.5625 → `3.563` (yuvarlanmış S'den 3.562 olurdu); "
                          "yuvarlanmış S `0` iken kesin S > 0 olduğundan geri ödeme yazılır.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 2.5 → `3`, 0.125 → `0.13`, -0.125 → `-0.13`, -0.5 → `-1`, "
                   "0.0625 → `0.063`.",
    "not-a-tie": "Yarıya 10⁻⁸ ölçeğinde yakın ama yarı olmayan değerler en yakına: 2.49999999 → `2`, "
                 "0.06249999975 → `0.062`.",
    "negative-zero": "Sıfıra yuvarlanan eksi değer `0.00` yazılır (-0.004 → `0.00`, -0.005 → `-0.01`); sabit fiyat "
                     "`-0` ile eksi kWh'nin parası `0.00`.",
    "decimal-forms": "`075`, `80.0`, `006000`, `90.00000000` gibi yazımlar sayısal değeriyle hesaplanır; hücreler "
                     "olduğu gibi kalır.",
    "independent-rows": "Aynı motor kodu üç satırda: her satır ayrı hesaplanır, birleştirilmez.",
    "exact-names": "Yalnız boşluktan oluşan sütun adı `\" \"` güç sütunu olarak eşlenir; tabloda `kwh` varken çıkış "
                   "`KWH` (harf duyarlı) geçerlidir.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "load-over"
OGRETI = ("Şebekeden çekilen güç mil gücü bölü verimdir; iki motor aynı mil gücünü aynı sürede verdiğinden yıllık "
          "enerji tasarrufu P × L/100 × h × (100/η_eski − 100/η_yeni) olur. Para tasarrufu kesin kWh'den, geri "
          "ödeme kesin paradan hesaplanır; her değer yalnız sonda bir kez half_up yuvarlanır. Tasarruf sıfır ya da "
          "eksiyse geri ödeme tanımsızdır ve boş yazılır; satır geçersiz sayılmaz.")
KAYNAK = ("Formül: genel elektrik makinesi verim tanımı (η = çıkış gücü / giriş gücü; giriş gücü = çıkış / η), "
          "iki giriş gücünün farkı × çalışma süresi; basit geri ödeme = yatırım / yıllık tasarruf. Yuvarlama: "
          "ondalık basamağa uygulanan roundTiesToAway (IEEE 754-2008) tanımı. Beklenen sonuçlar beceri koşusundan "
          "önce elle kesir hesabıyla bulundu; yalnız aritmetik denetimi için ayrıca `fractions.Fraction` ile "
          "sayılar karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda önce A = P × L/100 × h, sonra verim farkı f = 100/η_eski − 100/η_yeni kesir olarak;
kWh = A × f, S = kWh × c, geri ödeme = I / S (yalnız kesin S > 0). Her değer kendi `decimals` basamağına bir kez
`half_up` (tam yarıda sıfırdan uzağa) yuvarlandı; kesilen kısım yarıyla karşılaştırıldı.
Sütunlar aksi yazılmadıkça motor, P, yuk, saat, eta_eski, eta_yeni, fiyat, yatirim; çıkış sütunları
tasarruf_kWh, tasarruf_para, geri_odeme_yil; basamaklar aksi yazılmadıkça (0, 2, 3).
E31 = 10^31 (1 ve 31 sıfır, 32 basamak).

Varsayımlar (sözleşme açıkça söylemiyor):
- `decimals` için `2.0` sözleşmede geçersiz yazılıdır; ancak vektörler JCS ile yazıldığında `2.0` `2` olur ve JSON
  şeması `2.0`'ı tam sayı sayar. Bu yüzden `2.0` vektörü yazılmadı; `"2"` ve `true` sınandı.
- 32 tam basamak sınırı yuvarlanmış değerin işaretsiz tam kısmına uygulanır; eksi değerde 33 basamak ve
  yuvarlamayla 10^32'ye çıkan değer vektörle sınanmadı.

## price-column
Sözleşme Örnek 1.
M1: A = 75 × 0.8 × 6000 = 360000; f = 100/90 − 100/95 = 10/171; kWh = 400000/19 = 21052.63… → 21053;
S = 48000/19 = 2526.315… → 2526.32; geri ödeme = 9000 × 19/48000 = 3.5625 → tam yarı → 3.563 (yuvarlanmış
2526.32'den 3.56249… → 3.562 olurdu).
M2: A = 45000; f = 200/177 − 250/231 = 650/13629; kWh = 9750000/4543 = 2146.158… → 2146; S = 321.923… → 321.92;
geri ödeme = 1500/S = 4543/975 = 4.65948… → 4.659.
M3: A = 16500; f = 100/91 − 100/89.5 < 0; kWh = −4950000/16289 = −303.886… → −304; S = −36.466… → −36.47; S < 0 → "".

## price-constant
Sözleşme Örnek 2.
c = 0.2, basamaklar (1, 2, 1). A: eşit verim → 0.0, 0.00, "". B: 7700 × (1.25 − 1) = 1925 → 1925.0; S 385 →
385.00; I = 0 → 0.0. C: 176000 × (100/90 − 100/94) = 3520000/423 = 8321.513… → 8321.5; S 1664.302… → 1664.30;
1000/S = 0.6008… → 0.6. D: 0.01 × (100/90 − 100/89.99999999) ≈ −1.23×10⁻¹² → 0.0; S → 0.00; S < 0 → "".
`not` sütunundaki "" ve "x" denetlenmez.

## no-rows
Sözleşme Örnek 3: rows [] → sütunlar + üç çıkış adı, rows []. Satırsız tabloda sabit fiyat `-0.00000001` ve
tabloda olmayan fiyat sütunu `yok` → INVALID_INPUT.

## lower-limits
power-positive, efficiency-range, fraction-digits-max, decimals-range.
Basamaklar (8, 8, 0).
A: P 0.00000001, L 100, h 1000, η 50 → 100: f = 2 − 1 = 1; kWh = 10⁻⁸ × 1000 = 0.00001 → 0.00001000;
c 1 → S 0.00001000; I 0.00001 → 1 → `1`.
B: P 0.00000001, L 100, h 1, η 0.00000001 → 0.00000002: f = 10^10 − 5×10^9 = 5×10^9; kWh = 50 → 50.00000000;
c 0.00000001 → S = 5×10⁻⁷ → 0.00000050; I 0.00000001 → 10⁻⁸ / (5×10⁻⁷) = 0.02 → `0`.
Hemen dışı: P `0`, eski verim `0`, yeni verim `100.00000001`, P `75.000000001` (9 kesir) → INVALID_INPUT;
decimals 9, -1, "2", true → INVALID_INPUT.

## upper-limits
load-range, hours-range, efficiency-range.
U1: P 1, L 100, h 8784, η 96 → 100: f = 100/96 − 1 = 1/24; kWh = 8784/24 = 366; c 0.25 → S 91.5 → 91.50;
I 183 → 2 → 2.000.
U2: η 100 → 100 → 0, 0.00, "".
U3: P 99, h 1, η 100 → 99: kWh = 99 × (1 − 100/99) = −1 → -1; S −0.25 → -0.25; "".
Hemen dışı: L `100.00000001`, L `-0.00000001`, h `8784.00000001`, h `-0.00000001` → INVALID_INPUT.

## zero-load-hours-price
zero-savings, price-nonnegative.
Z1 L 0, Z2 h 0, Z3 L `-0` (= 0): kWh 0 → `0` (eksi işaret yok), S 0.00, "". Z4 c 0: A = 30 × 0.6 × 5000 = 90000;
kWh = 90000 × 10/171 = 5263.157… → 5263; S 0 → 0.00; "".
Fiyat hücresi `-0.00000001`, sabit `0.12` JSON sayısı → INVALID_INPUT. Yatırım `-0.00000001` → INVALID_INPUT;
yatırım 0 geçerli (Örnek 2 B).

## price-negative-zero-constant
negative-zero, price-nonnegative.
Sabit fiyat `-0` (= 0, geçerli). M1: 21053, S = 0 → 0.00, "". M3: −304, S = −303.886… × 0 = 0 → 0.00 (eksi
yazılmaz), "".

## integer-digits-max
Basamaklar (0, 0, 0). G1: P E31, L 100, h 1, η 50 → 100 → kWh E31; c 1 → S E31; I E31 → 1.
G2: P 1 → kWh 1, S 1; I E31 → geri ödeme E31 (32 basamak).
G3: P 1, L 1, h 1 → kWh 0.01 → `0`; c 0.00000001 → S 10⁻¹⁰ → `0`; kesin S > 0 → I 0.00000001 / 10⁻¹⁰ = 100 → `100`.
Hemen dışı: G1'de h 10 → kWh 10^32 (33 basamak) → INVALID_INPUT; G2'de c 0.1 → geri ödeme 10^32 → INVALID_INPUT.

## half-up-ties
half-up-tie, not-a-tie.
T1: P 2.5, L 100, h 1, η 50 → 100 → kWh 2.5 → 3; c 0.05 → S 0.125 → 0.13; I 0.0078125 → 0.0625 → 0.063.
T2: P 1, η 50 → 40: f = 2 − 2.5 = −0.5 → kWh −0.5 → -1; c 0.25 → S −0.125 → -0.13; "".
T3: P 2.49999999 → kWh 2.49999999 → 2; S 0.1249999995 → 0.12; geri ödeme 0.0078125 / 0.1249999995 =
0.06250000025… → 0.063.
T4: P 2.50000001 → kWh → 3; S 0.1250000005 → 0.13; geri ödeme 0.06249999975… → 0.062.

## negative-zero
Basamaklar (2, 2, 2). N1: P 1, L 100, h 0.008, η 50 → 40 → kWh −0.004 → 0.00; c 1 → S −0.004 → 0.00; "".
N2: h 0.01 → kWh −0.005 → tam yarı → -0.01; S -0.01; "".

## decimal-forms
decimal-forms, independent-rows.
Üç satır, hepsi `M1` kodlu. 1: Örnek 1 M1 → 21053, 2526.32, 3.563. 2: `075`, `80.0`, `006000`, `90.00000000`,
`095`, `0.120`, `09000` → aynı değerler → aynı sonuç; hücreler olduğu gibi. 3: Örnek 1 M2 değerleri → 2146,
321.92, 4.659.

## exact-names
Sütunlar motor, " ", yuk, saat, e1, e2, c, I, kwh; güç sütunu " "; çıkışlar KWH (0), Para (2), yil (3).
Satır Örnek 1 M2 değerleri → 2146, 321.92, 4.659; `kwh` hücresi `abc` denetlenmez ve taşınır.

## Sözleşme maddesi vektörleri
Fiyat iki alanlı, çıkış adları aynı, çıkış sütunu tabloda var (`motor`), eski ve yeni verim sütunu aynı, fiyat
sütunu yatırım sütunuyla aynı, hücrede `0,12`, eksik alan, fazla alan, `null` alan → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
MC = ["motor", "P", "yuk", "saat", "eta_eski", "eta_yeni", "fiyat", "yatirim"]
OUT = ["tasarruf_kWh", "tasarruf_para", "geri_odeme_yil"]
E31 = "1" + "0" * 31
E32 = "1" + "0" * 32


def MP(satirlar, price=None, dec=(0, 2, 3), sutunlar=None, **ek):
    girdi = {"table": T(sutunlar or MC, satirlar), "power_column": "P", "load_column": "yuk", "hours_column": "saat",
             "old_efficiency_column": "eta_eski", "new_efficiency_column": "eta_yeni",
             "price": price if price is not None else {"column": "fiyat"}, "investment_column": "yatirim",
             "energy_output": {"column": OUT[0], "decimals": dec[0]},
             "money_output": {"column": OUT[1], "decimals": dec[1]},
             "payback_output": {"column": OUT[2], "decimals": dec[2]}}
    girdi.update(ek)
    return girdi


def SONUC(satirlar, sutunlar=MC + OUT):
    return {"table": T(sutunlar, satirlar)}


def EK(satirlar, sonuclar):
    return [s + list(r) for s, r in zip(satirlar, sonuclar)]


def DEGIS(satir, sira, deger):
    yeni = list(satir)
    yeni[sira] = deger
    return yeni


M1 = ["M1", "75", "80", "6000", "90", "95", "0.12", "9000"]
M2 = ["M2", "15", "75", "4000", "88.5", "92.4", "0.15", "1500"]
M3 = ["M3", "11", "50", "3000", "91", "89.5", "0.12", "800"]
R1 = ("21053", "2526.32", "3.563")
R2 = ("2146", "321.92", "4.659")
TEMEL = [M1, M2, M3]
GECERSIZ = lambda sira, deger: MP([DEGIS(M1, sira, deger), M2, M3])  # noqa: E731

O2C = ["kod", "kW", "L", "h", "e1", "e2", "I", "not"]
O2 = [["A", "30", "60", "5000", "93", "93", "2000", ""], ["B", "5.5", "70", "2000", "80", "100", "0", "x"],
      ["C", "22", "100", "8000", "90", "94", "1000", ""], ["D", "1", "1", "1", "90", "89.99999999", "50", ""]]
ORNEK2 = {"table": T(O2C, O2), "power_column": "kW", "load_column": "L", "hours_column": "h",
          "old_efficiency_column": "e1", "new_efficiency_column": "e2", "price": {"constant": "0.2"},
          "investment_column": "I", "energy_output": {"column": "kWh", "decimals": 1},
          "money_output": {"column": "para", "decimals": 2}, "payback_output": {"column": "yil", "decimals": 1}}

ALT = [["A", "0.00000001", "100", "1000", "50", "100", "1", "0.00001"],
       ["B", "0.00000001", "100", "1", "0.00000001", "0.00000002", "0.00000001", "0.00000001"]]
UST = [["U1", "1", "100", "8784", "96", "100", "0.25", "183"], ["U2", "1", "100", "8784", "100", "100", "0.25", "183"],
       ["U3", "99", "100", "1", "100", "99", "0.25", "183"]]
SIFIR = [["Z1", "30", "0", "5000", "90", "95", "0.12", "1000"], ["Z2", "30", "60", "0", "90", "95", "0.12", "1000"],
         ["Z3", "30", "-0", "5000", "90", "95", "0.12", "1000"], ["Z4", "30", "60", "5000", "90", "95", "0", "1000"]]
BUYUK = [["G1", E31, "100", "1", "50", "100", "1", E31], ["G2", "1", "100", "1", "50", "100", "1", E31],
         ["G3", "1", "1", "1", "50", "100", "0.00000001", "0.00000001"]]
YARI = [["T1", "2.5", "100", "1", "50", "100", "0.05", "0.0078125"], ["T2", "1", "100", "1", "50", "40", "0.25", "1"],
        ["T3", "2.49999999", "100", "1", "50", "100", "0.05", "0.0078125"],
        ["T4", "2.50000001", "100", "1", "50", "100", "0.05", "0.0078125"]]
EKSI = [["N1", "1", "100", "0.008", "50", "40", "1", "1"], ["N2", "1", "100", "0.01", "50", "40", "1", "1"]]
BICIM = [M1, ["M1", "075", "80.0", "006000", "90.00000000", "095", "0.120", "09000"], ["M1"] + M2[1:]]
ADC = ["motor", " ", "yuk", "saat", "e1", "e2", "c", "I", "kwh"]
ADS = [["M2", "15", "75", "4000", "88.5", "92.4", "0.15", "1500", "abc"]]
ADLAR = MP(ADS, sutunlar=ADC, power_column=" ", old_efficiency_column="e1", new_efficiency_column="e2",
           price={"column": "c"}, investment_column="I", energy_output={"column": "KWH", "decimals": 0},
           money_output={"column": "Para", "decimals": 2}, payback_output={"column": "yil", "decimals": 3})

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical",
     "covers": ["half-up-tie", "negative-savings", "payback-from-exact", "price-column"], "oracle": "price-column",
     "input": MP(TEMEL), "expected": SONUC(EK(TEMEL, [R1, R2, ("-304", "-36.47", "")]))},
    {"id": "contract-example-2", "case": "typical",
     "covers": ["investment-nonnegative", "negative-zero", "price-constant", "zero-investment", "zero-savings"],
     "oracle": "price-constant", "input": ORNEK2,
     "expected": SONUC(EK(O2, [("0.0", "0.00", ""), ("1925.0", "385.00", "0.0"), ("8321.5", "1664.30", "0.6"),
                               ("0.0", "0.00", "")]), O2C + ["kWh", "para", "yil"])},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": MP([]), "expected": SONUC([])},
    {"id": "no-rows-bad-constant", "case": "invalid", "covers": ["no-rows", "price-nonnegative"], "oracle": "sozlesme",
     "input": MP([], price={"constant": "-0.00000001"})},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": MP([], price={"column": "yok"})},
    {"id": "lower-limits", "case": "boundary",
     "covers": ["decimals-range", "efficiency-range", "fraction-digits-max", "power-positive"],
     "oracle": "lower-limits",
     "input": MP(ALT, dec=(8, 8, 0)),
     "expected": SONUC(EK(ALT, [("0.00001000", "0.00001000", "1"), ("50.00000000", "0.00000050", "0")]))},
    {"id": "upper-limits", "case": "boundary", "covers": ["efficiency-range", "hours-range", "load-range"],
     "oracle": "upper-limits", "input": MP(UST),
     "expected": SONUC(EK(UST, [("366", "91.50", "2.000"), ("0", "0.00", ""), ("-1", "-0.25", "")]))},
    {"id": "zero-load-hours-price", "case": "boundary",
     "covers": ["hours-range", "load-range", "price-nonnegative", "zero-savings"],
     "oracle": "zero-load-hours-price", "input": MP(SIFIR),
     "expected": SONUC(EK(SIFIR, [("0", "0.00", ""), ("0", "0.00", ""), ("0", "0.00", ""), ("5263", "0.00", "")]))},
    {"id": "power-zero", "case": "invalid", "covers": ["power-positive"], "oracle": "sozlesme",
     "input": GECERSIZ(1, "0")},
    {"id": "load-over", "case": "invalid", "covers": ["load-range"], "oracle": "sozlesme",
     "input": GECERSIZ(2, "100.00000001")},
    {"id": "load-negative", "case": "invalid", "covers": ["load-range"], "oracle": "sozlesme",
     "input": GECERSIZ(2, "-0.00000001")},
    {"id": "hours-over", "case": "invalid", "covers": ["hours-range"], "oracle": "sozlesme",
     "input": GECERSIZ(3, "8784.00000001")},
    {"id": "hours-negative", "case": "invalid", "covers": ["hours-range"], "oracle": "sozlesme",
     "input": GECERSIZ(3, "-0.00000001")},
    {"id": "efficiency-old-zero", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": GECERSIZ(4, "0")},
    {"id": "efficiency-new-over", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": GECERSIZ(5, "100.00000001")},
    {"id": "price-cell-negative", "case": "invalid", "covers": ["price-nonnegative"], "oracle": "sozlesme",
     "input": GECERSIZ(6, "-0.00000001")},
    {"id": "price-constant-number", "case": "invalid", "covers": ["price-nonnegative"], "oracle": "sozlesme",
     "input": MP(TEMEL, price={"constant": 0.12})},
    {"id": "investment-negative", "case": "invalid", "covers": ["investment-nonnegative"], "oracle": "sozlesme",
     "input": GECERSIZ(7, "-0.00000001")},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": MP(TEMEL, dec=(9, 2, 3))},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": MP(TEMEL, dec=(0, 2, -1))},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": MP(TEMEL, dec=(0, "2", 3))},
    {"id": "decimals-boolean", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": MP(TEMEL, dec=(True, 2, 3))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "payback-from-exact"],
     "oracle": "integer-digits-max", "input": MP(BUYUK, dec=(0, 0, 0)),
     "expected": SONUC(EK(BUYUK, [(E31, E31, "1"), ("1", "1", E31), ("0", "0", "100")]))},
    {"id": "energy-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": MP([DEGIS(BUYUK[0], 3, "10")], dec=(0, 0, 0))},
    {"id": "payback-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": MP([DEGIS(BUYUK[1], 6, "0.1")], dec=(0, 0, 0))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": GECERSIZ(1, "75.000000001")},
    # uçlar
    {"id": "price-negative-zero-constant", "case": "edge", "covers": ["negative-zero", "price-nonnegative"],
     "oracle": "price-negative-zero-constant", "input": MP([M1, M3], price={"constant": "-0"}),
     "expected": SONUC(EK([M1, M3], [("21053", "0.00", ""), ("-304", "0.00", "")]))},
    {"id": "half-up-ties", "case": "edge", "covers": ["half-up-tie", "negative-savings", "not-a-tie"],
     "oracle": "half-up-ties", "input": MP(YARI),
     "expected": SONUC(EK(YARI, [("3", "0.13", "0.063"), ("-1", "-0.13", ""), ("2", "0.12", "0.063"),
                                 ("3", "0.13", "0.062")]))},
    {"id": "negative-zero", "case": "edge", "covers": ["half-up-tie", "negative-zero"], "oracle": "negative-zero",
     "input": MP(EKSI, dec=(2, 2, 2)), "expected": SONUC(EK(EKSI, [("0.00", "0.00", ""), ("-0.01", "-0.01", "")]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "independent-rows"],
     "oracle": "decimal-forms", "input": MP(BICIM), "expected": SONUC(EK(BICIM, [R1, R1, R2]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names", "input": ADLAR,
     "expected": SONUC(EK(ADS, [R2]), ADC + ["KWH", "Para", "yil"])},
    # sözleşme maddeleri ve şema
    {"id": "price-both", "case": "invalid", "oracle": "sozlesme",
     "input": MP(TEMEL, price={"column": "fiyat", "constant": "0.12"})},
    {"id": "output-names-equal", "case": "invalid", "oracle": "sozlesme",
     "input": MP(TEMEL, money_output={"column": OUT[0], "decimals": 2})},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": MP(TEMEL, payback_output={"column": "motor", "decimals": 3})},
    {"id": "input-columns-equal", "case": "invalid", "oracle": "sozlesme",
     "input": MP(TEMEL, new_efficiency_column="eta_eski")},
    {"id": "price-column-shared", "case": "invalid", "oracle": "sozlesme",
     "input": MP(TEMEL, price={"column": "yatirim"})},
    {"id": "cell-comma", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(6, "0,12")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in MP(TEMEL).items() if k != "investment_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**MP(TEMEL), "discount_rate": "0.05"}},
    {"id": "null-field", "case": "invalid", "oracle": "sozlesme", "input": {**MP(TEMEL), "price": None}},
]
