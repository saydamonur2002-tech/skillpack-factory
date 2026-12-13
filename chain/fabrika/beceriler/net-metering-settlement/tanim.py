from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "net-metering-settlement"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Settle each period row of production and consumption exactly into self-consumption, grid export, grid "
            "import and net consumption, with optional import cost and export credit, appended to the shared table.")
GOVDE = (
    "Her satırda (dönemde) üretim P ve tüketim C değerinden öz tüketimi, şebekeye verilen ve şebekeden alınan "
    "enerjiyi ve net tüketimi, birim fiyatlar verilmişse ödenecek ve alacak tutarlarını hesaplar ve yeni sütunlar "
    "olarak en sona ekler. Kaynak: net ölçüm tanımı, 16 U.S.C. 2621(d)(11) (ABD federal mevzuatı, kamu malı): "
    "yerinde üretilip şebekeye verilen enerji faturalama dönemi içinde şebekeden alınana mahsup edilir.\n\n"
    "Girdi: `table`, `production_column`, `consumption_column`, `decimals` (0–8 JSON tam sayısı) zorunlu; "
    "`import_price` ve `export_price` (ondalık metin) isteğe bağlı ve birbirinden bağımsızdır; başka alan yoktur; "
    "iki sütun adı birbirinden farklıdır.\n\n"
    "- Mahsuplaşma yalnız satır içinde yapılır: bir satır bir dönemdir; devir, birikmiş kredi ya da satırlar arası "
    "hesap yoktur; aynı dönem etiketi birden çok satırda geçse de satırlar birleştirilmez.\n"
    "- Birimler: P ve C kWh; fiyatlar para birimi/kWh; tutarlar fiyatın para birimindedir. Gerçek bir ülkenin oranı, "
    "tarifesi ya da vergisi gömülü değildir; birim ya da para dönüşümü yoktur.\n"
    "- Değer koşulları: her satırda P ve C ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` "
    "sıfırdır) ve ≥ 0. Verilen fiyat ondalık metin (JSON dizgisi) ve ≥ 0; satır olmasa da doğrulanır.\n"
    "- Hesap (kesin; ara yuvarlama ve kayan nokta yok): `self_consumption` = min(P, C); `grid_export` = "
    "max(0, P − C); `grid_import` = max(0, C − P); `net_consumption` = C − P; `import_cost` = kesin `grid_import` "
    "· `import_price` (yalnız fiyat verilmişse); `export_credit` = kesin `grid_export` · `export_price` (yalnız "
    "fiyat verilmişse). Tutarlar yuvarlanmış hücreden değil kesin enerjiden hesaplanır.\n"
    "- Yazım: her yeni hücre kendi kesin değerinden `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan "
    "uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz. "
    "Sütunlar ayrı yuvarlandığından `self_consumption` + `grid_export` = P eşitliği bozulabilir.\n"
    "- Çıkış sütunları bu sırayla en sona eklenir: `self_consumption`, `grid_export`, `grid_import`, "
    "`net_consumption`, verilmişse `import_cost`, verilmişse `export_credit`. Satırsız tablo: yalnız yeni sütun "
    "adları eklenir.\n\n"
    "Önkoşullar: ortak tablo (`columns` boş olmayan benzersiz adlar, her satır başlık genişliğinde, bütün hücreler "
    "dizgi); adı geçen sütunlar birebir (harf duyarlı, kırpmasız) eşitlikle tabloda vardır; eklenecek yeni sütun "
    "adları tabloda yoktur (eklenmeyecek bir adın bulunması sorun değildir). Yazılan bir hücre 32 tam basamağı "
    "aşarsa (yuvarlama eldesi dahil) girdi geçersizdir. Yalnız adı geçen iki sütunun hücreleri denetlenir. Kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
FIYAT = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "production_column", "consumption_column", "decimals"],
    "description": ("Dönem tablosu, üretim ve tüketim (kWh) sütunlarının adları, isteğe bağlı alış ve satış birim "
                    "fiyatları (para birimi/kWh, ondalık metin, ≥ 0) ve kesir basamağı (half_up)."),
    "properties": {
        "table": TABLO, "production_column": SUTUN_ADI, "consumption_column": SUTUN_ADI,
        "import_price": FIYAT, "export_price": FIYAT,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["both-prices", "export-price-only", "import-price-only", "no-prices"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "price-zero",
            "production-equals-consumption", "zero-values"]
UCLAR = ["equal-decimal-forms", "exact-before-rounding", "half-up-tie", "name-exact", "negative-zero",
         "no-carryover", "split-rounding", "unadded-name-present", "untouched-columns"]
KAPSAM = {
    "both-prices": "İki fiyat verilmiş: net üretici, net tüketici ve sıfır üretimli dönem; altı yeni sütun.",
    "no-prices": "Fiyat yok: yalnız dört enerji sütunu eklenir, tutar sütunu yazılmaz.",
    "import-price-only": "Yalnız `import_price`: beş sütun, son sütun `import_cost`.",
    "export-price-only": "Yalnız `export_price`: beş sütun, son sütun `export_credit`.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 (satırsız tabloda da) ve metin `\"2\"` "
                      "INVALID_INPUT.",
    "zero-values": "P ve C `0`, `-0`, `-0.0` geçerli (sıfır); hemen dışı `-0.00000001` INVALID_INPUT.",
    "price-zero": "Fiyat `0` ve `-0` geçerli (tutar sıfır); `-0.00000001` INVALID_INPUT.",
    "production-equals-consumption": "P = C: verilen ve alınan sıfır, net sıfır; 0.00000001 farkla yön değişir.",
    "integer-digits-max": "32 tam basamaklı enerji ve tutar geçerli; fiyatla çarpımda ya da yuvarlama eldesiyle "
                          "33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre ve fiyat geçerli; 9 kesir basamaklı hücre INVALID_INPUT.",
    "no-rows": "Satırsız tablo: verilen fiyatlara göre 4 ya da 6 sütun adı eklenir; fiyat ve `decimals` yine "
               "doğrulanır.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.15 → 0.2, -0.15 → -0.2, 0.075 → 0.1, 10.5 → 11.",
    "negative-zero": "Sıfıra yuvarlanan negatif net (-0.4, -0.00000001) `0` / `0.00` yazılır, `-0` değil.",
    "exact-before-rounding": "Tutar kesin enerjiden: alınan 0.5 `1` yazılır ama tutar 1.5 → `2` (3 değil); "
                             "alınan 0.4 `0` ama tutar 1.2 → `1`.",
    "split-rounding": "Ayrı yuvarlama: P 1, C 0.5, `decimals` 0 → öz tüketim `1` + verilen `1` ≠ P.",
    "no-carryover": "Aynı dönem etiketli iki satır ayrı hesaplanır; birinin fazlası diğerinin açığına devretmez.",
    "untouched-columns": "Diğer sütunlar (boş, boşluklu, `-`) denetlenmez ve aynen kopyalanır; sütun sırası korunur.",
    "unadded-name-present": "`import_price` yokken tablodaki `import_cost` sütunu sorun değildir; fiyat verilince "
                            "INVALID_INPUT.",
    "name-exact": "Yalnız boşluk ad `\" \"` sıradan addır; `C` ve `c` ayrı sütundur; `Self_Consumption` "
                  "`self_consumption` ile çakışmaz; `p ` kırpılmaz.",
    "equal-decimal-forms": "`007.50`, `2.000`, `-0.0`, `0010`, fiyat `02.50` ve `1.00000000` sayısal değeriyle "
                           "hesaplanır; hücreler olduğu gibi kalır.",
}
ORNEK_GECERLI = "both-prices"
ORNEK_GECERSIZ = "negative-production"
OGRETI = ("Her satır kendi mahsuplaşma dönemidir: öz tüketim min(P, C), fazlası şebekeye verilen, açığı şebekeden "
          "alınan, net tüketim C − P'dir. Tutarlar kesin enerjiyle fiyatın çarpımıdır ve yalnız sonda bir kez "
          "`half_up` ile yuvarlanır; her sütun ayrı yuvarlandığından yuvarlanmış hücrelerin toplamı P'yi tutmayabilir. "
          "Satırlar arası devir yoktur.")
KAYNAK = ("Net ölçüm tanımı: 16 U.S.C. 2621(d)(11) (Energy Policy Act of 2005 §1251 ile PURPA §111(d)'ye eklenen "
          "hüküm; ABD federal mevzuatı kamu malıdır). Beklenen sonuçlar beceri koşusundan önce elle hesaplandı "
          "(min/max/fark ve ondalık çarpım, half_up yuvarlama); yalnız aritmetik denetimi için ayrı bir "
          "`fractions.Fraction` / `decimal.Decimal` çarpımıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satır için önce kesin değerler: öz tüketim min(P, C), verilen max(0, P − C), alınan
max(0, C − P), net C − P, ödenecek kesin alınan · import_price, alacak kesin verilen · export_price. Sonra her hücre
ayrı ayrı `decimals` basamağına half_up (tam yarıda sıfırdan uzağa) yuvarlanır; `-0` yazılmaz.
Sütun sırası: girdi sütunları, self_consumption, grid_export, grid_import, net_consumption, [import_cost],
[export_credit]. Satırlar aşağıda "öz / verilen / alınan / net / ödenecek / alacak" sırasıyla yazıldı.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız not):
- `-0` fiyat sıfırdır ve ≥ 0 koşulunu sağlar (sözleşme: "`-0` sıfırdır"); bu yüzden geçerli sayıldı.
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olarak serileşir ve girdi geçerli hâle gelir; bu nedenle `2.0` için vektör yazılmadı, yalnız burada not edildi.
- Satırsız tabloda `decimals` ve fiyat yine doğrulanır (sözleşme açık); adı geçen sütunlar da tabloda bulunmalıdır.

## both-prices
Sözleşme Örnek 1'in iki satırı ve ek satır, decimals 2, import 2.5, export 1.25.
2026-06 P 120 C 80: 80.00 / 40.00 / 0.00 / -40.00 / 0 · 2.5 = 0.00 / 40 · 1.25 = 50.00.
2026-12 P 50.5 C 130.25: 50.50 / 0.00 / 79.75 / 79.75 / 79.75 · 2.5 = 199.375 → tam yarı → 199.38 / 0.00.
2027-01 P 0 C 45.6: 0.00 / 0.00 / 45.60 / 45.60 / 45.6 · 2.5 = 114 → 114.00 / 0.00.

## no-prices
Sözleşme Örnek 2, decimals 0, fiyat yok (dört sütun).
saat 10 P 10.5 C 10: 10 / 0.5 → 1 / 0 / -0.5 → -1.
saat 11 P 10.4 C 10: 10 / 0.4 → 0 / 0 / -0.4 → -0 → `0`.
saat 12 P 7 C 7.5: 7 / 0 / 0.5 → 1 / 0.5 → 1.

## import-price-only
decimals 2, import 1.8, export yok (beş sütun, son import_cost).
ay 1 P 300.5 C 420.25: 300.50 / 0.00 / 119.75 / 119.75 / 119.75 · 1.8 = 215.55 → 215.55.
ay 2 P 510 C 330.75: 330.75 / 179.25 / 0.00 / -179.25 / 0.00.

## export-price-only
decimals 3, export 0.85, import yok (beş sütun, son export_credit).
a P 12.345 C 7.5: 7.500 / 4.845 / 0.000 / -4.845 / 4.845 · 0.85 = 4.11825 → 4. kesir 2 < 5 → 4.118.
b P 3 C 9.125: 3.000 / 0.000 / 6.125 / 6.125 / 0.000.

## decimals-eight
decimals 8, import 0.5, export 0.33333333.
r1 P 0 C 0.00000001: 0.00000000 / 0.00000000 / 0.00000001 / 0.00000001 / 0.00000001 · 0.5 = 0.000000005 → tam
yarı → 0.00000001 / 0.00000000.
r2 P 1.23456789 C 0.00000003: 0.00000003 / 1.23456786 / 0.00000000 / -1.23456786 / 0.00000000 /
1.23456786 · 0.33333333 = 0.41152261|5884… (ilk 8 kesir 41152261, 9. kesir 5, ardı sıfır değil) →
0.41152262.

## zero-values
decimals 2, import 3, export 3. Satırlar (P, C): (0, 0), (-0, 0), (0, -0.0): bütün altı hücre 0.00.
(0.00000001, 0): öz 0 → 0.00; verilen 0.00000001 → 0.00; alınan 0.00; net -0.00000001 → `0.00` (-0 yazılmaz);
ödenecek 0.00; alacak 0.00000003 → 0.00.
Hemen dışı: C -0.00000001 → INVALID_INPUT.

## price-zero
decimals 1, import 0, export -0 (sıfır). (5, 2): 2.0 / 3.0 / 0.0 / -3.0 / 0.0 / 3 · 0 = 0.0.
(2, 5): 2.0 / 0.0 / 3.0 / 3.0 / 3 · 0 = 0.0 / 0.0. Hemen dışı: export -0.00000001 → INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). decimals 0, import 1, export 1.
(N, 0): 0 / N / 0 / -N / 0 / N. (0, N): 0 / 0 / N / N / N / 0.
(N.4, 0): 0 / N.4 → N / 0 / -N.4 → -N / 0 / N.4 · 1 → N.
Dışı: (N, 0) ve export 2 → alacak 2N = 199…998 (33 basamak) → INVALID_INPUT. (N.5, 0) fiyatsız → verilen N.5 →
half_up → 10^32 (33 basamak, yuvarlama eldesi) → INVALID_INPUT.

