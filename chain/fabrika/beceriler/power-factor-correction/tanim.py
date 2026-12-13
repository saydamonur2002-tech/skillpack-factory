from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "power-factor-correction"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the capacitor reactive power Qc = P(tan phi1 - tan phi2) needed to raise each row's power factor "
            "from pf1 to a target pf2, and append it rounded half-up as a new column of the shared table.")
GOVDE = (
    "Her satırda aktif güç P, mevcut güç faktörü pf1 ve hedef güç faktörü pf2'den, güç faktörünü pf1'den pf2'ye "
    "çıkarmak için gereken kondansatör gücünü Qc = P·(tan φ1 − tan φ2) hesaplar ve `output_column` adıyla tablonun "
    "sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: genel elektrik tanımı; sinüzoidal sistemde "
    "pf = cos φ, Q = P·tan φ, tan φ = √(1 − pf²)/pf. Belirli bir standarda dayanmaz.\n\n"
    "Doğruluk sınırı: harmonikler, kapasitif/endüktif ayrımı, gerilim düzeyi, kondansatör kademeleri, rezonans ve "
    "standart boyuta yuvarlama modellenmez; pf endüktif (geride) yük için kabul edilir. Birim dönüşümü yoktur: P kW "
    "ise Qc kVAr, P W ise Qc VAr.\n\n"
    "Girdi: `table`, `power_column`, `pf_current_column`, `pf_target` (`{\"column\": ad}` ya da "
    "`{\"constant\": ondalık metin}`, tam olarak biri), `output_column` ve `decimals` (0–8 JSON tam sayısı); altısı "
    "da zorunludur, başka alan yoktur.\n\n"
    "- `power_column`, `pf_current_column` ve `pf_target.column` birbirinden farklıdır ve tabloda vardır; "
    "`output_column` tabloda yoktur. `pf_target.constant` JSON metnidir ve `decimals` satır olmasa da doğrulanır.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). P ≥ 0; 0 < pf1 ≤ 1; "
    "0 < pf2 ≤ 1; pf2 ≥ pf1 (sayısal). pf2 < pf1 olan tek bir satır bütün girdiyi geçersiz kılar. pf 0–1 kesridir, "
    "yüzde değil.\n"
    "- Hesap Python `decimal` bağlamı `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999)` ile: "
    "her pf için a = 1 − pf·pf, r = √a (a = 0 ise 0), tan φ = r/pf; sonra d = tan φ1 − tan φ2 ve x = P·d, her işlem "
    "bağlamda (50 anlamlı basamak, yarımda çift). Son adım: x tek bir kez `decimals` kesir basamağına `half_up` "
    "(tam yarıda sıfırdan uzağa) yuvarlanır. Kayan nokta yoktur.\n"
    "- Yazım: tam `decimals` kesir basamağıyla (`decimals` 0 ise nokta yok); negatif sıfır yazılmaz. Yuvarlanmış "
    "sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir. Satırlar bağımsızdır.\n"
    "- Satırsız tablo: yalnız `output_column` adı eklenir. Adı geçmeyen sütunlar denetlenmez, aynen taşınır.\n\n"
    "Önkoşullar: sütun adları birebir eşleşir (harf duyarlı, kırpma yok; `\" \"` geçerli ad); her satır başlık "
    "genişliğinde. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "power_column", "pf_current_column", "pf_target", "output_column", "decimals"],
    "description": "Tablo, aktif güç ve mevcut pf sütunları, hedef pf (sütun ya da sabit), yeni sütun adı ve kesir "
                   "basamağı.",
    "properties": {
        "table": TABLO, "power_column": SUTUN_ADI, "pf_current_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "pf_target": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
            {"type": "object", "additionalProperties": False, "required": ["constant"],
             "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-target", "constant-target"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "pf-current-range",
            "pf-target-range", "power-range", "target-not-below-current"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "fifty-digit-intermediate", "full-compensation", "half-up-tie",
         "name-matching", "negative-zero", "unity-current", "unnamed-cells"]
KAPSAM = {
    "constant-target": "Sabit hedef pf2 = 0.95, beş yük (sözleşme Örnek 1).",
    "column-target": "Hedef pf satırdaki sütundan; tam yarı, pf = 1, P = 0 ve denetlenmeyen hücreler (Örnek 2).",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "pf-current-range": "pf1 = 1 ve pf1 = 0.00000001 geçerli; 1.00000001 ve 0 INVALID_INPUT.",
    "pf-target-range": "pf2 = 1 ve 0.00000001 geçerli; sabit 1.00000001, hücre 1.01, satırsızken sabit 1.05 "
                       "INVALID_INPUT.",
    "power-range": "P = 0 ve 0.00000001 geçerli; -0.00000001 INVALID_INPUT.",
    "target-not-below-current": "pf2 = pf1 (farklı yazımla da) Qc = 0; pf2, pf1'den 0.00000001 küçükse (sabitte, "
                                "sütunda ya da pf1 = 1 iken) INVALID_INPUT; 0.00000001 büyükse küçük pozitif Qc.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli (yuvarlamayla da); hesapla ya da yuvarlamayla 33 basamak "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı P, pf ve sabit kabul edilir; 9 kesir basamaklı pf hücresi "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız çıkış sütun adı; sabit hedef ve hedef sütunu yine doğrulanır.",
    "half-up-tie": "x tam yarıda sıfırdan uzağa: 0.225 → 0.23, 0.525 → 0.53, 0.0000000075 → 0.00000001.",
    "fifty-digit-intermediate": "Yuvarlama 50 basamaklı x'e uygulanır: kesin değeri 3.5 ve 0.5 olan, ama 50 "
                                "basamakta 3.4999… ve 0.4999… çıkan x aşağı yuvarlanır.",
    "full-compensation": "pf2 = 1: tan φ2 = 0, Qc = P·tan φ1.",
    "unity-current": "pf1 = 1 (a = 0, tan φ = 0) yalnız pf2 = 1 ile geçerli ve Qc = 0.",
    "negative-zero": "P `-0` ya da `-0.0`: Qc `0.00` yazılır, `-0.00` değil.",
    "equal-decimal-forms": "`0100`, `100.000`, `0.80`, `00.8`, sabit `0.950` sayısal değeriyle hesaplanır; hücreler "
                           "olduğu gibi kalır.",
    "name-matching": "`P` ve `p` farklı sütunlar; `\" \"` geçerli ad; çıkış `QC`, tablodaki `Qc`'den farklı.",
    "unnamed-cells": "Adı geçmeyen sütunlardaki boş, `x`, `abc`, `-1` hücreleri denetlenmez ve aynen taşınır.",
    "duplicate-rows": "Aynı değerli iki satır ayrı ve aynı biçimde hesaplanır.",
}
ORNEK_GECERLI = "constant-target"
ORNEK_GECERSIZ = "target-below-current-constant"
OGRETI = ("Kondansatör gücü iki reaktif gücün farkıdır: Qc = P·tan φ1 − P·tan φ2, tan φ = √(1 − pf²)/pf. Ara "
          "adımlar 50 anlamlı basamakta yarımda çifte yuvarlanır, son sonuç yalnız bir kez `decimals` basamağına "
          "yarımda yukarı yuvarlanır. Hedef pf mevcut pf'den küçükse ya da pf 0–1 aralığı dışındaysa girdi bütünüyle "
          "reddedilir.")
KAYNAK = ("Formül: genel elektrik tanımı (cos φ = pf, Q = P·tan φ, tan φ = √(1 − cos²φ)/cos φ; kompanzasyon iki "
          "durumdaki reaktif gücün farkı). Beklenen değerler beceri koşusundan önce sözleşmedeki adımlarla elle "
          "hesaplandı (karekök ve bölme 50 basamağa); yalnız aritmetik denetimi için ayrı küçük bir `decimal` "
          "hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her pf için a = 1 − pf², r = √a, tan φ = r/pf; d = tan φ1 − tan φ2; x = P·d. Ara adımlar
50 anlamlı basamakta (yarımda çift); x yalnız sonda `decimals` basamağına `half_up` yuvarlanır. Aşağıda değerler
kısaltılmış yazıldı; yuvarlama kararını veren basamaklar tam gösterildi.

Sık kullanılan tan değerleri: tan(0.8) = 0.6/0.8 = 0.75 (kesin); tan(0.6) = 0.8/0.6 =
1.3333333333333333333333333333333333333333333333333 (50 basamak; kesin değil); tan(0.95) = √0.0975/0.95 =
0.3122498999…/0.95 = 0.32868410517886306346…; tan(0.5) = √0.75/0.5 = 1.7320508075688772935…; tan(1) = 0.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir; yeni sütun en sona eklenir.
- Geçersiz vektörlerin çoğu tek koşulu bozar. İstisna: pf1 > 1 her zaman pf2 ≤ 1'den büyük olduğundan
  `pf-current-above-one` hem pf1 aralığını hem pf2 ≥ pf1 koşulunu bozar; sözleşmeye göre ikisi de INVALID_INPUT.
  Sabit hedef `0` (aralık dışı ve pf1'den küçük) aynı nedenle ayrıca yazılmadı.

## constant-target
pf2 = 0.95 sabit, decimals 2.
M1: 100 × (0.75 − 0.3286841051…) = 42.1315894… → 42.13. M2: 40 × (1.3333… − 0.3286841…) = 40.1859691… → 40.19.
M3: pf1 = pf2 → 0.00. M4: 0.3 × 0.4213158948… = 0.1263947… → 0.13. M5: 12.5 × (1.7320508… − 0.3286841…) =
17.5420837… → 17.54.

## column-target
Hedef sütundan, decimals 2. H1: tan(0.7) = √0.51/0.7 = 1.0202040612…; 250 × 1.0202040612… = 255.0510153… → 255.05.
H2: 0.3 × 0.75 = 0.225 kesin, tam yarı → 0.23. H3: tan(0.72) = √0.4816/0.72 = 0.9638528651…; tan(0.96) =
0.28/0.96 = 0.2916666…; 1200 × 0.6721861984… = 806.6234381… → 806.62. H4: pf1 = pf2 → 0.00. H5: P = 0 → 0.00.
H6: pf1 = pf2 = 1 → 0.00. `not` sütunu (boş, `x`) denetlenmez.

## constant-target-duplicates
pf2 = 0.92 sabit, decimals 3. tan(0.92) = √0.1536/0.92 = 0.3919183588…/0.92 = 0.4259982161…
tan(0.75) = √0.4375/0.75 = 0.6614378277…/0.75 = 0.8819171036…; tan(0.82) = √0.3276/0.82 = 0.5723635208…/0.82 =
0.6980042937…; tan(0.9) = √0.19/0.9 = 0.4358898943…/0.9 = 0.4843221048…
A: 500 × 0.4559188875… = 227.9594437… → 227.959. B: 250 × 0.2720060775… = 68.0015193… → 68.002.
C: 37.5 × 0.0583238887… = 2.1871458… → 2.187. D: A ile aynı değerler → 227.959 (yinelenme denetimi yok).

## decimals-range
decimals 0, pf2 = 0.95: 100/0.8 → 42.13158… → 42; 40/0.6 → 40.18596… → 40; 12.5/0.5 → 17.54208… → 18 (nokta yok).
decimals 8, P = 1, pf2 = 0.95: pf 0.8 → 0.42131589|48… → 0.42131589; pf 0.5 → 1.7320508075… − 0.3286841051… =
1.40336670|239… → 1.40336670; pf 0.6 → 1.3333333333… − 0.3286841051… = 1.00464922|815… → 1.00464923.
decimals 9 ve -1 → INVALID_INPUT.

## pf-extremes
Hedef sütundan, P = 1, decimals 8.
pf1 = 1, pf2 = 1: a = 0 → 0.00000000.
pf1 = 0.00000001, pf2 = 1: a = 1 − 10^-16 = 0.9999999999999999; √a = 0.99999999999999994999999999999999875…;
tan φ1 = √a / 10^-8 = 99999999.99999999|4999999999999999875 → 9. kesir basamağı 4 → 99999999.99999999.
pf1 = pf2 = 0.00000001: d = 0 → 0.00000000.

## power-range
pf1 = 0.8, pf2 = 1 (tan farkı 0.75 kesin), decimals 8. P = 0 → 0.00000000. P = 0.00000001 → 0.0000000075,
8. basamakta tam yarı → 0.00000001. P = -0.00000001 → INVALID_INPUT.

## target-not-below-current
pf2 = 0.95 sabit, P = 1000, decimals 8. pf1 `0.95` ve `0.950` → d = 0 → 0.00000000.
pf1 0.94999999: a = 0.0975000189999999, tan = 0.32868414066432515533…; d = 0.32868414066432515533… −
0.32868410517886306347… = 0.0000000354854620918630820…; x = 0.0000354854620918… → 0.00003549 (9. basamak 5,
devamı 4620… > 0 → yukarı).
pf1 0.95000001 (sabit 0.95'ten küçük hedef), hedef sütununda 3. satır 0.89999999 < pf1 0.9, pf1 = 1 iken sabit
0.99999999 → her biri INVALID_INPUT. pf1 1.00000001 ve 0 → INVALID_INPUT (pf1 aralığı). Sabit hedef 1.00000001
ve hedef hücresi 1.01 → INVALID_INPUT.

## integer-digits-max
Hedef sütundan, decimals 2.
R1: P = 6·10^31, pf1 0.6, pf2 1: x = 6·10^31 × 1.3333…3 (50 basamak) = 7.9999…998·10^31 =
79999999999999999999999999999999.999999999999999998 → 80000000000000000000000000000000.00 (32 tam basamak).
R2: P = 10^24, pf1 0.00000001, pf2 1: x = 10^24 × 99999999.999999994999999999999999875 =
99999999999999994999999999999999.874999… → 99999999999999994999999999999999.87 (32 tam basamak).
Sabit hedef 1, decimals 0: P = 74999999999999999999999999999999.55 → x = P × 4/3 − küçük hata =
99999999999999999999999999999999.3999… → 32 dokuz (geçerli).
P = 9·10^31, pf1 0.6 → x = 1.2·10^32 (33 basamak) → INVALID_INPUT.
P = 74999999999999999999999999999999.7, decimals 0 → x = 99999999999999999999999999999999.5999… → half_up →
10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
P = 100.12345678, pf1 = 0.70710678, sabit pf2 = 0.99999999, decimals 8.
tan(0.70710678): pf² = 0.4999999983219684 (kesin), a = 0.5000000016780316;
tan φ1 = 1.0000000033560632056…; tan(0.99999999): a = 0.0000000199999999, tan φ2 = 0.00014142135729796968…;
d = 0.99985858199876523594…; x = 100.12345678 × d = 100.10929752|0865… → 100.10929752.
pf hücresi 0.800000001 (9 kesir basamağı) → INVALID_INPUT.

## no-rows
rows [] → yalnız çıkış sütunu eklenir (sabit 0.95 ve hedef sütunu pf2 ile). Satırsızken sabit 1.05 ya da
tabloda olmayan hedef sütunu → INVALID_INPUT.

## half-up-tie
pf1 0.8, sabit pf2 1, decimals 2: x = 0.75·P kesin. 0.3 → 0.225 → 0.23; 0.7 → 0.525 → 0.53; 0.02 → 0.015 →
0.02; 2.5 → 1.875 → 1.88. (Yarımda çift ilk ikisinde 0.22 ve 0.52 verirdi.)

## fifty-digit-intermediate
Hedef sütundan, decimals 0.
F1: P 6, pf1 0.6, pf2 0.8: d = 1.3333…3 (50 basamak) − 0.75 = 0.58333…3; x = 6 × d =
3.4999999999999999999999999999999999999999999999998 → 3 (kesin aritmetik 3.5 → 4 verirdi; sözleşme 50 basamaklı
x'i yuvarlar).
F2: P 0.375, pf1 0.6, pf2 1: x = 0.375 × 1.3333…3 = 0.5 − 1.25·10^-50 → bağlamda
0.49999999999999999999999999999999999999999999999999 → 0 (kesin 0.5 → 1 verirdi).
F3: P 3, pf1 0.6, pf2 1: x = 3.9999999999999999999999999999999999999999999999999 → 4.

## equal-decimal-forms
Sabit `0.950`, decimals 2. `0100`/`0.80` ve `100.000`/`00.8` → 100 × (0.75 − 0.3286841…) → 42.13.
`-0.0`/`0.8` ve `-0`/`0.8` → x = −0 → 0.00 (negatif sıfır yazılmaz).

## full-compensation
Sabit pf2 = 1, decimals 2. 100/0.8 → 75.00. 30/0.6 → 30 × 1.3333…3 = 39.9999…9 → 40.00. 10/0.5 → 17.3205080… →
17.32. 240/0.96 → tan(0.96) = 0.2916666…67 (50 basamak, son basamak yukarı); 240 × … = 70.0000…001 → 70.00.

## name-matching
Sütunlar `P`, `p`, `" "`, `Qc`; power `p`, pf1 `" "`, sabit 0.95, çıkış `QC`. `P` sütunundaki `abc`, `-1` ve `Qc`
sütunundaki boş, `x` denetlenmez. 100/0.8 → 42.13; 40/0.6 → 40.19.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
SUT = lambda ad="pf2": {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def PF(satirlar, hedef, ondalik=2, sutunlar=None, guc="P", pf="pf", cikis="Qc"):
    sutunlar = sutunlar or (["yuk", "P", "pf", "pf2"] if "column" in hedef else ["yuk", "P", "pf"])
    return {"table": T(sutunlar, satirlar), "power_column": guc, "pf_current_column": pf, "pf_target": hedef,
            "output_column": cikis, "decimals": ondalik}


C3 = ["yuk", "P", "pf"]
C3Q = C3 + ["Qc"]
C4 = ["yuk", "P", "pf", "pf2"]
C4Q = C4 + ["Qc"]
ORNEK1 = [["M1", "100", "0.8"], ["M2", "40", "0.6"], ["M3", "75.5", "0.95"], ["M4", "0.3", "0.8"],
          ["M5", "12.5", "0.5"]]
ORNEK2 = [["H1", "250", "0.7", "1", ""], ["H2", "0.3", "0.8", "1", "x"], ["H3", "1200", "0.72", "0.96", ""],
          ["H4", "75.5", "0.85", "0.85", ""], ["H5", "0", "0.5", "0.9", ""], ["H6", "10", "1", "1", ""]]
IKI = [["A", "100", "0.8"], ["B", "40", "0.6"]]
YINE = [["A", "500", "0.75"], ["B", "250", "0.82"], ["C", "37.5", "0.9"], ["D", "500", "0.75"]]
D0 = [["A", "100", "0.8"], ["B", "40", "0.6"], ["C", "12.5", "0.5"]]
D8 = [["A", "1", "0.8"], ["B", "1", "0.5"], ["C", "1", "0.6"]]
UC = [["A", "1", "1", "1"], ["B", "1", "0.00000001", "1"], ["C", "1", "0.00000001", "0.00000001"]]
GUC = [["A", "0", "0.8"], ["B", "0.00000001", "0.8"]]
ESIT = [["A", "1000", "0.95"], ["B", "1000", "0.950"], ["C", "1000", "0.94999999"]]
BUYUK = [["R1", "60000000000000000000000000000000", "0.6", "1"], ["R2", "1000000000000000000000000", "0.00000001", "1"]]
YARIM = [["A", "0.3", "0.8"], ["B", "0.7", "0.8"], ["C", "0.02", "0.8"], ["D", "2.5", "0.8"]]
ELLI = [["F1", "6", "0.6", "0.8"], ["F2", "0.375", "0.6", "1"], ["F3", "3", "0.6", "1"]]
BICIM = [["A", "0100", "0.80"], ["B", "100.000", "00.8"], ["C", "-0.0", "0.8"], ["D", "-0", "0.8"]]
TAM = [["A", "100", "0.8"], ["B", "30", "0.6"], ["C", "10", "0.5"], ["D", "240", "0.96"]]
AD_SUT = ["P", "p", " ", "Qc"]
AD_SAT = [["abc", "100", "0.8", ""], ["-1", "40", "0.6", "x"]]
HEDEF_ALTI = [["A", "100", "0.8", "0.95"], ["B", "40", "0.6", "0.6"], ["C", "10", "0.9", "0.89999999"]]
N_ALT = "74999999999999999999999999999999"

VEKTORLER = [
    {"id": "constant-target", "case": "typical", "covers": ["constant-target"], "oracle": "constant-target",
     "input": PF(ORNEK1, SAB("0.95"), 2, guc="P_kW", cikis="Qc_kVAr", sutunlar=["yuk", "P_kW", "pf"]),
     "expected": SONUC(["yuk", "P_kW", "pf", "Qc_kVAr"], EK(ORNEK1, ["42.13", "40.19", "0.00", "0.13", "17.54"]))},
    {"id": "column-target", "case": "typical", "covers": ["column-target", "half-up-tie", "unity-current",
                                                          "unnamed-cells"],
     "oracle": "column-target",
     "input": PF(ORNEK2, SUT(), 2, sutunlar=["hat", "P", "pf1", "pf2", "not"], pf="pf1"),
     "expected": SONUC(["hat", "P", "pf1", "pf2", "not", "Qc"],
                       EK(ORNEK2, ["255.05", "0.23", "806.62", "0.00", "0.00", "0.00"]))},
    {"id": "constant-target-duplicates", "case": "typical", "covers": ["constant-target", "duplicate-rows"],
     "oracle": "constant-target-duplicates", "input": PF(YINE, SAB("0.92"), 3),
     "expected": SONUC(C3Q, EK(YINE, ["227.959", "68.002", "2.187", "227.959"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": PF(D0, SAB("0.95"), 0), "expected": SONUC(C3Q, EK(D0, ["42", "40", "18"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": PF(D8, SAB("0.95"), 8),
     "expected": SONUC(C3Q, EK(D8, ["0.42131589", "1.40336670", "1.00464923"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": PF(IKI, SAB("0.95"), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": PF(IKI, SAB("0.95"), -1)},
    {"id": "pf-extremes", "case": "boundary", "covers": ["pf-current-range", "pf-target-range", "unity-current"],
     "oracle": "pf-extremes", "input": PF(UC, SUT(), 8),
     "expected": SONUC(C4Q, EK(UC, ["0.00000000", "99999999.99999999", "0.00000000"]))},
    {"id": "pf-current-above-one", "case": "invalid", "covers": ["pf-current-range"], "oracle": "sozlesme",
     "input": PF([["A", "100", "0.8"], ["B", "40", "1.00000001"]], SAB("1"), 2)},
    {"id": "pf-current-zero", "case": "invalid", "covers": ["pf-current-range"], "oracle": "sozlesme",
     "input": PF([["A", "100", "0.8"], ["B", "40", "0"]], SAB("0.95"), 2)},
    {"id": "pf-target-above-one", "case": "invalid", "covers": ["pf-target-range"], "oracle": "sozlesme",
     "input": PF(IKI, SAB("1.00000001"), 2)},
    {"id": "pf-target-cell-above-one", "case": "invalid", "covers": ["pf-target-range"], "oracle": "sozlesme",
     "input": PF([["A", "100", "0.8", "0.95"], ["B", "40", "0.6", "1.01"]], SUT(), 2)},
    {"id": "power-range", "case": "boundary", "covers": ["half-up-tie", "power-range"], "oracle": "power-range",
     "input": PF(GUC, SAB("1"), 8), "expected": SONUC(C3Q, EK(GUC, ["0.00000000", "0.00000001"]))},
    {"id": "power-negative", "case": "invalid", "covers": ["power-range"], "oracle": "sozlesme",
     "input": PF([["A", "100", "0.8"], ["B", "-0.00000001", "0.8"]], SAB("0.95"), 2)},
    {"id": "target-equal-current", "case": "boundary", "covers": ["equal-decimal-forms", "target-not-below-current"],
     "oracle": "target-not-below-current", "input": PF(ESIT, SAB("0.95"), 8),
     "expected": SONUC(C3Q, EK(ESIT, ["0.00000000", "0.00000000", "0.00003549"]))},
    {"id": "target-below-current-constant", "case": "invalid", "covers": ["target-not-below-current"],
     "oracle": "sozlesme", "input": PF([["A", "100", "0.8"], ["B", "40", "0.95000001"]], SAB("0.95"), 2)},
    {"id": "target-below-current-column", "case": "invalid", "covers": ["target-not-below-current"],
     "oracle": "sozlesme", "input": PF(HEDEF_ALTI, SUT(), 2)},
    {"id": "current-one-target-below", "case": "invalid", "covers": ["target-not-below-current", "unity-current"],
     "oracle": "sozlesme", "input": PF([["A", "10", "1"]], SAB("0.99999999"), 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": PF(BUYUK, SUT(), 2),
     "expected": SONUC(C4Q, EK(BUYUK, ["80000000000000000000000000000000.00",
                                       "99999999999999994999999999999999.87"]))},
    {"id": "integer-digits-max-by-rounding", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": PF([["A", N_ALT + ".55", "0.6"]], SAB("1"), 0),
     "expected": SONUC(C3Q, [["A", N_ALT + ".55", "0.6", "9" * 32]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": PF([["A", "90000000000000000000000000000000", "0.6"]], SAB("1"), 2)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": PF([["A", N_ALT + ".7", "0.6"]], SAB("1"), 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": PF([["A", "100.12345678", "0.70710678"]], SAB("0.99999999"), 8),
     "expected": SONUC(C3Q, [["A", "100.12345678", "0.70710678", "100.10929752"]])},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": PF([["A", "100", "0.800000001"]], SAB("0.95"), 2)},
    {"id": "no-rows-constant", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": PF([], SAB("0.95"), 2), "expected": SONUC(C3Q, [])},
    {"id": "no-rows-column", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": PF([], SUT(), 2), "expected": SONUC(C4Q, [])},
    {"id": "no-rows-bad-constant", "case": "invalid", "covers": ["no-rows", "pf-target-range"], "oracle": "sozlesme",
     "input": PF([], SAB("1.05"), 2)},
    {"id": "no-rows-missing-target-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": PF([], SUT("yok"), 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": PF(YARIM, SAB("1"), 2), "expected": SONUC(C3Q, EK(YARIM, ["0.23", "0.53", "0.02", "1.88"]))},
    {"id": "fifty-digit-intermediate", "case": "edge", "covers": ["fifty-digit-intermediate"],
     "oracle": "fifty-digit-intermediate", "input": PF(ELLI, SUT(), 0),
     "expected": SONUC(C4Q, EK(ELLI, ["3", "0", "4"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "negative-zero"],
     "oracle": "equal-decimal-forms", "input": PF(BICIM, SAB("0.950"), 2),
     "expected": SONUC(C3Q, EK(BICIM, ["42.13", "42.13", "0.00", "0.00"]))},
    {"id": "full-compensation", "case": "edge", "covers": ["full-compensation"], "oracle": "full-compensation",
     "input": PF(TAM, SAB("1"), 2), "expected": SONUC(C3Q, EK(TAM, ["75.00", "40.00", "17.32", "70.00"]))},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching", "unnamed-cells"], "oracle": "name-matching",
     "input": PF(AD_SAT, SAB("0.95"), 2, sutunlar=AD_SUT, guc="p", pf=" ", cikis="QC"),
     "expected": SONUC(AD_SUT + ["QC"], EK(AD_SAT, ["42.13", "40.19"]))},
    # önkoşullar ve şema
    {"id": "pf-percent", "case": "invalid", "oracle": "sozlesme",
     "input": PF([["A", "100", "80"]], SAB("0.95"), 2)},
    {"id": "target-json-number", "case": "invalid", "oracle": "sozlesme", "input": PF(IKI, {"constant": 0.95}, 2)},
    {"id": "target-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": PF([["A", "100", "0.8", "0.95"]], {"column": "pf2", "constant": "0.95"}, 2)},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme", "input": PF(IKI, SAB("0.95"), 2, cikis="pf")},
    {"id": "power-same-as-current", "case": "invalid", "oracle": "sozlesme",
     "input": PF(IKI, SAB("0.95"), 2, pf="P")},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in PF(IKI, SAB("0.95"), 2).items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**PF(IKI, SAB("0.95"), 2), "rounding": "half_up"}},
]
