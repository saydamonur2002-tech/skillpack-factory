from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "one-rep-max"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Estimate the one-repetition maximum per row from lifted weight and reps (1 to 10) with both the Epley "
            "and the Brzycki formula, exactly, and append the two estimates as new columns of the shared table.")
GOVDE = (
    "Her satırda kaldırılan ağırlık (`weight_column`) ve tekrar sayısından (`reps_column`) bir tekrar maksimumunun "
    "(1RM) Epley ve Brzycki formülleriyle iki tahminini hesaplar ve bunları `epley_column` ve `brzycki_column` "
    "adlarıyla, bu sırayla, tablonun sonuna ekler. Formül seçimi yoktur; iki sütun her satırda birlikte yazılır. "
    "Diğer sütunlar ve satır sırası değişmez. Kaynak: Epley 1985 ve Brzycki 1993 tahmin formülleri (atıf bellekten, "
    "doğrulanmadı).\n\n"
    "Kapsam: tıbbi değerlendirme, egzersiz reçetesi, antrenman programı ya da sağlık tavsiyesi değildir; yalnız iki "
    "formülün verdiği sayılar yazılır. Diğer 1RM formülleri kapsam dışıdır.\n\n"
    "Girdi: `table`, `weight_column`, `reps_column`, `epley_column`, `brzycki_column` ve `decimals` (0–8 tam sayı); "
    "altı alan da zorunlu, başka alan yok.\n\n"
    "- Ağırlık hücresi ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç) ve > 0'dır (`0`, `-0`, "
    "negatif geçersiz). Birim kg ya da lb olabilir; beceri birimi bilmez, sonuç girdiyle aynı birimdedir.\n"
    "- Tekrar hücresi tam sayı metnidir (`^[0-9]{1,32}$`; baştaki sıfır kabul, `003` = 3) ve 1 ≤ tekrar ≤ 10.\n"
    "- `weight_column` ve `reps_column` tabloda vardır ve farklıdır; `epley_column` ve `brzycki_column` tabloda "
    "yoktur ve farklıdır. Dört ad boş ya da yalnız boşluk (`str.isspace()`) olamaz; eşleşme harf duyarlı birebir "
    "dizgi eşitliğidir, kırpma yoktur.\n"
    "- Adı geçmeyen sütunlar denetlenmez ve değişmeden geçer; yinelenen satırlar denetlenmez.\n\n"
    "Hesap (w ağırlık, r tekrar), kesin kesirle: Epley r ≥ 2 için w × (30 + r) / 30; Brzycki w × 36 / (37 − r). "
    "r = 1'de iki tahmin de w'dir (Epley için özel durum). Her değer kendi kesin değerinden `decimals` kesir "
    "basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla yazılır "
    "(`decimals` 0 ise nokta yok). Yuvarlanmış değerin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.\n\n"
    "Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz. Satırsız "
    "tablo: iki sütun adı eklenir, adlar ve `decimals` yine doğrulanır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "weight_column", "reps_column", "epley_column", "brzycki_column", "decimals"],
    "description": "Tablo, ağırlık ve tekrar sütunlarının adları, iki yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "weight_column": SUTUN_ADI, "reps_column": SUTUN_ADI,
        "epley_column": SUTUN_ADI, "brzycki_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-rep", "single-rep"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "reps-digits-max",
            "reps-range", "weight-positive"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "exact-names", "formulas-meet-at-ten", "half-up-tie",
         "leading-zero-reps", "not-a-tie", "rep-one-override", "rounds-to-zero", "unchecked-columns",
         "unit-agnostic"]
