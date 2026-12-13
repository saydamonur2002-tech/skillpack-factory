from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "floor-area-ratio-check"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the site coverage ratio (TAKS) and floor area ratio (KAKS) of each parcel exactly from its "
            "areas, compare each with the per-row limit and append ratios and pass flags to the shared table.")
GOVDE = (
    "Her satırda parsel alanı, taban alanı ve toplam inşaat alanından TAKS ve KAKS'ı hesaplar, her birini aynı "
    "satırdaki sınır değeriyle karşılaştırır ve `taks`, `kaks`, `taks_ok`, `kaks_ok` sütunlarını bu sırayla "
    "tablonun sonuna ekler. Kaynak: Planlı Alanlar İmar Yönetmeliği tanımlar maddesi: TAKS = taban alanı / parsel "
    "alanı, KAKS (emsal) = toplam inşaat alanı / parsel alanı. Yönetmelikten yalnız bu iki tanım alınır; hiçbir "
    "sınır değeri gömülmez.\n\n"
    "Girdi: `table`, `parcel_area_column`, `footprint_area_column`, `gross_floor_area_column`, "
    "`taks_limit_column`, `kaks_limit_column`; altısı zorunlu, başka alan yok; beş sütun adı birbirinden farklı.\n\n"
    "- Bir satır = bir parsel. Sınırlar satır başına sütundur. Hangi alanların taban alanına ve emsale dahil "
    "olduğu bu becerinin işi değildir; beceri yalnız böler ve karşılaştırır. Birim denetlenmez, dönüşüm yoktur.\n"
    "- Hücreler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır; baştaki sıfırlar "
    "geçerli). Parsel alanı > 0; taban alanı, toplam inşaat alanı, TAKS sınırı ve KAKS sınırı ≥ 0. Taban > inşaat, "
    "taban > parsel ve TAKS > 1 denetlenmez.\n"
    "- Oranlar kesin hesaplanır (kayan nokta yok). Karşılaştırma yuvarlanmamış kesin oranla ve sayısal değerle "
    "yapılır; sınıra eşitlik uygundur (`true`).\n"
    "- `taks` ve `kaks` 4 kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve her zaman tam 4 kesir "
    "basamağıyla yazılır; `taks_ok`, `kaks_ok` küçük harfli `true` ya da `false`. Yuvarlanmış değer sınıra eşit "
    "görünse de sonuç kesin orandan gelir.\n"
    "- Yuvarlanmış `taks` ya da `kaks` 32'den fazla tam basamak taşırsa girdi geçersizdir.\n"
    "- Girdi sütunları ve satırları aynen kalır. Dört çıkış adından biri tabloda varsa girdi geçersizdir. Satırsız "
    "tablo: yalnız dört sütun adı eklenir.\n"
    "- Sütun adları birebir dizgi eşitliğiyle eşlenir (harf duyarlı, kırpma yok; `\" \"` tabloda varsa geçerli). "
    "Adı geçmeyen sütunlar denetlenmez; yinelenen satırlar ayrı ayrı işlenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen beş sütun tabloda vardır. Kurala uymayan tek bir hücre "
    "bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "parcel_area_column", "footprint_area_column", "gross_floor_area_column",
                 "taks_limit_column", "kaks_limit_column"],
    "description": "Parsel tablosu; parsel, taban, toplam inşaat alanı ve TAKS, KAKS sınırı sütunlarının adları.",
    "properties": {
        "table": TABLO, "parcel_area_column": SUTUN_ADI, "footprint_area_column": SUTUN_ADI,
        "gross_floor_area_column": SUTUN_ADI, "taks_limit_column": SUTUN_ADI, "kaks_limit_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["per-row-limits", "uniform-limits"]
SINIRLAR = ["fraction-digits-max", "integer-digits-max", "limit-equality", "no-rows", "parcel-area-positive",
            "zero-values"]
UCLAR = ["column-name-matching", "equal-decimal-forms", "exact-vs-rounded", "half-up-tie", "ratio-above-one",
         "unchecked-columns"]
KAPSAM = {
    "per-row-limits": "Her parselin kendi TAKS ve KAKS sınırı; uyan, aşan ve sınıra eşit satırlar karışık.",
    "uniform-limits": "Bütün satırlarda aynı sınır değeri (0.35, 1.05) yazılı.",
    "limit-equality": "Kesin oran sınıra eşit `true`; 0.00000001 üstü `false`, 0.00000001 altı `true`.",
    "parcel-area-positive": "Parsel alanı 0.00000001 geçerli; `0` ve `-0` INVALID_INPUT.",
    "zero-values": "Taban, inşaat ve sınırlar `0` ve `-0` geçerli; sıfır sınırın 0.00000001 üstü `false`; "
                   "eksi taban ve eksi sınır INVALID_INPUT.",
    "integer-digits-max": "Yuvarlanmış oran 32 tam basamak geçerli; bölmeyle ya da yuvarlamayla 33 basamak ve 33 "
                          "basamaklı hücre INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler geçerli; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: dört çıkış adı eklenir; çıkış adı çakışması ve eksik sütun yine INVALID_INPUT.",
    "exact-vs-rounded": "Yazılan değer sınıra eşit ya da üstünde görünse de karar kesin orandan: 1/3 ile 0.3333, "
                        "0.33335 ile 0.33335, 0.33334 ile 0.3333.",
    "half-up-tie": "4. basamakta tam yarı sıfırdan uzağa (0.00005 → 0.0001, 0.15625 → 0.1563, 0.99995 → "
                   "1.0000); yarıya yakın ama yarı olmayanlar en yakına.",
    "ratio-above-one": "Taban > parsel (TAKS > 1) ve taban > inşaat geçerli girdi; yalnız karşılaştırmaya yansır.",
    "equal-decimal-forms": "`0400`, `0100.0`, `0.250`, `1.20000000` gibi yazımlar sayısal değeriyle; hücreler "
                           "olduğu gibi kalır.",
    "column-name-matching": "`Parsel` ≠ `parsel`, `taban ` ≠ `taban`, `\" \"` adı geçerli; `Taks` adlı sütun "
                            "çıkış adı `taks` ile çakışmaz; tabloda olmayan ad INVALID_INPUT.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş, `abc 1,5`, `1e3` taşınır; yinelenen satırlar ayrı işlenir.",
}
ORNEK_GECERLI = "per-row-limits"
ORNEK_GECERSIZ = "parcel-zero"
OGRETI = ("TAKS taban alanının, KAKS toplam inşaat alanının parsel alanına oranıdır. Oran kesin kesir olarak "
          "hesaplanır; karar bu kesin oranın satırdaki sınırla karşılaştırılmasıyla verilir, sınıra eşitlik uygundur. "
          "Yazılan oran yalnız sonda bir kez 4 kesir basamağına half_up yuvarlanır ve karara karışmaz. Tek bir "
          "kuralsız hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Oran tanımları: Planlı Alanlar İmar Yönetmeliği tanımlar maddesi (TAKS = taban alanı / parsel alanı, "
          "KAKS = toplam inşaat alanı / parsel alanı); resmî mevzuat metni, FSEK md. 31. Beklenen oranlar beceri "
          "koşusundan önce elle uzun bölmeyle hesaplandı, 4. basamaktan sonraki kalan yarıyla karşılaştırılarak "
          "yuvarlandı; yalnız aritmetik denetimi için ayrıca `fractions.Fraction` ile kesin oran ve sınır farkı "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce kesin oran (kesir ya da uzun bölme), sonra 5. kesir basamağından itibaren kalan yarıyla
karşılaştırılır; tam yarıda ya da üstünde yukarı (half_up, değerler ≥ 0). `taks_ok`/`kaks_ok` kesin oranın
sınırla karşılaştırmasıdır (≤ ise `true`). Satır biçimi: parsel, taban, inşaat, TAKS sınırı, KAKS sınırı →
taks, kaks, taks_ok, kaks_ok.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da çıkarım):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `-0` sıfırdır; `-0` taban ya da inşaat alanından çıkan oran 0'dır ve `0.0000` yazılır (sözleşmenin `0`→`0.0000`
  örneği; eksi işaretli sıfır ayrı bir değer sayılmadı).
