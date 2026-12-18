from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "trial-balance-check"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Append each account row's exact debit-minus-credit balance and side to the shared table, then one "
            "summary row that shows whether total debits equal total credits within a tolerance.")
GOVDE = (
    "Hesap satırlarının borç ve alacak tutarlarından her hesabın bakiyesini ve yönünü yazar, en sona toplam borç "
    "ile toplam alacağın verilen tolerans içinde eşit olup olmadığını gösteren tek bir özet satırı ekler. Kaynak: "
    "çift taraflı kayıt ilkesi (her kayıtta borç toplamı alacak toplamına eşittir, dolayısıyla bütün hesapların "
    "borç toplamı alacak toplamına eşit olmalıdır); kamu malı tanım Luca Pacioli, *Summa de arithmetica*, "
    "\"Particularis de computis et scripturis\" bölümü (1494).\n\n"
    "Girdi: `table`, `account_column`, `debit_column`, `credit_column`, `tolerance` (ondalık metin), "
    "`balance_column`, `side_column`, `total_label`, `decimals` (0–8 JSON tam sayısı); başka alan yok, eksik alan "
    "yok.\n\n"
    "- Bir satır = bir hesap. Hesap kodu tekrar edebilir: toplama yapılmaz, satırlar ayrı kalır.\n"
    "- `account_column`, `debit_column`, `credit_column` tabloda vardır ve üçü birbirinden farklıdır. "
    "`balance_column` ve `side_column` tabloda yoktur, boş değildir, yalnız boşluktan oluşmaz ve birbirinden "
    "farklıdır. Sütun adı eşleşmesi birebir dizgi eşitliğidir (harf duyarlı, kırpma yok). \"Yalnız boşluk\": boş "
    "olmayan ve Python `str.isspace()` sonucu doğru olan dizge.\n"
    "- Hesap hücresi boş olamaz ve yalnız boşluktan oluşamaz; başka biçim denetimi yoktur.\n"
    "- Borç ve alacak hücreleri ondalık metin ve ≥ 0 (`-0` sıfırdır ve kabul edilir); boş hücre geçersizdir.\n"
    "- `tolerance` JSON dizgisi, ondalık metin ve ≥ 0; JSON sayısı geçersizdir.\n"
    "- `total_label` boş değildir, yalnız boşluktan oluşmaz ve hesap sütunundaki hiçbir hücreye birebir eşit "
    "değildir (harf duyarlı).\n"
    "- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8. `tolerance`, `total_label`, `decimals` ve yeni sütun "
    "adları satır olmasa da doğrulanır.\n"
    "- Hesap satırı: bakiye = borç − alacak kesin hesaplanır; `balance_column` bakiyenin `decimals` basamağına "
    "`half_up` (tam yarıda sıfırdan uzağa) yuvarlanmış hali, tam `decimals` kesir basamağıyla (`decimals` 0 ise "
    "nokta yok). `side_column` kesin bakiyeye göre: > 0 `borc`, < 0 `alacak`, = 0 `sifir`.\n"
    "- Hesap satırlarının girdi hücreleri değiştirilmez; iki yeni hücre satırın sonuna eklenir.\n"
    "- Özet satırı (tam bir tane, en sonda): `account_column` = `total_label`; borç ve alacak sütunlarında kesin "
    "toplamlar, `balance_column`'da kesin toplam borç − kesin toplam alacak (yuvarlanmış toplamların farkı değil), "
    "hepsi aynı kuralla yuvarlanır; `side_column` |kesin fark| ≤ `tolerance` ise `denge`, değilse `dengesiz`. "
    "Diğer bütün sütunlar özet satırında `\"\"`.\n"
    "- Çıkış sütunları: girdi sütunları, sonra `balance_column`, sonra `side_column`. Satırsız tablo: yalnız özet "
    "satırı, toplamlar sıfır, yön `denge`.\n"
    "- Yazılan her sayı ondalık metin desenine (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`) sığmalıdır: tam kısmı 32 "
    "basamağı aşan toplam ya da bakiye girdiyi INVALID_INPUT yapar. Negatif sıfır yazılmaz.\n"
    "- Adı geçmeyen sütunların hücreleri denetlenmez. Her satır başlık genişliğindedir. Kurala uymayan tek bir "
    "hücre bütün girdiyi INVALID_INPUT yapar.\n\n"
    "Kapsam dışı: hesap planı doğrulaması, hesap türüne göre normal bakiye yönü, kapanış ve düzeltme kayıtları, "
    "fiş bazında denge. Beceri denetim görüşü, hile tespiti, vergi ya da hukuki görüş vermez; `denge` yalnız iki "
    "toplamın tolerans içinde eşit olduğunu söyler.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "account_column", "debit_column", "credit_column", "tolerance", "balance_column",
                 "side_column", "total_label", "decimals"],
    "description": "Hesap tablosu, hesap/borç/alacak sütun adları, tolerans, iki yeni sütun adı, özet satırı "
                   "etiketi ve kesir basamağı.",
    "properties": {
        "table": TABLO, "account_column": SUTUN_ADI, "debit_column": SUTUN_ADI, "credit_column": SUTUN_ADI,
        "tolerance": _ONDALIK, "balance_column": SUTUN_ADI, "side_column": SUTUN_ADI,
        "total_label": {"type": "string", "minLength": 1},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["balanced", "extra-columns", "unbalanced"]
SINIRLAR = ["account-cell", "decimals-range", "fraction-digits-max", "integer-digits-max", "new-column-names",
            "no-rows", "non-negative-amounts", "tolerance-boundary", "tolerance-non-negative", "total-label"]
UCLAR = ["duplicate-accounts", "equal-decimal-forms", "exact-names", "half-up-tie", "negative-zero",
         "rounded-zero-side", "summary-from-exact-totals"]
KAPSAM = {
    "balanced": "Sözleşme Örnek 1: borç, alacak ve sıfır bakiyeli olmayan üç hesap; toplamlar eşit, `denge`.",
    "unbalanced": "Toplam borç toplam alacaktan 0.51 fazla, tolerans 0.00: `dengesiz`.",
    "extra-columns": "Hesap sütunu ortada; adı geçmeyen sütunlar denetlenmez, aynen taşınır ve özet satırında "
                     "`\"\"` olur.",
    "account-cell": "Hesap hücresi `100.01.001`, ` 100` ve sıfır genişlikli boşluk (U+200B, `isspace` yanlış) "
                    "geçerli; bölünmez boşluk (U+00A0, `isspace` doğru) INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamaklı alacak INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı toplam ve bakiye geçerli; toplamla ya da `half_up` yuvarlamayla 33 "
                          "basamak INVALID_INPUT.",
    "new-column-names": "Var olan `bakiye` sütununa karşı `Bakiye` ve `bakiye ` geçerli; var olan ad, iki yeni "
                        "sütunun aynı adı ve yalnız boşluk ad INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız özet satırı, sıfır toplamlar, `denge`; geçersiz tolerans satırsız tabloda da "
               "INVALID_INPUT.",
    "non-negative-amounts": "Borç ve alacak `-0`, `-0.0`, `-0.00` geçerli; `-0.00000001` borç INVALID_INPUT.",
    "tolerance-boundary": "|fark| = tolerans `denge` (eksi farkta da); tolerans + 0.00000001 `dengesiz`, "
                          "yuvarlanmış fark toleransa eşit görünse bile.",
    "tolerance-non-negative": "Tolerans `-0` geçerli; `-0.00000001` ve JSON sayısı `0.05` INVALID_INPUT.",
    "total-label": "`TOPLAM` hesabı varken `toplam` etiketi geçerli; `100` (var olan hesap), `\" \\t\"` "
                   "INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 2.125 → 2.13, -2.125 → -2.13, 0.005 → 0.01; özet farkı 0.005 → "
                   "0.01 iken iki toplam 2.13.",
    "negative-zero": "-0.004 ve -0.001 bakiyeler ile özet farkı -0.001 `0.00` yazılır, `-0.00` değil.",
    "rounded-zero-side": "Yön kesin bakiyeye göre: `0.00` görünen 0.004 `borc`, -0.004 `alacak`, özet `0.00` "
                         "görünürken `dengesiz`.",
    "duplicate-accounts": "Sözleşme Örnek 2: `600` iki kez; satırlar toplanmaz, ayrı ayrı yazılır.",
    "summary-from-exact-totals": "Özet bakiyesi kesin farktan (0.04 → `0.0`), yuvarlanmış toplamların farkından "
                                 "(0.1) değil; tolerans 0.00 ile `dengesiz`.",
    "equal-decimal-forms": "`0100.50`, `000`, `00.0`, tolerans `00.00` sayısal değeriyle hesaplanır; hücreler "
                           "aynen kalır.",
    "exact-names": "Etiket ve sütun adları harf duyarlı birebir: başka sütunda bulunan etiket (`Kasa`) ve büyük "
                   "harfli `TOPLAM` hesabına karşı `toplam` geçerli.",
}
ORNEK_GECERLI = "balanced"
ORNEK_GECERSIZ = "total-label-taken"
OGRETI = ("Çift taraflı kayıtta bütün hesapların borç toplamı alacak toplamına eşittir. Her hesap satırında "
          "bakiye borç eksi alacak olarak kesin hesaplanır; yön yuvarlanmamış bakiyeden okunur. Özet satırı kesin "
          "toplamları ve kesin farkı yazar; denge kararı da yuvarlamadan önce, |fark| ≤ tolerans ile verilir. "
          "Yuvarlama yalnız yazarken, bir kez ve `half_up` ile yapılır.")
KAYNAK = ("Çift taraflı kayıt ilkesi: Luca Pacioli, *Summa de arithmetica, geometria, proportioni et "
          "proportionalita*, \"Particularis de computis et scripturis\" (Venedik, 1494; kamu malı). Tanım ve "
          "formül sözleşmenin kendi sözleridir. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; yalnız "
          "aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). "
          "Sözleşmenin dört elle hesaplanmış örneği aynen vektördür. Ortak `fabrika/tablo.py` gömülü.")

N = "9" * 32

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her hesap satırında bakiye = borç − alacak (kesin); yazılan bakiye `decimals` basamağına
`half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır; yön kesin bakiyenin
işaretinden (`borc`, `alacak`, `sifir`). Özet satırı: kesin toplam borç, kesin toplam alacak, kesin fark (aynı
yuvarlama); yön |kesin fark| ≤ tolerans ise `denge`, değilse `dengesiz`. Diğer sütunlar özette `""`.

Notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Başarı maddesi).
- `decimals` için JSON `2.0` sözleşmeye göre geçersizdir; ama vectors.json JCS ile yazıldığından `2.0` `2`
  olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı; yalnız burada not edildi.
  Aynı nedenle `true` ve `"2"` ayrı tutuldu; vektör yalnız `"2"` için yazıldı.
- `N` = 32 dokuz (99999999999999999999999999999999).
- "Yalnız boşluk" sözleşmede Python `str.isspace()` ile tanımlı: U+00A0 (bölünmez boşluk) ve sekme için doğru,
  U+200B (sıfır genişlikli boşluk) için yanlış. Bu yüzden U+200B hesap hücresi geçerlidir.
- Tolerans `-0`: sözleşme toleransın ≥ 0 olmasını ister ve `-0`'ı sıfır sayar; geçerli kabul edildi.

## balanced
Sözleşme Örnek 1 aynen; decimals 2, tolerans 0.00.
100: 1500.00 − 0 = 1500 → `1500.00`, `borc`. 120: 2500.5 − 500.25 = 2000.25 → `2000.25`, `borc`.
320: 0 − 3500.25 → `-3500.25`, `alacak`. Toplam borç 4000.5 → `4000.50`; toplam alacak 4000.5 → `4000.50`;
fark 0 → `0.00`; 0 ≤ 0 → `denge`.

## unbalanced
decimals 2, tolerans 0.00. 100: 1000 → `1000.00` `borc`. 320: −999.99 → `-999.99` `alacak`.
600: 250.5 − 250 = 0.5 → `0.50` `borc`. Toplam borç 1000 + 0 + 250.5 = 1250.5 → `1250.50`; toplam alacak
0 + 999.99 + 250 = 1249.99 → `1249.99`; fark 0.51 → `0.51`; 0.51 > 0 → `dengesiz`.

## extra-columns
Sütunlar ad, hesap, not, borc, alacak; hesap ikinci sütun. decimals 0, tolerans 0, etiket `Kasa` (yalnız `ad`
sütununda var, hesap sütununda yok → geçerli). `ad` ve `not` hücreleri (`""`, `abc`, `-`, `TOPLAM`) denetlenmez.
100: 10 − 0 = 10 → `10` `borc`. 120: 0 − 4 → `-4` `alacak`. 320: 3 − 9 = −6 → `-6` `alacak`.
Toplam borç 13, alacak 13, fark 0 → `denge`. Özet: [``, `Kasa`, ``, `13`, `13`, `0`, `denge`].

## decimals-range
decimals 0, tolerans 1: 2.5 → tam yarı → `3` `borc`; −1.5 → `-2` `alacak`; 0.49 → `0` `borc` (kesin > 0).
Toplam borç 2.5 + 0 + 0.49 = 2.99 → `3`; alacak 1.5 → `2`; kesin fark 1.49 → `1`; 1.49 > 1 → `dengesiz`
(yuvarlanmış fark toleransa eşit görünse de karar kesin farkla).
decimals 8, tolerans 0: 0.00000001 → `0.00000001` `borc`; 1 − 0.33333333 = 0.66666667 → `0.66666667` `borc`.
Toplam borç 1.00000001 → `1.00000001`; alacak `0.33333333`; fark 0.66666668 → `0.66666668`; `dengesiz`.
decimals 9, −1 ve `"2"` → INVALID_INPUT.

## tolerance-boundary
Eşit (eksi fark), decimals 2, tolerans 0.05: 100: 100 → `100.00` `borc`; 200: −100.05 → `-100.05` `alacak`.
Toplam borç `100.00`, alacak `100.05`, fark −0.05 → `-0.05`; |−0.05| = 0.05 ≤ 0.05 → `denge`.
Hemen dışı, tolerans 0.05: 100: 100.05000001 → `100.05` `borc`; 200: −100 → `-100.00` `alacak`. Toplam borç
100.05000001 → `100.05`; alacak `100.00`; fark 0.05000001 → `0.05`; 0.05000001 > 0.05 → `dengesiz`.

## tolerance-non-negative
Tolerans `-0` (= 0), decimals 2: 5 → `5.00` `borc`; −5 → `-5.00` `alacak`; toplamlar `5.00`, `5.00`, fark
`0.00`, 0 ≤ 0 → `denge`. Tolerans `-0.00000001` (< 0), JSON sayısı `0.05` ve satırsız tabloda `-1` →
INVALID_INPUT.

## non-negative-amounts
decimals 2, tolerans 0. 100: −0 − 3 = −3 → `-3.00` `alacak`. 200: 3 − (−0.0) = 3 → `3.00` `borc`.
300: −0.00 − (−0) = 0 → `0.00` `sifir`. Toplamlar 3 ve 3 → `3.00`, `3.00`, `0.00`, `denge`. Hücreler `-0`,
`-0.0`, `-0.00` aynen kalır. Borç `-0.00000001` → INVALID_INPUT.

## integer-digits-max
decimals 0, tolerans 0.4. 100: N.4 − 0 → N.4 → `N` (0.4 < 0.5) `borc`. 200: −N → `-N` `alacak`.
Toplam borç N.4 → `N`; alacak `N`; kesin fark 0.4 → `0`; 0.4 ≤ 0.4 → `denge`.
N + 1 = 10^32 toplam borç (33 basamak) → INVALID_INPUT. N.5 bakiye half_up → 10^32 (33 basamak) →
INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı hücreler decimals-eight vektöründe. Alacak `0.000000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sözleşme Örnek 3 aynen: decimals 0 → [`TOPLAM`, `0`, `0`, `0`, `denge`].
Sütunlar hesap, ad, borc, alacak; decimals 2, tolerans 0.5 → [`TOPLAM`, ``, `0.00`, `0.00`, `0.00`, `denge`].

## total-label
Sözleşme Örnek 4: `100` hesap sütununda var → INVALID_INPUT. `" \\t"` yalnız boşluk → INVALID_INPUT.
`TOPLAM` hesabı varken etiket `toplam`, decimals 0, tolerans 0: TOPLAM: 1 → `1` `borc`; 100: −1 → `-1`
`alacak`; özet [`toplam`, `1`, `1`, `0`, `denge`].

## new-column-names
Sütunlar hesap, borc, alacak, bakiye; yeni adlar `Bakiye` ve `bakiye ` (sonda boşluk) tabloda yok → geçerli.
decimals 1, tolerans 0: 100: 7 − 2 = 5 → `5.0` `borc`. Özet: borç `7.0`, alacak `2.0`, eski `bakiye` `""`,
fark `5.0`, `dengesiz`. Yeni ad `x` ve `x` (aynı) → INVALID_INPUT; `side_column` `" "` → INVALID_INPUT; var olan
`alacak` → INVALID_INPUT.

## account-cell
decimals 0, tolerans 0. `100.01.001`: 1 → `1` `borc`. ` 100`: −1 → `-1` `alacak`. U+200B: 0 → `0` `sifir`.
Özet `1`, `1`, `0`, `denge`. Hesap hücresi U+00A0 → INVALID_INPUT; boş alacak hücresi → INVALID_INPUT.

## half-up-tie
decimals 2, tolerans 0. 2.125 → `2.13` `borc`; −2.125 → `-2.13` `alacak`; 0.005 → `0.01` `borc`.
Toplam borç 2.13 → `2.13`; alacak 2.125 → `2.13`; fark 0.005 → `0.01`; 0.005 > 0 → `dengesiz`.

## negative-zero
decimals 2, tolerans 0. 100: −0.004 → `0.00` `alacak`. 200: 0.004 → `0.00` `borc`.
300: 0.001 − 0.002 = −0.001 → `0.00` `alacak`. Toplam borç 0.005 → `0.01`; alacak 0.006 → `0.01`; kesin fark
−0.001 → `0.00` (`-0.00` değil); 0.001 > 0 → `dengesiz`.

## duplicate-accounts
Sözleşme Örnek 2 aynen; decimals 1, tolerans 0.05. 600: 100.04 → `100.0` `borc`; 600: −100 → `-100.0`
`alacak`; 770: 0 → `0.0` `sifir`. Toplam borç 100.08 → `100.1`; alacak 100.04 → `100.0`; fark 0.04 → `0.0`;
0.04 ≤ 0.05 → `denge`.

## summary-from-exact-totals
Aynı girdi, tolerans 0.00: satırlar aynı; özet `100.1`, `100.0`, `0.0` (yuvarlanmış toplamların farkı 0.1
değil); 0.04 > 0 → `dengesiz`.

## equal-decimal-forms
decimals 2, tolerans `00.00`. 100: 0100.50 − 000 = 100.5 → `100.50` `borc`. 200: 00.0 − 100.5 → `-100.50`
`alacak`. Toplamlar `100.50`, `100.50`, fark `0.00`, `denge`. Hücreler aynen kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, tol="0", ondalik=2, hesap="hesap", borc="borc", alacak="alacak", bakiye="bakiye", yon="yon",
      etiket="TOPLAM"):
    return {"table": tablo, "account_column": hesap, "debit_column": borc, "credit_column": alacak,
            "tolerance": tol, "balance_column": bakiye, "side_column": yon, "total_label": etiket,
            "decimals": ondalik}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
