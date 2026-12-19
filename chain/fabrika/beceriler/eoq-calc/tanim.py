from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC  # noqa: F401

AD = "eoq-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the economic order quantity sqrt(2DS/H) per row from annual demand, cost per order and annual "
            "holding cost per unit, exactly, and append it as a new column. Use it for lot sizing in purchasing.")
GOVDE = (
    "Her satırda yıllık talep D (`demand_column`), sipariş başına maliyet S (`order_cost_column`) ve birim başına "
    "yıllık elde tutma maliyeti H (`holding_cost_column`) değerlerinden ekonomik sipariş miktarını "
    "Q* = √(2·D·S / H) hesaplar ve `output_column` adıyla tablonun en sonuna ekler. Kaynak: F. W. Harris, 1913. "
    "Girdi sütunları, hücreleri ve satır sırası değişmez; satırlar bağımsızdır (yinelenen satır ayrı hesaplanır). "
    "Birim dönüşümü yapılmaz: D ile H aynı döneme (yıl), S ile H aynı para birimine göre verilmelidir.\n\n"
    "Girdi: `table`, `demand_column`, `order_cost_column`, `holding_cost_column`, `output_column` ve `decimals` "
    "(JSON tam sayısı 0–8, satır olmasa da doğrulanır); altısı da zorunludur, başka alan yoktur.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). D ≥ 0 ve S ≥ 0 "
    "(sıfırsa EOQ 0); H > 0 (`0`, `-0` ve eksi H geçersiz).\n"
    "- Hesap yolu: q = 2·D·S/H kesin kesir; V = q'nun 50 anlamlı basamağa yarımda çifte yuvarlanmış ondalığı; "
    "E50 = V'nin 50 basamaklı Python `decimal` karekökü (q = 0 ise 0); sonuç E50'nin `decimals` kesir basamağına "
    "`half_up` (tam yarıda sıfırdan uzağa) yuvarlanmasıdır. `half_up` kesin değere değil E50'ye uygulanır. Kayan "
    "nokta kullanılmaz.\n"
    "- Sonuç tam `decimals` kesir basamağıyla yazılır (0 ise nokta yok); `-0` ve üs gösterimi yazılmaz. Yuvarlanmış "
    "EOQ'nun tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32 dahil) girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; üç değer sütunu tabloda vardır ve birbirinden farklıdır; "
    "`output_column` tabloda yoktur. Ad eşleşmesi birebir ve harf duyarlıdır; yalnız boşluktan oluşan ad geçerlidir, "
    "boş ad geçersizdir. Adı geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız `output_column` adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "demand_column", "order_cost_column", "holding_cost_column", "output_column", "decimals"],
    "description": "Tablo, yıllık talep, sipariş başına maliyet ve birim başına yıllık elde tutma maliyeti "
                   "sütunlarının adları, yeni EOQ sütununun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "demand_column": SUTUN_ADI, "order_cost_column": SUTUN_ADI,
        "holding_cost_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["irrational-eoq", "perfect-square-eoq"]
SINIRLAR = ["decimals-range", "demand-nonnegative", "fraction-digits-max", "holding-cost-positive",
            "integer-digits-max", "no-rows", "order-cost-nonnegative"]
UCLAR = ["decimal-forms", "exact-names", "fifty-digit-tie", "half-up-tie", "independent-rows", "negative-zero",
         "nonterminating-quotient", "unchecked-columns"]
KAPSAM = {
    "irrational-eoq": "2DS/H tam kare değil: karekök 50 basamağa, sonra `decimals` basamağına yuvarlanır "
                      "(√320000 → `565.69`, √80000 → `282.843`).",
    "perfect-square-eoq": "2DS/H tam kare: kesin kök (√40000 → `200.00`, √576 → `24.0`).",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT.",
    "demand-nonnegative": "D `0`, `-0`, `0.0`, `-0.0` geçerli (EOQ 0) ve `0.00000001` geçerli; `-0.00000001` "
                          "INVALID_INPUT.",
    "order-cost-nonnegative": "S `0`, `-0`, `0.00000000` geçerli (EOQ 0) ve `0.00000001` geçerli; `-0.00000001` "
                              "INVALID_INPUT.",
    "holding-cost-positive": "H `0.00000001` geçerli; `0`, `-0` ve `-0.00000001` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı EOQ geçerli (32 dokuz; `…99.5` `decimals` 1 ile); aynı girdi `decimals` "
                          "0 ile yuvarlamayla 10^32 olur ve INVALID_INPUT; ≈1.4 × 10^36 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır (√10^-16 → `0.00000001`); 9 kesir basamağı "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` adı; `decimals` 9 ya da tabloda var olan `output_column` "
               "INVALID_INPUT.",
    "half-up-tie": "Kesin tam yarı sıfırdan uzağa: 2.5 → `3`, 1.5 → `2`, 0.25 → `0.3`, 0.65 → `0.7`, 5·10^-9 → "
                   "`0.00000001`.",
    "fifty-digit-tie": "Kesin kök yarının hemen altında ama E50 tam yarı: `half_up` E50'ye uygulanır "
                       "(5·10^24 + ½ − 2.5·10^-26 → `5000000000000000000000001`).",
    "nonterminating-quotient": "q sonlu ondalık değil (200/3, 2/7, 4/3, 1887500/3): V 50 basamağa yuvarlanır.",
    "negative-zero": "D ya da S `-0` / `-0.0`: sonuç `0.00`, `-0.00` değil; girdi hücresi `-0` olarak kalır.",
    "decimal-forms": "`01200`, `0050.0`, `03`, `1200.0`, `007` değerleriyle hesaplanır; hücreler olduğu gibi kalır.",
    "independent-rows": "Birebir aynı iki satır ayrı ayrı ve aynı biçimde hesaplanır; tekilleştirme yok.",
    "exact-names": "Ad eşleşmesi harf duyarlı (`Talep` ile `talep` ayrı; `EOQ` varken `eoq` yeni ad olabilir); "
                   "yalnız boşluktan oluşan ad `\" \"` geçerli.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş, `x`, `1e3`, `NaN`, ` y ` hücreleri denetlenmez ve aynen "
                         "taşınır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "holding-cost-zero"
OGRETI = ("Ekonomik sipariş miktarı, sipariş maliyetiyle elde tutma maliyetinin toplamını en küçük yapan miktardır: "
          "Q* = √(2·D·S / H). q kesin kesirdir; bir kez 50 anlamlı basamağa bölünür, karekökü 50 basamakla alınır ve "
          "yalnız sonda `decimals` basamağına yarımda sıfırdan uzağa yuvarlanır. Bu yüzden son yuvarlama kesin köke "
          "değil 50 basamaklı köke uygulanır. H sıfır ya da eksi olamaz; D ya da S sıfırsa EOQ 0'dır.")
KAYNAK = ("Formül: F. W. Harris, \"How Many Parts to Make at Once\", Factory, The Magazine of Management, 10(2), "
          "1913; bugünkü gösterim TC(Q) = (D/Q)·S + (Q/2)·H, en küçüğü Q* = √(2DS/H). Hesap yolu ve yuvarlama "
          "sözleşmenin bağlayıcı adımlarıdır. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; yalnız "
          "aritmetik denetimi için sözleşmedeki adımları izleyen ayrı bir `fractions`/`decimal` hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda q = 2·D·S/H kesin kesir; V = q'nun 50 anlamlı basamağa yarımda çifte bölümü; E50 = V'nin
50 basamaklı karekökü; sonuç E50'nin `decimals` kesir basamağına `half_up` yuvarlanmasıdır. Tam karelerde kök kesindir;
diğerlerinde kök uzun karekök yöntemiyle bulundu ve yuvarlanacak basamağın ardındaki basamaklar yarıdan açıkça uzak.
Sütun adları vektörde verildiği gibidir; çıkış tablosu girdi sütunları + `output_column`.

Varsayımlar (sözleşme açıkça söylemiyor ya da yalnız örnekle söylüyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `decimals` için JSON `2.0` sözleşmeye göre geçersizdir; ancak vectors.json JCS ile yazıldığında `2.0` `2` olur ve
  girdi geçerli hâle gelir. Bu yüzden `2.0` vektörü yazılmadı; burada not olarak kalır.

## contract-example-1
Sözleşme Örnek 1, `decimals` 2. A: q = 2·1200·50/3 = 40000, √ = 200 → `200.00`. B: q = 2·10000·40/2.5 = 320000,
E50 = 565.68542494923801952… → 3. kesir basamağı 5, ardı 4923… → `565.69`. C: D = 0 → q = 0 → `0.00`.
D: q = 2·5000·75.5/1.2 = 1887500/3 = 629166.666…; V = 629166.66666666666666666666666666666666666666666667;
E50 = 793.20026895… → `793.20`. `not` sütunundaki boş ve `x` denetlenmez.

## irrational-eoq
`decimals` 3. 2·2400·25/1.5 = 80000, √ = 282.84271247… → `282.843`. 2·365·12.5/0.75 = 36500/3 = 12166.666…,
√ = 110.30261405… → `110.303`. 2·52000·180/4.8 = 3900000, √ = 1974.84176581… → `1974.842`. 2·1000·10/2 = 10000,
√ = 100 → `100.000`. `ek` sütunundaki `1e3`, `NaN`, ` y `, boş denetlenmez.

## perfect-square-eoq
`decimals` 1. 2·1000·10/2 = 10000 → 100 → `100.0`; 2·3600·20/1.6 = 90000 → 300 → `300.0`;
2·4.5·2/0.5 = 36 → 6 → `6.0`; 2·12·3/0.125 = 576 → 24 → `24.0`.

## contract-example-2
Sözleşme Örnek 2, `decimals` 0, `output_column` `" "`. q = 50/8 = 6.25 → 2.5 tam yarı → `3`; 18/8 = 2.25 → 1.5 →
`2`; D `-0` → 0 → `0` (hücre `-0` kalır); S = 0 → `0`; 2·12·3/0.125 = 576 → 24 → `24`.

## contract-example-3
Sözleşme Örnek 3: Örnek 2 satırsız → columns [D, S, H, " "], rows [].

## decimals-range
`decimals` 8: √320000 = 565.68542494|9238… → 9. basamak 9 → `565.68542495`; √4 = 2 → `2.00000000`;
√2 = 1.41421356|2373… → `1.41421356`. `decimals` 9, -1, `"2"` şema dışında → INVALID_INPUT.

## zero-demand-order-cost
`decimals` 4, H = 2 ya da 1. D `0`, `-0`, `0.0`, `-0.0` (S 10) → q = 0 → `0.0000`. D `0.00000001`, S 0.5, H 1 →
q = 10^-8 → √ = 0.0001 → `0.0001`. S `0`, `-0`, `0.00000000` (D 10) → `0.0000`. S `0.00000001`, D 0.5, H 1 →
`0.0001`. Eksi sıfır biçimleri sıfırdır ve D, S ≥ 0 koşulunu sağlar.

## holding-cost-positive
`decimals` 4. H = 0.00000001 (en küçük pozitif): 2·2·1/10^-8 = 4·10^8 → √ = 20000 → `20000.0000`;
2·10^-8·2·10^-8/10^-8 = 4·10^-8 → √ = 0.0002 → `0.0002`. H `0`, `-0`, `-0.00000001` → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz = 10^32 − 1. D = S = N, H = 2 → q = N² = 10^64 − 2·10^32 + 1 (64 basamak); V = ilk 50 basamak,
ardı 0…01 → aşağı: V = 10^64 − 2·10^32. √V = N·√(1 − 1/N²)… ≈ N − 5·10^-33; E50 (32 tam + 18 kesir basamak) =
N.000000000000000000 → `decimals` 0 → N (32 basamak, geçerli).
D = N, S = 5·10^31, H = 1 → q = 2·N·5·10^31 = 10^64 − 10^32 (V kesin). √q = 10^32·√(1 − 10^-32) =
10^32 − 0.5 − 1.25·10^-33 − …; E50: 18. kesir basamağından sonrası 99875… → yukarı → E50 = N.500000000000000000.
`decimals` 1 → `N.5` (32 tam basamak, geçerli). `decimals` 0 → `half_up` → 10^32 (33 basamak) → INVALID_INPUT.
Sözleşme örneği: D = S = N, H = 0.00000001 → q ≈ 2·10^72, EOQ ≈ 1.414·10^36 → INVALID_INPUT.

## fraction-digits-max
`decimals` 8. 2·10^-8·2·10^-8/(4·10^-8) = 10^-8 → √ = 10^-4 → `0.00010000`. 2·1·2·10^-8/10^-8 = 4 → `2.00000000`.
2·10^-8·10^-8/2 = 10^-16 → √ = 10^-8 → `0.00000001`. 2·10^-16/8 = 2.5·10^-17 → √ = 5·10^-9 (kesin tam yarı) →
`half_up` → `0.00000001`. 2·10^-16/32 = 6.25·10^-18 → √ = 2.5·10^-9 → `0.00000000` (üs yazılmaz).
9 kesir basamaklı `1.000000001` (D) → INVALID_INPUT.

## half-up-tie
`decimals` 1, H = 1. D·S·2: 2·0.25·0.125 = 0.0625 → 0.25 → `0.3`; 2·1.5625·0.5 = 1.5625 → 1.25 → `1.3`;
2·0.4225·0.5 = 0.4225 → 0.65 → `0.7`; 2·0.1225·0.5 = 0.1225 → 0.35 → `0.4`; yarı olmayan
2·0.0624·0.5 = 0.0624 → 0.24979991… → `0.2`.

## fifty-digit-tie
n = 5·10^24. D = 2n = 10^25, S = 2n + 2 = 10^25 + 2, H = 8 → q = 2·2n·(2n+2)/8 = n(n+1) = n² + n
= 25000000000000000000000005000000000000000000000000 (50 basamak, V kesin). √(n² + n) = n + ½ − 1/(8n) + … =
n + 0.5 − 2.5·10^-26 + …; E50'de 25 tam ve 25 kesir basamağı var; kesir kısmı 0.4999999999999999999999999|75…
→ yarımda çift kuralında yukarı → E50 = n + 0.5000000000000000000000000 (tam yarı). `decimals` 0 → `half_up` →
n + 1 = `5000000000000000000000001`. (Kesin köke `half_up` uygulansaydı `5000000000000000000000000` çıkardı;
sözleşme 5. adımı E50'yi bağlar.) Denetim satırı: D = S = 10^25, H = 8 → q = 2.5·10^49 → √ = 5·10^24 kesin →
`5000000000000000000000000`.

## nonterminating-quotient
`decimals` 4. 2·100·1/3 = 200/3 = 66.666… → √ = 8.16496580… → `8.1650`; 2·1·1/7 = 2/7 → √ = 0.53452248… →
`0.5345`; 2·2·3/9 = 4/3 → √ = 1.15470053… → `1.1547`; 1887500/3 → √ = 793.20026895… → `793.2003`.

## negative-zero
`decimals` 2. D `-0`, S `-0`, H 4 → 0 → `0.00`; D `-0.0`, S 5, H 2 → `0.00`; D 3, S `-0`, H 1 → `0.00`;
D 0, S 0, H 1 → `0.00`. Hiçbirinde `-0.00` yazılmaz; girdi hücreleri olduğu gibi kalır.

## decimal-forms
`decimals` 2. `01200`, `0050.0`, `03` = 1200, 50, 3 → 200 → `200.00`; `1200.0`, `50`, `3.0` → `200.00`; iki
birebir aynı `1200`, `50`, `3` satırı → ikisi de `200.00` (bağımsız satırlar); `007`, `14`, `1` → 2·7·14 = 196 →
14 → `14.00`; `0100`, `02`, `1` → 400 → 20 → `20.00`.

## exact-names
`decimals` 2; `demand_column` `talep` (küçük harf); `Talep` sütunu kullanılmaz. Satır 1: talep 1200, sip 50,
tut 3 → `200.00` (Talep 5000 kullanılsaydı √(500000/3) olurdu). Satır 2: talep 10000, sip 40, tut 2.5 → `565.69`
(Talep `abc` denetlenmez). Tabloda `EOQ` varken `output_column` `eoq` geçerlidir.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, ondalik, cikis="eoq", d="D", s="S", h="H": {  # noqa: E731
    "table": tablo, "demand_column": d, "order_cost_column": s, "holding_cost_column": h, "output_column": cikis,
    "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
DSH = ["D", "S", "H"]
DSHE = ["D", "S", "H", "eoq"]
N = "9" * 32
YARIM = "5" + "0" * 31
ON25 = "1" + "0" * 25
K1 = ["urun", "talep", "siparis_maliyeti", "tutma_maliyeti", "not"]
R1 = [["A", "1200", "50", "3", ""], ["B", "10000", "40", "2.5", "x"], ["C", "0", "100", "5", ""],
      ["D", "5000", "75.5", "1.2", ""]]
B1 = lambda tablo, ondalik=2, cikis="eoq", h="tutma_maliyeti", s="siparis_maliyeti": B(  # noqa: E731
    tablo, ondalik, cikis, "talep", s, h)
R2 = [["25", "1", "8"], ["9", "1", "8"], ["-0", "30", "4"], ["800", "0", "2"], ["12", "3", "0.125"]]
IRR = [["2400", "25", "1.5", "1e3"], ["365", "12.5", "0.75", "NaN"], ["52000", "180", "4.8", " y "],
       ["1000", "10", "2", ""]]
KARE = [["1000", "10", "2"], ["3600", "20", "1.6"], ["4.5", "2", "0.5"], ["12", "3", "0.125"]]
SEKIZ = [["10000", "40", "2.5"], ["2", "1", "1"], ["1", "1", "1"]]
SIFIR = [["0", "10", "2"], ["-0", "10", "2"], ["0.0", "10", "2"], ["-0.0", "10", "2"], ["0.00000001", "0.5", "1"],
         ["10", "0", "2"], ["10", "-0", "2"], ["10", "0.00000000", "2"], ["0.5", "0.00000001", "1"]]
HKUCUK = [["2", "1", "0.00000001"], ["0.00000001", "0.00000002", "0.00000001"]]
KESIR = [["0.00000001", "0.00000002", "0.00000004"], ["1", "0.00000002", "0.00000001"],
         ["0.00000001", "0.00000001", "2"], ["0.00000001", "0.00000001", "8"], ["0.00000001", "0.00000001", "32"]]
YARI = [["0.25", "0.125", "1"], ["1.5625", "0.5", "1"], ["0.4225", "0.5", "1"], ["0.1225", "0.5", "1"],
        ["0.0624", "0.5", "1"]]
ELLI = [[ON25, "1" + "0" * 24 + "2", "8"], [ON25, ON25, "8"]]
SONSUZ = [["100", "1", "3"], ["1", "1", "7"], ["2", "3", "9"], ["5000", "75.5", "1.2"]]
EKSI = [["-0", "-0", "4"], ["-0.0", "5", "2"], ["3", "-0", "1"], ["0", "0", "1"]]
BICIM = [["01200", "0050.0", "03"], ["1200.0", "50", "3.0"], ["1200", "50", "3"], ["1200", "50", "3"],
         ["007", "14", "1"], ["0100", "02", "1"]]
ADLAR = ["Talep", "talep", "sip", "tut", "EOQ"]
RADLAR = [["5000", "1200", "50", "3", "x"], ["abc", "10000", "40", "2.5", ""]]
TEK = lambda satir: T(DSH, [["1200", "50", "3"], satir])  # noqa: E731
VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical",
     "covers": ["demand-nonnegative", "irrational-eoq", "nonterminating-quotient", "perfect-square-eoq",
                "unchecked-columns"],
     "oracle": "contract-example-1", "input": B1(T(K1, R1)),
     "expected": SONUC(K1 + ["eoq"], EK(R1, ["200.00", "565.69", "0.00", "793.20"]))},
    {"id": "irrational-eoq", "case": "typical", "covers": ["irrational-eoq", "unchecked-columns"],
     "oracle": "irrational-eoq", "input": B(T(DSH + ["ek"], IRR), 3),
     "expected": SONUC(DSH + ["ek", "eoq"], EK(IRR, ["282.843", "110.303", "1974.842", "100.000"]))},
    {"id": "perfect-square-eoq", "case": "typical", "covers": ["perfect-square-eoq"], "oracle": "perfect-square-eoq",
     "input": B(T(DSH, KARE), 1), "expected": SONUC(DSHE, EK(KARE, ["100.0", "300.0", "6.0", "24.0"]))},
    # sınırlar
    {"id": "contract-example-2", "case": "edge",
     "covers": ["decimals-range", "exact-names", "half-up-tie", "negative-zero", "order-cost-nonnegative"],
     "oracle": "contract-example-2", "input": B(T(DSH, R2), 0, " "),
     "expected": SONUC(DSH + [" "], EK(R2, ["3", "2", "0", "0", "24"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "irrational-eoq"],
     "oracle": "decimals-range", "input": B(T(DSH, SEKIZ), 8),
     "expected": SONUC(DSHE, EK(SEKIZ, ["565.68542495", "2.00000000", "1.41421356"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(DSH, KARE[:1]), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(DSH, KARE[:1]), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(DSH, KARE[:1]), "2")},
    {"id": "zero-demand-order-cost", "case": "boundary",
     "covers": ["demand-nonnegative", "negative-zero", "order-cost-nonnegative"], "oracle": "zero-demand-order-cost",
     "input": B(T(DSH, SIFIR), 4),
     "expected": SONUC(DSHE, EK(SIFIR, ["0.0000"] * 4 + ["0.0001"] + ["0.0000"] * 3 + ["0.0001"]))},
    {"id": "demand-negative-tiny", "case": "invalid", "covers": ["demand-nonnegative"], "oracle": "sozlesme",
     "input": B(TEK(["-0.00000001", "50", "3"]), 2)},
    {"id": "order-cost-negative-tiny", "case": "invalid", "covers": ["order-cost-nonnegative"], "oracle": "sozlesme",
     "input": B(TEK(["1200", "-0.00000001", "3"]), 2)},
    {"id": "holding-cost-tiny", "case": "boundary", "covers": ["holding-cost-positive"],
     "oracle": "holding-cost-positive", "input": B(T(DSH, HKUCUK), 4),
     "expected": SONUC(DSHE, EK(HKUCUK, ["20000.0000", "0.0002"]))},
    {"id": "holding-cost-zero", "case": "invalid", "covers": ["holding-cost-positive"], "oracle": "sozlesme",
     "input": B1(T(K1, [R1[0], ["B", "10000", "40", "0", "x"]]))},
    {"id": "holding-cost-negative-zero", "case": "invalid", "covers": ["holding-cost-positive"], "oracle": "sozlesme",
     "input": B(TEK(["0", "50", "-0"]), 2)},
    {"id": "holding-cost-negative-tiny", "case": "invalid", "covers": ["holding-cost-positive"], "oracle": "sozlesme",
     "input": B(TEK(["1200", "50", "-0.00000001"]), 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(DSH, [[N, N, "2"]]), 0), "expected": SONUC(DSHE, [[N, N, "2", N]])},
    {"id": "integer-digits-max-half", "case": "boundary", "covers": ["fifty-digit-tie", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(T(DSH, [[N, YARIM, "1"]]), 1),
     "expected": SONUC(DSHE, [[N, YARIM, "1", N + ".5"]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["fifty-digit-tie", "integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(DSH, [[N, YARIM, "1"]]), 0)},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B1(T(K1, [R1[0], ["B", N, N, "0.00000001", ""]]))},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "half-up-tie"],
     "oracle": "fraction-digits-max", "input": B(T(DSH, KESIR), 8),
     "expected": SONUC(DSHE, EK(KESIR, ["0.00010000", "2.00000000", "0.00000001", "0.00000001", "0.00000000"]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(TEK(["1.000000001", "50", "3"]), 8)},
    {"id": "contract-example-3", "case": "boundary", "covers": ["no-rows"], "oracle": "contract-example-3",
     "input": B(T(DSH, []), 0, " "), "expected": SONUC(DSH + [" "], [])},
    {"id": "no-rows-bad-decimals", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(DSH, []), 9, " ")},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(DSH, []), 0, "H")},
    # uçlar
    {"id": "half-up-tie-fractional", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(DSH, YARI), 1), "expected": SONUC(DSHE, EK(YARI, ["0.3", "1.3", "0.7", "0.4", "0.2"]))},
    {"id": "fifty-digit-tie", "case": "edge", "covers": ["fifty-digit-tie"], "oracle": "fifty-digit-tie",
     "input": B(T(DSH, ELLI), 0),
     "expected": SONUC(DSHE, EK(ELLI, ["5" + "0" * 23 + "1", "5" + "0" * 24]))},
    {"id": "nonterminating-quotient", "case": "edge", "covers": ["nonterminating-quotient"],
     "oracle": "nonterminating-quotient", "input": B(T(DSH, SONSUZ), 4),
     "expected": SONUC(DSHE, EK(SONSUZ, ["8.1650", "0.5345", "1.1547", "793.2003"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": B(T(DSH, EKSI), 2), "expected": SONUC(DSHE, EK(EKSI, ["0.00"] * 4))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "independent-rows"],
     "oracle": "decimal-forms", "input": B(T(DSH, BICIM), 2),
     "expected": SONUC(DSHE, EK(BICIM, ["200.00", "200.00", "200.00", "200.00", "14.00", "20.00"]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unchecked-columns"], "oracle": "exact-names",
     "input": B(T(ADLAR, RADLAR), 2, "eoq", "talep", "sip", "tut"),
     "expected": SONUC(ADLAR + ["eoq"], EK(RADLAR, ["200.00", "565.69"]))},
    # önkoşullar ve şema
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": B1(T(K1, R1), s="talep")},
    {"id": "unknown-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B1(T(K1, R1), h="Tutma_maliyeti")},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme", "input": B1(T(K1, R1), cikis="not")},
    {"id": "output-empty", "case": "invalid", "oracle": "sozlesme", "input": B1(T(K1, R1), cikis="")},
    {"id": "cell-blank", "case": "invalid", "oracle": "sozlesme", "input": B(TEK(["", "50", "3"]), 2)},
    {"id": "cell-leading-space", "case": "invalid", "oracle": "sozlesme", "input": B(TEK([" 1200", "50", "3"]), 2)},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": B(TEK(["1e3", "50", "3"]), 2)},
    {"id": "cell-comma", "case": "invalid", "oracle": "sozlesme", "input": B(TEK(["1200", "12,5", "3"]), 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B1(T(K1, R1)), "holding_rate": "0.2"}},
    {"id": "missing-decimals", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": {k: v for k, v in B1(T(K1, R1)).items() if k != "decimals"}},
]