- "Sondaki boşluk geçersizdir" satır sonu karakterini de kapsar: `"1000\\n"` desene ECMA-262 anlamında uymaz
  (`$` satır sonundan önce eşleşmez).
- Çıkış adı çakışması da birebir dizgi eşitliğiyle denetlenir: `Taks` adlı sütun `taks` ile çakışmaz
  (sözleşmenin genel "sütun adları birebir eşlenir, harf duyarlı" kuralından).
- Girdide tam sayı alanı yoktur; bu yüzden `2.0` gibi JSON sayısıyla tam sayı alanı sınayan geçersiz vektör
  yazılmadı (vectors.json JCS ile yazılır, `2.0` → `2` olurdu).

## per-row-limits
A1: 200/500 = 0.4 → 0.4000, 0.4 ≤ 0.40 → true; 750/500 = 1.5 → 1.5000, = 1.50 → true.
A2: 400/1250 = 0.32 → 0.3200 > 0.30 → false; 2000/1250 = 1.6 → 1.6000 = 1.60 → true.
A3: 96/640 = 0.15 → 0.1500 ≤ 0.25 → true; 1100/640 = 1.71875 → 5. basamak 5 (tam yarı) → 1.7188; 1.71875 ≤ 1.75
→ true.
A4: 1000/2400 = 5/12 = 0.41666… → 0.4167 > 0.35 → false; 5000/2400 = 25/12 = 2.08333… → 2.0833 > 2.00 → false.