HBA = ["hesap", "borc", "alacak"]
HBAY = HBA + ["bakiye", "yon"]

ORNEK1 = [["100", "Kasa", "1500.00", "0"], ["120", "Alicilar", "2500.5", "500.25"],
          ["320", "Saticilar", "0", "3500.25"]]
ORNEK2 = [["600", "100.04", "0"], ["600", "0", "100"], ["770", "0.04", "0.04"]]
DENGESIZ = [["100", "1000", "0"], ["320", "0", "999.99"], ["600", "250.5", "250"]]
EKSUTUN = [["Kasa", "100", "abc", "10", "0"], ["", "120", "", "0", "4"], ["TOPLAM", "320", "-", "3", "9"]]
SIFIR_ONDALIK = [["100", "2.5", "0"], ["200", "0", "1.5"], ["300", "0.49", "0"]]
SEKIZ_ONDALIK = [["100", "0.00000001", "0"], ["200", "1", "0.33333333"]]
TOL_ESIT = [["100", "100", "0"], ["200", "0", "100.05"]]
TOL_DISI = [["100", "100.05000001", "0"], ["200", "0", "100"]]
BES = [["100", "5", "0"], ["200", "0", "5"]]
EKSI_SIFIR = [["100", "-0", "3"], ["200", "3", "-0.0"], ["300", "-0.00", "-0"]]
BUYUK = [["100", N + ".4", "0"], ["200", "0", N]]
ETIKET = [["TOPLAM", "1", "0"], ["100", "0", "1"]]
HESAP_HUCRE = [["100.01.001", "1", "0"], [" 100", "0", "1"], ["\u200b", "0", "0"]]
YARI = [["100", "2.125", "0"], ["200", "0", "2.125"], ["300", "0.005", "0"]]
NEG_SIFIR = [["100", "0", "0.004"], ["200", "0.004", "0"], ["300", "0.001", "0.002"]]
BICIM = [["100", "0100.50", "000"], ["200", "00.0", "100.5"]]
HATA_TABLO = T(HBA, [["100", "1", "0"], ["200", "0", "1"]])

