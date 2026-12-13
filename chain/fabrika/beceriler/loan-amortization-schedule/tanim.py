from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "loan-amortization-schedule"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Build an equal-installment (annuity) repayment schedule for every loan in the shared table from "
            "principal, periodic rate and term, rounded half-up to the given decimals, one row per period.")
GOVDE = (
    "Kredi tablosundaki her kredi için anapara, dönem faiz oranı ve vadeden eşit taksitli (annüite) ödeme planını "
    "kuruş yuvarlamasıyla üretir ve kredi başına her dönem bir satır olan yeni bir tablo döndürür. Kaynak: eşit "
    "taksitli kredi formülü, taksit = P·i / (1 − (1 + i)^−n); 12 CFR Part 1026 (Regulation Z) Ek J aktüeryal "
    "yöntemi: her ödeme önce kalan borca işleyen dönem faizine, kalanı anaparaya sayılır. Yuvarlama ve son taksit "
    "düzeltmesi bu sözleşmenin kuralıdır.\n\n"
    "Girdi: `table`, `loan_id_column`, `principal_column`, `rate_column`, `periods_column` ve `decimals` (0–8 JSON "
    "tam sayısı, satır olmasa da doğrulanır); hepsi zorunlu, başka alan yok; dört sütun adı birbirinden farklıdır.\n\n"
    "- Bir satır = bir kredi. Masraf, sigorta, ara ödeme, erken kapama, değişken faiz, ödemesiz dönem ve yıllık "
    "orandan dönem oranına dönüşüm yoktur; para birimi ve dönem süresi dönüştürülmez.\n"
    "- Anapara P: ondalık metin, > 0, P × 10^`decimals` tam sayı (`decimals` 2 iken `1000.5` geçerli, `1000.005` "
    "geçersiz).\n"
    "- Oran i: dönem başına oran, yüzde değil (%1 → `0.01`); 0 ≤ i ≤ 1; `0`, `0.0`, `-0` faizsizdir.\n"
    "- Vade n: tam sayı değerli ondalık metin (`12.0` = 12), 1 ≤ n ≤ 600. Bütün kredilerin n toplamı en çok 6000.\n"
    "- Kimlik: boş olmayan metin, en çok 64 Unicode kod noktası, tablo içinde birebir dizgi eşitliğiyle benzersiz "
    "(`K1`, `k1`, `\" K1\"` ayrı; yalnız boşluktan oluşan kimlik geçerli); hücreye birebir yazılır.\n\n"
    "Hesap (kesin kesir, kayan nokta yok): R(x) = `decimals` basamağa `half_up`. i > 0 ise A = R(P·i / (1 − "
    "(1 + i)^−n)), i = 0 ise A = R(P / n). B₀ = P; k = 1 … n: Iₖ = R(Bₖ₋₁ × i); k < n ise Tₖ = A, Cₖ = A − Iₖ, "
    "Bₖ = Bₖ₋₁ − Cₖ; son dönemde Cₙ = Bₙ₋₁, Tₙ = Iₙ + Bₙ₋₁, Bₙ = 0. k < n için Bₖ < 0 olursa girdi geçersizdir; "
    "Bₖ = 0 geçerlidir. Herhangi bir çıkış değeri 32'den fazla tam basamak taşırsa girdi geçersizdir.\n\n"
    "Çıkış sütunları: `loan_id_column` (girdideki adıyla), `period`, `payment`, `interest`, `principal_paid`, "
    "`balance`; krediler girdi sırasıyla, dönemler 1'den n'ye. `period` baştaki sıfırsız tam sayı; para değerleri "
    "tam `decimals` kesir basamağıyla (`decimals` 0 ise noktasız), `-0` yazılmaz. Girdinin diğer sütunları "
    "taşınmaz ve denetlenmez; `loan_id_column` sabit çıkış adlarından biriyse girdi geçersizdir.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`; adı geçen dört sütun tabloda var; her "
    "satır başlık genişliğinde. Kurala uymayan tek bir hücre ya da tek bir kredi bütün girdiyi INVALID_INPUT yapar; "
    "kısmi sonuç yazılmaz. Satırsız tablo: altı sütunlu satırsız sonuç.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "loan_id_column", "principal_column", "rate_column", "periods_column", "decimals"],
    "description": "Kredi tablosu, kimlik, anapara, dönem oranı ve vade sütunlarının adları, kesir basamağı.",
    "properties": {
        "table": TABLO, "loan_id_column": SUTUN_ADI, "principal_column": SUTUN_ADI, "rate_column": SUTUN_ADI,
        "periods_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["interest-bearing", "multi-loan", "zero-rate"]
SINIRLAR = ["decimals-range", "id-length", "integer-digits-max", "negative-balance", "no-rows", "periods-range",
            "principal-range", "rate-range", "total-rows-max"]
UCLAR = ["decimal-forms", "extra-columns", "half-up-tie", "id-exact", "last-payment-adjust", "zero-payment"]
KAPSAM = {
    "interest-bearing": "Faizli tek kredi: sözleşme Örnek 1 (1000, %1, 3 dönem) ve 10000, %1, 12 dönemlik plan.",
    "multi-loan": "İki kredi girdi sırasıyla ardışık satırlarda; faizli ve faizsiz kredi bir arada.",
    "zero-rate": "i = 0: A = R(P / n), faiz her dönem sıfır, son taksit kalanı kapatır.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 (satırsız tabloda), -1 ve `\"2\"` "
                      "INVALID_INPUT.",
    "rate-range": "Oran 1 (%100) ve 0.00000001 geçerli; 1.00000001 ve -0.00000001 INVALID_INPUT.",
    "periods-range": "n = 1 (taksit I₁ + P) ve n = 600 geçerli; 0, 601 ve 12.5 INVALID_INPUT.",
    "principal-range": "`decimals` 2 iken P = 0.01 ve `1000.5` = `1000.50` geçerli; `0.00` ve `1000.005` "
                       "INVALID_INPUT.",
    "total-rows-max": "10 kredi × 600 dönem = 6000 çıkış satırı geçerli; 6001 INVALID_INPUT.",
    "id-length": "64 kod noktalı kimlik (`ç` × 64 dahil) geçerli; 65 kod noktası INVALID_INPUT.",
    "negative-balance": "Kalan son dönemden önce tam 0 olabilir (Örnek 4); 0'ın altına inerse (faizsiz ve faizli) "
                        "INVALID_INPUT.",
    "integer-digits-max": "n = 1, i = 1: taksit 2P; 32 tam basamaklı taksit geçerli, 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: altı sütunlu satırsız sonuç; `decimals` yine doğrulanır.",
    "half-up-tie": "Tam yarılar yukarı: faiz 1.005 → 1.01, 0.505 → 0.51; taksit 0.125 → 0.13.",
    "last-payment-adjust": "Son taksit A'dan büyük (340.03), küçük (888.47, 0.09) ya da eşit (51.01) olabilir.",
    "zero-payment": "A = R(·) = 0 olabilir (faizsiz ve faizli); kalan son dönemde tek seferde ödenir.",
    "decimal-forms": "`0012`, `1000.0` (`decimals` 0), `-0`, `0.0`, `0.010`, `3.0`, `002` sayısal değeriyle "
                     "okunur.",
    "id-exact": "`K1`, `k1`, `\" K1\"` ve `\" \"` dört ayrı kimlik; hücreye birebir yazılır.",
    "extra-columns": "Adı geçmeyen sütunlar (boş ya da sayı olmayan hücreli, `payment`/`balance`/`period` adlı) "
                     "denetlenmez ve taşınmaz.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "negative-balance"
OGRETI = ("Taksit annüite formülüyle kesin kesir olarak hesaplanır ve bir kez yuvarlanır. Her dönem faiz kalan "
          "borçtan hesaplanıp yuvarlanır, taksitin kalanı anaparaya gider. Son dönem kalan borcun tamamını kapatır, "
          "bu yüzden son taksit yuvarlama farkı kadar A'dan sapabilir. Kalan son dönemden önce sıfırın altına "
          "inerse plan kurulmaz.")
KAYNAK = ("Annüite formülü genel finans bilgisi; aktüeryal yöntem 12 CFR Part 1026 (Regulation Z) Ek J. Yuvarlama "
          "ve son taksit düzeltmesi sözleşmenin kuralıdır. Beklenen planlar beceri koşusundan önce elle hesaplandı "
          "(kuvvetler ve bölmeler kesir olarak); yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` "
          "hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. R(x) = ⌊x·10^d + 1/2⌋ / 10^d. i > 0 ise A = R(P·i·(1+i)^n / ((1+i)^n − 1)), i = 0 ise
A = R(P / n). Her dönem I = R(B·i); k < n: T = A, C = A − I, B ← B − C; son dönem: C = B, T = I + B, B = 0.
Satırlar: kimlik, period, payment (T), interest (I), principal_paid (C), balance (B).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `decimals` için `2.0` geçersiz vektörü yazılmadı: vectors.json JCS ile yazıldığından `2.0`, `2` olur ve
  girdi geçerli hâle gelir. Yalnız metin `"2"` sınandı.
- Satırsız tabloda sütun varlığı, sütun adlarının farklılığı ve sabit ad kuralı sınanmadı (sözleşme satırsız
  tablo için yalnız `decimals` doğrulamasını açıkça yazıyor).
- 6000 satır sınırındaki çıkış, uzun kimlik ve 32 basamaklı değerlerle künyenin 524288 baytlık çıkış sınırını
  aşabilir; sözleşme bu etkileşimde sessiz, sınır vektörü kısa kimlik ve tek basamaklı değerlerle yazıldı.

## interest-bearing
Örnek 1: P = 1000, i = 0.01, n = 3, d = 2. (1.01)³ = 1.030301; A = 10.30301 / 0.030301 = 340.02211… → 340.02.
k1: I = 10 → 10.00, C = 330.02, B = 669.98. k2: I = 6.6998 → 6.70, C = 333.32, B = 336.66.
k3 (son): I = 3.3666 → 3.37, C = 336.66, T = 340.03, B = 0.00. ΣC = 1000.00.

## monthly-12
P = 10000, i = 0.01, n = 12, d = 2. (1.01)^12 = 1.126825030131969720661201;
A = 100 × 1.1268250301… / 0.1268250301… = 888.48788678… → 888.49.
B·i kesin değerleri ve yuvarlanmış faiz:
k1: 100 → 100.00, C 788.49, B 9211.51. k2: 92.1151 → 92.12, C 796.37, B 8415.14.
k3: 84.1514 → 84.15, C 804.34, B 7610.80. k4: 76.108 → 76.11, C 812.38, B 6798.42.
k5: 67.9842 → 67.98, C 820.51, B 5977.91. k6: 59.7791 → 59.78, C 828.71, B 5149.20.
k7: 51.492 → 51.49, C 837.00, B 4312.20. k8: 43.122 → 43.12, C 845.37, B 3466.83.
k9: 34.6683 → 34.67, C 853.82, B 2613.01. k10: 26.1301 → 26.13, C 862.36, B 1750.65.
k11: 17.5065 → 17.51, C 870.98, B 879.67.
k12 (son): 8.7967 → 8.80, C 879.67, T = 8.80 + 879.67 = 888.47 (A'dan 0.02 az), B 0.00.
Denetim: ΣC = 10000.00.

## multi-loan
Örnek 2, d = 2; `not` sütunu taşınmaz. `A`: P = 100.50, i = 0.01, n = 2: (1.01)² = 1.0201;
A = 1.025201 / 0.0201 = 51.0050248… → 51.01. k1: I = 1.005 → 1.01 (tam yarı), C = 50.00, B = 50.50.
k2 (son): I = 0.505 → 0.51 (tam yarı), C = 50.50, T = 51.01 (= A), B = 0.00.
`B`: P = 100, i = 0, n = `3.0` = 3: A = R(33.333…) = 33.33. k1: C 33.33, B 66.67; k2: C 33.33, B 33.34;
k3 (son): C = 33.34, T = 33.34, B = 0.00. Faiz her dönem 0.00.

## decimals-range
d = 0, Örnek 3: P = 1000, i = 0, n = 3: A = R(333.333…) = 333; satırlar 333/0/333/667, 333/0/333/334,
son 334/0/334/0.
d = 8: P = 1, i = 0.1, n = 3. (1.1)³ = 1.331; A = 0.1331 / 0.331 = 0.402114803… → 0.40211480.
k1: I = 0.1 → 0.10000000, C = 0.30211480, B = 0.69788520.
k2: I = 0.069788520 → 0.06978852, C = 0.33232628, B = 0.36555892.
k3 (son): I = 0.036555892 → 0.03655589, C = 0.36555892, T = 0.40211481, B = 0.00000000.
`decimals` 9 (satırsız tabloda), -1 ve metin `"2"` → INVALID_INPUT.

## rate-range
i = 1: P = 100, n = 2, d = 2. (1+i)² = 4; A = 100 × 1 × 4 / 3 = 133.333… → 133.33.
k1: I = 100.00, C = 33.33, B = 66.67. k2 (son): I = 66.67, C = 66.67, T = 133.34, B = 0.00.
i = 0.00000001: P = 1000, n = 2, d = 2. A = 1000·i·(1+i)² / ((1+i)² − 1) = 1000·(1+i)² / (2 + i)
= 500.0000075… → 500.00. k1: I = R(0.00001) = 0.00, C = 500.00, B = 500.00.
k2 (son): I = R(0.000005) = 0.00, C = 500.00, T = 500.00, B = 0.00.
i = 1.00000001 ve -0.00000001 → INVALID_INPUT.

## periods-range
n = 1: P = 1000, i = 0.05, d = 2: I = 50.00, C = 1000.00, T = 1050.00, B = 0.00.
n = 1, i = 0: P = 250: I = 0.00, C = 250.00, T = 250.00, B = 0.00.
n = 600 total-rows-max vektöründe. n = 0, 601, 12.5 → INVALID_INPUT.

## principal-range
d = 2. `M`: P = 0.01, i = 0.01, n = 2: A = 0.01 × 1.0201 / 0.0201 = 0.0050751… → 0.01.
k1: I = R(0.0001) = 0.00, C = 0.01, B = 0.00. k2 (son): I = 0.00, C = 0.00, T = 0.00, B = 0.00.
`N` (P = `1000.5`) ve `O` (P = `1000.50`), i = 0.02, n = 3: (1.02)³ = 1.061208;
A = 20.01 × 1.061208 / 0.061208 = 21.23477208 / 0.061208 = 346.928049… → 346.93.
k1: I = 20.01, C = 326.92, B = 673.58. k2: I = 13.4716 → 13.47, C = 333.46, B = 340.12.
k3 (son): I = 6.8024 → 6.80, C = 340.12, T = 346.92, B = 0.00. İki kredi aynı plan.
P = `0.00` ve `1000.005` (d = 2) → INVALID_INPUT.

## total-rows-max
10 kredi `L0` … `L9`, her biri P = 600, i = 0, n = 600, d = 0: A = R(1) = 1. k < 600: T 1, I 0, C 1,
B = 600 − k. k = 600 (son): B₅₉₉ = 1, C = 1, T = 1, B = 0. Toplam 6000 satır.
Aynı 10 kredi + n = 1'lik 11. kredi = 6001 satır → INVALID_INPUT.

## id-length
Kimlikler `ç` × 64 ve `x` × 64 (64 kod noktası), P = 5, i = 0, n = 1, d = 0: satır 1/5/0/5/0.
`ç` × 65 → INVALID_INPUT.

## integer-digits-max
P = 3·10^31 (32 basamak), i = 1, n = 1, d = 0: I = 3·10^31, C = 3·10^31, T = 6·10^31 (32 basamak), B = 0.
P = 5·10^31 → T = 10^32 (33 basamak) → INVALID_INPUT.

## no-rows
Örnek 5: satırsız tablo, d = 2 → altı sütunlu satırsız sonuç.

## negative-balance
Örnek 4: P = 2, i = 0, n = 3, d = 0: A = R(0.666…) = 1. k1: B 1; k2: B 0; k3 (son): C 0, T 0, B 0. Geçerli.
Örnek 6: P = 3, i = 0, n = 5, d = 0: A = R(0.6) = 1; B 2, 1, 0, −1 (k = 4) → INVALID_INPUT.
P = 3, i = 0.01, n = 5, d = 0: A = R(0.6181…) = 1; I₁ = R(0.03) = 0, B 2; I₂ = R(0.02) = 0, B 1;
I₃ = R(0.01) = 0, B 0; I₄ = 0, B −1 (k = 4) → INVALID_INPUT.

## half-up-tie
P = 1, i = 0, n = 8, d = 2: A = R(0.125) = 0.13 (tam yarı, yukarı). k1…k7: C 0.13, B 0.87, 0.74, 0.61,
0.48, 0.35, 0.22, 0.09. k8 (son): C = 0.09, T = 0.09 (A'dan küçük), B = 0.00.

## zero-payment
d = 0. `F0`: P = 1, i = 0, n = 3: A = R(0.333…) = 0. k1, k2: T 0, C 0, B 1. k3 (son): C 1, T 1, B 0.
`F1`: P = 1, i = 0.01, n = 5: A = R(1·0.01·1.0510100501 / 0.0510100501) = R(0.2060…) = 0.
Her dönem I = R(0.01) = 0; k1…k4: T 0, C 0, B 1. k5 (son): C 1, T 1, B 0.

## decimal-forms
d = 0. `D1`: P `0012` = 12, i `0.0`, n `3.0` = 3: A = 4; satırlar 4/0/4/8, 4/0/4/4, son 4/0/4/0.
`D2`: P `1000.0` = 1000 (d = 0 iken geçerli), i `-0`, n `002` = 2: A = 500; 500/0/500/500, son 500/0/500/0.
`D3`: P `100`, i `0.010` = 0.01, n `1`: I = 1, C = 100, T = 101, B = 0.

## id-exact
d = 0, her kredi P = 1, i = 0, n = 1: satır 1/1/0/1/0. Kimlikler `K1`, `k1`, ` K1`, ` ` ayrı ve birebir yazılır.

## extra-columns
Tablo sütunları `payment`, `kimlik`, `P`, `i`, `n`, `balance`, `period`; `payment`, `balance`, `period`
hücreleri boş ya da `abc` (denetlenmez, taşınmaz). Kimlik sütunu `kimlik`. d = 2: `E1` P = 100, i = 0, n = 2:
A = 50.00; 50.00/0.00/50.00/50.00, son 50.00/0.00/50.00/0.00.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
G = lambda tablo, ondalik, kimlik="id", p="P", i="i", n="n": {  # noqa: E731
    "table": tablo, "loan_id_column": kimlik, "principal_column": p, "rate_column": i, "periods_column": n,
    "decimals": ondalik}
CIKIS = ["period", "payment", "interest", "principal_paid", "balance"]
SONUC = lambda satirlar, kimlik="id": {"table": T([kimlik] + CIKIS, satirlar)}  # noqa: E731
GS = ["id", "P", "i", "n"]
PLAN = lambda kimlik, satirlar: [[kimlik, str(k + 1)] + list(s) for k, s in enumerate(satirlar)]  # noqa: E731

AYLIK = [("888.49", "100.00", "788.49", "9211.51"), ("888.49", "92.12", "796.37", "8415.14"),
         ("888.49", "84.15", "804.34", "7610.80"), ("888.49", "76.11", "812.38", "6798.42"),
         ("888.49", "67.98", "820.51", "5977.91"), ("888.49", "59.78", "828.71", "5149.20"),
         ("888.49", "51.49", "837.00", "4312.20"), ("888.49", "43.12", "845.37", "3466.83"),
         ("888.49", "34.67", "853.82", "2613.01"), ("888.49", "26.13", "862.36", "1750.65"),
         ("888.49", "17.51", "870.98", "879.67"), ("888.47", "8.80", "879.67", "0.00")]
ON_KREDI = [["L" + str(j), "600", "0", "600"] for j in range(10)]
ON_PLAN = [["L" + str(j), str(k), "1", "0", "1", str(600 - k)] for j in range(10) for k in range(1, 601)]
UC = "3" + "0" * 31
BES = "5" + "0" * 31
CE64, CE65, X64 = "ç" * 64, "ç" * 65, "x" * 64
ARTI = [("346.93", "20.01", "326.92", "673.58"), ("346.93", "13.47", "333.46", "340.12"),
        ("346.92", "6.80", "340.12", "0.00")]
VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "covers": ["interest-bearing", "last-payment-adjust"],
     "oracle": "interest-bearing",
     "input": G(T(["kredi", "anapara", "oran", "vade"], [["K1", "1000", "0.01", "3"]]), 2, "kredi", "anapara",
                "oran", "vade"),
     "expected": SONUC([["K1", "1", "340.02", "10.00", "330.02", "669.98"],
                        ["K1", "2", "340.02", "6.70", "333.32", "336.66"],
                        ["K1", "3", "340.03", "3.37", "336.66", "0.00"]], "kredi")},
    {"id": "monthly-12", "case": "typical", "covers": ["interest-bearing", "last-payment-adjust"],
     "oracle": "monthly-12",
     "input": G(T(GS, [["H12", "10000", "0.01", "12"]]), 2),
     "expected": SONUC(PLAN("H12", AYLIK))},
    {"id": "multi-loan", "case": "typical",
     "covers": ["extra-columns", "half-up-tie", "last-payment-adjust", "multi-loan", "zero-rate"],
     "oracle": "multi-loan",
     "input": G(T(["id", "P", "i", "n", "not"], [["A", "100.50", "0.01", "2", ""], ["B", "100", "0", "3.0", "x"]]),
                2),
     "expected": SONUC([["A", "1", "51.01", "1.01", "50.00", "50.50"], ["A", "2", "51.01", "0.51", "50.50", "0.00"],
                        ["B", "1", "33.33", "0.00", "33.33", "66.67"], ["B", "2", "33.33", "0.00", "33.33", "33.34"],
                        ["B", "3", "33.34", "0.00", "33.34", "0.00"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "zero-rate"], "oracle": "decimals-range",
     "input": G(T(["k", "p", "r", "v"], [["Z", "1000", "0", "3"]]), 0, "k", "p", "r", "v"),
     "expected": SONUC([["Z", "1", "333", "0", "333", "667"], ["Z", "2", "333", "0", "333", "334"],
                        ["Z", "3", "334", "0", "334", "0"]], "k")},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": G(T(GS, [["S8", "1", "0.1", "3"]]), 8),
     "expected": SONUC([["S8", "1", "0.40211480", "0.10000000", "0.30211480", "0.69788520"],
                        ["S8", "2", "0.40211480", "0.06978852", "0.33232628", "0.36555892"],
                        ["S8", "3", "0.40211481", "0.03655589", "0.36555892", "0.00000000"]])},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": G(T(GS, []), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "100", "0", "1"]]), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "100", "0", "1"]]), "2")},
    {"id": "rate-one", "case": "boundary", "covers": ["rate-range"], "oracle": "rate-range",
     "input": G(T(GS, [["R1", "100", "1", "2"]]), 2),
     "expected": SONUC([["R1", "1", "133.33", "100.00", "33.33", "66.67"],
                        ["R1", "2", "133.34", "66.67", "66.67", "0.00"]])},
    {"id": "rate-tiny", "case": "boundary", "covers": ["rate-range"], "oracle": "rate-range",
     "input": G(T(GS, [["R0", "1000", "0.00000001", "2"]]), 2),
     "expected": SONUC([["R0", "1", "500.00", "0.00", "500.00", "500.00"],
                        ["R0", "2", "500.00", "0.00", "500.00", "0.00"]])},
    {"id": "rate-over-one", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["R2", "100", "1.00000001", "2"]]), 2)},
    {"id": "rate-negative", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["R3", "100", "-0.00000001", "2"]]), 2)},
    {"id": "periods-one", "case": "boundary", "covers": ["periods-range"], "oracle": "periods-range",
     "input": G(T(GS, [["N1", "1000", "0.05", "1"], ["N2", "250", "0", "1"]]), 2),
     "expected": SONUC([["N1", "1", "1050.00", "50.00", "1000.00", "0.00"],
                        ["N2", "1", "250.00", "0.00", "250.00", "0.00"]])},
    {"id": "periods-zero", "case": "invalid", "covers": ["periods-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["N0", "100", "0.01", "0"]]), 2)},
    {"id": "periods-over", "case": "invalid", "covers": ["periods-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["N601", "601", "0", "601"]]), 0)},
    {"id": "periods-fraction", "case": "invalid", "covers": ["periods-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["NF", "100", "0.01", "12.5"]]), 2)},
    {"id": "principal-range", "case": "boundary", "covers": ["negative-balance", "principal-range"],
     "oracle": "principal-range",
     "input": G(T(GS, [["M", "0.01", "0.01", "2"], ["N", "1000.5", "0.02", "3"], ["O", "1000.50", "0.02", "3"]]),
                2),
     "expected": SONUC([["M", "1", "0.01", "0.00", "0.01", "0.00"], ["M", "2", "0.00", "0.00", "0.00", "0.00"]]
                       + PLAN("N", ARTI) + PLAN("O", ARTI))},
    {"id": "principal-zero", "case": "invalid", "covers": ["principal-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["P0", "0.00", "0.01", "2"]]), 2)},
    {"id": "principal-scale-over", "case": "invalid", "covers": ["principal-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["P3", "1000.005", "0.01", "2"]]), 2)},
    {"id": "total-rows-max", "case": "boundary", "covers": ["periods-range", "total-rows-max", "zero-rate"],
     "oracle": "total-rows-max",
     "input": G(T(GS, ON_KREDI), 0), "expected": SONUC(ON_PLAN)},
    {"id": "total-rows-over", "case": "invalid", "covers": ["total-rows-max"], "oracle": "sozlesme",
     "input": G(T(GS, ON_KREDI + [["L10", "1", "0", "1"]]), 0)},
    {"id": "id-length-max", "case": "boundary", "covers": ["id-length"], "oracle": "id-length",
     "input": G(T(GS, [[CE64, "5", "0", "1"], [X64, "5", "0", "1"]]), 0),
     "expected": SONUC([[CE64, "1", "5", "0", "5", "0"], [X64, "1", "5", "0", "5", "0"]])},
    {"id": "id-too-long", "case": "invalid", "covers": ["id-length"], "oracle": "sozlesme",
     "input": G(T(GS, [[CE65, "5", "0", "1"]]), 0)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "rate-range"],
     "oracle": "integer-digits-max",
     "input": G(T(GS, [["G", UC, "1", "1"]]), 0),
     "expected": SONUC([["G", "1", "6" + "0" * 31, UC, UC, "0"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(GS, [["G", BES, "1", "1"]]), 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(GS, []), 2), "expected": SONUC([])},
    {"id": "zero-balance-before-end", "case": "boundary", "covers": ["negative-balance"],
     "oracle": "negative-balance",
     "input": G(T(GS, [["Q", "2", "0", "3"]]), 0),
     "expected": SONUC([["Q", "1", "1", "0", "1", "1"], ["Q", "2", "1", "0", "1", "0"],
                        ["Q", "3", "0", "0", "0", "0"]])},
    {"id": "negative-balance", "case": "invalid", "covers": ["negative-balance"], "oracle": "sozlesme",
     "input": G(T(GS, [["Q", "3", "0", "5"]]), 0)},
    {"id": "negative-balance-interest", "case": "invalid", "covers": ["negative-balance"], "oracle": "sozlesme",
     "input": G(T(GS, [["Q", "3", "0.01", "5"]]), 0)},
    # uçlar
    {"id": "half-up-tie-payment", "case": "edge", "covers": ["half-up-tie", "last-payment-adjust", "zero-rate"],
     "oracle": "half-up-tie",
     "input": G(T(GS, [["Y", "1", "0", "8"]]), 2),
     "expected": SONUC(PLAN("Y", [("0.13", "0.00", "0.13", b) for b in
                                  ("0.87", "0.74", "0.61", "0.48", "0.35", "0.22", "0.09")]
                            + [("0.09", "0.00", "0.09", "0.00")]))},
    {"id": "zero-payment", "case": "edge", "covers": ["zero-payment"], "oracle": "zero-payment",
     "input": G(T(GS, [["F0", "1", "0", "3"], ["F1", "1", "0.01", "5"]]), 0),
     "expected": SONUC(PLAN("F0", [("0", "0", "0", "1")] * 2 + [("1", "0", "1", "0")])
                       + PLAN("F1", [("0", "0", "0", "1")] * 4 + [("1", "0", "1", "0")]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "principal-range"],
     "oracle": "decimal-forms",
     "input": G(T(GS, [["D1", "0012", "0.0", "3.0"], ["D2", "1000.0", "-0", "002"], ["D3", "100", "0.010", "1"]]),
                0),
     "expected": SONUC(PLAN("D1", [("4", "0", "4", "8"), ("4", "0", "4", "4"), ("4", "0", "4", "0")])
                       + PLAN("D2", [("500", "0", "500", "500"), ("500", "0", "500", "0")])
                       + [["D3", "1", "101", "1", "100", "0"]])},
    {"id": "id-exact", "case": "edge", "covers": ["id-exact"], "oracle": "id-exact",
     "input": G(T(GS, [[k, "1", "0", "1"] for k in ("K1", "k1", " K1", " ")]), 0),
     "expected": SONUC([[k, "1", "1", "0", "1", "0"] for k in ("K1", "k1", " K1", " ")])},
    {"id": "extra-columns", "case": "edge", "covers": ["extra-columns"], "oracle": "extra-columns",
     "input": G(T(["payment", "kimlik", "P", "i", "n", "balance", "period"],
                  [["", "E1", "100", "0", "2", "abc", ""]]), 2, "kimlik"),
     "expected": SONUC([["E1", "1", "50.00", "0.00", "50.00", "50.00"], ["E1", "2", "50.00", "0.00", "50.00", "0.00"]],
                       "kimlik")},
    # önkoşullar
    {"id": "duplicate-id", "case": "invalid", "covers": ["id-exact"], "oracle": "sozlesme",
     "input": G(T(GS, [["K1", "1", "0", "1"], ["K1", "2", "0", "1"]]), 0)},
    {"id": "empty-id", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(GS, [["", "1", "0", "1"]]), 0)},
    {"id": "loan-id-fixed-name", "case": "invalid", "covers": ["extra-columns"], "oracle": "sozlesme",
     "input": G(T(["period", "P", "i", "n"], [["A", "1", "0", "1"]]), 0, "period")},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["id", "P", "x"], [["A", "100", "1"]]), 2, i="x", n="x")},
    {"id": "rate-percent-sign", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(GS, [["A", "100", "%1", "2"]]), 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(T(GS, [["A", "100", "0", "1"]]), 2), "fee": "0"}},
]
