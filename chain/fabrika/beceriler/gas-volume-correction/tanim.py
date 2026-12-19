from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "gas-volume-correction"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Correct metered gas volumes to standard conditions (1.01325 bar, 0 or 15 C) from meter pressure, gas "
            "temperature and an optional compressibility ratio, exactly, and append the corrected volume and the "
            "correction factor as new columns of the shared table. Use it for gas metering reports.")
GOVDE = (
    "Her satırda ölçülen gaz hacmini sayaç basıncı, gaz sıcaklığı ve isteğe bağlı sıkıştırılabilirlik oranıyla "
    "standart koşullara düzeltir; `corrected_volume` ve `correction_factor` sütunlarını (bu sırayla) tablonun "
    "sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: birleşik gaz yasasından (P·V/(Z·T) sabit) "
    "türeyen genel tanım Vn = V·(P/Pn)·(Tn/T)·(Zn/Z); kelvin dönüşümü T = t + 273.15 ve 1 bar = 1000 mbar NIST "
    "SP 811 tanımlarıdır. Z/Zn oranı hesaplanmaz, kullanıcıdan gelir.\n\n"
    "Girdi: `table`, `volume_column`, `pressure_column`, `temperature_column`, `pressure_unit` (`mbar_gauge` ya da "
    "`bar_abs`), `standard_temperature` (JSON tam sayısı, yalnız 0 ya da 15), `volume_decimals` ve "
    "`factor_decimals` (0–8 JSON tam sayısı) zorunludur; `compressibility_column` isteğe bağlıdır (yoksa Z/Zn = "
    "1; `null` geçersizdir; verilmişse sütun tabloda olmalıdır); `atmospheric_pressure_mbar` (ondalık metin, > 0) "
    "`mbar_gauge` ile zorunludur, `bar_abs` ile bulunmamalıdır. Başka alan yoktur. Adı geçen sütun adları "
    "birbirinden farklıdır ve birebir dizgi eşitliğiyle bulunur (harf duyarlı, kırpma ve normalleştirme yok; "
    "`\" \"` geçerli bir addır). Tabloda `corrected_volume` ya da `correction_factor` sütunu zaten varsa girdi "
    "geçersizdir (`Corrected_Volume` sorun değildir). Birim metinleri birebir eşleşir.\n\n"
    "- Hücreler ve `atmospheric_pressure_mbar` ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta "
    "ayraç; `-0` sıfırdır). Hacim V ≥ 0 (m³); sıcaklık t > −273.15 °C; oran r = Z/Zn > 0. `bar_abs`: basınç p > "
    "0 bar, P = p. `mbar_gauge`: gösterge basıncı p_g eksi olabilir, P = (p_g + p_atm)/1000 bar ve p_g + p_atm > "
    "0. Adı geçen sütunlarda boş, yalnız boşluklu ya da başı/sonu boşluklu hücre geçersizdir (Z sütununda boş "
    "hücre 1 sayılmaz); diğer sütunlar denetlenmez ve olduğu gibi aktarılır.\n"
    "- Hesap, bütünüyle kesin kesirle: Pn = 1.01325 bar; Tn 288.15 K (15) ya da 273.15 K (0); T = t + 273.15; "
    "`C = (P / 1.01325) · (Tn / T) · (1 / r)`; `Vn = V · C` (kesin C'den, yuvarlanmış katsayıdan değil).\n"
    "- Yazım: Vn `volume_decimals`, C `factor_decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa); "
    "her zaman tam istenen basamakla, basamak 0 ise noktasız; eksi işaret çıkmaz. Ara yuvarlama ve kayan nokta "
    "yoktur. Yazılan değer 32 tam basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; birim, atmosfer basıncı, standart sıcaklık ve iki basamak alanı "
    "satır olmasa da doğrulanır. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar. "
    "Satırsız tablo: yalnız iki sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "volume_column", "pressure_column", "temperature_column", "pressure_unit",
                 "standard_temperature", "volume_decimals", "factor_decimals"],
    "description": "Tablo, hacim, basınç, sıcaklık ve isteğe bağlı Z/Zn sütunlarının adları, basınç birimi, "
                   "gösterge basıncında atmosfer basıncı, standart sıcaklık ve iki kesir basamağı.",
    "properties": {
        "table": TABLO, "volume_column": SUTUN_ADI, "pressure_column": SUTUN_ADI, "temperature_column": SUTUN_ADI,
        "compressibility_column": SUTUN_ADI,
        "pressure_unit": {"enum": ["mbar_gauge", "bar_abs"]},
        "atmospheric_pressure_mbar": {"type": "string", "pattern": ONDALIK},
        "standard_temperature": {"type": "integer", "enum": [0, 15]},
        "volume_decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "factor_decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["absolute-pressure", "gauge-pressure", "with-compressibility", "without-compressibility"]
SINIRLAR = ["absolute-pressure-floor", "atmospheric-field-presence", "atmospheric-floor", "compressibility-floor",
            "decimals-range", "fraction-digits-max", "gauge-total-floor", "integer-digits-max", "no-rows",
            "standard-temperature-values", "temperature-floor", "volume-zero"]
UCLAR = ["column-name-exactness", "decimal-forms", "exact-factor-for-volume", "half-up-tie", "negative-gauge",
         "untouched-columns"]
KAPSAM = {
    "gauge-pressure": "Gösterge basıncı mbar + atmosfer basıncı (sözleşme Örnek 1 ve atmosfer 1000 mbar, Tn 0 "
                      "°C, Z sütunlu ikinci vektör).",
    "absolute-pressure": "Mutlak basınç bar (sözleşme Örnek 2 ve Z sütunsuz Tn 15 °C vektörü).",
    "with-compressibility": "Z/Zn sütunu verilir; C'ye 1/r çarpanı girer (0.99, 1.25, 0.998, 1.002, 0.985).",
    "without-compressibility": "`compressibility_column` yok; her satırda r = 1.",
    "decimals-range": "`volume_decimals` ve `factor_decimals` 0 (noktasız) ve 8 geçerli; `volume_decimals` 9 ve "
                      "`factor_decimals` -1 INVALID_INPUT.",
    "standard-temperature-values": "`standard_temperature` 0 ve 15 geçerli; 20 ve `\"15\"` INVALID_INPUT.",
    "temperature-floor": "t = -273.14999999 (T = 1e-8 K) geçerli; t = -273.15 (T = 0) INVALID_INPUT.",
    "absolute-pressure-floor": "`bar_abs` p = 0.00000001 geçerli; p = 0 INVALID_INPUT.",
    "gauge-total-floor": "Atmosfer 1013.25 iken gösterge -1013.24999999 (P = 1e-11 bar) geçerli; -1013.25 (P = 0) "
                         "INVALID_INPUT.",
    "atmospheric-floor": "`atmospheric_pressure_mbar` 0.00000001 geçerli; 0 INVALID_INPUT.",
    "atmospheric-field-presence": "`mbar_gauge` ile alan var, `bar_abs` ile yok: geçerli; `mbar_gauge` ile eksik ya "
                                  "da `bar_abs` ile verilmiş (satırsız tabloda da) INVALID_INPUT.",
    "volume-zero": "Hacim `0`, `-0`, `0.00000000` geçerli ve `0.000` yazılır (katsayı yine yazılır); -0.00000001 "
                   "INVALID_INPUT.",
    "compressibility-floor": "r = 0.00000001 geçerli (C = 1e8); r = 0 ve boş Z hücresi INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı Vn yazılır; yuvarlamayla 10^32 olan Vn INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler geçerli; 9 kesir basamaklı hacim INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki sütun adı eklenir; satırsızken `bar_abs` ile atmosfer basıncı yine "
               "INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 850.25 → `850.3`, Vn 1.5 → `2`, C 0.5 → `1`, C 1.5 → `2`.",
    "exact-factor-for-volume": "Vn yuvarlanmış katsayıdan değil kesin C'den: C 0.5 `1` yazılırken 3 m³ → `2` (1.5); "
                               "C 0.01 `0` yazılırken 10 m³ → `0.100`.",
    "negative-gauge": "Eksi gösterge basıncı (vakum) geçerli: -13.25 mbar (P = 1 bar), -12.5 mbar.",
    "column-name-exactness": "Yalnız boşluktan oluşan `\" \"` sütun adı kullanılır; `v` ≠ `V`; tabloda "
                             "`Corrected_Volume` olması sorun değildir.",
    "decimal-forms": "`0100`, `021.0`, `10.00`, `1013.250`, `-0` sıcaklık sayısal değeriyle hesaplanır; hücreler "
                     "olduğu gibi kalır.",
    "untouched-columns": "Adı geçmeyen sütundaki boş ve boşluklu hücreler denetlenmez, aynen aktarılır; yinelenen "
                         "satırlar ayrı ayrı hesaplanır.",
}
ORNEK_GECERLI = "ornek-1-gauge"
ORNEK_GECERSIZ = "atmospheric-with-bar-abs"
OGRETI = ("Düzeltme katsayısı C = (P/1.01325)·(Tn/T)·(1/r) kesin kesirle hesaplanır; düzeltilmiş hacim kesin C ile "
          "çarpılarak bulunur, yazılan (yuvarlanmış) katsayıyla değil. İki değer yalnız sonda, birbirinden bağımsız "
          "olarak kendi basamaklarına yarımda sıfırdan uzağa yuvarlanır. Gösterge basıncına atmosfer basıncı eklenir; "
          "mutlak basınçta atmosfer alanı verilmez.")
KAYNAK = ("Birleşik gaz yasası P·V/(Z·T) = sabit (kamu malı fizik tanımı) ve NIST SP 811 (kelvin dönüşümü, 1 bar = "
          "1000 mbar). Beklenen sonuçlar beceri koşusundan önce sözleşmedeki formülle elle hesaplandı; yalnız "
          "aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: P (bar, mutlak), T = t + 273.15, Tn, r ile kesin C = (P/1.01325)·(Tn/T)/r, Vn = V·C; yalnız sonda
`volume_decimals` ve `factor_decimals` basamağına yarımda sıfırdan uzağa yuvarlama. Ondalık açılımlar 15 kesir
basamağına kısaltılmıştır; kesin değerler kesirdir. Pn = 1.01325 = 4053/4000.

Notlar:
- `volume_decimals`, `factor_decimals`, `standard_temperature` için JSON `2.0` ya da `15.0` ile geçersiz vektör
  yazılmadı: vectors.json JCS ile yazıldığından `2.0` → `2`, `15.0` → `15` olur ve girdi geçerli hâle gelir.
  Sözleşmeye göre bu değerler geçersizdir; ancak JSON metni olarak sınanabilir.
- Sözleşmede kural olmayan noktalar için vektör yazılmadı (raporda listelendi).

## ornek-1-gauge
Sözleşme Örnek 1. mbar_gauge, atmosfer 1013.25, Tn 288.15, Z yok, vd 3, fd 6.
S1: P = 1034.25/1000 = 1.03425; T = 283.15; C = 1.03425·288.15/(1.01325·283.15) = 1.038749852464731…;
Vn = 103.874985246473… → `103.875`, `1.038750`.
S2: P = 1.31325; T = 268.15; C = 1.392745037446450…; Vn = 2500.5·C = 3482.558966134849… → `3482.559`, `1.392745`.
S3: P = 1.03425; T = 288.15; C = 1.03425/1.01325 = 1.020725388601036…; Vn = 0 → `0.000`, `1.020725`.
S4: P = (−13.25 + 1013.25)/1000 = 1; C = 1/1.01325 = 0.986923266716012…; Vn = 1233.654083395016… → `1233.654`,
`0.986923`.

## ornek-2-absolute-z
Sözleşme Örnek 2. bar_abs, Tn 273.15, Z/Zn sütunu, vd 1, fd 5.
1: T = 285.65; C = (4.01325/1.01325)(273.15/285.65)/0.99 = 3.825704165443819…; Vn = 3825.704165443819… → `3825.7`,
`3.82570`.
2: P = Pn, T = Tn, r = 1 → C = 1; Vn = 850.25 → tam yarı → `850.3`, `1.00000`.
3: T = 253.15; C = (2/1.01325)(273.15/253.15)/1.25 = 1.703831501029295…; Vn = 17.038315010292… → `17.0`, `1.70383`.

## gauge-with-z
mbar_gauge, atmosfer 1000, Tn 273.15, Z/Zn sütunu, vd 2, fd 6.
200 m³, 26.5 mbar, 20 °C, r 0.998: P = 1.0265; T = 293.15; C = (1.0265/1.01325)(273.15/293.15)/0.998 =
0.945851825419630…; Vn = 189.170365083926… → `189.17`, `0.945852`.
75.25 m³, −12.5 mbar, −3.5 °C, r 1.002: P = 0.9875; T = 269.65; C = 0.985266123324222…; Vn = 74.141275780147… →
`74.14`, `0.985266`.
4000 m³, 350 mbar, 8 °C, r 0.985: P = 1.35; T = 281.15; C = 1.314147286334666…; Vn = 5256.589145338664… →
`5256.59`, `1.314147`.

## absolute-no-z
bar_abs, Tn 288.15, Z yok, vd 3, fd 6.
1234.5678 m³, 2.5 bar, 7.35 °C: T = 280.5; C = (2.5/1.01325)(288.15/280.5) = 2.534598389520669…; Vn =
3129.133557634075… → `3129.134`, `2.534598`.
60 m³, 1.519875 bar (= 1.5·Pn), 15 °C: C = 1.5 tam; Vn = 90 → `90.000`, `1.500000`.
0.5 m³, 8.1 bar, 35 °C: T = 308.15; C = 7.475235139912947…; Vn = 3.737617569956473… → `3.738`, `7.475235`.

## decimals-zero
bar_abs, Tn 288.15, t 15 (T = Tn), vd 0, fd 0; C = p/1.01325.
100, 1.01325 → C 1 → `100`, `1`. 2, 2.0265 → C 2 → `4`, `2`. 1, 1.519875 → C 1.5 → Vn 1.5 → `2`, `2` (iki tam
yarı). 3, 0.506625 → C 0.5 → `1` (tam yarı); Vn = 3·0.5 = 1.5 → `2` (yuvarlanmış C = 1 ile 3 çıkardı).

## decimals-eight
bar_abs, Tn 273.15, vd 8, fd 8.
1 m³, 1 bar, 0 °C: C = 1/1.01325 = 0.98692326|67… → `0.98692327`; Vn aynı → `0.98692327`.
123.45678901 m³, 3 bar, −10.5 °C: T = 262.65; C = (3/1.01325)(273.15/262.65) = 3.07913295|6064… → `3.07913296`;
Vn = 380.13986769|0637… → `380.13986769`.

## pressure-temperature-floor
bar_abs, Tn 273.15, vd 4, fd 8.
1 m³, p 0.00000001, t −273.14999999 (T = 1e-8): C = (1e-8/1.01325)(273.15/1e-8) = 273.15/1.01325 =
269.578090303478…; Vn aynı → `269.5781`, `269.57809030`.
5 m³, p 0.00000001, t 0: C = 1e-8/1.01325 = 0.00000000986923… → `0.00000001`; Vn = 0.0000000493461… → `0.0000`.

## gauge-total-floor
mbar_gauge, atmosfer 1013.25, Tn 288.15, vd 8, fd 8.
1000 m³, −1013.24999999 mbar, 15 °C: P = 0.00000001/1000 = 1e-11 bar; C = 1e-11/1.01325 = 9.869…e-12 →
`0.00000000`; Vn = 9.869232…e-9 → `0.00000001`.
1 m³, −1013.2 mbar, 15 °C: P = 0.05/1000 = 0.00005; C = 0.00004934|6163… → `0.00004935`; Vn aynı → `0.00004935`.

## atmospheric-floor
mbar_gauge, atmosfer 0.00000001, Tn 288.15, vd 6, fd 6.
1000000 m³, 0 mbar, 15 °C: P = 1e-11; C = 9.869…e-12 → `0.000000`; Vn = 0.0000098692… → `0.000010`.
7 m³, 1013.24999999 mbar, 15 °C: P = 1013.25/1000 = Pn; C = 1 → `7.000000`, `1.000000`.

## volume-zero-forms
bar_abs, Tn 273.15, 2 bar, 0 °C, vd 3, fd 4: C = 2/1.01325 = 1.97384653… → `1.9738`. Hacim `0`, `-0`,
`0.00000000` → Vn = 0 → `0.000` (eksi işaret yok).

## compressibility-floor
bar_abs 1.01325, t 15, Tn 288.15 (P/Pn = 1, Tn/T = 1), vd 3, fd 0.
0.00000001 m³, r 0.00000001: C = 1e8 → `100000000`; Vn = 1 → `1.000`.
10 m³, r 100: C = 0.01 → `0`; Vn = 0.1 (kesin C'den) → `0.100`.

## integer-digits-max
N = 32 dokuz. bar_abs 1.01325, 15 °C, Tn 288.15 → C = 1. vd 0, fd 0.
V = N → `N`, `1`. V = N.4 → `N` (0.4 < 0.5), `1`.
V = N.5 → yarımda yukarı 10^32 (33 tam basamak) → INVALID_INPUT (integer-digits-over vektörü).

## no-rows
columns [V, p, t, z], rows []; mbar_gauge, atmosfer 1013.25, Z sütunu z → columns [V, p, t, z, corrected_volume,
correction_factor], rows [].

## column-name-exactness
columns [" ", v, P, T, Corrected_Volume]; volume_column " " (tek boşluk), pressure P, temperature T; v ve
Corrected_Volume adı geçmeyen sütunlar. bar_abs, Tn 288.15, vd 2, fd 3. 60 m³, 1.519875 bar, 15 °C → C 1.5 →
`90.00`, `1.500`.

## decimal-forms-untouched
mbar_gauge, atmosfer `1013.250` (= 1013.25), Tn 288.15, vd 3, fd 6; `not` sütunu denetlenmez.
`0100`, `021.0`, `10.00` = Örnek 1 S1 → `103.875`, `1.038750` (iki yinelenen satır, ikisi de aynı).
`0100`, `21`, `-0`: P = 1.03425, T = 273.15; C = (1.03425/1.01325)(288.15/273.15) = 1.076778402802081…;
Vn = 107.677840280208… → `107.678`, `1.076778`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
EK2 = ["corrected_volume", "correction_factor"]


def GV(satirlar, birim, st, vd, fd, atm=None, sutunlar=None, z=None, v="V", p="p", t="t"):
    if sutunlar is None:
        sutunlar = ["V", "p", "t"] + ([z] if z else [])
    girdi = {"table": T(sutunlar, satirlar), "volume_column": v, "pressure_column": p, "temperature_column": t}
    if z is not None:
        girdi["compressibility_column"] = z
    girdi["pressure_unit"] = birim
    if atm is not None:
        girdi["atmospheric_pressure_mbar"] = atm
    girdi.update({"standard_temperature": st, "volume_decimals": vd, "factor_decimals": fd})
    return girdi


def SON(girdi, ekler):
    tab = girdi["table"]
    return {"table": T(tab["columns"] + EK2, [s + e for s, e in zip(tab["rows"], ekler)])}


def VK(kimlik, case, covers, girdi, ekler=None, oracle=None):
    v = {"id": kimlik, "case": case, "covers": covers, "oracle": oracle or (kimlik if ekler is not None else "sozlesme"),
         "input": girdi}
    if ekler is not None:
        v["expected"] = SON(girdi, ekler)
    return v


N = "9" * 32
GEC = lambda satirlar, **kw: GV(satirlar, "bar_abs", 15, 3, 6, **kw)  # noqa: E731
GOS = lambda satirlar, **kw: GV(satirlar, "mbar_gauge", 15, 3, 6, atm="1013.25", **kw)  # noqa: E731
OR1 = GV([["S1", "100", "21", "10"], ["S2", "2500.5", "300", "-5"], ["S3", "0", "21", "15"],
          ["S4", "1250", "-13.25", "15"]], "mbar_gauge", 15, 3, 6, atm="1013.25", sutunlar=["sayac", "V", "p", "t"])
OR2 = GV([["1000", "4.01325", "12.5", "0.99"], ["850.25", "1.01325", "0", "1"], ["10", "2", "-20", "1.25"]],
         "bar_abs", 0, 1, 5, sutunlar=["V", "P", "t", "zr"], z="zr", p="P")
VEKTORLER = [
    VK("ornek-1-gauge", "typical",
       ["atmospheric-field-presence", "gauge-pressure", "negative-gauge", "volume-zero", "without-compressibility"],
       OR1, [["103.875", "1.038750"], ["3482.559", "1.392745"], ["0.000", "1.020725"], ["1233.654", "0.986923"]]),
    VK("ornek-2-absolute-z", "typical",
       ["absolute-pressure", "atmospheric-field-presence", "half-up-tie", "standard-temperature-values",
        "with-compressibility"],
       OR2, [["3825.7", "3.82570"], ["850.3", "1.00000"], ["17.0", "1.70383"]]),
    VK("gauge-with-z", "typical", ["gauge-pressure", "negative-gauge", "standard-temperature-values",
                                   "with-compressibility"],
       GV([["200", "26.5", "20", "0.998"], ["75.25", "-12.5", "-3.5", "1.002"], ["4000", "350", "8", "0.985"]],
          "mbar_gauge", 0, 2, 6, atm="1000", z="z"),
       [["189.17", "0.945852"], ["74.14", "0.985266"], ["5256.59", "1.314147"]]),
    VK("absolute-no-z", "typical", ["absolute-pressure", "without-compressibility"],
       GEC([["1234.5678", "2.5", "7.35"], ["60", "1.519875", "15"], ["0.5", "8.1", "35"]]),
       [["3129.134", "2.534598"], ["90.000", "1.500000"], ["3.738", "7.475235"]]),
    # sınırlar
    VK("decimals-zero", "boundary", ["decimals-range", "exact-factor-for-volume", "half-up-tie"],
       GV([["100", "1.01325", "15"], ["2", "2.0265", "15"], ["1", "1.519875", "15"], ["3", "0.506625", "15"]],
          "bar_abs", 15, 0, 0),
       [["100", "1"], ["4", "2"], ["2", "2"], ["2", "1"]]),
    VK("decimals-eight", "boundary", ["decimals-range", "fraction-digits-max"],
       GV([["1", "1", "0"], ["123.45678901", "3", "-10.5"]], "bar_abs", 0, 8, 8),
       [["0.98692327", "0.98692327"], ["380.13986769", "3.07913296"]]),
    VK("volume-decimals-nine", "invalid", ["decimals-range"], GV([["1", "1", "0"]], "bar_abs", 0, 9, 8)),
    VK("factor-decimals-negative", "invalid", ["decimals-range"], GV([["1", "1", "0"]], "bar_abs", 0, 3, -1)),
    VK("standard-temperature-twenty", "invalid", ["standard-temperature-values"],
       GV([["1", "1", "0"]], "bar_abs", 20, 3, 6)),
    VK("standard-temperature-string", "invalid", ["standard-temperature-values"],
       GV([["1", "1", "0"]], "bar_abs", "15", 3, 6)),
    VK("pressure-temperature-floor", "boundary",
       ["absolute-pressure-floor", "fraction-digits-max", "temperature-floor"],
       GV([["1", "0.00000001", "-273.14999999"], ["5", "0.00000001", "0"]], "bar_abs", 0, 4, 8),
       [["269.5781", "269.57809030"], ["0.0000", "0.00000001"]]),
    VK("temperature-at-floor", "invalid", ["temperature-floor"], GEC([["1", "1", "15"], ["1", "1", "-273.15"]])),
    VK("absolute-pressure-zero", "invalid", ["absolute-pressure-floor"], GEC([["1", "0", "15"]])),
    VK("gauge-total-floor", "boundary", ["gauge-total-floor", "negative-gauge"],
       GV([["1000", "-1013.24999999", "15"], ["1", "-1013.2", "15"]], "mbar_gauge", 15, 8, 8, atm="1013.25"),
       [["0.00000001", "0.00000000"], ["0.00004935", "0.00004935"]]),
    VK("gauge-total-zero", "invalid", ["gauge-total-floor"], GOS([["1", "21", "15"], ["1", "-1013.25", "15"]])),
    VK("atmospheric-floor", "boundary", ["atmospheric-floor"],
       GV([["1000000", "0", "15"], ["7", "1013.24999999", "15"]], "mbar_gauge", 15, 6, 6, atm="0.00000001"),
       [["0.000010", "0.000000"], ["7.000000", "1.000000"]]),
    VK("atmospheric-zero", "invalid", ["atmospheric-floor"],
       GV([["1", "21", "15"]], "mbar_gauge", 15, 3, 6, atm="0")),
    VK("volume-zero-forms", "boundary", ["volume-zero"],
       GV([["0", "2", "0"], ["-0", "2", "0"], ["0.00000000", "2", "0"]], "bar_abs", 0, 3, 4),
       [["0.000", "1.9738"]] * 3),
    VK("volume-negative", "invalid", ["volume-zero"], GEC([["1", "2", "15"], ["-0.00000001", "2", "15"]])),
    VK("compressibility-floor", "boundary", ["compressibility-floor", "exact-factor-for-volume"],
       GV([["0.00000001", "1.01325", "15", "0.00000001"], ["10", "1.01325", "15", "100"]], "bar_abs", 15, 3, 0,
          z="z"),
       [["1.000", "100000000"], ["0.100", "0"]]),
    VK("compressibility-zero", "invalid", ["compressibility-floor"], GEC([["1", "2", "15", "0"]], z="z")),
    VK("compressibility-empty", "invalid", ["compressibility-floor"],
       GEC([["1", "2", "15", "1"], ["1", "2", "15", ""]], z="z")),
    VK("integer-digits-max", "boundary", ["integer-digits-max"],
       GV([[N, "1.01325", "15"], [N + ".4", "1.01325", "15"]], "bar_abs", 15, 0, 0), [[N, "1"], [N, "1"]]),
    VK("integer-digits-over", "invalid", ["integer-digits-max"],
       GV([[N + ".5", "1.01325", "15"]], "bar_abs", 15, 0, 0)),
    VK("fraction-digits-over", "invalid", ["fraction-digits-max"], GEC([["1.000000001", "2", "15"]])),
    VK("no-rows", "boundary", ["no-rows"], GV([], "mbar_gauge", 15, 3, 6, atm="1013.25", z="z"), []),
    VK("no-rows-atmospheric-with-bar-abs", "invalid", ["atmospheric-field-presence", "no-rows"],
       GV([], "bar_abs", 15, 3, 6, atm="1013.25")),
    VK("atmospheric-with-bar-abs", "invalid", ["atmospheric-field-presence"],
       GV([["100", "2", "15"]], "bar_abs", 15, 3, 6, atm="1013.25")),
    VK("atmospheric-missing-gauge", "invalid", ["atmospheric-field-presence"],
       GV([["100", "21", "15"]], "mbar_gauge", 15, 3, 6)),
    # uçlar
    VK("column-name-exactness", "edge", ["column-name-exactness"],
       GV([["60", "abc", "1.519875", "15", "x"]], "bar_abs", 15, 2, 3, sutunlar=[" ", "v", "P", "T", "Corrected_Volume"],
          v=" ", p="P", t="T"),
       [["90.00", "1.500"]]),
    VK("decimal-forms-untouched", "edge", ["decimal-forms", "untouched-columns"],
       GV([["0100", "021.0", "10.00", ""], ["0100", "021.0", "10.00", " x "], ["0100", "21", "-0", "-"]],
          "mbar_gauge", 15, 3, 6, atm="1013.250", sutunlar=["V", "p", "t", "not"]),
       [["103.875", "1.038750"], ["103.875", "1.038750"], ["107.678", "1.076778"]]),
    # geçersiz
    VK("compressibility-null", "invalid", [], {**GEC([["1", "2", "15"]]), "compressibility_column": None}),
    VK("pressure-unit-bar", "invalid", [], GV([["1", "2", "15"]], "bar", 15, 3, 6)),
    VK("output-column-exists", "invalid", [],
       GEC([["1", "2", "15", "x"]], sutunlar=["V", "p", "t", "correction_factor"])),
    VK("unknown-column", "invalid", [], GEC([["1", "2", "15"]], v="v")),
    VK("same-column-names", "invalid", [], GEC([["1", "2", "15"]], t="p")),
    VK("temperature-leading-space", "invalid", [], GEC([["1", "2", " 15"]])),
    VK("extra-field", "invalid", [], {**GEC([]), "reference_pressure": "1.01325"}),
    VK("missing-standard-temperature", "invalid", [],
       {k: v for k, v in GEC([["1", "2", "15"]]).items() if k != "standard_temperature"}),
]
