from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "short-circuit-current"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute per row a transformer's rated secondary current In = S*1000/(sqrt3*U) and the three-phase "
            "symmetrical short-circuit current Ik = In/(uk/100) behind an infinite grid, appended in A and kA.")
GOVDE = (
    "Her satırda trafo anma gücü S (kVA), sekonder hat gerilimi U (V, faz arası) ve kısa devre gerilimi uk (%) "
    "değerlerinden, şebekeyi sonsuz güçlü sayarak trafo sekonder terminalindeki anma akımını In = S·1000/(√3·U) ve "
    "üç fazlı simetrik kısa devre akımını Ik = S·1000/(√3·U·uk/100) hesaplar; `in_a`, `ik_a`, `ik_ka` sütunlarını "
    "en sona ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: kamuya açık genel elektrik tanımları "
    "(S = √3·U·I; uk tanımı). IEC 60909 kaynak olarak kullanılmaz.\n\n"
    "Basitleştirme: üst şebeke, kablo ve bara empedansı sıfır; motor katkısı, ark direnci, c ve KT katsayıları yok "
    "(c = 1, KT = 1); yalnız başlangıç simetrik etkin değeri. Sonuç yaklaşıktır. Birim dönüşümü yoktur: S kVA, U V, "
    "uk yüzde.\n\n"
    "Girdi: `table`, `power_column`, `voltage_column`, `uk_column`, `decimals` (0–8 JSON tam sayısı); beşi de "
    "zorunludur, başka alan yoktur.\n\n"
    "- Üç sütun adı birbirinden farklıdır ve tabloda vardır; sabit çıkış adları `in_a`, `ik_a`, `ik_ka` tabloda "
    "yoktur (satır olmasa da). Ad eşleşmesi birebir (harf duyarlı, kırpma yok).\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). S > 0; U > 0; "
    "0 < uk ≤ 100.\n"
    "- Hesap Python `decimal` bağlamı B = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999)` "
    "ile: r = √3; a = r·U; P = S·1000; In50 = P/a; b = (a·uk)/100; Ik50 = P/b; IkkA50 = Ik50/1000; her işlem "
    "bağlamda. Son adım: üç değer ayrı ayrı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) bir "
    "kez yuvarlanır; `ik_ka` yuvarlanmış `ik_a`'dan değil IkkA50'den yuvarlanır. Kayan nokta yoktur.\n"
    "- Yazım: tam `decimals` kesir basamağıyla (`decimals` 0 ise nokta yok); sıfıra yuvarlanan değer `0.00` "
    "biçiminde. Yuvarlanmış değerlerden birinin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n"
    "- Satırsız tablo: yalnız üç sütun adı eklenir. Adı geçmeyen sütunlar denetlenmez, aynen taşınır.\n\n"
    "Önkoşullar: her satır başlık genişliğinde. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; "
    "kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "power_column", "voltage_column", "uk_column", "decimals"],
    "description": "Tablo, anma gücü (kVA), sekonder hat gerilimi (V) ve kısa devre gerilimi (%) sütunları ile ortak "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "power_column": SUTUN_ADI, "voltage_column": SUTUN_ADI, "uk_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["lv-distribution", "mv-secondary"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "power-range", "uk-range",
            "voltage-range"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "ka-from-unrounded", "name-matching", "rounds-to-zero",
         "trailing-zeros", "uk-as-percent", "uk-hundred", "unnamed-cells"]