## uniform-limits
Sınırlar her satırda 0.35 ve 1.05.
B1: 350/1000 = 0.35 → 0.3500 → true (eşit); 1050/1000 = 1.05 → 1.0500 → true (eşit).
B2: 300/812.5 = 24/65 = 0.369230… → 0.3692 → false; 900/812.5 = 72/65 = 1.107692… → 1.1077 → false.
B3: 420.75/1500 = 0.2805 → 0.2805 → true; 1260/1500 = 0.84 → 0.8400 → true.
B4: 351/1000 = 0.351 → 0.3510 → false; 1049.99/1000 = 1.04999 → 1.0499|9 → 1.0500; kesin 1.04999 ≤ 1.05 → true.

## limit-equality
E1: 1/3 = 0.3333333333… > 0.33333333 → false, 0.3333; 2/3 = 0.6666666666… ≤ 0.66666667 → true, 0.6667.
E2: 40000001/100000000 = 0.40000001 > 0.4 → false, 0.4000; 120000000/100000000 = 1.2 = 1.2 → true, 1.2000.
E3: 3/8 = 0.375 = 0.375 → true, 0.3750; 9/8 = 1.125 = 1.125 → true, 1.1250.
E4: 3/8 = 0.375 > 0.37499999 → false, 0.3750; 1.125 ≤ 1.12500001 → true, 1.1250.

## exact-vs-rounded
R1 (sözleşme örneği 101/3): 1/3 → 0.3333, kesin > 0.3333 → false; 2/3 → 0.6667, ≤ 0.6667 → true.
R2: 6667/20000 = 0.33335 → tam yarı → 0.3334 (yazılan sınırdan büyük görünür); kesin 0.33335 ≤ 0.33335 → true.
13333/20000 = 0.66665 → 0.6667; kesin 0.66665 > 0.66664 → false.
R3: 6666.8/20000 = 0.33334 → 0.3333 (yazılan sınıra eşit görünür); kesin 0.33334 > 0.3333 → false.
13331/20000 = 0.66655 → tam yarı → 0.6666; kesin 0.66655 = 0.66655 → true.

