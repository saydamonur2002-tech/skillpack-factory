from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "heat-recovery-potential"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the recoverable heat Q = m cp (T_in - T_out) eff/100 in kW of each waste heat stream, exactly, and "
            "append it, optionally with annual energy in MWh, as new columns of the shared table.")
GOVDE = (
    "Her satırda bir atık ısı akışının kütle debisi ṁ, özgül ısısı cp, giriş ve çıkış sıcaklığı ve geri kazanım "
    "verimi η'dan geri kazanılabilir ısı gücünü Q = ṁ·cp·(T_giriş − T_çıkış)·η/100 (kW) hesaplar ve `output_column` "
    "adıyla tablonun sonuna ekler; `annual` verilirse yıllık enerjiyi E = Q·saat/1000 (MWh) `annual.column` adıyla "
    "ikinci yeni sütun olarak ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: genel termodinamik tanımı "
    "(faz değişimi olmayan akışta Q = ṁ·cp·ΔT; enerji = güç × süre).\n\n"
    "Doğruluk sınırı: cp'nin sıcaklıkla değişimi, yoğuşma, çiğ noktası alt sınırı, ısı değiştirici tasarımı, "
    "alıcı tarafın kullanımı ve kayıplar modellenmez; çıkış sıcaklığının ulaşılabilirliği kullanıcıya aittir. "
    "Birimler: ṁ kg/s, cp kJ/(kg·K), sıcaklık °C (ya da ikisi de K), η %, Q kW, saat h, E MWh; birim dönüşümü yoktur.\n\n"
    "Girdi: `table`, `mass_flow_column`, `cp_column`, `inlet_column`, `outlet_column`, `output_column`, `decimals` "
    "(zorunlu) ve isteğe bağlı `efficiency` (`{\"column\": ad}` ya da `{\"constant\": ondalık metin}`, tam olarak "
    "biri; yoksa η = 100) ile `annual` (`hours` — sütun ya da sabit, tam olarak biri —, `column`, `decimals`; üçü "
    "de zorunlu); başka alan yoktur, `null` hiçbir alanda geçerli değildir.\n\n"
    "- Girdi sütunları birbirinden farklıdır ve tabloda vardır; çıkış sütunları birbirinden farklıdır ve tabloda "
    "yoktur. Sabitler JSON metnidir; sabitler ve `decimals`/`annual.decimals` (0–8 JSON tam sayısı) satır olmasa da "
    "doğrulanır.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). ṁ ≥ 0; cp > 0; "
    "sıcaklıklar eksi olabilir; T_çıkış ≤ T_giriş (büyük olan tek satır bütün girdiyi geçersiz kılar); "
    "0 ≤ η ≤ 100 (yüzde sayısı: `0.75` %0.75 demektir); 0 ≤ saat ≤ 8784.\n"
    "- Hesap kesin kesirle; E yuvarlanmamış kesin Q'dan. Q `decimals`, E `annual.decimals` kesir basamağına "
    "`half_up` (tam yarıda sıfırdan uzağa) birer kez yuvarlanır, tam o basamakla yazılır (0 ise nokta yok); "
    "negatif sıfır yazılmaz. Yuvarlanmış Q ya da E'nin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n"
    "- Satırlar bağımsızdır, toplama yoktur. Satırsız tablo: yalnız yeni sütun adları eklenir. Adı geçmeyen "
    "sütunlar denetlenmez, aynen taşınır.\n\n"
    "Önkoşullar: sütun adları birebir eşleşir (harf duyarlı, kırpma yok; `\" \"` geçerli ad); her satır başlık "
    "genişliğinde. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
_KAYNAK = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
_BASAMAK = {"type": "integer", "minimum": 0, "maximum": 8}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "mass_flow_column", "cp_column", "inlet_column", "outlet_column", "output_column",
                 "decimals"],
    "description": "Tablo, debi, cp, giriş ve çıkış sıcaklığı sütunları, isteğe bağlı verim (sütun ya da sabit), "
                   "Q sütun adı ve kesir basamağı, isteğe bağlı yıllık enerji (saat, sütun adı, kesir basamağı).",
    "properties": {
        "table": TABLO, "mass_flow_column": SUTUN_ADI, "cp_column": SUTUN_ADI, "inlet_column": SUTUN_ADI,
        "outlet_column": SUTUN_ADI, "output_column": SUTUN_ADI, "decimals": _BASAMAK, "efficiency": _KAYNAK,
        "annual": {"type": "object", "additionalProperties": False, "required": ["hours", "column", "decimals"],
                   "properties": {"hours": _KAYNAK, "column": SUTUN_ADI, "decimals": _BASAMAK}},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["annual-column-hours", "annual-constant-hours", "efficiency-column", "efficiency-constant",
            "efficiency-default", "no-annual"]
SINIRLAR = ["cp-range", "decimals-range", "efficiency-range", "fraction-digits-max", "hours-range",
            "integer-digits-max", "mass-flow-range", "no-rows", "outlet-not-above-inlet"]
UCLAR = ["efficiency-as-percent", "energy-from-exact-power", "equal-decimal-forms", "half-up-tie", "name-matching",
         "negative-temperatures", "negative-zero", "unnamed-cells"]
KAPSAM = {
    "efficiency-column": "Verim satırdaki sütundan (sözleşme Örnek 1).",
    "efficiency-constant": "Verim bütün satırlar için sabit (Örnek 3).",
    "efficiency-default": "`efficiency` yok: η = 100 (Örnek 2).",
    "annual-column-hours": "Yıllık saat satırdaki sütundan; E ikinci yeni sütun (Örnek 1).",
    "annual-constant-hours": "Yıllık saat sabit (Örnek 3).",
    "no-annual": "`annual` yok: yalnız Q sütunu eklenir (Örnek 2).",
    "decimals-range": "`decimals` ve `annual.decimals` 0 (noktasız) ve 8 geçerli; 9 INVALID_INPUT.",
    "mass-flow-range": "ṁ `0` ve `-0` geçerli (Q = 0); -0.00000001 INVALID_INPUT.",
    "cp-range": "cp 0.00000001 geçerli; `0` INVALID_INPUT.",
    "efficiency-range": "η 0, 0.00000001 ve 100 (sütunda ve sabitte) geçerli; 100.00000001 sütunda ve sabitte "
                        "INVALID_INPUT.",
    "hours-range": "Saat 0, 8783.99999999 ve 8784 (sütunda ve sabitte) geçerli; 8784.00000001 sütunda ve satırsız "
                   "tabloda sabit 8785 INVALID_INPUT.",
    "outlet-not-above-inlet": "T_çıkış = T_giriş (farklı yazımla da) Q = 0; 0.00000001 altı küçük pozitif Q; "
                              "0.00000001 üstü (eksi sıcaklıklarda da) INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı Q ve E geçerli; Q'da hesapla ya da yuvarlamayla, E'de hesapla 33 basamak "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı değerler kesin hesaplanır; 9 kesir basamaklı hücre INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki yeni sütun adı, `rows` boş; sabitler yine doğrulanır.",
    "energy-from-exact-power": "E yuvarlanmamış Q'dan: Q 0.125 → `0.13` yazılır ama E = 0.125 × 4000/1000 = `0.50` "
                               "(0.52 değil); Q 0.004 → `0.00`, E `0.03`.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 850.5 → 851, 0.25 → 0.3, 136.575 → 136.58, 0.000000005 → 0.00000001.",
    "negative-temperatures": "Eksi sıcaklıklar: −5/−20, 0/−273.15, −40.5/−60.75; fark doğru işaretle.",
    "negative-zero": "ṁ `-0`, T `-0`/`0` ve η `0`: sonuç `0.00`, `-0.00` değil.",
    "efficiency-as-percent": "η `0.75` %0.75 demektir (3.00), `75` %75 (300.00).",
    "equal-decimal-forms": "`02.50`, `1.050`, `180.0`, `090`, `060`, `06000.0` sayısal değerleriyle; hücreler "
                           "olduğu gibi kalır.",
    "name-matching": "`m` ve `M` farklı sütunlar; `\" \"` geçerli ad; çıkış `q`, tablodaki `Q`'dan farklı.",
    "unnamed-cells": "Adı geçmeyen sütunlardaki boş, `x`, `abc` hücreleri denetlenmez ve aynen taşınır.",
}
ORNEK_GECERLI = "efficiency-column-annual-column"
ORNEK_GECERSIZ = "outlet-above-inlet"
OGRETI = ("Duyulur ısı gücü Q = ṁ·cp·ΔT, verimle çarpılır; yıllık enerji yuvarlanmamış Q'dan saatle çarpılıp 1000'e "
          "bölünür. Bütün ara adımlar kesin kesirdir; Q ve E yalnız sonda birer kez yarımda yukarı yuvarlanır. Çıkış "
          "sıcaklığı girişten yüksek tek bir satır ya da aralık dışı tek bir hücre bütün girdiyi reddeder.")
KAYNAK = ("Formül: genel termodinamik tanımı (faz değişimi olmayan akışta Q = ṁ·cp·ΔT; enerji = güç × süre; "
          "1 MWh = 1000 kWh). Beklenen değerler beceri koşusundan önce elle kesin kesirle hesaplandı; yalnız aritmetik "
          "denetimi için ayrı küçük bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: Q = ṁ × cp × (T_giriş − T_çıkış) × η / 100 kesin; E = Q × saat / 1000, yuvarlanmamış Q'dan.
Yuvarlama sonda, birer kez, `half_up` (tam yarıda sıfırdan uzağa). Varsayılan sütunlar akis, m, cp, Tg, Tc.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir; Q sütunu, varsa ardından E sütunu en sona eklenir.
- "Yuvarlanmış Q ya da E'nin tam kısmı 32 basamağı aşarsa" yalnız `annual` verildiğinde E için de uygulanır;
  Q 32 basamakta kalıp E 33 basamağa çıkarsa girdi geçersizdir.

## efficiency-column-annual-column
Sözleşme Örnek 1. Q `decimals` 2, E `annual.decimals` 0.
baca: 2.5 × 1.05 × 90 × 0.60 = 141.75 → 141.75; E = 141.75 × 6000/1000 = 850.5 tam yarı → 851.
sogutma: 0.8 × 4.18 × 45 × 0.75 = 112.86; E = 902.88 → 903. bypass: ΔT 0 → 0.00, 0.
soguk: ΔT = −5 − (−20) = 15; 0.35 × 1.1 × 15 × 0.5 = 2.8875 → 2.89; E = 2.8875 × 8.76 = 25.2945 → 25.
yedek: 3 × 1 × 20.5 = 61.5 → 61.50; saat 0 → 0.

## efficiency-default
Sözleşme Örnek 2, η = 100, decimals 1. A: 1.5 × 2.1 × 80 = 252 → 252.0. B: 0.25 × 1 × 1 = 0.25 → 0.3 (tam yarı).
C: 10 × 0.9 × 0.005 = 0.045 → 0.0. `not` sütunu denetlenmez.

## efficiency-constant-annual-constant
Sözleşme Örnek 3. Q = 2 × 1.2 × 50 × 0.5 = 60 → 60.00; E = 60 × 8 = 480 → 480.0.

## decimals-range
Örnek 1'in baca ve soguk satırları ve üçüncü satır; Q `decimals` 0, E `annual.decimals` 8.
baca: Q 141.75 → 142; E 850.5 → 850.50000000. soguk: Q 2.8875 → 3; E 25.2945 → 25.29450000.
R3: 1.234 × 3.21 × (95.5 − 40.25) × 0.85 = 3.96114 × 55.25 × 0.85 = 186.02503725 → 186;
E = 186.02503725 × 8123.5 / 1000 = 1511.174390100375 → 8 basamak: 1511.17439010|0375 → 1511.17439010.
`decimals` 9 ve `annual.decimals` 9 → INVALID_INPUT.

## efficiency-range
Q ve E 8 basamak; ṁ 2, cp 1.5, ΔT 80, saat 5000 (ilk üç satır). ṁ × cp × ΔT = 240.
η 0 → Q 0.00000000, E 0.00000000. η 100 → 240.00000000, E 240 × 5 = 1200.00000000.
η 0.00000001 → Q = 240 × 10^-10 = 0.000000024 → 0.00000002; E = 0.000000024 × 5 = 0.00000012 → 0.00000012.
ṁ 0 ve ṁ −0 (η 80) → 0.00000000, 0.00000000.
Sabit η 100, sabit saat 8784, Q 2, E 3 basamak: 1.5 × 4.19 × 45 = 282.825 → 282.83 (tam yarı);
E = 282.825 × 8.784 = 2484.3348 → 2484.335. 0.6 × 1.005 × 200.5 = 120.9015 → 120.90; E = 120.9015 × 8.784 =
1061.998776 → 1061.999.
η sütununda 100.00000001 ve sabit η 100.00000001 → INVALID_INPUT.

## cp-range
ṁ 1, cp 0.00000001, ΔT 100, η 100: Q = 0.000001 → 8 basamak 0.00000100. cp 0 → INVALID_INPUT.

## mass-flow-range
ṁ −0.00000001 → INVALID_INPUT (geçerli 0 ve −0 satırları efficiency-range altında).

## hours-range
ṁ 10, cp 2.5, ΔT 40, η 100 → Q 1000 → 1000.00; E 8 basamak: saat 0 → 0.00000000; 8784 → 8784.00000000;
8783.99999999 → 8783.99999999. Saat hücresi 8784.00000001 → INVALID_INPUT; satırsız tabloda sabit 8785 →
INVALID_INPUT.

## outlet-not-above-inlet
ṁ 2, cp 1.5, η 100, Q 8 basamak. Tg 90 / Tc 90.0 → ΔT 0 → 0.00000000. Tg 90 / Tc 89.99999999 → ΔT 0.00000001 →
Q = 3 × 10^-8 → 0.00000003. Tg −5 / Tc −5.00000001 → ΔT 0.00000001 → 0.00000003.
Tc = Tg + 0.00000001 (ikinci satırda) → INVALID_INPUT. Tg −20 / Tc −5 → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. cp 1, Tg 1, Tc 0, η 100, sabit saat 1000; Q ve E 0 basamak.
ṁ N → Q = N → N; E = N × 1000/1000 = N → N. ṁ N.4 → Q = N.4 → N; E = N.4 → N.
ṁ N, cp 2 → Q = 2N = 199999999999999999999999999999998 (33 basamak) → INVALID_INPUT.
ṁ N.5 → Q = N.5 → half_up → 10^32 (33 basamak) → INVALID_INPUT.
ṁ N, saat 1001 → Q = N geçerli ama E = N × 1.001 = 100099999999999999999999999999998.999 → 33 basamak →
INVALID_INPUT.

## fraction-digits-max
ṁ 0.00000001, cp 1, ΔT 1, η 50 → Q = 0.000000005, 8 basamakta tam yarı → 0.00000001.
Tc hücresi 40.000000001 (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Örnek 1'in parametreleri, rows [] → columns sonuna Q_kW, E_MWh; rows [].

## energy-from-exact-power
η 100, Q 2, E 2 basamak, saat sütundan. R1: ṁ 0.125, cp 1, ΔT 1 → Q 0.125 → 0.13 (tam yarı);
E = 0.125 × 4000/1000 = 0.5 → 0.50 (yuvarlanmış Q'dan 0.52 olurdu). R2: ṁ 1, cp 1, ΔT 0.004 → Q 0.004 → 0.00;
E = 0.004 × 8 = 0.032 → 0.03 (yuvarlanmış Q'dan 0.00 olurdu).

## negative-temperatures
η sütundan, Q 2 basamak. ṁ 0.35, cp 1.1, −5/−20, η 50 → 2.8875 → 2.89. ṁ 0.5, cp 1, 0/−273.15, η 100 →
136.575 → 136.58 (tam yarı). ṁ 1, cp 1, −0/0, η 100 → ΔT 0 → 0.00. ṁ 0.4, cp 2, −40.5/−60.75 (ΔT 20.25), η 90 →
0.8 × 20.25 × 0.9 = 14.58 → 14.58.

## efficiency-as-percent
ṁ 2, cp 4, ΔT 50 → 400. η 0.75 → 400 × 0.0075 = 3 → 3.00. η 75 → 300 → 300.00.

## equal-decimal-forms
`02.50`, `1.050`, `180.0`, `090`, η `060`, saat `06000.0` → baca satırıyla aynı: Q 141.75, E 850.5 → 851.

## name-matching
Sütunlar m, M, `" "`, Tg, Tc, Q; ṁ `M`, cp `" "`, çıkış `q`, η 100, decimals 1. `m` ve `Q` sütunlarındaki `abc`,
boş, `x` denetlenmez. R1: 2 × 1.5 × 80 = 240 → 240.0. R2: 0.5 × 4 × 0.5 = 1 → 1.0.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
EK = lambda satirlar, *sonuclar: [s + list(r) for s, r in zip(satirlar, zip(*sonuclar))]  # noqa: E731
C5 = ["akis", "m", "cp", "Tg", "Tc"]


def HR(satirlar, ondalik=2, verim=None, yillik=None, sutunlar=None, debi="m", cp="cp", giris="Tg", cikis="Tc",
       sonuc="Q_kW"):
    g = {"table": T(sutunlar or C5, satirlar), "mass_flow_column": debi, "cp_column": cp, "inlet_column": giris,
         "outlet_column": cikis, "output_column": sonuc, "decimals": ondalik}
    if verim is not None:
        g["efficiency"] = verim
    if yillik is not None:
        g["annual"] = yillik
    return g


def YIL(saat, ondalik=0, ad="E_MWh"):
    return {"hours": saat, "column": ad, "decimals": ondalik}


C7 = C5 + ["eta", "saat"]
C7E = C7 + ["Q_kW", "E_MWh"]
ORNEK1 = [["baca", "2.5", "1.05", "180", "90", "60", "6000"], ["sogutma", "0.8", "4.18", "85", "40", "75", "8000"],
          ["bypass", "1.2", "1.02", "250", "250", "80", "7000"], ["soguk", "0.35", "1.1", "-5", "-20", "50", "8760"],
          ["yedek", "3", "1", "120.5", "100", "100", "0"]]
O1 = lambda satirlar, ondalik=2, yil_ondalik=0, **k: HR(  # noqa: E731
    satirlar, ondalik, SUT("eta"), YIL(SUT("saat"), yil_ondalik), sutunlar=C7, **k)
ORNEK2_SUT = ["kod", "debi", "cp", "giris", "cikis", "not"]
ORNEK2 = [["A", "1.5", "2.1", "150", "70", ""], ["B", "0.25", "1", "101", "100", "x"],
          ["C", "10", "0.9", "60", "59.995", ""]]
ORNEK2_G = HR(ORNEK2, 1, sutunlar=ORNEK2_SUT, debi="debi", giris="giris", cikis="cikis", sonuc="Q")
BASAMAK = [ORNEK1[0], ORNEK1[3], ["R3", "1.234", "3.21", "95.5", "40.25", "85", "8123.5"]]
VERIM = [["R1", "2", "1.5", "100", "20", "0", "5000"], ["R2", "2", "1.5", "100", "20", "100", "5000"],
         ["R3", "2", "1.5", "100", "20", "0.00000001", "5000"], ["R4", "0", "1.5", "100", "20", "80", "5000"],
         ["R5", "-0", "1.5", "100", "20", "80", "5000"]]
SABIT = [["R1", "1.5", "4.19", "80", "35"], ["R2", "0.6", "1.005", "320.5", "120"]]
SAAT = [["R1", "10", "2.5", "60", "20", "100", "0"], ["R2", "10", "2.5", "60", "20", "100", "8784"],
        ["R3", "10", "2.5", "60", "20", "100", "8783.99999999"]]
CIKIS = [["R1", "2", "1.5", "90", "90.0"], ["R2", "2", "1.5", "90", "89.99999999"],
         ["R3", "2", "1.5", "-5", "-5.00000001"]]
N = "9" * 32
BUYUK = [["R1", N, "1", "1", "0"], ["R2", N + ".4", "1", "1", "0"]]
C6S = C5 + ["saat"]
ENERJI = [["R1", "0.125", "1", "1", "0", "4000"], ["R2", "1", "1", "0.004", "0", "8000"]]
C6E = C5 + ["eta"]
EKSI = [["R1", "0.35", "1.1", "-5", "-20", "50"], ["R2", "0.5", "1", "0", "-273.15", "100"],
        ["R3", "1", "1", "-0", "0", "100"], ["R4", "0.4", "2", "-40.5", "-60.75", "90"]]
YUZDE = [["R1", "2", "4", "90", "40", "0.75"], ["R2", "2", "4", "90", "40", "75"]]
BICIM = [["baca", "02.50", "1.050", "180.0", "090", "060", "06000.0"]]
AD_SUT = ["m", "M", " ", "Tg", "Tc", "Q"]
AD_SAT = [["abc", "2", "1.5", "100", "20", "x"], ["", "0.5", "4", "35.5", "35", ""]]
TEK = [["R1", "2", "1.5", "100", "20", "80", "5000"], ["R2", "1", "2", "50", "30", "60", "4000"]]


def BOZ(satir_no, sutun, deger, satirlar=TEK):
    kopya = [list(s) for s in satirlar]
    kopya[satir_no][C7.index(sutun)] = deger
    return kopya


VEKTORLER = [
    {"id": "efficiency-column-annual-column", "case": "typical",
     "covers": ["annual-column-hours", "efficiency-column", "half-up-tie", "negative-temperatures"],
     "oracle": "efficiency-column-annual-column", "input": O1(ORNEK1),
     "expected": SONUC(C7E, EK(ORNEK1, ["141.75", "112.86", "0.00", "2.89", "61.50"],
                               ["851", "903", "0", "25", "0"]))},
    {"id": "efficiency-default", "case": "typical",
     "covers": ["efficiency-default", "half-up-tie", "no-annual", "unnamed-cells"], "oracle": "efficiency-default",
     "input": ORNEK2_G, "expected": SONUC(ORNEK2_SUT + ["Q"], EK(ORNEK2, ["252.0", "0.3", "0.0"]))},
    {"id": "efficiency-constant-annual-constant", "case": "typical",
     "covers": ["annual-constant-hours", "efficiency-constant"], "oracle": "efficiency-constant-annual-constant",
     "input": HR([["F1", "2", "1.2", "90", "40"]], 2, SAB("50"), YIL(SAB("8000"), 1)),
     "expected": SONUC(C5 + ["Q_kW", "E_MWh"], [["F1", "2", "1.2", "90", "40", "60.00", "480.0"]])},
    # sınırlar
    {"id": "decimals-zero-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O1(BASAMAK, 0, 8),
     "expected": SONUC(C7E, EK(BASAMAK, ["142", "3", "186"], ["850.50000000", "25.29450000", "1511.17439010"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(TEK, 9, 0)},
    {"id": "annual-decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(TEK, 2, 9)},
    {"id": "efficiency-range", "case": "boundary",
     "covers": ["decimals-range", "efficiency-range", "mass-flow-range", "negative-zero"], "oracle": "efficiency-range",
     "input": O1(VERIM, 8, 8),
     "expected": SONUC(C7E, EK(VERIM, ["0.00000000", "240.00000000", "0.00000002", "0.00000000", "0.00000000"],
                               ["0.00000000", "1200.00000000", "0.00000012", "0.00000000", "0.00000000"]))},
    {"id": "efficiency-hours-constant-max", "case": "boundary", "covers": ["efficiency-range", "hours-range"],
     "oracle": "efficiency-range", "input": HR(SABIT, 2, SAB("100"), YIL(SAB("8784"), 3)),
     "expected": SONUC(C5 + ["Q_kW", "E_MWh"], EK(SABIT, ["282.83", "120.90"], ["2484.335", "1061.999"]))},
    {"id": "efficiency-above", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": O1(BOZ(1, "eta", "100.00000001"))},
    {"id": "efficiency-constant-above", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": HR(SABIT, 2, SAB("100.00000001"))},
    {"id": "mass-flow-negative", "case": "invalid", "covers": ["mass-flow-range"], "oracle": "sozlesme",
     "input": O1(BOZ(1, "m", "-0.00000001"))},
    {"id": "cp-tiny", "case": "boundary", "covers": ["cp-range"], "oracle": "cp-range",
     "input": HR([["R1", "1", "0.00000001", "100", "0"]], 8),
     "expected": SONUC(C5 + ["Q_kW"], [["R1", "1", "0.00000001", "100", "0", "0.00000100"]])},
    {"id": "cp-zero", "case": "invalid", "covers": ["cp-range"], "oracle": "sozlesme",
     "input": O1(BOZ(1, "cp", "0"))},
    {"id": "hours-range", "case": "boundary", "covers": ["hours-range"], "oracle": "hours-range",
     "input": O1(SAAT, 2, 8),
     "expected": SONUC(C7E, EK(SAAT, ["1000.00", "1000.00", "1000.00"],
                               ["0.00000000", "8784.00000000", "8783.99999999"]))},
    {"id": "hours-above", "case": "invalid", "covers": ["hours-range"], "oracle": "sozlesme",
     "input": O1(BOZ(1, "saat", "8784.00000001"))},
    {"id": "outlet-equal-or-below", "case": "boundary",
     "covers": ["equal-decimal-forms", "negative-temperatures", "outlet-not-above-inlet"],
     "oracle": "outlet-not-above-inlet", "input": HR(CIKIS, 8),
     "expected": SONUC(C5 + ["Q_kW"], EK(CIKIS, ["0.00000000", "0.00000003", "0.00000003"]))},
    {"id": "outlet-above-inlet", "case": "invalid", "covers": ["outlet-not-above-inlet"], "oracle": "sozlesme",
     "input": O1(BOZ(1, "Tc", "50.00000001"))},
    {"id": "outlet-above-inlet-negative", "case": "invalid",
     "covers": ["negative-temperatures", "outlet-not-above-inlet"], "oracle": "sozlesme",
     "input": O1(BOZ(1, "Tc", "-5", BOZ(1, "Tg", "-20")))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": HR(BUYUK, 0, yillik=YIL(SAB("1000"), 0)),
     "expected": SONUC(C5 + ["Q_kW", "E_MWh"], EK(BUYUK, [N, N], [N, N]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": HR([["R1", N, "2", "1", "0"]], 0, yillik=YIL(SAB("1000"), 0))},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": HR([["R1", N + ".5", "1", "1", "0"]], 0, yillik=YIL(SAB("1000"), 0))},
    {"id": "energy-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": HR([["R1", N, "1", "1", "0"]], 0, yillik=YIL(SAB("1001"), 0))},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "half-up-tie"],
     "oracle": "fraction-digits-max", "input": HR([["R1", "0.00000001", "1", "1", "0"]], 8, SAB("50")),
     "expected": SONUC(C5 + ["Q_kW"], [["R1", "0.00000001", "1", "1", "0", "0.00000001"]])},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": O1(BOZ(1, "Tc", "30.000000001"))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O1([]), "expected": SONUC(C7E, [])},
    {"id": "no-rows-bad-hours-constant", "case": "invalid", "covers": ["hours-range", "no-rows"],
     "oracle": "sozlesme", "input": HR([], 2, SAB("60"), YIL(SAB("8785"), 0))},
    # uçlar
    {"id": "energy-from-exact-power", "case": "edge", "covers": ["energy-from-exact-power", "half-up-tie"],
     "oracle": "energy-from-exact-power", "input": HR(ENERJI, 2, yillik=YIL(SUT("saat"), 2), sutunlar=C6S),
     "expected": SONUC(C6S + ["Q_kW", "E_MWh"], EK(ENERJI, ["0.13", "0.00"], ["0.50", "0.03"]))},
    {"id": "negative-temperatures", "case": "edge", "covers": ["half-up-tie", "negative-temperatures", "negative-zero"],
     "oracle": "negative-temperatures", "input": HR(EKSI, 2, SUT("eta"), sutunlar=C6E),
     "expected": SONUC(C6E + ["Q_kW"], EK(EKSI, ["2.89", "136.58", "0.00", "14.58"]))},
    {"id": "efficiency-as-percent", "case": "edge", "covers": ["efficiency-as-percent"],
     "oracle": "efficiency-as-percent", "input": HR(YUZDE, 2, SUT("eta"), sutunlar=C6E),
     "expected": SONUC(C6E + ["Q_kW"], EK(YUZDE, ["3.00", "300.00"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": O1(BICIM), "expected": SONUC(C7E, EK(BICIM, ["141.75"], ["851"]))},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching", "unnamed-cells"], "oracle": "name-matching",
     "input": HR(AD_SAT, 1, sutunlar=AD_SUT, debi="M", cp=" ", sonuc="q"),
     "expected": SONUC(AD_SUT + ["q"], EK(AD_SAT, ["240.0", "1.0"]))},
    # önkoşullar ve şema
    {"id": "efficiency-null", "case": "invalid", "oracle": "sozlesme", "input": {**O1(TEK), "efficiency": None}},
    {"id": "efficiency-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": {**O1(TEK), "efficiency": {"column": "eta", "constant": "60"}}},
    {"id": "efficiency-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": {**O1(TEK), "efficiency": {"constant": 60}}},
    {"id": "annual-missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {**O1(TEK), "annual": {"hours": {"column": "saat"}, "column": "E_MWh"}}},
    {"id": "annual-column-same-as-output", "case": "invalid", "oracle": "sozlesme",
     "input": {**O1(TEK), "annual": YIL(SUT("saat"), 0, "Q_kW")}},
    {"id": "annual-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": {**O1(TEK), "annual": YIL(SUT("saat"), 0, "akis")}},
    {"id": "outlet-same-as-inlet-column", "case": "invalid", "oracle": "sozlesme", "input": O1(TEK, cikis="Tg")},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme", "input": O1(TEK, sonuc="m")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**O1(TEK), "total": True}},
]