KAPSAM = {
    "lv-distribution": "400 V ve 690 V sekonderli dağıtım trafoları, decimals 2 (sözleşme Örnek 1).",
    "mv-secondary": "6300 V, 10500 V ve 11000 V sekonderli trafolar, decimals 1.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "power-range": "S `0.00000001` geçerli; `0` INVALID_INPUT.",
    "voltage-range": "U `0.00000001` geçerli; `0` INVALID_INPUT.",
    "uk-range": "uk `100` ve `0.00000001` geçerli; `0` ve `100.00000001` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı `in_a` ve `ik_a` geçerli; 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı S, U, uk geçerli; 9 kesir basamaklı U INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç çıkış adı; sabit çıkış adı tabloda varsa satırsızken de INVALID_INPUT.",
    "uk-hundred": "uk = 100: b = a, Ik = In (sözleşme Örnek 2).",
    "trailing-zeros": "Sondaki sıfırlar yazılır: `38.490` (sözleşme Örnek 2).",
    "ka-from-unrounded": "Ik50 = 24064.9979…: `ik_a` `24065.00`, ama `ik_ka` 24.0649979…'dan `24.06` (yuvarlanmış "
                         "`ik_a`'dan gidilseydi `24.07`).",
    "rounds-to-zero": "Çok küçük değerler `0.00` yazılır; eksi işaret yok.",
    "uk-as-percent": "uk `0.06` %0.06 sayılır ve uk `6`'nın 100 katı Ik verir; beceri ayırt etmez.",
    "name-matching": "`S` ve `s` farklı sütunlar; `\" \"` geçerli ad; tablodaki `In_A` sabit `in_a` ile çakışmaz.",
    "unnamed-cells": "Adı geçmeyen sütunlardaki `abc`, boş, `x` hücreleri denetlenmez ve aynen taşınır.",
    "duplicate-rows": "Aynı değerli satırlar ayrı ve aynı biçimde hesaplanır.",
    "equal-decimal-forms": "`01000`, `400.000`, `06.0` sayısal değeriyle hesaplanır; hücreler olduğu gibi kalır.",
}
ORNEK_GECERLI = "lv-distribution"
ORNEK_GECERSIZ = "uk-zero"
OGRETI = ("Sonsuz güçlü şebekede trafo terminalindeki kısa devre akımı anma akımının uk/100'e bölümüdür: "
          "In = S·1000/(√3·U), Ik = S·1000/(√3·U·uk/100). Ara adımlar 50 anlamlı basamakta yarımda çifte "
          "yuvarlanır; üç sonuç ayrı ayrı yalnız bir kez `decimals` basamağına yarımda yukarı yuvarlanır ve kA "
          "değeri yuvarlanmamış Ik'dan türetilir. S, U, uk sıfır ya da eksiyse veya uk 100'ü aşarsa girdi bütünüyle "
          "reddedilir.")