## production-equals-consumption
decimals 8, import 2, export 2.
(7.5, 7.5): 7.50000000 / 0.00000000 / 0.00000000 / 0.00000000 / 0.00000000 / 0.00000000.
(7.50000001, 7.5): 7.50000000 / 0.00000001 / 0.00000000 / -0.00000001 / 0.00000000 / 0.00000002.
(7.5, 7.50000001): 7.50000000 / 0.00000000 / 0.00000001 / 0.00000001 / 0.00000002 / 0.00000000.

## no-rows
Fiyatsız, columns [p, c] → [p, c, self_consumption, grid_export, grid_import, net_consumption], rows [].
İki fiyat (1.5 ve 0.5), columns [donem, p, c] → altı yeni ad eklenir, rows []. Satırsızken export -0.1,
decimals 9 → INVALID_INPUT.

## half-up-tie
decimals 1, import 0.5, export 0.5.
(0.15, 0): 0.0 / 0.15 → 0.2 / 0.0 / -0.15 → -0.2 / 0.0 / 0.075 → 0.1.
(0, 0.15): 0.0 / 0.0 / 0.2 / 0.2 / 0.075 → 0.1 / 0.0.
(0, 0.3): 0.0 / 0.0 / 0.3 / 0.3 / 0.15 → 0.2 / 0.0.
(0.3, 0): 0.0 / 0.3 / 0.0 / -0.3 / 0.0 / 0.15 → 0.2.