## half-up-tie
Sınırlar 1 ve 1 (H5'te 1 ve 2); X satırı sözleşme örneği 2.
X: 1/20000 = 0.00005 → 0.0001; ≤ 0.0001 → true. 0/20000 = 0 → 0.0000; ≤ 0 → true.
H2: 0.9999/20000 = 0.000049995 → yarının altı → 0.0000; 3/20000 = 0.00015 → tam yarı → 0.0002.
H3: 1/16 = 0.0625 → 0.0625; 2.5/16 = 0.15625 → tam yarı → 0.1563.
H4: 9.99999/200000 = 0.0000499999|5 → yarının altı → 0.0000; 10.00001/200000 = 0.0000500000|5 → yarının üstü →
0.0001.
H5: 19999/20000 = 0.99995 → tam yarı → 1.0000; kesin < 1 → true. 39999/20000 = 1.99995 → 2.0000; ≤ 2 → true.
Hepsinde true.

## ratio-above-one
U1: 150/100 = 1.5 → 1.5000 > 1 → false; 120/100 = 1.2 → 1.2000 ≤ 2 → true (taban > inşaat da geçerli).
U2: 100/100 = 1 → 1.0000 = 1 → true; 0/100 → 0.0000 ≤ 0 → true.
U3: 3/0.5 = 6 → 6.0000 > 5 → false; 2/0.5 = 4 → 4.0000 = 4 → true (taban > inşaat).

## zero-values
Sınırlar 0 ve 0.
Z1: 0/1000, 0/1000 → 0.0000, 0.0000, true, true.
Z2: 1/1000 = 0.001 → 0.0010 > 0 → false; aynı kaks → 0.0010, false.
Z3: 0.00000001/1000 = 0.00000000001 → 0.0000 (yazılan sıfır) ama kesin > 0 → false; 0/1000 → 0.0000, true.
negative-zero-cells: parsel 1000, taban `-0`, inşaat `-0.0`, sınırlar `-0` ve `-0.00` → 0.0000, 0.0000, true, true.
Taban `-0.00000001` ve TAKS sınırı `-0.1` → INVALID_INPUT.

## parcel-area-positive
Parsel 0.00000001, taban 0.00000001, inşaat 0.00000002, sınırlar 1 ve 2: taks 1 → 1.0000 → true; kaks 2 → 2.0000
→ true. Parsel `0` ve `-0` → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz (99999999999999999999999999999999).
I1: parsel 1, taban N, inşaat N, sınırlar N ve N → N.0000 (32 tam basamak), N ≤ N → true, true.
I2: parsel 1, taban N.99994, inşaat 0, sınırlar N ve 0 → N.9999|4 → N.9999 (32 tam basamak); kesin N.99994 > N →
false; kaks 0.0000 → true.
I3: parsel 0.00000001, taban 0.00000001, inşaat 3·10^23 (24 basamak), sınırlar 1 ve 1 → taks 1.0000 → true;
kaks 3·10^23 / 10^-8 = 3·10^31 (32 basamak) → `3` + 31 sıfır + `.0000` → false.
Parsel 0.00000001, inşaat 3·10^24 → kaks 3·10^32 (33 basamak) → INVALID_INPUT.
Parsel 1, taban N.99995 → tam yarı → 10^32 (33 basamak) → INVALID_INPUT (sınır yuvarlanmış değere uygulanır).
Taban hücresi 10^32 (33 basamak) desene uymaz → INVALID_INPUT.

## fraction-digits-max
Parsel 0.12345678, taban 0.01234567, inşaat 0.24691356, sınırlar 0.1 ve 2.
taks = 1234567/12345678 = 0.1 − 0.8/12345678 = 0.0999999351… → 0.0999|999… → 0.1000; kesin < 0.1 → true.
kaks = 24691356/12345678 = 2 → 2.0000 → true.
TAKS sınırı `0.400000001` ve parsel `1000.000000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sözleşme örneği 3: columns a, t, k, ts, ks; rows [] → dört ad eklenir, rows []. Satırsız tabloda `taks` sütunu
bulunması ve tabloda olmayan sütun adı → INVALID_INPUT.

## equal-decimal-forms
Q1: 0400, 0100.0, 00800, 0.250, 2.0 → 100/400 = 0.25 → 0.2500, = 0.250 → true; 800/400 = 2 → 2.0000, = 2.0 →
true.
Q2: 0001000, 400.00000000, 1200.0, 0.40, 1.20000000 → 0.4000, 1.2000, true, true.

## column-name-matching
Sütunlar Parsel, parsel, taban, `taban `, insaat, `" "`, ks, Taks. Parametreler parsel, `taban `, insaat, `" "`,
ks. Satır: Parsel 999 ve taban 1 kullanılmaz. 50/200 = 0.25 → 0.2500 ≤ 0.25 → true; 300/200 = 1.5 → 1.5000 ≤ 1.5
→ true. `Taks` sütunu (x) çıkışta aynen kalır. Tabloda olmayan `parsel ` (sonda boşluk) → INVALID_INPUT.

## unchecked-columns
`not` sütunu: boş, `abc 1,5`, `1e3`; ilk iki satır aynı ada (yinelenen kimlik) ve aynı değerlerle.
101/1: 400/1000 → 0.4000, true; 1200/1000 → 1.2000, true (iki kez).
Boş kimlikli satır: 300.5/750 = 0.400666… → 0.4007 > 0.40 → false; 1500/750 = 2 → 2.0000 → true.
"""

C = ["ada", "parsel", "taban", "insaat", "taks_s", "kaks_s"]
CO = C + ["taks", "kaks", "taks_ok", "kaks_ok"]
N = "9" * 32
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def F(satirlar, sutunlar=C, p="parsel", t="taban", k="insaat", ts="taks_s", ks="kaks_s"):
    return {"table": T(sutunlar, satirlar), "parcel_area_column": p, "footprint_area_column": t,
            "gross_floor_area_column": k, "taks_limit_column": ts, "kaks_limit_column": ks}


def TEK(parsel="1000", taban="400", insaat="1200", ts="0.40", ks="1.20"):
    return F([["X", parsel, taban, insaat, ts, ks]])


def OK(v):
    return "true" if v else "false"


def GECERLI(id_, case, covers, oracle, satirlar, sonuclar):
    return {"id": id_, "case": case, "covers": covers, "oracle": oracle, "input": F(satirlar),
            "expected": SONUC(CO, EK(satirlar, sonuclar))}


def GECERSIZ(id_, girdi, covers=()):
    return {"id": id_, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


SATIR_TIPIK = [["A1", "500", "200", "750", "0.40", "1.50"], ["A2", "1250", "400", "2000", "0.30", "1.60"],
               ["A3", "640", "96", "1100", "0.25", "1.75"], ["A4", "2400", "1000", "5000", "0.35", "2.00"]]
SATIR_ORTAK = [["B1", "1000", "350", "1050", "0.35", "1.05"], ["B2", "812.5", "300", "900", "0.35", "1.05"],
               ["B3", "1500", "420.75", "1260", "0.35", "1.05"], ["B4", "1000", "351", "1049.99", "0.35", "1.05"]]
SATIR_ESIT = [["E1", "3", "1", "2", "0.33333333", "0.66666667"],
              ["E2", "100000000", "40000001", "120000000", "0.4", "1.2"],
              ["E3", "8", "3", "9", "0.375", "1.125"], ["E4", "8", "3", "9", "0.37499999", "1.12500001"]]
SATIR_KESIN = [["R1", "3", "1", "2", "0.3333", "0.6667"], ["R2", "20000", "6667", "13333", "0.33335", "0.66664"],
               ["R3", "20000", "6666.8", "13331", "0.3333", "0.66655"]]
SATIR_YARI = [["X", "20000", "1", "0", "0.0001", "0"], ["H2", "20000", "0.9999", "3", "1", "1"],
              ["H3", "16", "1", "2.5", "1", "1"], ["H4", "200000", "9.99999", "10.00001", "1", "1"],
              ["H5", "20000", "19999", "39999", "1", "2"]]
SATIR_BIR = [["U1", "100", "150", "120", "1", "2"], ["U2", "100", "100", "0", "1", "0"],
             ["U3", "0.5", "3", "2", "5", "4"]]
SATIR_SIFIR = [["Z1", "1000", "0", "0", "0", "0"], ["Z2", "1000", "1", "1", "0", "0"],
               ["Z3", "1000", "0.00000001", "0", "0", "0"]]
SATIR_BUYUK = [["I1", "1", N, N, N, N], ["I2", "1", N + ".99994", "0", N, "0"],
               ["I3", "0.00000001", "0.00000001", "3" + "0" * 23, "1", "1"]]
SATIR_ESDEGER = [["Q1", "0400", "0100.0", "00800", "0.250", "2.0"],
                 ["Q2", "0001000", "400.00000000", "1200.0", "0.40", "1.20000000"]]
AD_SUTUN = ["Parsel", "parsel", "taban", "taban ", "insaat", " ", "ks", "Taks"]
AD_SATIR = [["999", "200", "1", "50", "300", "0.25", "1.5", "x"]]
SERBEST = ["ada", "not", "parsel", "taban", "insaat", "taks_s", "kaks_s"]
SERBEST_SATIR = [["101/1", "", "1000", "400", "1200", "0.40", "1.20"],
                 ["101/1", "abc 1,5", "1000", "400", "1200", "0.40", "1.20"],
                 ["", "1e3", "750", "300.5", "1500", "0.40", "2.00"]]

VEKTORLER = [
    GECERLI("per-row-limits", "typical", ["limit-equality", "per-row-limits"], "per-row-limits", SATIR_TIPIK,
            [["0.4000", "1.5000", "true", "true"], ["0.3200", "1.6000", "false", "true"],
             ["0.1500", "1.7188", "true", "true"], ["0.4167", "2.0833", "false", "false"]]),
    GECERLI("uniform-limits", "typical", ["uniform-limits"], "uniform-limits", SATIR_ORTAK,
            [["0.3500", "1.0500", "true", "true"], ["0.3692", "1.1077", "false", "false"],
             ["0.2805", "0.8400", "true", "true"], ["0.3510", "1.0500", "false", "true"]]),
    # sınırlar
    GECERLI("limit-equality", "boundary", ["limit-equality"], "limit-equality", SATIR_ESIT,
            [["0.3333", "0.6667", "false", "true"], ["0.4000", "1.2000", "false", "true"],
             ["0.3750", "1.1250", "true", "true"], ["0.3750", "1.1250", "false", "true"]]),
    GECERLI("zero-values", "boundary", ["zero-values"], "zero-values", SATIR_SIFIR,
            [["0.0000", "0.0000", "true", "true"], ["0.0010", "0.0010", "false", "false"],
             ["0.0000", "0.0000", "false", "true"]]),
    GECERLI("negative-zero-cells", "boundary", ["equal-decimal-forms", "zero-values"], "zero-values",
            [["N0", "1000", "-0", "-0.0", "-0", "-0.00"]], [["0.0000", "0.0000", "true", "true"]]),
    GECERSIZ("footprint-negative", TEK(taban="-0.00000001"), ["zero-values"]),
    GECERSIZ("taks-limit-negative", TEK(ts="-0.1"), ["zero-values"]),
    GECERLI("parcel-area-tiny", "boundary", ["parcel-area-positive"], "parcel-area-positive",
            [["P1", "0.00000001", "0.00000001", "0.00000002", "1", "2"]], [["1.0000", "2.0000", "true", "true"]]),
    GECERSIZ("parcel-zero", TEK(parsel="0"), ["parcel-area-positive"]),
    GECERSIZ("parcel-negative-zero", TEK(parsel="-0"), ["parcel-area-positive"]),
    GECERLI("integer-digits-max", "boundary", ["integer-digits-max"], "integer-digits-max", SATIR_BUYUK,
            [[N + ".0000", N + ".0000", "true", "true"], [N + ".9999", "0.0000", "false", "true"],
             ["1.0000", "3" + "0" * 31 + ".0000", "true", "false"]]),
    GECERSIZ("integer-digits-over-division", TEK(parsel="0.00000001", taban="0", insaat="3" + "0" * 24),
             ["integer-digits-max"]),
    GECERSIZ("integer-digits-over-rounding", TEK(parsel="1", taban=N + ".99995", insaat="0"),
             ["integer-digits-max"]),
    GECERSIZ("integer-digits-over-cell", TEK(taban="1" + "0" * 32), ["integer-digits-max"]),
    GECERLI("fraction-digits-max", "boundary", ["exact-vs-rounded", "fraction-digits-max"], "fraction-digits-max",
            [["F1", "0.12345678", "0.01234567", "0.24691356", "0.1", "2"]], [["0.1000", "2.0000", "true", "true"]]),
    GECERSIZ("fraction-digits-over-limit", TEK(ts="0.400000001"), ["fraction-digits-max"]),
    GECERSIZ("fraction-digits-over-parcel", TEK(parsel="1000.000000001"), ["fraction-digits-max"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": F([], ["a", "t", "k", "ts", "ks"], "a", "t", "k", "ts", "ks"),
     "expected": SONUC(["a", "t", "k", "ts", "ks", "taks", "kaks", "taks_ok", "kaks_ok"], [])},
    GECERSIZ("no-rows-output-name-exists", F([], C + ["taks"]), ["no-rows"]),
    GECERSIZ("no-rows-unknown-column", F([], C, ks="kaks_sinir"), ["no-rows"]),
    # uçlar
    GECERLI("exact-vs-rounded", "edge", ["exact-vs-rounded", "half-up-tie"], "exact-vs-rounded", SATIR_KESIN,
            [["0.3333", "0.6667", "false", "true"], ["0.3334", "0.6667", "true", "false"],
             ["0.3333", "0.6666", "false", "true"]]),
    GECERLI("half-up-tie", "edge", ["half-up-tie"], "half-up-tie", SATIR_YARI,
            [["0.0001", "0.0000", "true", "true"], ["0.0000", "0.0002", "true", "true"],
             ["0.0625", "0.1563", "true", "true"], ["0.0000", "0.0001", "true", "true"],
             ["1.0000", "2.0000", "true", "true"]]),
    GECERLI("ratio-above-one", "edge", ["ratio-above-one"], "ratio-above-one", SATIR_BIR,
            [["1.5000", "1.2000", "false", "true"], ["1.0000", "0.0000", "true", "true"],
             ["6.0000", "4.0000", "false", "true"]]),
    GECERLI("equal-decimal-forms", "edge", ["equal-decimal-forms"], "equal-decimal-forms", SATIR_ESDEGER,
            [["0.2500", "2.0000", "true", "true"], ["0.4000", "1.2000", "true", "true"]]),
    {"id": "column-name-matching", "case": "edge", "covers": ["column-name-matching"],
     "oracle": "column-name-matching",
     "input": F(AD_SATIR, AD_SUTUN, "parsel", "taban ", "insaat", " ", "ks"),
     "expected": SONUC(AD_SUTUN + ["taks", "kaks", "taks_ok", "kaks_ok"],
                       EK(AD_SATIR, [["0.2500", "1.5000", "true", "true"]]))},
    GECERSIZ("column-name-trailing-space", F([["X", "1000", "400", "1200", "0.40", "1.20"]], p="parsel "),
             ["column-name-matching"]),
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": F(SERBEST_SATIR, SERBEST),
     "expected": SONUC(SERBEST + ["taks", "kaks", "taks_ok", "kaks_ok"],
                       EK(SERBEST_SATIR, [["0.4000", "1.2000", "true", "true"], ["0.4000", "1.2000", "true", "true"],
                                          ["0.4007", "2.0000", "false", "true"]]))},
    # biçim, önkoşullar ve şema
    GECERSIZ("parcel-comma", TEK(parsel="1,000")),
    GECERSIZ("parcel-leading-space", TEK(parsel=" 1000")),
    GECERSIZ("parcel-trailing-newline", TEK(parsel="1000\n")),
    GECERSIZ("parcel-exponent", TEK(parsel="1e3")),
    GECERSIZ("footprint-empty", TEK(taban="")),
    GECERSIZ("bad-cell-after-valid-rows",
             F([["A", "1000", "400", "1200", "0.40", "1.20"], ["B", "750", "300", "900", "0.40", "1.20"],
                ["C", "500", "200", "12OO", "0.40", "1.20"]])),
    GECERSIZ("output-name-exists", F([["X", "1000", "400", "1200", "0.40", "1.20", "y"]], C + ["taks"])),
    GECERSIZ("same-column-twice", F([["X", "1000", "400", "1200", "0.40", "1.20"]], t="parsel")),
    GECERSIZ("unknown-column", F([["X", "1000", "400", "1200", "0.40", "1.20"]], k="insaat_m2")),
    GECERSIZ("row-width", F([["X", "1000", "400", "1200", "0.40", "1.20"], ["Y", "1000", "400", "1200", "0.40"]])),
    GECERSIZ("extra-field", {**TEK(), "decimals": 4}),
    GECERSIZ("missing-kaks-limit-column",
             {k: v for k, v in TEK().items() if k != "kaks_limit_column"}),
]
