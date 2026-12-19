from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "npv-irr-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute net present value, internal rate of return and simple payback period from a table of period "
            "cash flows and a discount rate, exactly, as a one-row summary table.")
GOVDE = (
    "Dönem nakit akışları tablosu ve dönem başına iskonto oranından net bugünkü değeri (`npv`), iç verim oranını "
    "(`irr`) ve basit geri ödeme süresini (`payback_period`) hesaplar; sonuç tek satırlık yeni tablodur "
    "(sütunlar `npv`, `irr`, `payback_period`). Kaynak: NIST Handbook 135 ve OMB Circular A-94 tanımları; İVO "
    "tekliği için Descartes işaret kuralı.\n\n"
    "Girdi: `table`, `period_column`, `cash_flow_column` (iki ad farklı, tabloda birebir bulunur), `rate` "
    "(ondalık metin, kesir olarak, r > −1) ve `decimals` (0–8 JSON tam sayısı); başka alan yoktur.\n\n"
    "- Tablo 1–500 satırdır; bir satır bir dönemdir. Dönem hücreleri tam sayı değerli ondalık metindir (`3.0` = 3, "
    "`-0` = 0) ve tablo sırasıyla tam olarak 0, 1, …, n−1 olmalıdır. Nakit akışı hücreleri ondalık metindir "
    "(`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`); eksi çıkış, artı giriştir. Boş hücre geçersizdir. Diğer sütunlar "
    "denetlenmez ve çıkışa aktarılmaz.\n"
    "- NBD = Σ CF_t / (1 + r)^t kesin kesirle hesaplanır.\n"
    "- İVO: sıfırlar atıldıktan sonra akış dizisinde tam 1 işaret değişimi varsa (−1, ∞)'daki tek kök; kesin "
    "ikiye bölmeyle `decimals` basamağına bulunur. 0 ya da ≥ 2 işaret değişiminde `irr` boş metindir.\n"
    "- Geri ödeme: C_{k−1} < 0 ve C_k ≥ 0 olan en küçük k ≥ 1 için (k − 1) + (−C_{k−1}) / CF_k (yalnız ilk geçiş); "
    "böyle k yoksa boş metin.\n"
    "- Dolu değerler `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır, tam o kadar kesir "
    "basamağıyla yazılır, `-0` yazılmaz. Kayan nokta yoktur. Yuvarlanmış `npv` ya da `irr` 32 tam basamağı aşarsa "
    "girdi geçersizdir. İVO −1'e s/2'den yakınsa `-1` yazılır.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "period_column", "cash_flow_column", "rate", "decimals"],
    "description": "Nakit akışı tablosu, dönem ve akış sütunlarının adları, dönem başına iskonto oranı (kesir) ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "period_column": SUTUN_ADI, "cash_flow_column": SUTUN_ADI,
        "rate": {"type": "string", "pattern": ONDALIK}, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multiple-sign-changes", "no-sign-change", "single-sign-change"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "irr-near-minus-one", "rate-range",
            "row-count"]
UCLAR = ["exact-root-tie", "fixed-output-names", "loan-pattern", "negative-irr", "negative-rate", "negative-zero",
         "payback-exact-zero", "payback-first-crossing", "payback-none", "period-forms", "zero-flows"]
