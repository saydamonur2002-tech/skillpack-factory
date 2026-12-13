from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "maturity-method"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the cumulative Nurse-Saul temperature-time factor per specimen from time-ordered concrete "
            "temperature readings and a given datum temperature, exactly, as a new maturity column of the shared table.")
GOVDE = (
    "Numune başına zaman sıralı beton sıcaklığı okumalarından, istekte verilen datum sıcaklığına göre Nurse-Saul "
    "sıcaklık-zaman faktörünü (olgunluk indeksi) her okuma anına kadar kümülatif hesaplar ve sabit adlı `maturity` "
    "sütununu tablonun sonuna ekler. M(t) = Σ max(0, T_a − T_0) × Δt.\n\n"
    "Girdi: `table`, `specimen_column`, `time_column`, `temperature_column`, `datum_temperature` (ondalık metin) "
    "ve `decimals` (0–8 tam sayı); hepsi zorunlu, başka alan yok. Bir satır bir okumadır.\n\n"
    "- Numune kimliği herhangi bir boş olmayan metindir; eşitlik birebir dizgi eşitliğidir (`A`, `a`, `\" A\"`, "
    "`1`, `1.0` ayrı numunelerdir).\n"
    "- Zaman ve sıcaklık hücreleri ile `datum_temperature` ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, "
    "nokta ayraç; `-0` sıfırdır); eksi değer serbesttir. Birim dönüşümü ve fiziksel olasılık denetimi yapılmaz.\n"
    "- Numunelerin satırları iç içe gelebilir; her numune kendi satırlarıyla, tablo sırasıyla hesaplanır. Bir "
    "numunede zaman kesin artan olmalıdır; eşit (`2` ile `2.0`) ya da geri giden zaman girdiyi geçersiz yapar.\n"
    "- İlk okumada M = 0. Sonraki her aralıkta Δt = t_k − t_(k−1), T_a = (T_(k−1) + T_k) / 2; katkı "
    "max(0, T_a − T_0) × Δt (kırpma aralık ortalamasına uygulanır; T_a = T_0 katkı 0). M_k = M_(k−1) + katkı.\n"
    "- Hesap kesindir; her satırın kesin kümülatif değeri bir kez `decimals` basamağına `half_up` (tam yarıda "
    "sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla yazılır; yuvarlanmış değerler toplanmaz; "
    "`-0` yazılmaz. Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (≥ 10^32) girdi geçersizdir.\n"
    "- Çıkış: girdi sütunları ve hücreleri değişmeden, satır sırası aynı, sonda `maturity`. Satırsız tablo: yalnız "
    "sütun adı eklenir.\n\n"
    "Önkoşullar: üç sütun adı tabloda var ve birbirinden farklı; `maturity` tabloda yok (`Maturity` sorun değil); "
    "her satır başlık genişliğinde; adı geçmeyen sütunlar denetlenmez. `datum_temperature` ve `decimals` satır "
    "olmasa da doğrulanır. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "specimen_column", "time_column", "temperature_column", "datum_temperature", "decimals"],
    "description": "Okuma tablosu, numune, zaman ve sıcaklık sütunlarının adları, datum sıcaklığı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "specimen_column": SUTUN_ADI, "time_column": SUTUN_ADI, "temperature_column": SUTUN_ADI,
        "datum_temperature": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["interleaved-specimens", "single-specimen"]
SINIRLAR = ["datum-clipping", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "single-reading", "strictly-increasing-time"]
UCLAR = ["equal-decimal-forms", "half-up-tie", "maturity-name-case", "negative-time-temperature",
         "no-intermediate-rounding", "not-a-tie", "specimen-identity", "trapezoid-mean", "unrelated-columns"]
KAPSAM = {
    "interleaved-specimens": "İki numunenin satırları iç içe; her numune ayrı kümülatif, satır sırası korunur "
                             "(sözleşme örneği 1).",
    "single-specimen": "Tek numune, düzensiz aralıklar, T_0 = 0 (sözleşme örneği 2).",
    "datum-clipping": "T_a = T_0 katkı 0; T_a = T_0 + 0.000000005 katkı yazılır; T_a = T_0 − 0.000000005 katkı 0.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"1\"` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre ve datum geçerli; 9 kesir basamağı zaman hücresinde ya da "
                           "datumda INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; çarpımla, kümülatif toplamla ya da yuvarlamayla "
                          "10^32'ye ulaşan sonuç INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `maturity` eklenir; datum tipi, `decimals` ve sütun adları yine denetlenir.",
    "single-reading": "Tek okumalı numunenin olgunluğu 0'dır; eksi sıcaklık da olsa.",
    "strictly-increasing-time": "En küçük artış 0.00000001 geçerli; eşit zaman (`2`/`2.0`, `0`/`-0`) ya da geri "
                                "giden zaman INVALID_INPUT; farklı numuneler arasında zaman serbest.",
    "equal-decimal-forms": "`-0`, `000.50`, `010`, `05.50`, `-0.0` sayısal değeriyle hesaplanır; hücreler aynen "
                           "taşınır; datum `-0` sıfırdır.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 0.5 → 1, 2.5 → 3, 0.75 → 0.8, 4.875 → 4.88, 1.333333335 → 1.33333334.",
    "maturity-name-case": "`Maturity` adlı girdi sütunu çakışma değildir, aynen taşınır.",
    "negative-time-temperature": "Eksi zamanlar ve eksi sıcaklıklar, eksi datum ile.",
    "no-intermediate-rounding": "Her satır kesin kümülatif değerden yuvarlanır: 0.4'lük katkılar 0, 0, 1, 1, 2, 2 "
                                "verir.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değerler (0.49999999, 0.50000001) en yakına.",
    "specimen-identity": "`A`, `a`, `\" A\"`, `\" \"`, `1`, `1.0` altı ayrı numunedir.",
    "trapezoid-mean": "Kırpma okumaya değil aralık ortalamasına uygulanır; olgunluk azalmaz.",
    "unrelated-columns": "Adı geçmeyen sütunlarda boş, `1e1`, `12:30` hücreler denetlenmez ve aynen taşınır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "equal-time"
OGRETI = ("Olgunluk, datumun üstündeki sıcaklık-zaman alanıdır: ardışık iki okuma arasındaki aralığın ortalama "
          "sıcaklığı (yamuk kuralı) datumdan çıkarılır, eksi ise 0 alınır ve aralık süresiyle çarpılır; katkılar "
          "numune başına tablo sırasıyla toplanır. Hesap kesindir; her satır yalnız sonda bir kez yarımda sıfırdan "
          "uzağa yuvarlanır. Bir numunede eşit ya da geri giden zaman, tek bir bozuk hücre bütün girdiyi reddeder.")
KAYNAK = ("Nurse-Saul olgunluk fonksiyonunun tanımı, M(t) = Σ (T_a − T_0) × Δt: N. J. Carino ve H. S. Lew, "
          "\"The Maturity Method: From Theory to Application\" (NIST, kamu malı) ve FHWA-HIF-07-004 olgunluk "
          "bölümü. Beklenen değerler beceri koşusundan önce elle hesaplandı (aralık ortalaması, datum farkı, çarpım, "
          "kümülatif toplam, yarımda yuvarlama); ayrıca yalnız aritmetik denetimi için tek tek çarpım ve toplamlar "
          "`fractions.Fraction` ile karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her numune için okumalar tablo sırasıyla alındı; aralık başına T_a = (T_(k−1) + T_k) / 2,
katkı = max(0, T_a − T_0) × Δt, M_k = M_(k−1) + katkı; ilk okuma 0. Her satır kesin M_k'den bir kez `decimals`
basamağına yarımda sıfırdan uzağa yuvarlandı ve tam `decimals` kesir basamağıyla yazıldı.
Sütun adları aksi yazılmadıkça `numune`, `saat`, `sicaklik`; sonuç sütunları girdi sütunları + `maturity`.

Varsayımlar ve notlar (sözleşmenin açık söylemediği ya da sınanamayan noktalar):
- Sonuç `{"table": {...}}` biçimindedir (sözleşmede yazılı).
- `decimals` için `1.0` (JSON ondalık sayı) sözleşmeye göre geçersizdir, ama vectors.json JCS ile yazıldığından
  `1.0` değeri `1` olarak yazılır ve girdi geçerli hâle gelir; bu yüzden bu durum için vektör yazılmadı. Yerine
  `"1"` (metin) geçersiz vektörü var.
- Ara değerlerin (Δt, T_a − T_0) 32 tam basamağı aşıp aşamayacağı sözleşmede açık değil; sınır yalnız
  yuvarlanmış sonuca yazılmış. Bu nokta için vektör yazılmadı.

## interleaved-specimens
Sözleşme örneği 1, T_0 = −10, decimals 1.
A: t 0 → 0.0. t 2: T_a = (20 + 24)/2 = 22; 32 × 2 = 64 → 64.0. t 4: T_a = 21; 31 × 2 = 62 → 126.0.
t 6: T_a = (18 − 12)/2 = 3; 13 × 2 = 26 → 152.0 (okuma −12 datumun altında, ortalama değil).
B: t 0 → 0.0. t 1.5: T_a = −13 < −10 → 0 → 0.0. t 3: T_a = −9.5; 0.5 × 1.5 = 0.75 → tam yarı → 0.8.

## single-specimen
Sözleşme örneği 2, T_0 = 0, decimals 2, `not` sütununda boş hücreler.
t 0 → 0.00. t 0.25: T_a 15.75 × 0.25 = 3.9375 → 3.94. t 1: T_a 15.15 × 0.75 = 11.3625 → M 15.3 → 15.30.
t 2.5: T_a 7.15 × 1.5 = 10.725 → M 26.025 → tam yarı → 26.03.

## decimals-range
decimals 0: örnek 2, T_0 = −10: katkılar 25.75 × 0.25 = 6.4375, 25.15 × 0.75 = 18.8625, 17.15 × 1.5 = 25.725;
kümülatif 0, 6.4375, 25.3, 51.025 → `0`, `6`, `25`, `51` (nokta yok).
decimals 8, T_0 = 0, numune D: (0, 1), (0.33333333, 1), (1, 2).
t 0.33333333: T_a 1 × 0.33333333 → 0.33333333. t 1: Δt = 0.66666667, T_a 1.5; 1.5 × 0.66666667 = 1.000000005;
M = 1.333333335 → 9. basamak 5, tam yarı → 1.33333334. İlk satır 0.00000000.
Geçersiz: decimals 9, −1, `"1"`.

## datum-clipping
T_0 = 0, decimals 8, numune S, (t, T): (0, −0.00000001), (1, 0.00000001), (2, 0.00000002), (3, −0.00000002),
(4, −0.00000001), (5, 0), (7, 0.00000001).
t 1: T_a = 0 = T_0 → 0 → 0.00000000. t 2: T_a = 0.000000015 × 1 → M 0.000000015 → 0.00000002.
t 3: T_a = 0 → 0 → 0.00000002. t 4: T_a = −0.000000015 → 0 → 0.00000002.
t 5: T_a = −0.000000005 (T_0'ın hemen altı) → 0 → 0.00000002.
t 7: T_a = 0.000000005 (T_0'ın hemen üstü) × Δt 2 = 0.00000001 → M 0.000000025 → tam yarı → 0.00000003.

## strictly-increasing-time
T_0 = 0, decimals 8. P: (1, 20), (1.00000001, 20): Δt 0.00000001 × 20 = 0.0000002 → 0.00000020.
Q (P'den sonra, daha küçük zamanlarla; numuneler arası sıra serbest): (0.5, 20), (0.50000001, −20):
T_a 0 → 0 → 0.00000000.
Geçersiz: A saatleri 0, 2, 2.0 (eşit); 0, 4, 2 (geri); 0, −0 (eşit, −0 sıfırdır).

## single-reading
T_0 = 0, decimals 0. Satırlar A(7, −40), B(0, 10), C(3, 5), B(2, 10).
A tek okuma → 0; B ilk → 0; C tek okuma → 0; B t 2: T_a 10 × 2 = 20 → 20.

## no-rows
Örnek 1 tablosu satırsız → columns + `maturity`, rows []. Satırsızken datum `-10` sayı tipi, decimals 9 ya da
tabloda olmayan `sicaklik2` sütunu → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. T_0 = 0, decimals 0.
A: (0, N), (1, N): T_a = N × 1 → N (32 basamak, geçerli).
B: (0, 2·10^17), (499999999999999.5, 2·10^17): 2·10^17 × 499999999999999.5 = 999999999999999 × 10^17
= 99999999999999900000000000000000 (32 basamak, geçerli).
decimals 1, A: (0, N.5), (1, N.5) → M = N.5 → `N.5` geçerli.
Geçersiz: B'de Δt = 5·10^14 → 2·10^17 × 5·10^14 = 10^32 (33 basamak). decimals 0 ile N.5 → half_up → 10^32.
(0, N), (1, N), (2, N): M_3 = 2N (33 basamak; önceki satırlar geçerli olsa da bütün girdi geçersiz).

## fraction-digits-max
T_0 = −0.12345678 (8 kesir), decimals 8, F: (0.5, 0.00000001), (0.75, 0.00000003).
T_a = 0.00000002; T_a − T_0 = 0.12345680; × 0.25 = 0.0308642 → 0.03086420. İlk satır 0.00000000.
Geçersiz: zaman `0.123456789`; datum `0.000000001` (9 kesir).

## half-up-tie
T_0 = 0, decimals 0, H: (0, 1), (0.5, 1), (2.5, 1), (3, 0), (4, 0).
t 0.5: 1 × 0.5 = 0.5 → 1 (half_even 0 olurdu). t 2.5: 1 × 2 → M 2.5 → 3 (half_even 2 olurdu).
t 3: T_a 0.5 × 0.5 = 0.25 → M 2.75 → 3. t 4: T_a 0 → M 2.75 → 3.

## not-a-tie
T_0 = 0, decimals 0, T sabit 1; zamanlar 0, 0.49999999, 0.50000001, 2.49999999, 2.50000001.
M = 0, 0.49999999, 0.50000001, 2.49999999, 2.50000001 → 0, 0, 1, 2, 3.

## no-intermediate-rounding
T_0 = 0, decimals 0, T sabit 0.4, zamanlar 0…5 (Δt 1): M = 0, 0.4, 0.8, 1.2, 1.6, 2.0 → 0, 0, 1, 1, 2, 2.
Yuvarlanmış önceki değere eklenseydi hep 0 olurdu.

## specimen-identity
T_0 = 0, decimals 0. Numuneler `A`, `a`, ` A`, ` ` (tek boşluk), `1`, `1.0`; her birinin ilk okuması t 0 → 0.
İkinci okumalar: A (1, 10): 10 × 1 = 10. a (2, 20): 20 × 2 = 40. ` A` (3, 30): 90. ` ` (1, 40): 40.
`1` (1, 50): 50. `1.0` (1, 60): 60. (`1` ile `1.0` ya da `A` ile ` A` birleştirilseydi eşit zaman olurdu.)

## unrelated-columns
Sütunlar `Maturity`, `numune`, `saat`, `sicaklik`, `x`; T_0 = 10, decimals 2. `Maturity` ve `x` hücreleri
(boş, `x`, `12:30`, `1e1`, ` `) denetlenmez.
S1: t 0 → 0.00. t 0.5: T_a 25; 15 × 0.5 = 7.5 → 7.50. t 1.25: T_a 15; 5 × 0.75 = 3.75 → M 11.25 → 11.25.

## equal-decimal-forms
T_0 = `-0` (0), decimals 3, K: (`-0`, `010`), (`000.50`, `-0.0`), (`1.0`, `05.50`).
t 0.5: T_a 5 × 0.5 = 2.5 → 2.500. t 1: T_a 2.75 × 0.5 = 1.375 → M 3.875 → 3.875. İlk satır 0.000.

## trapezoid-mean
T_0 = 0, decimals 0, Z: (0, −10), (1, 30), (2, −30), (3, −20), (4, 50).
t 1: T_a 10 → 10 (okuma 30 ya da okuma kırpılarak 15 değil). t 2: T_a 0 → 10. t 3: T_a −25 → 0 → 10
(azalmaz). t 4: T_a 15 → 25.

## negative-time-temperature
T_0 = −5, decimals 2, N: (−2, −3), (−0.5, −6), (0, −1), (1.5, −4.5).
t −0.5: Δt 1.5, T_a −4.5; 0.5 × 1.5 = 0.75 → 0.75. t 0: Δt 0.5, T_a −3.5; 1.5 × 0.5 = 0.75 → M 1.5 → 1.50.
t 1.5: Δt 1.5, T_a −2.75; 2.25 × 1.5 = 3.375 → M 4.875 → tam yarı → 4.88.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
NST = ["numune", "saat", "sicaklik"]
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar + ["maturity"], satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def G(satirlar, datum, ondalik, sutunlar=NST, numune="numune", zaman="saat", sicaklik="sicaklik"):
    return {"table": T(sutunlar, satirlar), "specimen_column": numune, "time_column": zaman,
            "temperature_column": sicaklik, "datum_temperature": datum, "decimals": ondalik}


def TEK(ad, okumalar):
    return [[ad, t, s] for t, s in okumalar]


N = "9" * 32
IKI17 = "2" + "0" * 17
ORNEK1 = [["A", "0", "20"], ["A", "2", "24"], ["B", "0", "-15"], ["A", "4", "18"], ["B", "1.5", "-11"],
          ["A", "6", "-12"], ["B", "3", "-8"]]
ORNEK2_SUT = ["not", "sensor", "t", "T"]
ORNEK2 = [["", "K1", "0", "15.5"], ["", "K1", "0.25", "16"], ["ara", "K1", "1", "14.3"], ["", "K1", "2.5", "0"]]
O2 = lambda datum, ondalik: G(ORNEK2, datum, ondalik, ORNEK2_SUT, "sensor", "t", "T")  # noqa: E731
TABAN = [["A", "0", "20"], ["A", "2", "24"]]
ONDALIK8 = TEK("D", [("0", "1"), ("0.33333333", "1"), ("1", "2")])
KIRPMA = TEK("S", [("0", "-0.00000001"), ("1", "0.00000001"), ("2", "0.00000002"), ("3", "-0.00000002"),
                   ("4", "-0.00000001"), ("5", "0"), ("7", "0.00000001")])
ARTIS = [["P", "1", "20"], ["P", "1.00000001", "20"], ["Q", "0.5", "20"], ["Q", "0.50000001", "-20"]]
TEKOKUMA = [["A", "7", "-40"], ["B", "0", "10"], ["C", "3", "5"], ["B", "2", "10"]]
BUYUK = [["A", "0", N], ["B", "0", IKI17], ["A", "1", N], ["B", "499999999999999.5", IKI17]]
YARIM = TEK("A", [("0", N + ".5"), ("1", N + ".5")])
KESIR = TEK("F", [("0.5", "0.00000001"), ("0.75", "0.00000003")])
YARI = TEK("H", [("0", "1"), ("0.5", "1"), ("2.5", "1"), ("3", "0"), ("4", "0")])
YAKIN = TEK("Y", [(t, "1") for t in ("0", "0.49999999", "0.50000001", "2.49999999", "2.50000001")])
ARA = TEK("R", [(str(t), "0.4") for t in range(6)])
KIMLIK = [["A", "0", "10"], ["a", "0", "20"], [" A", "0", "30"], [" ", "0", "40"], ["1", "0", "50"],
          ["1.0", "0", "60"], ["A", "1", "10"], ["a", "2", "20"], [" A", "3", "30"], [" ", "1", "40"],
          ["1", "1", "50"], ["1.0", "1", "60"]]
ILGISIZ_SUT = ["Maturity", "numune", "saat", "sicaklik", "x"]
ILGISIZ = [["", "S1", "0", "30", "1e1"], ["x", "S1", "0.5", "20", ""], ["12:30", "S1", "1.25", "10", " "]]
YAZIM = TEK("K", [("-0", "010"), ("000.50", "-0.0"), ("1.0", "05.50")])
YAMUK = TEK("Z", [("0", "-10"), ("1", "30"), ("2", "-30"), ("3", "-20"), ("4", "50")])
EKSI = TEK("N", [("-2", "-3"), ("-0.5", "-6"), ("0", "-1"), ("1.5", "-4.5")])

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical",
     "covers": ["half-up-tie", "interleaved-specimens", "trapezoid-mean"], "oracle": "interleaved-specimens",
     "input": G(ORNEK1, "-10", 1),
     "expected": SONUC(NST, EK(ORNEK1, ["0.0", "64.0", "0.0", "126.0", "0.0", "152.0", "0.8"]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["half-up-tie", "single-specimen", "unrelated-columns"],
     "oracle": "single-specimen", "input": O2("0", 2),
     "expected": SONUC(ORNEK2_SUT, EK(ORNEK2, ["0.00", "3.94", "15.30", "26.03"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "single-specimen"],
     "oracle": "decimals-range", "input": O2("-10", 0),
     "expected": SONUC(ORNEK2_SUT, EK(ORNEK2, ["0", "6", "25", "51"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": G(ONDALIK8, "0", 8),
     "expected": SONUC(NST, EK(ONDALIK8, ["0.00000000", "0.33333333", "1.33333334"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(TABAN, "-10", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(TABAN, "-10", -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(TABAN, "-10", "1")},
    {"id": "datum-clipping", "case": "boundary", "covers": ["datum-clipping"], "oracle": "datum-clipping",
     "input": G(KIRPMA, "0", 8),
     "expected": SONUC(NST, EK(KIRPMA, ["0.00000000", "0.00000000", "0.00000002", "0.00000002", "0.00000002",
                                        "0.00000002", "0.00000003"]))},
    {"id": "time-min-increment", "case": "boundary", "covers": ["interleaved-specimens", "strictly-increasing-time"],
     "oracle": "strictly-increasing-time", "input": G(ARTIS, "0", 8),
     "expected": SONUC(NST, EK(ARTIS, ["0.00000000", "0.00000020", "0.00000000", "0.00000000"]))},
    {"id": "equal-time", "case": "invalid", "covers": ["strictly-increasing-time"], "oracle": "sozlesme",
     "input": G(TABAN + [["A", "2.0", "22"]], "-10", 1)},
    {"id": "time-goes-back", "case": "invalid", "covers": ["strictly-increasing-time"], "oracle": "sozlesme",
     "input": G([["A", "0", "20"], ["A", "4", "24"], ["A", "2", "22"]], "-10", 1)},
    {"id": "equal-time-negative-zero", "case": "invalid", "covers": ["equal-decimal-forms", "strictly-increasing-time"],
     "oracle": "sozlesme", "input": G([["A", "0", "20"], ["A", "-0", "24"]], "-10", 1)},
    {"id": "single-reading", "case": "boundary", "covers": ["single-reading"], "oracle": "single-reading",
     "input": G(TEKOKUMA, "0", 0), "expected": SONUC(NST, EK(TEKOKUMA, ["0", "0", "0", "20"]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G([], "-10", 1), "expected": SONUC(NST, [])},
    {"id": "no-rows-datum-number", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G([], -10, 1)},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": G([], "-10", 9)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G([], "-10", 1, sicaklik="sicaklik2")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": G(BUYUK, "0", 0),
     "expected": SONUC(NST, EK(BUYUK, ["0", "0", N, "999999999999999" + "0" * 17]))},
    {"id": "integer-digits-max-fraction", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": G(YARIM, "0", 1),
     "expected": SONUC(NST, EK(YARIM, ["0.0", N + ".5"]))},
    {"id": "integer-digits-over-product", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(TEK("B", [("0", IKI17), ("500000000000000", IKI17)]), "0", 0)},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "sozlesme", "input": G(YARIM, "0", 0)},
    {"id": "integer-digits-over-cumulative", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": G(TEK("A", [("0", N), ("1", N), ("2", N)]), "0", 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": G(KESIR, "-0.12345678", 8),
     "expected": SONUC(NST, EK(KESIR, ["0.00000000", "0.03086420"]))},
    {"id": "fraction-digits-over-time", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": G(TEK("F", [("0.5", "0.00000001"), ("0.123456789", "0.00000003")]), "-0.12345678", 8)},
    {"id": "fraction-digits-over-datum", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": G(KESIR, "0.000000001", 8)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["decimals-range", "half-up-tie"], "oracle": "half-up-tie",
     "input": G(YARI, "0", 0), "expected": SONUC(NST, EK(YARI, ["0", "1", "3", "3", "3"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": G(YAKIN, "0", 0), "expected": SONUC(NST, EK(YAKIN, ["0", "0", "1", "2", "3"]))},
    {"id": "no-intermediate-rounding", "case": "edge", "covers": ["no-intermediate-rounding"],
     "oracle": "no-intermediate-rounding", "input": G(ARA, "0", 0),
     "expected": SONUC(NST, EK(ARA, ["0", "0", "1", "1", "2", "2"]))},
    {"id": "specimen-identity", "case": "edge", "covers": ["interleaved-specimens", "specimen-identity"],
     "oracle": "specimen-identity", "input": G(KIMLIK, "0", 0),
     "expected": SONUC(NST, EK(KIMLIK, ["0"] * 6 + ["10", "40", "90", "40", "50", "60"]))},
    {"id": "unrelated-columns", "case": "edge", "covers": ["maturity-name-case", "unrelated-columns"],
     "oracle": "unrelated-columns", "input": G(ILGISIZ, "10", 2, ILGISIZ_SUT),
     "expected": SONUC(ILGISIZ_SUT, EK(ILGISIZ, ["0.00", "7.50", "11.25"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": G(YAZIM, "-0", 3), "expected": SONUC(NST, EK(YAZIM, ["0.000", "2.500", "3.875"]))},
    {"id": "trapezoid-mean", "case": "edge", "covers": ["trapezoid-mean"], "oracle": "trapezoid-mean",
     "input": G(YAMUK, "0", 0), "expected": SONUC(NST, EK(YAMUK, ["0", "10", "10", "10", "25"]))},
    {"id": "negative-time-temperature", "case": "edge", "covers": ["half-up-tie", "negative-time-temperature"],
     "oracle": "negative-time-temperature", "input": G(EKSI, "-5", 2),
     "expected": SONUC(NST, EK(EKSI, ["0.00", "0.75", "1.50", "4.88"]))},
    # önkoşullar ve şema
    {"id": "specimen-empty", "case": "invalid", "oracle": "sozlesme",
     "input": G(TABAN + [["", "1", "20"]], "-10", 1)},
    {"id": "time-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": G([["A", "0", "20"], ["A", " 2", "24"]], "-10", 1)},
    {"id": "temperature-comma-late-row", "case": "invalid", "oracle": "sozlesme",
     "input": G(TABAN + [["B", "0", "20"], ["B", "1", "20,5"]], "-10", 1)},
    {"id": "datum-missing", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in G(TABAN, "-10", 1).items() if k != "datum_temperature"}},
    {"id": "same-time-temperature-column", "case": "invalid", "oracle": "sozlesme",
     "input": G(TABAN, "-10", 1, sicaklik="saat")},
    {"id": "maturity-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": G([r + ["x"] for r in TABAN], "-10", 1, NST + ["maturity"])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(TABAN, "-10", 1), "function": "arrhenius"}},
]