VEKTORLER = [
    # bölümler
    {"id": "balanced", "case": "typical", "covers": ["balanced"], "oracle": "balanced",
     "input": B(T(["hesap", "ad", "borc", "alacak"], ORNEK1), "0.00", 2),
     "expected": SONUC(["hesap", "ad", "borc", "alacak", "bakiye", "yon"],
                       EK(ORNEK1, [["1500.00", "borc"], ["2000.25", "borc"], ["-3500.25", "alacak"]])
                       + [["TOPLAM", "", "4000.50", "4000.50", "0.00", "denge"]])},
    {"id": "unbalanced", "case": "typical", "covers": ["unbalanced"], "oracle": "unbalanced",
     "input": B(T(HBA, DENGESIZ), "0.00", 2),
     "expected": SONUC(HBAY, EK(DENGESIZ, [["1000.00", "borc"], ["-999.99", "alacak"], ["0.50", "borc"]])
                       + [["TOPLAM", "1250.50", "1249.99", "0.51", "dengesiz"]])},
    {"id": "extra-columns", "case": "typical", "covers": ["exact-names", "extra-columns"], "oracle": "extra-columns",
     "input": B(T(["ad", "hesap", "not", "borc", "alacak"], EKSUTUN), "0", 0, etiket="Kasa"),
     "expected": SONUC(["ad", "hesap", "not", "borc", "alacak", "bakiye", "yon"],
                       EK(EKSUTUN, [["10", "borc"], ["-4", "alacak"], ["-6", "alacak"]])
                       + [["", "Kasa", "", "13", "13", "0", "denge"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "tolerance-boundary"],
     "oracle": "decimals-range",
     "input": B(T(HBA, SIFIR_ONDALIK), "1", 0),
     "expected": SONUC(HBAY, EK(SIFIR_ONDALIK, [["3", "borc"], ["-2", "alacak"], ["0", "borc"]])
                       + [["TOPLAM", "3", "2", "1", "dengesiz"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-range",
     "input": B(T(HBA, SEKIZ_ONDALIK), "0", 8),
     "expected": SONUC(HBAY, EK(SEKIZ_ONDALIK, [["0.00000001", "borc"], ["0.66666667", "borc"]])
                       + [["TOPLAM", "1.00000001", "0.33333333", "0.66666668", "dengesiz"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(HATA_TABLO, "0", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(HATA_TABLO, "0", -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(HATA_TABLO, "0", "2")},
    {"id": "tolerance-equal", "case": "boundary", "covers": ["tolerance-boundary"], "oracle": "tolerance-boundary",
     "input": B(T(HBA, TOL_ESIT), "0.05", 2),
     "expected": SONUC(HBAY, EK(TOL_ESIT, [["100.00", "borc"], ["-100.05", "alacak"]])
                       + [["TOPLAM", "100.00", "100.05", "-0.05", "denge"]])},
    {"id": "tolerance-just-over", "case": "boundary", "covers": ["tolerance-boundary"],
     "oracle": "tolerance-boundary",
     "input": B(T(HBA, TOL_DISI), "0.05", 2),
     "expected": SONUC(HBAY, EK(TOL_DISI, [["100.05", "borc"], ["-100.00", "alacak"]])
                       + [["TOPLAM", "100.05", "100.00", "0.05", "dengesiz"]])},
    {"id": "tolerance-negative-zero", "case": "boundary", "covers": ["tolerance-non-negative"],
     "oracle": "tolerance-non-negative",
     "input": B(T(HBA, BES), "-0", 2),
     "expected": SONUC(HBAY, EK(BES, [["5.00", "borc"], ["-5.00", "alacak"]])
                       + [["TOPLAM", "5.00", "5.00", "0.00", "denge"]])},
    {"id": "tolerance-negative", "case": "invalid", "covers": ["tolerance-non-negative"], "oracle": "sozlesme",
     "input": B(HATA_TABLO, "-0.00000001", 2)},
    {"id": "tolerance-number", "case": "invalid", "covers": ["tolerance-non-negative"], "oracle": "sozlesme",
     "input": B(HATA_TABLO, 0.05, 2)},
    {"id": "amounts-negative-zero", "case": "boundary", "covers": ["non-negative-amounts"],
     "oracle": "non-negative-amounts",
     "input": B(T(HBA, EKSI_SIFIR), "0", 2),
     "expected": SONUC(HBAY, EK(EKSI_SIFIR, [["-3.00", "alacak"], ["3.00", "borc"], ["0.00", "sifir"]])
                       + [["TOPLAM", "3.00", "3.00", "0.00", "denge"]])},
    {"id": "debit-negative", "case": "invalid", "covers": ["non-negative-amounts"], "oracle": "sozlesme",
     "input": B(T(HBA, [["100", "1", "0"], ["200", "-0.00000001", "0"]]), "0", 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "tolerance-boundary"],
     "oracle": "integer-digits-max",
     "input": B(T(HBA, BUYUK), "0.4", 0),
     "expected": SONUC(HBAY, EK(BUYUK, [[N, "borc"], ["-" + N, "alacak"]]) + [["TOPLAM", N, N, "0", "denge"]])},
    {"id": "integer-digits-over-sum", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(HBA, [["100", N, "0"], ["200", "1", "0"]]), "0", 0)},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(HBA, [["100", N + ".5", "0"]]), "0", 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(HBA, [["100", "0", "0.000000001"]]), "0", 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["decimals-range", "no-rows"], "oracle": "no-rows",
     "input": B(T(HBA, []), "0", 0),
     "expected": SONUC(HBAY, [["TOPLAM", "0", "0", "0", "denge"]])},
    {"id": "no-rows-other-columns", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(["hesap", "ad", "borc", "alacak"], []), "0.5", 2),
     "expected": SONUC(["hesap", "ad", "borc", "alacak", "bakiye", "yon"],
                       [["TOPLAM", "", "0.00", "0.00", "0.00", "denge"]])},
    {"id": "no-rows-bad-tolerance", "case": "invalid", "covers": ["no-rows", "tolerance-non-negative"],
     "oracle": "sozlesme", "input": B(T(HBA, []), "-1", 2)},
    {"id": "total-label-taken", "case": "invalid", "covers": ["total-label"], "oracle": "sozlesme",
     "input": B(T(["hesap", "ad", "borc", "alacak"], ORNEK1), "0.00", 2, etiket="100")},
    {"id": "total-label-case", "case": "boundary", "covers": ["exact-names", "total-label"], "oracle": "total-label",
     "input": B(T(HBA, ETIKET), "0", 0, etiket="toplam"),
     "expected": SONUC(HBAY, EK(ETIKET, [["1", "borc"], ["-1", "alacak"]]) + [["toplam", "1", "1", "0", "denge"]])},
    {"id": "total-label-whitespace", "case": "invalid", "covers": ["total-label"], "oracle": "sozlesme",
     "input": B(HATA_TABLO, "0", 2, etiket=" \t")},
    {"id": "new-columns-near-names", "case": "boundary", "covers": ["exact-names", "new-column-names"],
     "oracle": "new-column-names",
     "input": B(T(HBA + ["bakiye"], [["100", "7", "2", "x"]]), "0", 1, bakiye="Bakiye", yon="bakiye "),
     "expected": SONUC(HBA + ["bakiye", "Bakiye", "bakiye "],
                       [["100", "7", "2", "x", "5.0", "borc"], ["TOPLAM", "7.0", "2.0", "", "5.0", "dengesiz"]])},
    {"id": "new-column-exists", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": B(HATA_TABLO, "0", 2, bakiye="alacak")},
    {"id": "new-columns-same", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": B(HATA_TABLO, "0", 2, bakiye="x", yon="x")},
    {"id": "side-column-blank", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": B(HATA_TABLO, "0", 2, yon=" ")},
    {"id": "account-cell-free-form", "case": "boundary", "covers": ["account-cell"], "oracle": "account-cell",
     "input": B(T(HBA, HESAP_HUCRE), "0", 0),
     "expected": SONUC(HBAY, EK(HESAP_HUCRE, [["1", "borc"], ["-1", "alacak"], ["0", "sifir"]])
                       + [["TOPLAM", "1", "1", "0", "denge"]])},
    {"id": "account-cell-blank", "case": "invalid", "covers": ["account-cell"], "oracle": "sozlesme",
     "input": B(T(HBA, [["100", "1", "0"], ["\u00a0", "0", "1"]]), "0", 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(HBA, YARI), "0", 2),
     "expected": SONUC(HBAY, EK(YARI, [["2.13", "borc"], ["-2.13", "alacak"], ["0.01", "borc"]])
                       + [["TOPLAM", "2.13", "2.13", "0.01", "dengesiz"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero", "rounded-zero-side"],
     "oracle": "negative-zero",
     "input": B(T(HBA, NEG_SIFIR), "0", 2),
     "expected": SONUC(HBAY, EK(NEG_SIFIR, [["0.00", "alacak"], ["0.00", "borc"], ["0.00", "alacak"]])
                       + [["TOPLAM", "0.01", "0.01", "0.00", "dengesiz"]])},
    {"id": "duplicate-accounts", "case": "edge", "covers": ["duplicate-accounts", "summary-from-exact-totals"],
     "oracle": "duplicate-accounts",
     "input": B(T(HBA, ORNEK2), "0.05", 1),
     "expected": SONUC(HBAY, EK(ORNEK2, [["100.0", "borc"], ["-100.0", "alacak"], ["0.0", "sifir"]])
                       + [["TOPLAM", "100.1", "100.0", "0.0", "denge"]])},
    {"id": "summary-from-exact-totals", "case": "edge", "covers": ["summary-from-exact-totals"],
     "oracle": "summary-from-exact-totals",
     "input": B(T(HBA, ORNEK2), "0.00", 1),
     "expected": SONUC(HBAY, EK(ORNEK2, [["100.0", "borc"], ["-100.0", "alacak"], ["0.0", "sifir"]])
                       + [["TOPLAM", "100.1", "100.0", "0.0", "dengesiz"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(HBA, BICIM), "00.00", 2),
     "expected": SONUC(HBAY, EK(BICIM, [["100.50", "borc"], ["-100.50", "alacak"]])
                       + [["TOPLAM", "100.50", "100.50", "0.00", "denge"]])},
    # önkoşullar ve şema
    {"id": "roles-not-distinct", "case": "invalid", "oracle": "sozlesme",
     "input": B(HATA_TABLO, "0", 2, alacak="borc")},
    {"id": "credit-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(HBA, [["100", "1", ""]]), "0", 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(HBA, [["100", "1", "0"], ["200", "1"]]), "0", 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(HBA, []), "0", 2), "rounding": "half_up"}},
]