## exact-before-rounding
decimals 0, import 3, export 3.
(0, 0.4): 0 / 0 / 0.4 → 0 / 0.4 → 0 / 1.2 → 1 (yuvarlanmış 0 · 3 = 0 olurdu) / 0.
(0, 0.5): 0 / 0 / 0.5 → 1 / 0.5 → 1 / 1.5 → 2 (yuvarlanmış 1 · 3 = 3 olurdu) / 0.
(1.4, 0): 0 / 1.4 → 1 / 0 / -1.4 → -1 / 0 / 4.2 → 4 (yuvarlanmış 3 olurdu).
(1, 0.5) (split-rounding): öz 0.5 → 1, verilen 0.5 → 1 (1 + 1 = 2 ≠ P 1), 0, net -0.5 → -1, 0, alacak 1.5 → 2.

## independent-rows
columns [donem, c, not, p]: üretim sütunu tüketimden sonra; `not` hücreleri boş, " x ", "-" denetlenmez.
decimals 0, import 1, export 1.
2026-05 (P 100, C 40): 40 / 60 / 0 / -60 / 0 / 60.
2026-05 (P 10, C 70): 10 / 0 / 60 / 60 / 60 / 0 (ilk satırın 60 fazlası mahsup edilmez, satırlar birleşmez).
2026-06 (P 0, C 0): 0 / 0 / 0 / 0 / 0 / 0.