KAYNAK = ("Formül: genel elektrik tanımları (üç fazlı görünür güç S = √3·U·I; kısa devre gerilimi uk, anma akımını "
          "geçirmek için gereken gerilimin anma gerilimine yüzdesi). Beklenen değerler beceri koşusundan önce "
          "sözleşmedeki adımlarla elle hesaplandı (karekök ve bölmeler 50 anlamlı basamağa); yalnız aritmetik "
          "denetimi için ayrı küçük bir `decimal` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. r = √3 = 1.7320508075688772935274463415058723669428052538104 (50 anlamlı basamak);
a = r·U; P = S·1000; In50 = P/a; b = a·uk/100; Ik50 = P/b; IkkA50 = Ik50/1000. Ara işlemler 50 anlamlı basamakta
(yarımda çift); son adımda her biri `decimals` basamağına `half_up`. Değerler kısaltılmış yazıldı; yuvarlama
kararını veren basamaklar gösterildi. Çıkış sütunları her vektörde girdi sütunları + `in_a`, `ik_a`, `ik_ka`.

Sık kullanılan değerler: a(400) = 692.82032302755091741…; a(690) = 1195.11505722252533…; a(1) = r.
1 kVA, 400 V, uk 6: Ik50 = 24.056261216234406854547…

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar (vektör yazılmadı):
- Sonuç `{"table": {...}}` biçimindedir.
- Tam yarı (`half_up`) √3 irrasyonel olduğundan 50 basamaklı ara değerlerde pratikte oluşmaz; tam yarı vektörü
  yazılamadı. Aynı nedenle "yuvarlamayla 33 basamağa çıkma" sınırı tam kurulamaz; 32 ve 33 basamak hesapla
  sınandı.
- "Ik, In50 × 100 / uk yoluyla hesaplanmaz" kuralı farkı yalnız 50. anlamlı basamakta doğurur; en çok 32+8
  basamak yazıldığından bu fark ancak yuvarlama sınırına denk gelen bir girdide görülebilir; böyle bir girdi
  kurulamadı, vektör yazılmadı.
- Yuvarlama (`quantize`) hangi bağlamda yapılır, sözleşme söylemiyor; 32 tam + 8 kesir basamak 50'yi aşmadığından
  B bağlamında sonuç aynıdır. Varsayılan 28 basamaklı bağlamda 28 basamağı aşan sonuçlar hata verir; sözleşme
  yalnız "32 basamağı aşarsa geçersiz" dediğinden 32 basamaklı sonucun geçerli olması beklendi.
- `decimals` için JSON `2.0` geçersiz vektörü yazılmadı: vectors.json JCS ile yazılınca `2.0`, `2` olur ve girdi
  geçerli hâle gelir. Bu kural yalnız not olarak kalır.

## lv-distribution
Sözleşme Örnek 1, decimals 2.
TR1: In50 = 1000000 / 692.8203230275… = 1443.37567297… → `1443.38`; b = 41.5692193816…; Ik50 = 24056.26121623… →
`24056.26`; IkkA50 = 24.0562612… → `24.06`.
TR2: In50 = 909.32667397… → `909.33`; Ik50 = 22733.16684934… → `22733.17`; 22.7331668… → `22.73`.
TR3: In50 = 2500000 / 1195.1150572… = 2091.84880141… → `2091.85`; Ik50 = 34864.14669019… → `34864.15`;
34.8641466… → `34.86`.

## mv-secondary
decimals 1.
TA 2000 kVA, 6300 V, uk 6: a = 10911.92008768…; In50 = 2000000 / a = 183.28579974… → `183.3`; Ik50 = 3054.76332904…
→ `3054.8`; IkkA50 = 3.0547633… → `3.1`.
TB 5000 kVA, 10500 V, uk 8: In50 = 274.92869961… → `274.9`; Ik50 = 3436.60874517… → `3436.6`; 3.4366087… → `3.4`.
TC 16000 kVA, 11000 V, uk 10: In50 = 839.78220973… → `839.8`; Ik50 = 8397.82209730… → `8397.8`; 8.3978220… → `8.4`.

## decimals-range
decimals 0, Örnek 1 satırları: 1443.37… → `1443`, 24056.26… → `24056`, 24.056… → `24`; 909.32… → `909`,
22733.16… → `22733`, 22.733… → `23`; 2091.84… → `2092`, 34864.14… → `34864`, 34.864… → `35`. Nokta yazılmaz.
decimals 8: TR1 1443.37567297|40… → `1443.37567297`; 24056.26121623|44… → `24056.26121623`; 24.05626121|62… →
`24.05626122`. S 1, U 1, uk 100: In50 = Ik50 = 1000 / r = 577.35026918|96… → `577.35026919`; IkkA50 =
0.57735026|918… → `0.57735027`.
decimals 9 ve -1 → INVALID_INPUT.

## power-range
decimals 8, U 400, uk 6, S 0.00000001: In50 = 1.4433756…·10^-8 → `0.00000001`; Ik50 = 2.4056261…·10^-7 →
`0.00000024`; IkkA50 = 2.4…·10^-10 → `0.00000000`. S `0` → INVALID_INPUT.

## voltage-range
decimals 2, S 0.00000001, U 0.00000001, uk 100: P = 0.00001, a = r·10^-8; In50 = Ik50 = 1000 / r = 577.35026… →
`577.35`; IkkA50 = 0.57735… → `0.58`. U `0` → INVALID_INPUT.

## uk-range
decimals 2. S 1000, U 400, uk 100: In50 = Ik50 = 1443.3756… → `1443.38`, `1443.38`; IkkA50 = 1.44337… → `1.44`.
S 0.00001, U 400, uk 0.00000001: In50 = 0.0000144337… → `0.00`; b = a·10^-10; Ik50 = 0.01 / (6.928…·10^-8) =
144337.56729… → `144337.57`; IkkA50 = 144.33756… → `144.34`.
uk `0` ve `100.00000001` → INVALID_INPUT.

## integer-digits-max
decimals 8, S = 17·10^28 (30 basamak), U 1, uk 100: P = 17·10^31; In50 = Ik50 = P / r =
98149545762236379966555292685332.767460092297715920 (32 tam basamak) → `98149545762236379966555292685332.76746009`;
IkkA50 = 98149545762236379966555292685.33276746|009… → `98149545762236379966555292685.33276746`.
S = 18·10^28: In50 = Ik50 = 103923048454132637611646780490352.34… (33 tam basamak) → INVALID_INPUT.

## fraction-digits-max
decimals 8, S 0.12345678, U 400.12345678, uk 5.12345678: In50 = 0.17813953|158… → `0.17813953`;
Ik50 = 3.47694026|186… → `3.47694026`; IkkA50 = 0.00347694|026… → `0.00347694`.
U `400.000000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Örnek 1, `rows` [] → sekiz sütun, rows []. Satırsızken tabloda `in_a` adlı sütun → INVALID_INPUT.

## uk-hundred
Sözleşme Örnek 2, decimals 3.
1: 144.33756729… → `144.338`; 3608.43918243… → `3608.439`; 3.60843918… → `3.608`.
2: 2309.40107675… → `2309.401`; 38490.01794597… → `38490.018`; 38.49001794… → `38.490` (sondaki sıfır yazılır).
3: uk 100 → b = a; In50 = Ik50 = 0.72168783… → `0.722`, `0.722`; IkkA50 = 0.00072168… → `0.001`.

## ka-from-unrounded
decimals 2, U 400, uk 6, S 1000.36318128: Ik50 = 1000.36318128 × 24.0562612162… = 24064.99799997… → `24065.00`;
IkkA50 = 24.06499799997… → 3. kesir basamağı 4 → `24.06` (yuvarlanmış 24065.00'dan gidilseydi 24.065 → `24.07`).
In50 = 1443.8998… → `1443.90`.

## rounds-to-zero
decimals 2. S 0.00000001, U 400, uk 6: In50 1.44…·10^-8, Ik50 2.41…·10^-7, IkkA50 2.41…·10^-10 → üçü de `0.00`.
S 0.001, U 690, uk 6: In50 = 0.00083673… → `0.00`; Ik50 = 0.01394565… → `0.01`; IkkA50 = 0.0000139… → `0.00`.

## uk-as-percent
decimals 2, S 1000, U 400. uk 6 → `1443.38`, `24056.26`, `24.06`. uk 0.06 (%0.06): b = 0.4156921938…;
Ik50 = 2405626.12162344… → `2405626.12`; IkkA50 = 2405.62612… → `2405.63`; In aynı `1443.38`.

## name-matching
Sütunlar `S`, `s`, `" "`, `UK`, `In_A`; güç `s`, gerilim `" "`, uk `UK`; decimals 2. 630/400/4 → `909.33`,
`22733.17`, `22.73`. 1000/400/6 → `1443.38`, `24056.26`, `24.06`. `S` ve `In_A` sütunlarındaki `abc`, boş, `x`
denetlenmez; `In_A` sabit `in_a` ile çakışmaz.

## equal-decimal-forms
decimals 2. `01000`/`400.000`/`06.0` iki kez ve `1000`/`400`/`6` bir kez: üçü de 1000/400/6 → `1443.38`,
`24056.26`, `24.06`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
CIK = ["in_a", "ik_a", "ik_ka"]
S4 = ["trafo", "S", "U", "uk"]


def SC(satirlar, ondalik=2, sutunlar=S4, guc="S", gerilim="U", uk="uk"):
    return {"table": T(list(sutunlar), satirlar), "power_column": guc, "voltage_column": gerilim, "uk_column": uk,
            "decimals": ondalik}


def SS(satirlar, sonuclar, sutunlar=S4):
    return SONUC(list(sutunlar) + CIK, EK(satirlar, sonuclar))


S1 = ["trafo", "S_kVA", "U_V", "uk", "not"]
R1 = [["TR1", "1000", "400", "6", ""], ["TR2", "630", "400", "4", "x"], ["TR3", "2500", "690", "6", ""]]


def ORN1(**degis):
    girdi = {"table": T(S1, [list(r) for r in R1]), "power_column": "S_kVA", "voltage_column": "U_V",
             "uk_column": "uk", "decimals": 2}
    girdi.update(degis)
    return girdi


def ORN1_HUCRE(sutun, deger, satir=0):
    girdi = ORN1()
    girdi["table"]["rows"][satir][S1.index(sutun)] = deger
    return girdi


def ORN1_SIZ(alan):
    girdi = ORN1()
    del girdi[alan]
    return girdi


O1 = [("1443.38", "24056.26", "24.06"), ("909.33", "22733.17", "22.73"), ("2091.85", "34864.15", "34.86")]
TR1 = ("1443.38", "24056.26", "24.06")
MV = [["TA", "2000", "6300", "6"], ["TB", "5000", "10500", "8"], ["TC", "16000", "11000", "10"]]
D8 = [["TR1", "1000", "400", "6"], ["B", "1", "1", "100"]]
GUC = [["A", "0.00000001", "400", "6"]]
GERILIM = [["A", "0.00000001", "0.00000001", "100"]]
UK = [["A", "1000", "400", "100"], ["B", "0.00001", "400", "0.00000001"]]
S_MAX = "17" + "0" * 28
S_FAZLA = "18" + "0" * 28
BUYUK = [["A", S_MAX, "1", "100"]]
KESIR = [["A", "0.12345678", "400.12345678", "5.12345678"]]
ORN2_SUT = ["no", "S", "U", "uk"]
ORN2 = [["1", "100", "400", "4"], ["2", "1600", "400", "6"], ["3", "0.5", "400", "100"]]
KA = [["A", "1000.36318128", "400", "6"]]
SIFIR = [["A", "0.00000001", "400", "6"], ["B", "0.001", "690", "6"]]
YUZDE = [["A", "1000", "400", "6"], ["B", "1000", "400", "0.06"]]
AD_SUT = ["S", "s", " ", "UK", "In_A"]
AD_SAT = [["abc", "630", "400", "4", ""], ["", "1000", "400", "6", "x"]]
BICIM = [["A", "01000", "400.000", "06.0"], ["A", "01000", "400.000", "06.0"], ["B", "1000", "400", "6"]]

VEKTORLER = [
    # bölümler
    {"id": "lv-distribution", "case": "typical", "covers": ["lv-distribution", "unnamed-cells"],
     "oracle": "lv-distribution", "input": ORN1(), "expected": SONUC(S1 + CIK, EK(R1, O1))},
    {"id": "mv-secondary", "case": "typical", "covers": ["mv-secondary"], "oracle": "mv-secondary",
     "input": SC(MV, 1),
     "expected": SS(MV, [("183.3", "3054.8", "3.1"), ("274.9", "3436.6", "3.4"), ("839.8", "8397.8", "8.4")])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": ORN1(decimals=0),
     "expected": SONUC(S1 + CIK, EK(R1, [("1443", "24056", "24"), ("909", "22733", "23"), ("2092", "34864", "35")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": SC(D8, 8),
     "expected": SS(D8, [("1443.37567297", "24056.26121623", "24.05626122"),
                         ("577.35026919", "577.35026919", "0.57735027")])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": ORN1(decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": ORN1(decimals=-1)},
    {"id": "power-tiny", "case": "boundary", "covers": ["power-range"], "oracle": "power-range",
     "input": SC(GUC, 8), "expected": SS(GUC, [("0.00000001", "0.00000024", "0.00000000")])},
    {"id": "power-zero", "case": "invalid", "covers": ["power-range"], "oracle": "sozlesme",
     "input": ORN1_HUCRE("S_kVA", "0")},
    {"id": "voltage-tiny", "case": "boundary", "covers": ["voltage-range"], "oracle": "voltage-range",
     "input": SC(GERILIM, 2), "expected": SS(GERILIM, [("577.35", "577.35", "0.58")])},
    {"id": "voltage-zero", "case": "invalid", "covers": ["voltage-range"], "oracle": "sozlesme",
     "input": ORN1_HUCRE("U_V", "0")},
    {"id": "uk-limits", "case": "boundary", "covers": ["uk-range"], "oracle": "uk-range", "input": SC(UK, 2),
     "expected": SS(UK, [("1443.38", "1443.38", "1.44"), ("0.00", "144337.57", "144.34")])},
    {"id": "uk-zero", "case": "invalid", "covers": ["uk-range"], "oracle": "sozlesme", "input": ORN1_HUCRE("uk", "0")},
    {"id": "uk-over-hundred", "case": "invalid", "covers": ["uk-range"], "oracle": "sozlesme",
     "input": ORN1_HUCRE("uk", "100.00000001")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": SC(BUYUK, 8),
     "expected": SS(BUYUK, [("98149545762236379966555292685332.76746009", "98149545762236379966555292685332.76746009",
                             "98149545762236379966555292685.33276746")])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": SC([["A", S_FAZLA, "1", "100"]], 8)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": SC(KESIR, 8),
     "expected": SS(KESIR, [("0.17813953", "3.47694026", "0.00347694")])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": ORN1_HUCRE("U_V", "400.000000001")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": ORN1(table=T(S1, [])), "expected": SONUC(S1 + CIK, [])},
    {"id": "no-rows-fixed-name", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": ORN1(table=T(["trafo", "S_kVA", "U_V", "uk", "in_a"], []))},
    # uçlar
    {"id": "uk-hundred", "case": "edge", "covers": ["trailing-zeros", "uk-hundred"], "oracle": "uk-hundred",
     "input": SC(ORN2, 3, ORN2_SUT),
     "expected": SS(ORN2, [("144.338", "3608.439", "3.608"), ("2309.401", "38490.018", "38.490"),
                           ("0.722", "0.722", "0.001")], ORN2_SUT)},
    {"id": "ka-from-unrounded", "case": "edge", "covers": ["ka-from-unrounded"], "oracle": "ka-from-unrounded",
     "input": SC(KA, 2), "expected": SS(KA, [("1443.90", "24065.00", "24.06")])},
    {"id": "rounds-to-zero", "case": "edge", "covers": ["rounds-to-zero"], "oracle": "rounds-to-zero",
     "input": SC(SIFIR, 2), "expected": SS(SIFIR, [("0.00", "0.00", "0.00"), ("0.00", "0.01", "0.00")])},
    {"id": "uk-as-percent", "case": "edge", "covers": ["uk-as-percent"], "oracle": "uk-as-percent",
     "input": SC(YUZDE, 2), "expected": SS(YUZDE, [TR1, ("1443.38", "2405626.12", "2405.63")])},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching", "unnamed-cells"], "oracle": "name-matching",
     "input": SC(AD_SAT, 2, AD_SUT, "s", " ", "UK"),
     "expected": SS(AD_SAT, [("909.33", "22733.17", "22.73"), TR1], AD_SUT)},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["duplicate-rows", "equal-decimal-forms"],
     "oracle": "equal-decimal-forms", "input": SC(BICIM, 2), "expected": SS(BICIM, [TR1, TR1, TR1])},
    # önkoşullar ve şema
    {"id": "uk-percent-sign", "case": "invalid", "oracle": "sozlesme", "input": ORN1_HUCRE("uk", "6%")},
    {"id": "power-with-space", "case": "invalid", "oracle": "sozlesme", "input": ORN1_HUCRE("S_kVA", "1 000")},
    {"id": "voltage-negative", "case": "invalid", "oracle": "sozlesme", "input": ORN1_HUCRE("U_V", "-400")},
    {"id": "same-column", "case": "invalid", "oracle": "sozlesme", "input": ORN1(uk_column="U_V")},
    {"id": "unknown-column-case", "case": "invalid", "oracle": "sozlesme", "input": ORN1(power_column="s_kva")},
    {"id": "fixed-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1(table=T(["trafo", "S_kVA", "U_V", "uk", "ik_a"], [list(r) for r in R1]))},
    {"id": "decimals-string", "case": "invalid", "oracle": "sozlesme", "input": ORN1(decimals="2")},
    {"id": "decimals-missing", "case": "invalid", "oracle": "sozlesme", "input": ORN1_SIZ("decimals")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": ORN1(c_factor="1.1")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1(table=T(S1, [list(r) for r in R1] + [["TR4", "1000", "400", "6"]]))},
]