KAPSAM = {
    "multi-rep": "Tekrar 2–9 olan satırlar: iki formül farklı değer verir, Epley büyüktür.",
    "single-rep": "Tekrar 1: iki sütun da ağırlığın kendisi, `decimals` basamağına yuvarlanmış.",
    "reps-range": "Tekrar 1 ve 10 (ve hemen içi 2, 9) geçerli; 0 ve 11 INVALID_INPUT.",
    "reps-digits-max": "32 karakterlik tekrar metni (`000…010`) geçerli; 33 karakter INVALID_INPUT.",
    "weight-positive": "En küçük pozitif ağırlık `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"2\"` metni INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı yazım geçerli (yuvarlamayla 32 dokuzda kalan dahil); yuvarlamayla 10^32 "
                          "olan ya da yalnız Epley'de 33 basamağa çıkan satır INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı ağırlık kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir; tabloda zaten olan yeni ad satırsızken de INVALID_INPUT.",
    "formulas-meet-at-ten": "Tekrar 10'da iki formül de w × 4/3 verir; iki sütun aynıdır.",
    "rep-one-override": "Tekrar 1'de Epley sütununa w yazılır, w × 31/30 değil (`30` → `30.00`, `31.00` değil).",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 16.5 → 17, 4.5 → 5, 2.5 → 3, 0.375 × 4/3 = 0.5 → 1.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değerler (55.499999995, 55.500000006, 4.4999999887) en yakına.",
    "rounds-to-zero": "Çok küçük ağırlıkta yuvarlanmış yazım `0` olur ve geçerlidir; `-0` yazılmaz.",
    "leading-zero-reps": "Baştaki sıfırlı tekrar (`001`, `05`, `0010`) sayısal değeriyle; hücre olduğu gibi kalır.",
    "equal-decimal-forms": "`082.50`, `100.000`, `0100` gibi ağırlık yazımları sayısal değeriyle hesaplanır; hücreler "
                           "değişmez.",
    "exact-names": "`Epley` varken `epley` yeni ad olarak geçerli; `Agirlik`/`agirlik` ve `Tekrar`/`tekrar` ayrı "
                   "sütunlardır.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş, boşluklu ya da sayısal olmayan metin denetlenmez.",
    "duplicate-rows": "Aynı üye, ağırlık ve tekrarlı iki satır ayrı ayrı ve aynı hesaplanır.",
    "unit-agnostic": "kg ve lb satırları aynı formülle; sonuç girdiyle aynı birimde, birim sütunu değişmez.",
}
ORNEK_GECERLI = "multi-rep"
ORNEK_GECERSIZ = "reps-eleven"
OGRETI = ("İki tahmin, kesin kesirle ve yalnız sonda bir kez `half_up` yuvarlanarak hesaplanır: Epley w × (30 + r) "
          "/ 30, Brzycki w × 36 / (37 − r); tekrar 1'de ikisi de w'dir. Tekrar 1–10 dışındaki, ağırlığı pozitif "
          "olmayan ya da yazımı desene uymayan tek bir satır bütün girdiyi reddeder. Tekrar 10'da iki formül "
          "birleşir.")