## unadded-name-present
columns [p, c, import_cost]; yalnız export 2 → import_cost eklenmez, tablodaki import_cost ("abc") aynen kalır.
decimals 2. (3, 1): 1.00 / 2.00 / 0.00 / -2.00 / alacak 2 · 2 = 4.00. Aynı tablo import 1 ile → INVALID_INPUT.

## name-exact
columns [" ", "C", "Self_Consumption", "c"], production " ", consumption "C"; decimals 1, fiyat yok.
(2.5, 1): 1.0 / 1.5 / 0.0 / -1.5. `c` sütunundaki "abc" kullanılmaz ve denetlenmez.

## equal-decimal-forms
decimals 2, import 02.50 (= 2.5), export 1.00000000 (= 1).
(007.50, 2.000): 2.00 / 5.50 / 0.00 / -5.50 / 0.00 / 5.50.
(-0.0, 0010): 0.00 / 0.00 / 10.00 / 10.00 / 25.00 / 0.00.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
YENI = ["self_consumption", "grid_export", "grid_import", "net_consumption"]
PC = ["p", "c"]
N = "9" * 32


def NM(tablo, ondalik, ithal=None, ihrac=None, p="p", c="c"):
    girdi = {"table": tablo, "production_column": p, "consumption_column": c, "decimals": ondalik}
    if ithal is not None:
        girdi["import_price"] = ithal
    if ihrac is not None:
        girdi["export_price"] = ihrac
    return girdi