KAPSAM = {
    "single-sign-change": "Klasik yatırım: eksi başlangıç, artı girişler; NBD, İVO ve geri ödeme dolu.",
    "multiple-sign-changes": "İki ya da daha çok işaret değişimi: `irr` boş; NBD ve geri ödeme yine hesaplanır.",
    "no-sign-change": "Bütün sıfır olmayan akışlar aynı işaretli: `irr` boş.",
    "row-count": "1 ve 500 satır geçerli; 0 ve 501 satır INVALID_INPUT.",
    "rate-range": "`rate` −0.99999999 geçerli; `-1` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı `npv` ve `irr` geçerli; 33 basamaklı `npv` ya da İVO INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı akış ve oran geçerli; 9 kesir basamağı INVALID_INPUT.",
    "irr-near-minus-one": "ρ = −0.9999999999, `decimals` 8: −1'e s/2'den yakın → `-1.00000000`.",
    "exact-root-tie": "Kök tam yarım noktada: ρ = 0.15 (1 basamak) → `0.2`, ρ = 0.5 (0 basamak) → `1`.",
    "negative-irr": "Eksi İVO: tam yarıda sıfırdan uzağa ρ = −0.25 → `-0.3`; tam olmayan ρ → `-0.6298`.",
    "negative-zero": "−0.001 İVO `0.00`, −6e-16 NBD `0.00000000` yazılır; `-0` yazılmaz.",
    "zero-flows": "Ara ve baştaki sıfır akışlar işaret sayımında atılır.",
    "loan-pattern": "Artı başlangıç, eksi son akış (σ eksi): İVO 0.1; geri ödeme boş.",
    "payback-exact-zero": "Kümülatif akış tam 0'a ulaşınca geri ödeme o dönemde tamamlanır.",
    "payback-first-crossing": "Yalnız ilk geçiş sayılır (sonra yeniden eksiye düşse de); artı başlangıçtan sonra eksiye düşüp dönen akış.",
    "payback-none": "Kümülatif akış hiç 0'a ulaşmaz ya da hiç eksi olmaz: `payback_period` boş.",
    "negative-rate": "Eksi iskonto oranı (−0.05) geçerlidir.",
    "period-forms": "Dönem `-0`, `1.0`, `02`, `3.00000000`; oran `00.1000` sayısal değeriyle okunur.",
    "fixed-output-names": "Girdi tablosunda `npv` ve `irr` adlı sütunlar ve yalnız boşluktan oluşan dönem sütunu "
                          "adı sorun değildir; diğer sütunlar çıkışa aktarılmaz.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "period-out-of-order"
OGRETI = ("NBD, her dönem akışının (1 + r)^t ile iskonto edilmiş toplamıdır. İVO yalnız akış dizisinde tek işaret "
          "değişimi varken tanımlıdır ve kesin işaret karşılaştırmalı ikiye bölmeyle istenen basamağa bulunur. Basit "
          "geri ödeme, kümülatif akışın eksiden ilk kez sıfıra ya da artıya geçtiği dönemde doğrusal aradeğerlemedir. "
          "Hesap kesin kesirle yapılır, yalnız sonda bir kez half_up yuvarlanır.")
KAYNAK = ("NIST Handbook 135 (Fuller ve Petersen, 1995) ve OMB Circular A-94: bugünkü değer, NBD, İVO ve basit geri "
          "ödeme tanımları; İVO tekliği için Descartes işaret kuralı. Beklenen sonuçlar beceri koşusundan önce elle "
          "hesaplandı: NBD kesin kesirle, İVO kapalı biçimle (iki ve üç dönemlik akışlarda) ya da yarım noktalarda "
          "f(q) işaretinin elle hesabıyla; ayrıca yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` "
          "betiğiyle karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. NBD kesin kesir; İVO ρ için yuvarlanmış değer m·s'nin doğruluğu, (m − ½)s ve (m + ½)s yarım
noktalarında f(q) = Σ CF_t / (1 + q)^t işaretiyle gösterildi (σ son sıfır olmayan akışın işareti; f(q) işareti σ
ise q < ρ). Geri ödeme kümülatif akıştan. Çıkış satırı [npv, irr, payback_period].
Sütunlar aksi yazılmadıkça `t` (dönem) ve `cf` (akış).

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar (bunları sınayan vektör yok):
- Dönem hücresi için yalnız "ondalık metin ve tam sayı değerli" denir; akış ve oran gibi desen açıkça yazılmaz.
  9 kesir basamaklı tam sayı değerli dönem (`1.000000000`) ya da 33 basamaklı dönem yazımı sınanmadı.
- Hata öncelikleri (aynı girdide birden çok kural ihlali) sınanmadı; her geçersiz vektör tek kuralı bozar.
- `decimals` için JSON `2.0`: sözleşmede geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` → `2` olur ve
  girdi geçerli hâle gelir; bu yüzden vektör olarak yazılmadı, yalnız burada not edildi.

## contract-example-1
Sözleşme örneği 1 (decimals 4, rate 0.10, `not` sütunu denetlenmez). NBD = −1000 + 400/1.1 + 400/1.21 + 400/1.331 =
−7000/1331 = −5.25920360… → -5.2592. Tek değişim, σ +: f(0.09695) = +0.1065 > 0 (q < ρ), f(0.09705) = −0.0702 < 0
→ 0.0970. Kümülatif −1000, −600, −200, 200 → k = 3: 2 + 200/400 = 2.5 → 2.5000.

## contract-example-2
Akışlar −100, 115; rate 0; decimals 1. NBD 15 → 15.0. ρ = 0.15 kesin (f(0.15) = −100 + 115/1.15 = 0) → half_up 0.2.
Geri ödeme 100/115 = 0.8695… → 0.9.

## contract-example-3
Akışlar −100, 230, −132; rate 0.1; decimals 2. NBD = −100 + 209.0909… − 109.0909… = 0 → 0.00. İki değişim → `irr`
boş. Kümülatif −100, 130, −2 → ilk geçiş k = 1: 100/230 = 0.4347… → 0.43.

## contract-example-4
Akışlar −100, 10, 10; rate 0.08; decimals 4. NBD = −100 + 10/1.08 + 10/1.1664 = −59900/729 = −82.167352… → -82.1674.
x = 1/(1+ρ): 10x² + 10x − 100 = 0 → x = (−1 + √41)/2 = 2.701562… → ρ = 1/x − 1 = −0.629843788… → -0.6298
(f(−0.62985) = +0.0029, f(−0.62975) = −0.0438). Kümülatif −100, −90, −80 → boş.

## project-five-years
Akışlar −25000, 6000, 7500, 8000, 8000, 5500; rate 0.07; decimals 2.
NBD = −25000 + 6000/1.07 + 7500/1.1449 + 8000/1.225043 + 8000/1.31079601 + 5500/1.4025517307
= −25000 + 5607.4766 + 6550.7031 + 6530.3864 + 6103.1648 + 3921.5049 = 3713.2358 → 3713.24.
Tek değişim; f(0.115) = +552.46 > 0, f(0.125) = −75.62 < 0 → ρ ∈ (0.115, 0.125) → 0.12 (ρ = 0.123775…).
Kümülatif −25000, −19000, −11500, −3500, 4500 → k = 4: 3 + 3500/8000 = 3.4375 → 3.44.

## decimals-range
decimals 8: akışlar −1000, 300, 400, 500; rate 0.05. NBD = −1000 + 285.71428571… + 362.81179138… + 431.91919191… =
745000/9261 = 80.44487636… → 80.44487636. f(0.088963385) = +1.88e-5, f(0.088963395) = −5.95e-7 → 0.08896339.
Kümülatif −1000, −700, −300, 200 → 2 + 300/500 = 2.6 → 2.60000000.
decimals 0: exact-root-tie ve integer-digits-max vektörleri. decimals 9 ve -1 → INVALID_INPUT.

## row-count
1 satır: dönem 0, akış −50, rate 0.1, decimals 2 → NBD −50.00; tek sıfır olmayan akış → 0 değişim → `irr` boş;
kümülatif −50 hiç ≥ 0 değil → boş. Satır: [-50.00, "", ""].
500 satır: dönem 0 … 499; akış CF_0 = −1, CF_499 = 1, aradakiler 0; rate 0; decimals 2. NBD = −1 + 1 = 0 → 0.00.
Tek değişim; f(0) = 0 → ρ = 0 → 0.00. Kümülatif −1 (k = 0 … 498), 0 (k = 499) → 498 + 1/1 = 499 → 499.00.
0 satır ve 501 satır (dönem 0 … 500) → INVALID_INPUT.

## rate-range
rate −0.99999999 (1 + r = 1e-8), akışlar −1, 1, decimals 2: NBD = −1 + 1/1e-8 = 99999999 → 99999999.00.
ρ: −1 + 1/(1+ρ) = 0 → ρ = 0 → 0.00. Kümülatif −1, 0 → k = 1: 1/1 = 1 → 1.00.
rate `-1` → INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). Akışlar −1, N; rate 0; decimals 0. NBD = N − 1 =
99999999999999999999999999999998 (32 basamak). ρ: −1 + N/(1+ρ) = 0 → ρ = N − 1 (32 basamak; K((10^32 − ½)) yanlış)
→ 99999999999999999999999999999998. Geri ödeme 1/N = 1e-32 → 0.
rate −0.99999999, akışlar 0, 0, 0, 0, 0.99999999, decimals 0: NBD = 0.99999999·(1e-8)^-4 = 0.99999999·10^32 =
99999999000000000000000000000000 (32 basamak); işaret değişimi yok → `irr` boş; kümülatif hiç eksi değil → boş.
Geçersiz: aynı oranla son akış 1 → NBD 10^32 (33 basamak). Akışlar −0.00000001, N, rate 0 → ρ = N·10^8 − 1 ≈ 10^40;
f(10^32 − ½) > 0 (σ +, q < ρ) → İVO 32 tam basamağı aşar → INVALID_INPUT.

## fraction-digits-max
Akışlar −0.00000003, 0.00000001, 0.00000001, 0.00000001; rate 0.00000001; decimals 8. NBD = −3e-8 + 1e-8·(1/1.00000001
+ 1/1.00000001² + 1/1.00000001³) = −3e-8 + 1e-8·(3 − 6e-8 + …) = −6.0e-16 (kesin değer −5.9999999…e-16) → -0.00000000
→ 0.00000000. Akış toplamı 0 → f(0) = 0 → ρ = 0 → 0.00000000. Kümülatif −3, −2, −1, 0 (×1e-8) → k = 3:
2 + 1e-8/1e-8 = 3 → 3.00000000. Akış `-0.000000001` (9 kesir basamağı) → INVALID_INPUT.

## irr-near-minus-one
Akışlar −100, 0.00000001; rate 0.1; decimals 8. NBD = −100 + 0.00000001/1.1 = −99.9999999909… → -99.99999999.
1 + ρ = 1e-10 → ρ = −0.9999999999. Yarım nokta −1 + s/2 = −0.999999995: f = −100 + 1e-8/5e-9 = −98 < 0, işareti σ
(+) değil → q > ρ → ρ, −1'e s/2'den yakın → -1.00000000. Kümülatif −100, −99.99999999 → boş.

## exact-root-tie
Akışlar −2, 3; rate 0; decimals 0. NBD 1 → 1. ρ = 0.5 kesin (f(0.5) = −2 + 3/1.5 = 0) → half_up 1. Geri ödeme
2/3 = 0.666… → 1. Satır [1, 1, 1].

## negative-irr
Akışlar −100, 75; rate 0; decimals 1. NBD −25 → -25.0. 1 + ρ = 0.75 → ρ = −0.25 kesin (f(−0.25) = −100 + 75/0.75 =
0) → sıfırdan uzağa -0.3. Kümülatif −100, −25 → boş.

## negative-zero
Akışlar −1000, 999; rate 0; decimals 2 → NBD −1 → -1.00; 1 + ρ = 0.999 → ρ = −0.001; yarım noktalar:
f(−0.005) = +4.02 > 0 (q < ρ), f(0.005) = −5.97 < 0 → m = 0 → 0.00 (−0.00 yazılmaz). Kümülatif −1000, −1 → boş.

## zero-flows
(a) Akışlar −100, 0, 0, 0, 150; rate 0.1; decimals 6. NBD = −100 + 150/1.4641 = 35900/14641 = 2.4520183… → 2.452018.
Sıfırlar atılır → tek değişim. (1 + ρ)^4 = 1.5 → ρ = 1.5^(1/4) − 1 = 0.10668191… (f(0.1066815) > 0,
f(0.1066825) < 0) → 0.106682. Kümülatif −100, −100, −100, −100, 50 → 3 + 100/150 = 3.6666… → 3.666667.
(b) Akışlar 0, −100, 110; rate 0.05; decimals 4. NBD = −100/1.05 + 110/1.1025 = 2000/441 = 4.5351473… → 4.5351.
Baştaki sıfır atılır → tek değişim; −100/(1+ρ) + 110/(1+ρ)² = 0 → ρ = 0.1 → 0.1000. Kümülatif 0, −100, 10 → k = 2:
1 + 100/110 = 1.90909… → 1.9091.

## loan-pattern
Akışlar 100, −110; rate 0.08; decimals 4. NBD = 100 − 110/1.08 = −50/27 = −1.851851… → -1.8519. Tek değişim, σ −;
100 − 110/(1+ρ) = 0 → ρ = 0.1 → 0.1000. Kümülatif 100, −10: C_0 eksi değil, k = 1 olamaz, sonra dönem yok → boş.

## payback-exact-zero
Akışlar −100, 50, 50; rate 0.1; decimals 2. NBD = −100 + 45.4545… + 41.3223… = −1600/121 = −13.2231… → -13.22.
Akış toplamı 0 → f(0) = 0 → ρ = 0 → 0.00. Kümülatif −100, −50, 0 → k = 2 (C_2 = 0 ≥ 0): 1 + 50/50 = 2 → 2.00.

## payback-first-crossing
Akışlar 50, −80, 60; rate 0; decimals 2. NBD 30 → 30.00. İşaretler +, −, + → 2 değişim → boş. Kümülatif 50, −30,
30 → k = 2 (C_1 < 0, C_2 ≥ 0): 1 + 30/60 = 1.5 → 1.50.
contract-example-3'te de ilk geçişten (k = 1) sonra kümülatif −2'ye düşer; sonuç 0.43 kalır.

## no-sign-change
Akışlar 100, 200; rate 0.1; decimals 2 → NBD = 100 + 181.8181… = 281.82; değişim yok → `irr` boş; kümülatif hiç
eksi değil → `payback_period` boş.

## negative-rate
Akışlar −100, 60, 60; rate −0.05; decimals 3. NBD = −100 + 60/0.95 + 60/0.9025 = 10700/361 = 29.6398891… → 29.640.
x = 1/(1+ρ): 60x² + 60x − 100 = 0 → x = (−1 + √(1 + 20/3))/2 = 0.884437… → ρ = 0.13066238… (f(0.1305) = +0.0211,
f(0.1315) = −0.1087) → 0.131. Kümülatif −100, −40, 20 → 1 + 40/60 = 1.6666… → 1.667.

## period-forms
contract-example-1 akışları, dönem hücreleri `-0`, `1.0`, `02`, `3.00000000`, rate `00.1000` (= 0.1), decimals 4 →
aynı sonuç: -5.2592, 0.0970, 2.5000.

## fixed-output-names
Sütunlar ` ` (tek boşluk, dönem), `npv` (akış), `irr` (denetlenmez: `abc`, boş). Akışlar −100, 0, 121; rate 0.1;
decimals 4. NBD = −100 + 121/1.21 = 0 → 0.0000. (1 + ρ)² = 1.21 → ρ = 0.1 → 0.1000. Kümülatif −100, −100, 21 →
k = 2: 1 + 100/121 = 1.826446… → 1.8264. Çıkış yalnız üç sabit sütundur.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
CIK = ["npv", "irr", "payback_period"]
N = "9" * 32


def GIR(akislar, oran, ondalik, donemler=None):
    if donemler is None:
        donemler = [str(i) for i in range(len(akislar))]
    return {"table": T(["t", "cf"], [[d, a] for d, a in zip(donemler, akislar)]), "period_column": "t",
            "cash_flow_column": "cf", "rate": oran, "decimals": ondalik}


def OK(akislar, oran, ondalik, sonuc, donemler=None):
    return {"input": GIR(akislar, oran, ondalik, donemler), "expected": {"table": T(CIK, [sonuc])}}


def BAD(akislar, oran="0.1", ondalik=2, donemler=None):
    return {"input": GIR(akislar, oran, ondalik, donemler)}


ORN1 = [["0", "-1000", "yatirim"], ["1", "400", ""], ["2", "400", ""], ["3", "400", ""]]
UZUN = ["-1"] + ["0"] * 498 + ["1"]
VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "covers": ["single-sign-change"], "oracle": "contract-example-1",
     "input": {"table": T(["donem", "akis", "not"], ORN1), "period_column": "donem", "cash_flow_column": "akis",
               "rate": "0.10", "decimals": 4},
     "expected": {"table": T(CIK, [["-5.2592", "0.0970", "2.5000"]])}},
    {"id": "project-five-years", "case": "typical", "covers": ["single-sign-change"], "oracle": "project-five-years",
     **OK(["-25000", "6000", "7500", "8000", "8000", "5500"], "0.07", 2, ["3713.24", "0.12", "3.44"])},
    {"id": "contract-example-3", "case": "typical", "covers": ["multiple-sign-changes", "payback-first-crossing"],
     "oracle": "contract-example-3", **OK(["-100", "230", "-132"], "0.1", 2, ["0.00", "", "0.43"])},
    {"id": "no-sign-change", "case": "typical", "covers": ["no-sign-change", "payback-none"],
     "oracle": "no-sign-change", **OK(["100", "200"], "0.1", 2, ["281.82", "", ""])},
    # sınırlar
    {"id": "single-row", "case": "boundary", "covers": ["payback-none", "row-count"], "oracle": "row-count",
     **OK(["-50"], "0.1", 2, ["-50.00", "", ""])},
    {"id": "rows-500", "case": "boundary", "covers": ["payback-exact-zero", "row-count"], "oracle": "row-count",
     **OK(UZUN, "0", 2, ["0.00", "0.00", "499.00"])},
    {"id": "rows-zero", "case": "invalid", "covers": ["row-count"], "oracle": "sozlesme", **BAD([])},
    {"id": "rows-501", "case": "invalid", "covers": ["row-count"], "oracle": "sozlesme", **BAD(UZUN + ["0"], "0")},
    {"id": "rate-min", "case": "boundary", "covers": ["rate-range"], "oracle": "rate-range",
     **OK(["-1", "1"], "-0.99999999", 2, ["99999999.00", "0.00", "1.00"])},
    {"id": "rate-minus-one", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     **BAD(["-1", "1"], "-1")},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "single-sign-change"],
     "oracle": "decimals-range", **OK(["-1000", "300", "400", "500"], "0.05", 8,
                                      ["80.44487636", "0.08896339", "2.60000000"])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     **BAD(["-100", "115"], "0", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     **BAD(["-100", "115"], "0", -1)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["decimals-range", "integer-digits-max"],
     "oracle": "integer-digits-max", **OK(["-1", N], "0", 0, [N[:-1] + "8", N[:-1] + "8", "0"])},
    {"id": "npv-integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "no-sign-change"],
     "oracle": "integer-digits-max",
     **OK(["0", "0", "0", "0", "0.99999999"], "-0.99999999", 0, ["99999999" + "0" * 24, "", ""])},
    {"id": "npv-integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     **BAD(["0", "0", "0", "0", "1"], "-0.99999999", 0)},
    {"id": "irr-integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     **BAD(["-0.00000001", N], "0", 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "negative-zero",
                                                                 "payback-exact-zero"],
     "oracle": "fraction-digits-max",
     **OK(["-0.00000003", "0.00000001", "0.00000001", "0.00000001"], "0.00000001", 8,
          ["0.00000000", "0.00000000", "3.00000000"])},
    {"id": "fraction-digits-over-flow", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     **BAD(["-0.000000001", "1"])},
    {"id": "irr-near-minus-one", "case": "boundary", "covers": ["irr-near-minus-one", "negative-irr", "payback-none"],
     "oracle": "irr-near-minus-one", **OK(["-100", "0.00000001"], "0.1", 8, ["-99.99999999", "-1.00000000", ""])},
    # uçlar
    {"id": "contract-example-2", "case": "edge", "covers": ["exact-root-tie"], "oracle": "contract-example-2",
     **OK(["-100", "115"], "0", 1, ["15.0", "0.2", "0.9"])},
    {"id": "exact-root-tie-integer", "case": "edge", "covers": ["decimals-range", "exact-root-tie"],
     "oracle": "exact-root-tie", **OK(["-2", "3"], "0", 0, ["1", "1", "1"])},
    {"id": "contract-example-4", "case": "edge", "covers": ["negative-irr", "payback-none"],
     "oracle": "contract-example-4", **OK(["-100", "10", "10"], "0.08", 4, ["-82.1674", "-0.6298", ""])},
    {"id": "negative-irr-tie", "case": "edge", "covers": ["exact-root-tie", "negative-irr"], "oracle": "negative-irr",
     **OK(["-100", "75"], "0", 1, ["-25.0", "-0.3", ""])},
    {"id": "negative-zero-irr", "case": "edge", "covers": ["negative-irr", "negative-zero"], "oracle": "negative-zero",
     **OK(["-1000", "999"], "0", 2, ["-1.00", "0.00", ""])},
    {"id": "zero-flows-middle", "case": "edge", "covers": ["zero-flows"], "oracle": "zero-flows",
     **OK(["-100", "0", "0", "0", "150"], "0.1", 6, ["2.452018", "0.106682", "3.666667"])},
    {"id": "zero-flows-leading", "case": "edge", "covers": ["zero-flows"], "oracle": "zero-flows",
     **OK(["0", "-100", "110"], "0.05", 4, ["4.5351", "0.1000", "1.9091"])},
    {"id": "loan-pattern", "case": "edge", "covers": ["loan-pattern", "payback-none"], "oracle": "loan-pattern",
     **OK(["100", "-110"], "0.08", 4, ["-1.8519", "0.1000", ""])},
    {"id": "payback-exact-zero", "case": "edge", "covers": ["payback-exact-zero"], "oracle": "payback-exact-zero",
     **OK(["-100", "50", "50"], "0.1", 2, ["-13.22", "0.00", "2.00"])},
    {"id": "payback-after-positive-start", "case": "edge", "covers": ["multiple-sign-changes",
                                                                     "payback-first-crossing"],
     "oracle": "payback-first-crossing", **OK(["50", "-80", "60"], "0", 2, ["30.00", "", "1.50"])},
    {"id": "negative-rate", "case": "edge", "covers": ["negative-rate"], "oracle": "negative-rate",
     **OK(["-100", "60", "60"], "-0.05", 3, ["29.640", "0.131", "1.667"])},
    {"id": "period-forms", "case": "edge", "covers": ["period-forms"], "oracle": "period-forms",
     **OK(["-1000", "400", "400", "400"], "00.1000", 4, ["-5.2592", "0.0970", "2.5000"],
          ["-0", "1.0", "02", "3.00000000"])},
    {"id": "fixed-output-names", "case": "edge", "covers": ["fixed-output-names"], "oracle": "fixed-output-names",
     "input": {"table": T([" ", "npv", "irr"], [["0", "-100", "abc"], ["1", "0", ""], ["2", "121", "x"]]),
               "period_column": " ", "cash_flow_column": "npv", "rate": "0.1", "decimals": 4},
     "expected": {"table": T(CIK, [["0.0000", "0.1000", "1.8264"]])}},
    # önkoşullar ve şema
    {"id": "period-out-of-order", "case": "invalid", "oracle": "sozlesme",
     **BAD(["-100", "50", "60"], donemler=["0", "2", "1"])},
    {"id": "period-duplicate", "case": "invalid", "oracle": "sozlesme",
     **BAD(["-100", "50", "60"], donemler=["0", "1", "1"])},
    {"id": "period-not-from-zero", "case": "invalid", "oracle": "sozlesme",
     **BAD(["-100", "50", "60"], donemler=["1", "2", "3"])},
    {"id": "period-fractional", "case": "invalid", "oracle": "sozlesme", **BAD(["-100", "50"], donemler=["0", "0.5"])},
    {"id": "cash-flow-empty", "case": "invalid", "oracle": "sozlesme", **BAD(["-100", ""])},
    {"id": "same-column-names", "case": "invalid", "oracle": "sozlesme",
     "input": {**GIR(["-100", "110"], "0.1", 2), "cash_flow_column": "t"}},
    {"id": "missing-rate", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in GIR(["-100", "110"], "0.1", 2).items() if k != "rate"}},
]