KAYNAK = ("Formüller: Epley 1985 (w × (1 + r/30)) ve Brzycki 1993 (w × 36 / (37 − r)) bir tekrar maksimumu tahmin "
          "formülleri; atıf sözleşmedeki gibi bellekten, doğrulanmadı. Beklenen değerler beceri koşusundan önce elle "
          "kesir hesabıyla bulundu; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile kesin değer ve "
          "yarım farkı karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: Epley w × (30 + r) / 30 (r ≥ 2), Brzycki w × 36 / (37 − r); r = 1'de ikisi de w. Kesin kesirden
`decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa), tam `decimals` kesir basamağıyla yazım.
Çarpanlar: r 2 → 32/30 ve 36/35; 3 → 11/10 ve 18/17; 4 → 34/30 ve 12/11; 5 → 7/6 ve 9/8; 6 → 6/5 ve 36/31;
7 → 37/30 ve 6/5; 8 → 19/15 ve 36/29; 9 → 13/10 ve 9/7; 10 → 4/3 ve 4/3.

Notlar (vektör yazılmadı):
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` → `2` olur ve
  girdi geçerli hâle gelir; bu yüzden vektörü yoktur.
- İstek JSON'unda yinelenen anahtar `INVALID_JSON`dır; nesne vektörüyle ifade edilemez.
- İstekteki anahtar sırasının çıkışı değiştirmemesi JCS sıralaması yüzünden vectors.json'da sınanamaz.
- Ortak tablonun adı geçmeyen bir sütununun adı yalnız boşluk olabilir mi, sözleşme söylemiyor; vektör yok.

## multi-rep
decimals 2. A-1 120 r4: 120 × 34/30 = 136 → 136.00; 120 × 12/11 = 1440/11 = 130.9090… → 130.91.
A-2 72.5 r6: 72.5 × 6/5 = 87 → 87.00; 72.5 × 36/31 = 2610/31 = 84.1935… → 84.19.
A-3 55 r2: 55 × 32/30 = 176/3 = 58.666… → 58.67; 55 × 36/35 = 396/7 = 56.5714… → 56.57.
A-4 140 r8: 140 × 19/15 = 532/3 = 177.333… → 177.33; 140 × 36/29 = 5040/29 = 173.7931… → 173.79.
A-5 90 r9: 90 × 13/10 = 117 → 117.00; 90 × 9/7 = 810/7 = 115.7142… → 115.71.
A-6 30 r7: 30 × 37/30 = 37 → 37.00; 30 × 6/5 = 36 → 36.00.
A-7 66 r3: 66 × 11/10 = 72.6 → 72.60; 66 × 18/17 = 1188/17 = 69.8823… → 69.88.

## contract-example-1
Sözleşme Örnek 1, yeniden hesaplandı. decimals 2. U-011 100 r5: 100 × 7/6 = 116.666… → 116.67; 100 × 9/8 = 112.5 →
112.50. U-012 60 r10: 60 × 4/3 = 80 → 80.00 ikisi. U-013 82.5 r3: 82.5 × 11/10 = 90.75; 82.5 × 18/17 = 1485/17 =
87.3529… → 87.35.

## single-rep
decimals 1, ağırlık sütunu tekrardan önce. r = 1 (S-3 `001`): ikisi de w. 150 → 150.0; 97.25 → tam yarı → 97.3;
62.5 → 62.5; 33.33 → 33.3; 47.45 → tam yarı → 47.5. (Epley formülü uygulansaydı 150 → 155.0 olurdu.)

## contract-example-2
Sözleşme Örnek 2, yeniden hesaplandı. decimals 1. 142.5 r1 → 142.5 ikisi; 97.25 r1 → 97.3 ikisi; 225 (lb) r8:
225 × 19/15 = 285 → 285.0; 225 × 36/29 = 8100/29 = 279.3103… → 279.3. Birim sütunu (`kg`, `lb`) değişmez.

## reps-one-and-ten
decimals 3. 61 r1 → 61.000 ikisi. 61 r10 → 244/3 = 81.333… → 81.333 ikisi. 75 r10 → 100.000 ikisi.
52.5 r10 → 70.000 ikisi. Hemen içi: 61 r9: 61 × 13/10 = 79.3 → 79.300; 61 × 9/7 = 549/7 = 78.42857… → 78.429.
61 r2: 61 × 32/30 = 976/15 = 65.0666… → 65.067; 61 × 36/35 = 2196/35 = 62.742857… → 62.743.
Tekrar 0 ve 11 → INVALID_INPUT.

## reps-digits-32
decimals 0. Tekrar `0`×30 + `10` (32 karakter) = 10: 90 × 4/3 = 120 → 120 ikisi. `0`×31 + `1` (32 karakter) = 1:
90 ikisi. `0`×31 + `10` (33 karakter) → INVALID_INPUT.

## weight-tiny
decimals 8. 0.00000001 r1 → 0.00000001 ikisi. 0.00000001 r10 → 0.0000000133… → 0.00000001 ikisi.
0.00000001 r2: 0.0000000106… → 0.00000001; 0.0000000102857… → 0.00000001.
0.00000003 r10 → 0.00000004 ikisi (kesin).
0.00000009 r5: Epley 0.00000009 × 7/6 = 0.000000105 → tam yarı → 0.00000011; Brzycki × 9/8 = 0.00000010125 →
0.00000010. Ağırlık `0` ve `-0` → INVALID_INPUT.

## decimals-eight
decimals 8. 100 r7: 100 × 37/30 = 370/3 = 123.33333333|33… → 123.33333333; 100 × 6/5 = 120 → 120.00000000.
1 r3: 1.1 → 1.10000000; 18/17 = 1.05882352|94… → 1.05882353.
7 r6: 7 × 6/5 = 8.4 → 8.40000000; 7 × 36/31 = 252/31 = 8.12903225|806… → 8.12903226.
decimals 9, -1 ve `"2"` → INVALID_INPUT.

## integer-digits-max
decimals 1. N = 32 dokuz. N r1 → N.0 ikisi (32 tam basamak).
7·10^31 r10 → 28·10^31/3 = 93333333333333333333333333333333.333… → …333.3 ikisi (32 tam basamak).
8·10^31 r5: Epley × 7/6 = 93333333333333333333333333333333.333… → …333.3; Brzycki × 9/8 = 9·10^31 →
90000000000000000000000000000000.0.
W = 74999999999999999999999999999999.625 = 75·10^30 − 3/8, r10: W × 4/3 = 10^32 − 1/2 =
99999999999999999999999999999999.5 → decimals 1'de kesin, 32 tam basamak, ikisi.
Aynı W, decimals 0: 99…9.5 → half_up → 10^32 (33 basamak) → INVALID_INPUT.
87·10^30 r5, decimals 1: Epley 87·10^30 × 7/6 = 101.5·10^30 (33 basamak) → INVALID_INPUT; Brzycki 97.875·10^30
32 basamakta kalırdı, ama tek yazılan değer bütün girdiyi geçersiz kılar.

## fraction-digits-max
decimals 8. 100.12345678 r3: Epley × 11/10 = 110.135802458 → 9. basamak 8 → 110.13580246; Brzycki × 18/17 =
1802.22222204 / 17 = 106.01307188|47… → 106.01307188.
0.12345678 r10: 0.49382712 / 3 = 0.16460904 (kesin) ikisi.
Ağırlık `100.123456789` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
columns [tekrar, agirlik], rows [], decimals 0 → columns [tekrar, agirlik, epley, brzycki], rows [].
Satırsızken `epley_column` tabloda var → INVALID_INPUT.

## half-up-tie
decimals 0. 15 r3: 15 × 11/10 = 16.5 → 17; 15 × 18/17 = 270/17 = 15.88… → 16.
4 r5: 4 × 7/6 = 4.666… → 5; 4 × 9/8 = 4.5 → 5. 1.25 r7: 1.25 × 37/30 = 1.541666… → 2; 1.25 × 6/5 = 1.5 → 2.
2.5 r1 → 2.5 → 3 ikisi. (half_even olsaydı 16, 4, 2, 2 çıkardı.)

## contract-example-3
Sözleşme Örnek 3, yeniden hesaplandı. decimals 0. 45 r7: 45 × 37/30 = 55.5 → 56; 45 × 6/5 = 54. 60 r5: 70; 60 × 9/8 =
67.5 → 68. 35 r9: 35 × 13/10 = 45.5 → 46; 35 × 9/7 = 45.

## not-a-tie
decimals 0, r3 ve r5. 50.45454545 r3: × 11/10 = 55.499999995 → 55; × 18/17 = 908.1818181 / 17 = 53.4224… → 53.
50.45454546 r3: 55.500000006 → 56; 908.18181828 / 17 = 53.4224… → 53.
4.00000001 r5: × 7/6 = 4.6666666783… → 5; × 9/8 = 4.5000000112… → 5.
3.99999999 r5: × 7/6 = 4.6666666550 → 5; × 9/8 = 4.4999999887… → 4.

## rep-one-override
decimals 2. 30 r1 → 30.00 (formül 31.00 verirdi); 0.3 r1 → 0.30 (0.31); 123.45 r1 → 123.45 (127.565 → 127.57);
200 r `01` → 200.00 (206.67).

## equal-decimal-forms
decimals 2. `082.50` r `003`: 82.5 × 11/10 = 90.75; 1485/17 = 87.3529… → 87.35. `100.000` r `05`: 116.666… → 116.67;
112.5 → 112.50. `0100` r `0010`: 400/3 = 133.333… → 133.33 ikisi. `060.0` r `010`: 80 → 80.00 ikisi. Hücreler
olduğu gibi kalır.

## exact-names
decimals 1. columns [Agirlik, agirlik, Tekrar, tekrar, Epley]; ağırlık `agirlik`, tekrar `tekrar`, yeni `epley` ve
`Brzycki`. `Agirlik`, `Tekrar`, `Epley` sütunları adı geçmediği için denetlenmez (`x`, `abc`, boş).
100 r5: 116.666… → 116.7; 112.5 → 112.5. 50 r2: 50 × 32/30 = 160/3 = 53.333… → 53.3; 50 × 36/35 = 360/7 = 51.428… →
51.4.

## unchecked-columns
decimals 0. U-1 80 r4 (iki kez): 80 × 34/30 = 272/3 = 90.666… → 91; 80 × 12/11 = 960/11 = 87.27… → 87.
U-2 100.5 r6: 100.5 × 6/5 = 120.6 → 121; 100.5 × 36/31 = 3618/31 = 116.709… → 117.
`not` ve `tarih` sütunlarındaki boş, boşluklu ve tarih olmayan metin denetlenmez.

## rounds-to-zero
decimals 0. 0.4 r1 → 0 ikisi. 0.3 r10 → 0.4 → 0 ikisi. 0.37 r10 → 0.4933… → 0 ikisi. 0.38 r10 → 0.50666… → 1 ikisi.
0.375 r10 → 0.5 tam yarı → 1 ikisi. 0.42 r2: 0.42 × 32/30 = 0.448 → 0; 0.42 × 36/35 = 0.432 → 0.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
UTA = ["uye", "tekrar", "agirlik"]
UTAEB = UTA + ["epley", "brzycki"]
TA = ["tekrar", "agirlik"]
TAEB = TA + ["epley", "brzycki"]


def I(tablo, ondalik, w="agirlik", r="tekrar", e="epley", b="brzycki"):  # noqa: E741,E743
    return {"table": tablo, "weight_column": w, "reps_column": r, "epley_column": e, "brzycki_column": b,
            "decimals": ondalik}


def C(agirlik, tekrar="5", ondalik=2):
    return I(T(UTA, [["U-1", tekrar, agirlik]]), ondalik)


N = "9" * 32
W_YARI = "74999999999999999999999999999999.625"
COK = [["A-1", "4", "120"], ["A-2", "6", "72.5"], ["A-3", "2", "55"], ["A-4", "8", "140"], ["A-5", "9", "90"],
       ["A-6", "7", "30"], ["A-7", "3", "66"]]
TEK = [["S-1", "150", "1"], ["S-2", "97.25", "1"], ["S-3", "62.5", "001"], ["S-4", "33.33", "1"],
       ["S-5", "47.45", "1"]]
ORN1 = [["U-011", "5", "100"], ["U-012", "10", "60"], ["U-013", "3", "82.5"]]
ORN2 = [["U-021", "kg", "1", "142.5"], ["U-022", "kg", "1", "97.25"], ["U-023", "lb", "8", "225"]]
ORN3 = [["U-031", "7", "45"], ["U-032", "5", "60"], ["U-033", "9", "35"]]
UC_ON = [["R-1", "1", "61"], ["R-10", "10", "61"], ["R-10b", "10", "75"], ["R-10c", "10", "52.5"],
         ["R-9", "9", "61"], ["R-2", "2", "61"]]
HANE32 = [["0" * 30 + "10", "90"], ["0" * 31 + "1", "90"]]
KUCUK = [["1", "0.00000001"], ["10", "0.00000001"], ["2", "0.00000001"], ["10", "0.00000003"],
         ["5", "0.00000009"]]
SEKIZ = [["7", "100"], ["3", "1"], ["6", "7"]]
BUYUK = [["1", N], ["10", "7" + "0" * 31], ["5", "8" + "0" * 31], ["10", W_YARI]]
KESIR = [["3", "100.12345678"], ["10", "0.12345678"]]
YARI = [["3", "15"], ["5", "4"], ["7", "1.25"], ["1", "2.5"]]
YAKIN = [["3", "50.45454545"], ["3", "50.45454546"], ["5", "4.00000001"], ["5", "3.99999999"]]
BIR = [["U-1", "1", "30"], ["U-2", "1", "0.3"], ["U-3", "1", "123.45"], ["U-4", "01", "200"]]
BICIM = [["U-1", "003", "082.50"], ["U-2", "05", "100.000"], ["U-3", "0010", "0100"], ["U-4", "010", "060.0"]]
ADLAR = ["Agirlik", "agirlik", "Tekrar", "tekrar", "Epley"]
AD_SAT = [["x", "100", "abc", "5", "eski"], ["-1", "50", "", "2", ""]]
DENETSIZ_S = ["uye", "not", "tekrar", "agirlik", "tarih"]
DENETSIZ = [["U-1", "", "4", "80", "   "], ["U-1", "", "4", "80", "   "], ["U-2", "yok!", "6", "100.5", "2026-13-45"]]
SIFIR = [["1", "0.4"], ["10", "0.3"], ["10", "0.37"], ["10", "0.38"], ["10", "0.375"], ["2", "0.42"]]

VEKTORLER = [
    {"id": "multi-rep", "case": "typical", "covers": ["multi-rep"], "oracle": "multi-rep",
     "input": I(T(UTA, COK), 2),
     "expected": SONUC(UTAEB, EK(COK, [("136.00", "130.91"), ("87.00", "84.19"), ("58.67", "56.57"),
                                       ("177.33", "173.79"), ("117.00", "115.71"), ("37.00", "36.00"),
                                       ("72.60", "69.88")]))},
    {"id": "contract-example-1", "case": "typical", "covers": ["multi-rep"], "oracle": "contract-example-1",
     "input": I(T(UTA, ORN1), 2, e="epley_1rm", b="brzycki_1rm"),
     "expected": SONUC(UTA + ["epley_1rm", "brzycki_1rm"],
                       EK(ORN1, [("116.67", "112.50"), ("80.00", "80.00"), ("90.75", "87.35")]))},
    {"id": "single-rep", "case": "typical", "covers": ["leading-zero-reps", "rep-one-override", "single-rep"],
     "oracle": "single-rep", "input": I(T(["sporcu", "agirlik", "tekrar"], TEK), 1),
     "expected": SONUC(["sporcu", "agirlik", "tekrar", "epley", "brzycki"],
                       EK(TEK, [("150.0", "150.0"), ("97.3", "97.3"), ("62.5", "62.5"), ("33.3", "33.3"),
                                ("47.5", "47.5")]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["half-up-tie", "single-rep", "unit-agnostic"],
     "oracle": "contract-example-2",
     "input": I(T(["kod", "birim", "reps", "w"], ORN2), 1, w="w", r="reps", e="E", b="B"),
     "expected": SONUC(["kod", "birim", "reps", "w", "E", "B"],
                       EK(ORN2, [("142.5", "142.5"), ("97.3", "97.3"), ("285.0", "279.3")]))},
    # sınırlar
    {"id": "reps-one-and-ten", "case": "boundary", "covers": ["formulas-meet-at-ten", "reps-range"],
     "oracle": "reps-one-and-ten", "input": I(T(UTA, UC_ON), 3),
     "expected": SONUC(UTAEB, EK(UC_ON, [("61.000", "61.000"), ("81.333", "81.333"), ("100.000", "100.000"),
                                         ("70.000", "70.000"), ("79.300", "78.429"), ("65.067", "62.743")]))},
    {"id": "reps-zero", "case": "invalid", "covers": ["reps-range"], "oracle": "sozlesme", "input": C("100", "0")},
    {"id": "reps-eleven", "case": "invalid", "covers": ["reps-range"], "oracle": "sozlesme", "input": C("100", "11")},
    {"id": "reps-digits-32", "case": "boundary", "covers": ["leading-zero-reps", "reps-digits-max"],
     "oracle": "reps-digits-32", "input": I(T(TA, HANE32), 0),
     "expected": SONUC(TAEB, EK(HANE32, [("120", "120"), ("90", "90")]))},
    {"id": "reps-digits-33", "case": "invalid", "covers": ["reps-digits-max"], "oracle": "sozlesme",
     "input": C("90", "0" * 31 + "10", 0)},
    {"id": "weight-tiny", "case": "boundary", "covers": ["half-up-tie", "weight-positive"], "oracle": "weight-tiny",
     "input": I(T(TA, KUCUK), 8),
     "expected": SONUC(TAEB, EK(KUCUK, [("0.00000001", "0.00000001"), ("0.00000001", "0.00000001"),
                                        ("0.00000001", "0.00000001"), ("0.00000004", "0.00000004"),
                                        ("0.00000011", "0.00000010")]))},
    {"id": "weight-zero", "case": "invalid", "covers": ["weight-positive"], "oracle": "sozlesme",
     "input": I(T(UTA, [["U-1", "5", "100"], ["U-2", "5", "0"]]), 2)},
    {"id": "weight-negative-zero", "case": "invalid", "covers": ["weight-positive"], "oracle": "sozlesme",
     "input": C("-0")},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-eight",
     "input": I(T(TA, SEKIZ), 8),
     "expected": SONUC(TAEB, EK(SEKIZ, [("123.33333333", "120.00000000"), ("1.10000000", "1.05882353"),
                                        ("8.40000000", "8.12903226")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": C("100", "5", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": C("100", "5", -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": C("100", "5", "2")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": I(T(TA, BUYUK), 1),
     "expected": SONUC(TAEB, EK(BUYUK, [(N + ".0", N + ".0"), ("9" + "3" * 31 + ".3", "9" + "3" * 31 + ".3"),
                                        ("9" + "3" * 31 + ".3", "9" + "0" * 31 + ".0"),
                                        (N + ".5", N + ".5")]))},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": C(W_YARI, "10", 0)},
    {"id": "integer-digits-over-epley-only", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": C("87" + "0" * 30, "5", 1)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": I(T(TA, KESIR), 8),
     "expected": SONUC(TAEB, EK(KESIR, [("110.13580246", "106.01307188"), ("0.16460904", "0.16460904")]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": C("100.123456789", "3", 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": I(T(TA, []), 0), "expected": SONUC(TAEB, [])},
    {"id": "no-rows-epley-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": I(T(TA + ["epley"], []), 0)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["decimals-range", "half-up-tie"], "oracle": "half-up-tie",
     "input": I(T(TA, YARI), 0),
     "expected": SONUC(TAEB, EK(YARI, [("17", "16"), ("5", "5"), ("2", "2"), ("3", "3")]))},
    {"id": "contract-example-3", "case": "edge", "covers": ["half-up-tie"], "oracle": "contract-example-3",
     "input": I(T(UTA, ORN3), 0),
     "expected": SONUC(UTAEB, EK(ORN3, [("56", "54"), ("70", "68"), ("46", "45")]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": I(T(TA, YAKIN), 0),
     "expected": SONUC(TAEB, EK(YAKIN, [("55", "53"), ("56", "53"), ("5", "5"), ("5", "4")]))},
    {"id": "rep-one-override", "case": "edge", "covers": ["leading-zero-reps", "rep-one-override"],
     "oracle": "rep-one-override", "input": I(T(UTA, BIR), 2),
     "expected": SONUC(UTAEB, EK(BIR, [("30.00", "30.00"), ("0.30", "0.30"), ("123.45", "123.45"),
                                       ("200.00", "200.00")]))},
    {"id": "equal-decimal-forms", "case": "edge",
     "covers": ["equal-decimal-forms", "formulas-meet-at-ten", "leading-zero-reps"], "oracle": "equal-decimal-forms",
     "input": I(T(UTA, BICIM), 2),
     "expected": SONUC(UTAEB, EK(BICIM, [("90.75", "87.35"), ("116.67", "112.50"), ("133.33", "133.33"),
                                         ("80.00", "80.00")]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unchecked-columns"], "oracle": "exact-names",
     "input": I(T(ADLAR, AD_SAT), 1, b="Brzycki"),
     "expected": SONUC(ADLAR + ["epley", "Brzycki"], EK(AD_SAT, [("116.7", "112.5"), ("53.3", "51.4")]))},
    {"id": "unchecked-columns", "case": "edge", "covers": ["duplicate-rows", "unchecked-columns"],
     "oracle": "unchecked-columns", "input": I(T(DENETSIZ_S, DENETSIZ), 0),
     "expected": SONUC(DENETSIZ_S + ["epley", "brzycki"],
                       EK(DENETSIZ, [("91", "87"), ("91", "87"), ("121", "117")]))},
    {"id": "rounds-to-zero", "case": "edge", "covers": ["half-up-tie", "rounds-to-zero"], "oracle": "rounds-to-zero",
     "input": I(T(TA, SIFIR), 0),
     "expected": SONUC(TAEB, EK(SIFIR, [("0", "0"), ("0", "0"), ("0", "0"), ("1", "1"), ("1", "1"),
                                        ("0", "0")]))},
    # önkoşullar ve şema
    {"id": "reps-decimal", "case": "invalid", "oracle": "sozlesme", "input": C("100", "3.0")},
    {"id": "weight-comma", "case": "invalid", "oracle": "sozlesme", "input": C("82,5")},
    {"id": "epley-equals-brzycki", "case": "invalid", "oracle": "sozlesme",
     "input": I(T(UTA, [["U-1", "5", "100"]]), 2, e="tahmin", b="tahmin")},
    {"id": "weight-equals-reps", "case": "invalid", "oracle": "sozlesme",
     "input": I(T(UTA, [["U-1", "5", "100"]]), 2, w="tekrar")},
    {"id": "reps-column-case", "case": "invalid", "oracle": "sozlesme",
     "input": I(T(UTA, [["U-1", "5", "100"]]), 2, r="Tekrar")},
    {"id": "brzycki-whitespace", "case": "invalid", "oracle": "sozlesme",
     "input": I(T(UTA, [["U-1", "5", "100"]]), 2, b=" ")},
    {"id": "missing-brzycki", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in C("100").items() if k != "brzycki_column"}},
    {"id": "extra-formula", "case": "invalid", "oracle": "sozlesme", "input": {**C("100"), "formula": "epley"}},
    {"id": "unnamed-number-cell", "case": "invalid", "oracle": "sozlesme",
     "input": I(T(UTA, [[11, "5", "100"]]), 2)},
]