def EK(satirlar, sonuclar):
    return [s + r for s, r in zip(satirlar, sonuclar)]


IKI = YENI + ["import_cost", "export_credit"]
ORNEK1 = [["2026-06", "120", "80"], ["2026-12", "50.5", "130.25"], ["2027-01", "0", "45.6"]]
ORNEK2 = [["10", "10.5", "10"], ["11", "10.4", "10"], ["12", "7", "7.5"]]
ALIS = [["1", "300.5", "420.25"], ["2", "510", "330.75"]]
SATIS = [["a", "12.345", "7.5"], ["b", "3", "9.125"]]
SEKIZ = [["0", "0.00000001"], ["1.23456789", "0.00000003"]]
SIFIR = [["0", "0"], ["-0", "0"], ["0", "-0.0"], ["0.00000001", "0"]]
FSIFIR = [["5", "2"], ["2", "5"]]
BUYUK = [[N, "0"], ["0", N], [N + ".4", "0"]]
ESIT = [["7.5", "7.5"], ["7.50000001", "7.5"], ["7.5", "7.50000001"]]
YARI = [["0.15", "0"], ["0", "0.15"], ["0", "0.3"], ["0.3", "0"]]
KESIN = [["0", "0.4"], ["0", "0.5"], ["1.4", "0"], ["1", "0.5"]]
BAGIMSIZ = [["2026-05", "40", "", "100"], ["2026-05", "70", " x ", "10"], ["2026-06", "0", "-", "0"]]
BICIM = [["007.50", "2.000"], ["-0.0", "0010"]]
GECERLI = T(["donem", "p", "c"], [["2026-06", "120", "80"]])
Z8 = "0.00000000"

VEKTORLER = [
    # bölümler
    {"id": "both-prices", "case": "typical", "covers": ["both-prices", "half-up-tie"], "oracle": "both-prices",
     "input": NM(T(["donem", "uretim", "tuketim"], ORNEK1), 2, "2.5", "1.25", "uretim", "tuketim"),
     "expected": SONUC(["donem", "uretim", "tuketim"] + IKI, EK(ORNEK1, [
         ["80.00", "40.00", "0.00", "-40.00", "0.00", "50.00"],
         ["50.50", "0.00", "79.75", "79.75", "199.38", "0.00"],
         ["0.00", "0.00", "45.60", "45.60", "114.00", "0.00"]]))},
    {"id": "no-prices", "case": "typical", "covers": ["decimals-range", "half-up-tie", "negative-zero", "no-prices"],
     "oracle": "no-prices", "input": NM(T(["saat", "p", "c"], ORNEK2), 0),
     "expected": SONUC(["saat", "p", "c"] + YENI, EK(ORNEK2, [
         ["10", "1", "0", "-1"], ["10", "0", "0", "0"], ["7", "0", "1", "1"]]))},
    {"id": "import-price-only", "case": "typical", "covers": ["import-price-only"], "oracle": "import-price-only",
     "input": NM(T(["ay", "pv", "yuk"], ALIS), 2, ithal="1.8", p="pv", c="yuk"),
     "expected": SONUC(["ay", "pv", "yuk"] + YENI + ["import_cost"], EK(ALIS, [
         ["300.50", "0.00", "119.75", "119.75", "215.55"], ["330.75", "179.25", "0.00", "-179.25", "0.00"]]))},
    {"id": "export-price-only", "case": "typical", "covers": ["export-price-only"], "oracle": "export-price-only",
     "input": NM(T(["gun", "p", "c"], SATIS), 3, ihrac="0.85"),
     "expected": SONUC(["gun", "p", "c"] + YENI + ["export_credit"], EK(SATIS, [
         ["7.500", "4.845", "0.000", "-4.845", "4.118"], ["3.000", "0.000", "6.125", "6.125", "0.000"]]))},
    # sınırlar
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max", "half-up-tie"],
     "oracle": "decimals-eight", "input": NM(T(PC, SEKIZ), 8, "0.5", "0.33333333"),
     "expected": SONUC(PC + IKI, EK(SEKIZ, [
         [Z8, Z8, "0.00000001", "0.00000001", "0.00000001", Z8],
         ["0.00000003", "1.23456786", Z8, "-1.23456786", Z8, "0.41152262"]]))},
    {"id": "zero-values", "case": "boundary", "covers": ["negative-zero", "zero-values"], "oracle": "zero-values",
     "input": NM(T(PC, SIFIR), 2, "3", "3"),
     "expected": SONUC(PC + IKI, EK(SIFIR, [["0.00"] * 6] * 4))},
    {"id": "price-zero", "case": "boundary", "covers": ["price-zero"], "oracle": "price-zero",
     "input": NM(T(PC, FSIFIR), 1, "0", "-0"),
     "expected": SONUC(PC + IKI, EK(FSIFIR, [["2.0", "3.0", "0.0", "-3.0", "0.0", "0.0"],
                                             ["2.0", "0.0", "3.0", "3.0", "0.0", "0.0"]]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": NM(T(PC, BUYUK), 0, "1", "1"),
     "expected": SONUC(PC + IKI, EK(BUYUK, [["0", N, "0", "-" + N, "0", N], ["0", "0", N, N, N, "0"],
                                            ["0", N, "0", "-" + N, "0", N]]))},
    {"id": "production-equals-consumption", "case": "boundary", "covers": ["production-equals-consumption"],
     "oracle": "production-equals-consumption", "input": NM(T(PC, ESIT), 8, "2", "2"),
     "expected": SONUC(PC + IKI, EK(ESIT, [
         ["7.50000000", Z8, Z8, Z8, Z8, Z8],
         ["7.50000000", "0.00000001", Z8, "-0.00000001", Z8, "0.00000002"],
         ["7.50000000", Z8, "0.00000001", "0.00000001", "0.00000002", Z8]]))},
    {"id": "no-rows-no-prices", "case": "boundary", "covers": ["no-prices", "no-rows"], "oracle": "no-rows",
     "input": NM(T(PC, []), 0), "expected": SONUC(PC + YENI, [])},
    {"id": "no-rows-both-prices", "case": "boundary", "covers": ["both-prices", "no-rows"], "oracle": "no-rows",
     "input": NM(T(["donem", "p", "c"], []), 2, "1.5", "0.5"), "expected": SONUC(["donem", "p", "c"] + IKI, [])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": NM(T(PC, YARI), 1, "0.5", "0.5"),
     "expected": SONUC(PC + IKI, EK(YARI, [["0.0", "0.2", "0.0", "-0.2", "0.0", "0.1"],
                                           ["0.0", "0.0", "0.2", "0.2", "0.1", "0.0"],
                                           ["0.0", "0.0", "0.3", "0.3", "0.2", "0.0"],
                                           ["0.0", "0.3", "0.0", "-0.3", "0.0", "0.2"]]))},
    {"id": "exact-before-rounding", "case": "edge", "covers": ["exact-before-rounding", "split-rounding"],
     "oracle": "exact-before-rounding", "input": NM(T(PC, KESIN), 0, "3", "3"),
     "expected": SONUC(PC + IKI, EK(KESIN, [["0", "0", "0", "0", "1", "0"], ["0", "0", "1", "1", "2", "0"],
                                            ["0", "1", "0", "-1", "0", "4"], ["1", "1", "0", "-1", "0", "2"]]))},
    {"id": "independent-rows", "case": "edge", "covers": ["no-carryover", "untouched-columns"],
     "oracle": "independent-rows", "input": NM(T(["donem", "c", "not", "p"], BAGIMSIZ), 0, "1", "1"),
     "expected": SONUC(["donem", "c", "not", "p"] + IKI, EK(BAGIMSIZ, [
         ["40", "60", "0", "-60", "0", "60"], ["10", "0", "60", "60", "60", "0"], ["0", "0", "0", "0", "0", "0"]]))},
    {"id": "unadded-name-present", "case": "edge", "covers": ["export-price-only", "unadded-name-present"],
     "oracle": "unadded-name-present", "input": NM(T(["p", "c", "import_cost"], [["3", "1", "abc"]]), 2, ihrac="2"),
     "expected": SONUC(["p", "c", "import_cost"] + YENI + ["export_credit"],
                       [["3", "1", "abc", "1.00", "2.00", "0.00", "-2.00", "4.00"]])},
    {"id": "name-exact", "case": "edge", "covers": ["name-exact", "untouched-columns"], "oracle": "name-exact",
     "input": NM(T([" ", "C", "Self_Consumption", "c"], [["2.5", "1", "x", "abc"]]), 1, p=" ", c="C"),
     "expected": SONUC([" ", "C", "Self_Consumption", "c"] + YENI, [["2.5", "1", "x", "abc", "1.0", "1.5", "0.0",
                                                                     "-1.5"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "negative-zero"],
     "oracle": "equal-decimal-forms", "input": NM(T(PC, BICIM), 2, "02.50", "1.00000000"),
     "expected": SONUC(PC + IKI, EK(BICIM, [["2.00", "5.50", "0.00", "-5.50", "0.00", "5.50"],
                                            ["0.00", "0.00", "10.00", "10.00", "25.00", "0.00"]]))},
    # geçersiz: değerler
    {"id": "negative-production", "case": "invalid", "covers": ["zero-values"], "oracle": "sozlesme",
     "input": NM(T(["saat", "p", "c"], [["10", "10.5", "10"], ["11", "-1", "10"]]), 0)},
    {"id": "consumption-below-zero", "case": "invalid", "covers": ["zero-values"], "oracle": "sozlesme",
     "input": NM(T(PC, [["1", "2"], ["0", "-0.00000001"]]), 2)},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": NM(T(["saat", "p", "c"], [["10", "", "10"]]), 0)},
    {"id": "cell-nine-fraction-digits", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": NM(T(PC, [["1.000000001", "1"]]), 8)},
    {"id": "price-below-zero", "case": "invalid", "covers": ["price-zero"], "oracle": "sozlesme",
     "input": NM(T(PC, [["5", "2"]]), 2, ihrac="-0.00000001")},
    {"id": "price-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": NM(T(PC, [["5", "2"]]), 2, ihrac=1.25)},
    {"id": "price-null", "case": "invalid", "oracle": "sozlesme",
     "input": {**NM(T(PC, [["5", "2"]]), 2, ihrac="1.25"), "import_price": None}},
    {"id": "no-rows-negative-price", "case": "invalid", "covers": ["no-rows", "price-zero"], "oracle": "sozlesme",
     "input": NM(T(PC, []), 2, ihrac="-0.1")},
    {"id": "integer-digits-over-by-price", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": NM(T(PC, [[N, "0"]]), 0, ihrac="2")},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": NM(T(PC, [[N + ".5", "0"]]), 0)},
    # geçersiz: decimals
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": NM(GECERLI, 9, p="p", c="c")},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": NM(GECERLI, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": NM(GECERLI, "2")},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": NM(T(PC, []), 9)},
    # geçersiz: adlar ve tablo
    {"id": "same-columns", "case": "invalid", "oracle": "sozlesme", "input": NM(GECERLI, 2, p="p", c="p")},
    {"id": "unknown-column-no-trim", "case": "invalid", "covers": ["name-exact"], "oracle": "sozlesme",
     "input": NM(GECERLI, 2, p="p ")},
    {"id": "empty-column-name", "case": "invalid", "oracle": "sozlesme", "input": NM(GECERLI, 2, p="")},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": NM(T(["p", "c", "self_consumption"], [["1", "2", "x"]]), 2)},
    {"id": "added-price-column-exists", "case": "invalid", "covers": ["unadded-name-present"], "oracle": "sozlesme",
     "input": NM(T(["p", "c", "import_cost"], [["3", "1", "abc"]]), 2, "1", "2")},
    {"id": "duplicate-header", "case": "invalid", "oracle": "sozlesme",
     "input": NM(T(["p", "c", "p"], [["1", "2", "3"]]), 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": NM(T(PC, [["1", "2"], ["3"]]), 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**NM(T(PC, [["1", "2"]]), 2), "carryover": "yearly"}},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(PC, [["1", "2"]]), "production_column": "p", "consumption_column": "c"}},
]
