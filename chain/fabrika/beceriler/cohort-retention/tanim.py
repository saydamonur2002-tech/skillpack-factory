from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cohort-retention"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Assign each customer to the month of their first row and return, for every cohort and every later "
            "calendar month up to the last month in the data, the share of the cohort active again, half-up rounded.")
GOVDE = (
    "Sipariş ya da etkinlik satırlarından her müşteriyi ilk göründüğü aya (kohort) atar ve her kohort için sonraki "
    "her ayda en az bir satırı olan müşterilerin kohort boyutuna oranını (elde tutma) yeni bir tablo olarak "
    "döndürür. Yalnız aylık dönem; tarihi aya çevirmek date-to-period'un (`\"period\":\"month\"`) işidir, bu beceri "
    "yalnız `YYYY-MM` dönem etiketi okur.\n\n"
    "Girdi: `table` (ortak tablo), `customer_column`, `period_column` (iki ad farklı ve tabloda var; ad eşleşmesi "
    "birebir, harf duyarlı, kırpmasız; yalnız boşluktan oluşan ad geçerli bir addır) ve `decimals` (JSON tam sayı, "
    "0–8); dört alan zorunlu, başka alan yoktur. Ad ve `decimals` koşulları satır olmasa da denetlenir.\n\n"
    "- Her hücre JSON metnidir (hangi sütunda olursa olsun). Adı geçmeyen sütunlar denetlenmez, hesaba girmez, "
    "çıkışa taşınmaz.\n"
    "- Müşteri hücresi boş olamaz ve yalnız `str.isspace()` boşluk karakterlerinden oluşamaz. Müşteriler birebir "
    "dizgi eşitliğiyle karşılaştırılır (kırpma, harf katlama, normalleştirme yok).\n"
    "- Dönem hücresi tam olarak `^[0-9]{4}-(0[1-9]|1[0-2])$` desenine uyar ve yıl `0001`–`9999` aralığındadır.\n"
    "- Ay sırası i = YYYY × 12 + (MM − 1). Kohort = müşterinin en erken ayı; S(c) = kohorttaki farklı müşteri "
    "sayısı; L = tablodaki en geç ay. Her kohort için k = 0 … i(L) − i(c), veride satırı olmayan ara aylar dahil. "
    "active(c, k) = kohortu c olan ve i(c) + k ayında en az bir satırı bulunan farklı müşteri sayısı; aynı (müşteri, "
    "ay) birden çok satırı bir kez sayılır; satırların sırası önemsizdir.\n"
    "- Oran active / S kesin kesirdir, yalnız sonda `half_up` ile `decimals` kesir basamağına yuvarlanır ve tam o "
    "kadar kesir basamağıyla yazılır (`decimals` 0 ise nokta yok).\n"
    "- Çıkış sütunları: `cohort`, `period_index`, `cohort_size`, `active_customers`, `retention`; tam sayılar başında "
    "sıfırsız ondalıksız metin. Satırlar `cohort` takvim sırasıyla, kohort içinde `period_index` sayısal artan. "
    "Girdide bu adlarda sütun bulunması sorun değildir.\n"
    "- Çıktı satır sayısı Σ (i(L) − i(c) + 1) en çok 10.000'dir; 10.001 ve üstü INVALID_INPUT. Satırsız tablo: beş "
    "sütun adlı satırsız tablo.\n\n"
    "Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "customer_column", "period_column", "decimals"],
    "description": "Satır tablosu, müşteri ve YYYY-MM dönem sütunlarının adları ve oranın kesir basamağı.",
    "properties": {
        "table": TABLO, "customer_column": SUTUN_ADI, "period_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-cohort", "single-cohort"]
SINIRLAR = ["decimals-range", "month-range", "no-rows", "output-row-limit", "whitespace-cell", "year-range",
            "zero-span"]
UCLAR = ["calendar-gap", "duplicate-rows", "exact-equality", "foreign-customers", "half-up-tie",
         "numeric-index-order", "reserved-column-names", "round-to-zero", "row-order-invariance", "unchecked-columns",
         "whitespace-column-name", "year-crossing"]
KAPSAM = {
    "multi-cohort": "Sözleşme örnekleri 1 ve 2: iki kohort, ortak son aya kadar izleme, aktifsiz ay `0.00`.",
    "single-cohort": "Bütün müşteriler aynı ayda başlar: tek kohort, S = 5, oranlar 3/5, 2/5, 1/5.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT (satırsız tabloda da).",
    "month-range": "Ay `01` ve `12` geçerli; `00` ve `13` INVALID_INPUT.",
    "year-range": "Yıl `0001` ve `9999` geçerli; `0000` INVALID_INPUT.",
    "no-rows": "Satırsız tablo: beş çıkış sütun adlı satırsız tablo; ad ve `decimals` yine denetlenir.",
    "output-row-limit": "Tek kohortta tam 10.000 çıktı satırı geçerli; 10.001 tek kohortta ya da iki kohortun "
                        "toplamında (5001 + 5000) INVALID_INPUT.",
    "whitespace-cell": "Boş, yalnız boşluk, U+00A0, U+3000 müşteri INVALID_INPUT; `str.isspace()` yanlış dönen "
                       "U+200B ve U+00A0 ile başlayan metin geçerli müşteri.",
    "zero-span": "Bütün satırlar tek ayda: L = c, yalnız k = 0 satırı.",
    "calendar-gap": "Veride hiç satırı olmayan ara aylar da `0` aktifle yazılır; ay atlanmaz.",
    "duplicate-rows": "Aynı (müşteri, ay) satırları bir kez sayılır; S de farklı müşteri sayısıdır.",
    "exact-equality": "`M1`, `m1`, ` M1`, `M1 ` dört ayrı müşteri; `P` ile `p` ayrı.",
    "foreign-customers": "Başka kohorttaki müşteriler (o ayda ilk kez görünenler dahil) sayılmaz.",
    "half-up-tie": "Tam yarı yukarı: 1/4 → `0.3`, 1/2 → `1`, 1/8 → `0.13`, 5/8 → `0.63`.",
    "numeric-index-order": "`period_index` sayısal sıralanır (9 < 10 < 11), metin sırası değil.",
    "reserved-column-names": "Girdi sütunları `cohort`, `retention`, `period_index` adlı; müşteri sütunu `cohort`.",
    "round-to-zero": "`decimals` 0 ile 1/3 → `0` (aktif 1 olsa da), 2/3 → `1`.",
    "row-order-invariance": "Örnek 1'in satırları ters sırada: aynı çıktı; kohort en erken aydır, ilk satır değil.",
    "unchecked-columns": "Adı geçmeyen sütundaki boş, `x`, `1.5` metinleri denetlenmez ve çıkışa taşınmaz; "
                         "o sütunda sayı (metin olmayan) hücre INVALID_INPUT.",
    "whitespace-column-name": "Sütun adları `\" \"` ve `\"  \"` geçerli ve birebir eşleşir.",
    "year-crossing": "`2025-12` → `2026-01` farkı 1 ay.",
}
ORNEK_GECERLI = "example-1"
ORNEK_GECERSIZ = "month-thirteen"
OGRETI = ("Her müşteri ilk göründüğü aya bağlanır; kohortlar tablodaki en geç aya kadar, aradaki her takvim ayı "
          "için bir satırla izlenir. Bir ayda aktif sayılan müşteri yalnız o kohorttan ve o ayda en az bir satırı "
          "olan müşteridir; yinelenen satırlar bir kez sayılır. Oran kesin kesirdir ve yalnız sonda bir kez "
          "`half_up` ile yuvarlanır. Tek bir bozuk müşteri ya da dönem hücresi bütün girdiyi reddeder.")
KAYNAK = ("Kohort analizinin ve müşteri elde tutma oranının kamuya açık genel tanımları (aynı dönemde başlangıç "
          "olayını yaşayan birimler kohorttur; elde tutma = dönemde yeniden etkin kohort üyesi / kohort boyutu). "
          "Beklenen satırlar beceri koşusundan önce elle, her kohortun üyeleri ve her ayın etkin üyeleri tek tek "
          "sayılarak bulundu; ay farkları i = YYYY × 12 + (MM − 1) ile elle hesaplandı. Yalnız aritmetik denetimi "
          "için `fractions.Fraction` ile kesirlerin `half_up` yazımı karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her müşterinin bütün satırlarındaki en erken ay kohorttur; S(c) kohortun farklı müşteri sayısı;
L tablodaki en geç ay; her kohort için k = 0 … i(L) − i(c) ayları tek tek yazıldı ve o ayda satırı bulunan
kohort üyeleri sayıldı. i = YYYY × 12 + (MM − 1). Oran active / S kesin kesir; `half_up`: `decimals` basamağından
sonra kalan kısım ≥ 1/2 ise yukarı. Çıkış sütunları her vektörde cohort, period_index, cohort_size,
active_customers, retention.

Varsayımlar ve notlar (sözleşmenin açıkça söylemediği ya da sınanamayan yerler):
- Dönem hücresi "tam olarak" desene uymalıdır: sondaki satır sonu (`"2026-01\\n"`) yedi karakterlik biçime uymaz,
  INVALID_INPUT sayıldı (Python `re` `$`'ı satır sonundan önce de eşleştirir; `fullmatch` gerekir).
- `decimals` için `2.0` geçersizdir ama vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0` → `2` olur ve
  girdi geçerli hâle gelir. Bu durum yalnız burada not edilir.
- 10.000 satırlık çıktı (`decimals` 2) 339.013 bayttır; künyedeki 524.288 baytlık
  çıktı sınırının altında.

## example-1
Sözleşme örnek 1, `decimals` 2. Kohortlar: A, B, C `2026-01` (A'nın ilk satırı `2026-03` ama en erken ayı
`2026-01`); D, E `2026-02`. L = `2026-04`. A `2026-01` iki satır, bir kez.
Kohort `2026-01`, S 3: k0 3/3 `1.00`; k1 `2026-02` B → 1/3 = 0.333… `0.33`; k2 `2026-03` A → `0.33`;
k3 `2026-04` kimse (E başka kohort) → 0 `0.00`.
Kohort `2026-02`, S 2: k0 `1.00`; k1 `2026-03` D → 1/2 `0.50`; k2 `2026-04` D, E → 2/2 `1.00`. 7 satır.

## example-2
Sözleşme örnek 2, `decimals` 1. `P` ≠ `p`. Kohort `2025-12` {P, Q, R, S}, S 4; kohort `2026-01` {T, p}, S 2.
L = `2026-02`. i(`2026-01`) − i(`2025-12`) = 24312 − 24311 = 1.
`2025-12`: k0 `1.0`; k1 `2026-01` T ve p başka kohort → 0 `0.0`; k2 `2026-02` P → 1/4 = 0.25 tam yarı → `0.3`.
`2026-01`: k0 `1.0`; k1 `2026-02` yalnız P (başka kohort) → 0 `0.0`.

## single-cohort
uye M1–M5 hepsi `2026-03`; `2026-04` M1, M2, M3; `2026-05` M1, M4; `2026-06` M2. `kanal` denetlenmez.
S 5, L `2026-06`, k 0…3, `decimals` 4: 5/5 `1.0000`; 3/5 `0.6000`; 2/5 `0.4000`; 1/5 `0.2000`.

## zero-span
A, B, A hepsi `2026-07`: L = c = `2026-07`, tek satır k0. S 2 (A yinelenen), 2/2 → `decimals` 0 → `1`.

## decimals-zero
X, Y, Z `2026-01`; U, V `2026-02` (X de `2026-02`'de ama kohortu `2026-01`); `2026-03` X, Y, U; `2026-04` X, Y, Z.
L `2026-04`, `decimals` 0.
`2026-01`, S 3: k0 `1`; k1 X → 1/3 = 0.33 → `0`; k2 X, Y → 2/3 = 0.67 → `1`; k3 X, Y, Z → `1`.
`2026-02`, S 2: k0 `1`; k1 `2026-03` U → 1/2 tam yarı → `1`; k2 `2026-04` U, V yok → `0`.

## decimals-eight
C1–C7 `2025-06`; D1–D3 `2025-07` (C1 de `2025-07`'de); `2025-08` C1–C3, D1; `2025-09` C1–C6, D1, D2.
L `2025-09`, `decimals` 8.
`2025-06`, S 7: k0 `1.00000000`; k1 C1 → 1/7 = 0.14285714|28… → `0.14285714`; k2 3/7 = 0.42857142|857… →
`0.42857143`; k3 6/7 = 0.85714285|714… → `0.85714286`.
`2025-07`, S 3: k0 `1.00000000`; k1 D1 → 1/3 → `0.33333333`; k2 D1, D2 → 2/3 = 0.66666666|6… → `0.66666667`.

## no-rows
columns [musteri, ay], rows [], `decimals` 2 → beş sütun adı, rows []. Geçersiz: satırsız tabloda `decimals`
-1 ya da `"2"`; satırsız tabloda `period_column` `donem` (tabloda yok).

## row-limit-max
A `2000-01` ve `2833-04`. i = 2000 × 12 + 0 = 24000; 2833 × 12 + 3 = 33999; fark 9999 → k 0…9999 = 10.000 satır.
S 1; k0 ve k9999 aktif 1 → `1.00`; k1…k9998 aktif 0 → `0.00`. Geçersiz: `2833-05` (34000, fark 10000, 10.001
satır). İki kohortun toplamı: A `2000-01`, B `2000-02`, A `2416-09` (2416 × 12 + 8 = 29000): 5001 + 5000 = 10.001
→ INVALID_INPUT; her kohort tek başına sınırın altında.

## year-min
A `0001-01`, `0001-03`; B `0001-02`. L `0001-03`, `decimals` 1.
`0001-01`, S 1: k0 `1.0`; k1 `0001-02` A yok (B başka kohort) → `0.0`; k2 A → `1.0`.
`0001-02`, S 1: k0 `1.0`; k1 `0001-03` B yok → `0.0`. Geçersiz: yıl `0000`.

## year-max
B `9999-11`, `9999-12`; C `9999-12`. L `9999-12`, `decimals` 1.
`9999-11`, S 1: k0 `1.0`; k1 B → `1.0`. `9999-12`, S 1 (C): k0 `1.0`.

## month-bounds
A `2024-01`, `2024-12`; B `2024-12`. L `2024-12`; i fark 11 → `2024-01` için k 0…11, `decimals` 2.
k0 `1.00`; k1…k10 aktif 0 `0.00` (aylar `2024-02`…`2024-11` veride yok, yine yazılır); k11 A → `1.00` (B başka
kohort). `2024-12`, S 1 (B): k0 `1.00`. Sıra 0, 1, …, 9, 10, 11 (sayısal). Geçersiz: ay `00`, `13`.

## whitespace-lookalike
Müşteriler U+200B (sıfır genişlikli boşluk, `isspace()` yanlış) ve U+00A0 + `x` (yalnız boşluk değil) `2026-05`;
`2026-06` U+200B. S 2, `decimals` 2: k0 `1.00`; k1 1/2 → `0.50`.
Geçersiz müşteri hücreleri: `""`, `"   "`, U+00A0, U+3000 (her biri ilgisiz bir satırda).

## calendar-gap
A, B `2026-01`; A, C `2026-04`. `2026-02` ve `2026-03`'te hiç satır yok. L `2026-04`, `decimals` 2.
`2026-01`, S 2: k0 `1.00`; k1 0 `0.00`; k2 0 `0.00`; k3 A → 1/2 `0.50` (C başka kohort).
`2026-04`, S 1 (C): k0 `1.00`.

## row-order-reversed
Örnek 1'in 11 satırı ters sırada. Satır kümesi aynı → çıktı example-1 ile aynı 7 satır.

## reserved-names
Sütunlar `cohort` (müşteri), `retention` (dönem), `period_index` (denetlenmez: `x`, boş, `1.5`).
a, b `2026-02`; a `2026-03`. S 2, `decimals` 2: k0 `1.00`; k1 a → 1/2 `0.50`.

## whitespace-column-name
Sütunlar `" "` (müşteri) ve `"  "` (dönem). k `2026-08`, `2026-09`. S 1, `decimals` 2: k0 `1.00`; k1 `1.00`.

## exact-equality
`M1`, `m1`, ` M1`, `M1 ` `2026-05` (M1 iki kez); `2026-06` yalnız `M1`. S 4, `decimals` 2: k0 `1.00`;
k1 1/4 = 0.25 → `0.25`.

## half-up-eighths
H1–H8 `2026-01`; `2026-02` H1; `2026-03` H1–H3; `2026-04` H1–H5; `2026-05` H1–H7. S 8, `decimals` 2:
k0 `1.00`; 1/8 = 0.125 → `0.13`; 3/8 = 0.375 → `0.38`; 5/8 = 0.625 → `0.63`; 7/8 = 0.875 → `0.88`
(`half_even` olsaydı 0.12, 0.38, 0.62, 0.88).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
CR = lambda tablo, ondalik, musteri="musteri", donem="ay": {  # noqa: E731
    "table": tablo, "customer_column": musteri, "period_column": donem, "decimals": ondalik}
CIKIS = ["cohort", "period_index", "cohort_size", "active_customers", "retention"]
SONUC = lambda satirlar: {"table": T(CIKIS, satirlar)}  # noqa: E731
MA = ["musteri", "ay"]
E1 = [["A", "2026-03", "10"], ["D", "2026-02", "5"], ["B", "2026-01", ""], ["E", "2026-04", "x"],
      ["A", "2026-01", "7"], ["C", "2026-01", "1"], ["D", "2026-03", "2"], ["B", "2026-02", "3"],
      ["E", "2026-02", "4"], ["D", "2026-04", "8"], ["A", "2026-01", "9"]]
E1_GIRDI = lambda satirlar: CR(T(["musteri", "ay", "tutar"], satirlar), 2)  # noqa: E731
E1_CIKTI = [["2026-01", "0", "3", "3", "1.00"], ["2026-01", "1", "3", "1", "0.33"], ["2026-01", "2", "3", "1", "0.33"],
            ["2026-01", "3", "3", "0", "0.00"], ["2026-02", "0", "2", "2", "1.00"], ["2026-02", "1", "2", "1", "0.50"],
            ["2026-02", "2", "2", "2", "1.00"]]
E2 = [["P", "2025-12"], ["Q", "2025-12"], ["R", "2025-12"], ["S", "2025-12"], ["T", "2026-01"], ["p", "2026-01"],
      ["P", "2026-02"]]
E2_GIRDI = lambda satirlar=E2, **k: CR(T(["cust", "period"], satirlar), k.pop("decimals", 1),  # noqa: E731
                                        k.pop("musteri", "cust"), k.pop("donem", "period"))
DONEM = lambda deger: E2[:6] + [["P", deger]]  # noqa: E731
MUSTERI = lambda deger: E2[:3] + [[deger, "2025-12"]] + E2[4:]  # noqa: E731
BOS = T(MA, [])
TEK = [["M1", "2026-03", "web"], ["M2", "2026-03", "web"], ["M3", "2026-03", "magaza"], ["M4", "2026-03", "web"],
       ["M5", "2026-03", "web"], ["M1", "2026-04", ""], ["M2", "2026-04", ""], ["M3", "2026-04", ""],
       ["M1", "2026-05", ""], ["M4", "2026-05", ""], ["M2", "2026-06", ""]]
SIFIR = [["X", "2026-01"], ["Y", "2026-01"], ["Z", "2026-01"], ["X", "2026-02"], ["U", "2026-02"], ["V", "2026-02"],
         ["X", "2026-03"], ["Y", "2026-03"], ["U", "2026-03"], ["X", "2026-04"], ["Y", "2026-04"], ["Z", "2026-04"]]
SEKIZ = ([[f"C{n}", "2025-06"] for n in range(1, 8)] + [["C1", "2025-07"]]
         + [[f"D{n}", "2025-07"] for n in range(1, 4)] + [[f"C{n}", "2025-08"] for n in range(1, 4)]
         + [["D1", "2025-08"]] + [[f"C{n}", "2025-09"] for n in range(1, 7)] + [["D1", "2025-09"], ["D2", "2025-09"]])
SEKIZDE_BIR = ([[f"H{n}", "2026-01"] for n in range(1, 9)] + [["H1", "2026-02"]]
               + [[f"H{n}", "2026-03"] for n in range(1, 4)] + [[f"H{n}", "2026-04"] for n in range(1, 6)]
               + [[f"H{n}", "2026-05"] for n in range(1, 8)])
SINIR_SATIRLARI = [["2000-01", str(k), "1", "1" if k in (0, 9999) else "0", "1.00" if k in (0, 9999) else "0.00"]
                   for k in range(10000)]
VEKTORLER = [
    {"id": "example-1", "case": "typical", "covers": ["duplicate-rows", "foreign-customers", "multi-cohort",
                                                       "unchecked-columns"],
     "oracle": "example-1", "input": E1_GIRDI(E1), "expected": SONUC(E1_CIKTI)},
    {"id": "example-2", "case": "typical", "covers": ["exact-equality", "foreign-customers", "half-up-tie",
                                                       "multi-cohort", "year-crossing"],
     "oracle": "example-2", "input": E2_GIRDI(),
     "expected": SONUC([["2025-12", "0", "4", "4", "1.0"], ["2025-12", "1", "4", "0", "0.0"],
                        ["2025-12", "2", "4", "1", "0.3"], ["2026-01", "0", "2", "2", "1.0"],
                        ["2026-01", "1", "2", "0", "0.0"]])},
    {"id": "single-cohort", "case": "typical", "covers": ["single-cohort", "unchecked-columns"],
     "oracle": "single-cohort", "input": CR(T(["uye", "donem", "kanal"], TEK), 4, "uye", "donem"),
     "expected": SONUC([["2026-03", "0", "5", "5", "1.0000"], ["2026-03", "1", "5", "3", "0.6000"],
                        ["2026-03", "2", "5", "2", "0.4000"], ["2026-03", "3", "5", "1", "0.2000"]])},
    # sınırlar
    {"id": "zero-span", "case": "boundary", "covers": ["decimals-range", "duplicate-rows", "zero-span"],
     "oracle": "zero-span", "input": CR(T(MA, [["A", "2026-07"], ["B", "2026-07"], ["A", "2026-07"]]), 0),
     "expected": SONUC([["2026-07", "0", "2", "2", "1"]])},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "foreign-customers", "half-up-tie",
                                                            "round-to-zero"],
     "oracle": "decimals-zero", "input": CR(T(MA, SIFIR), 0),
     "expected": SONUC([["2026-01", "0", "3", "3", "1"], ["2026-01", "1", "3", "1", "0"],
                        ["2026-01", "2", "3", "2", "1"], ["2026-01", "3", "3", "3", "1"],
                        ["2026-02", "0", "2", "2", "1"], ["2026-02", "1", "2", "1", "1"],
                        ["2026-02", "2", "2", "0", "0"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-eight",
     "input": CR(T(MA, SEKIZ), 8),
     "expected": SONUC([["2025-06", "0", "7", "7", "1.00000000"], ["2025-06", "1", "7", "1", "0.14285714"],
                        ["2025-06", "2", "7", "3", "0.42857143"], ["2025-06", "3", "7", "6", "0.85714286"],
                        ["2025-07", "0", "3", "3", "1.00000000"], ["2025-07", "1", "3", "1", "0.33333333"],
                        ["2025-07", "2", "3", "2", "0.66666667"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E2_GIRDI(decimals=9)},
    {"id": "decimals-negative-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": CR(BOS, -1)},
    {"id": "decimals-string-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": CR(BOS, "2")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": CR(BOS, 2),
     "expected": SONUC([])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": CR(BOS, 2, "musteri", "donem")},
    {"id": "row-limit-max", "case": "boundary", "covers": ["numeric-index-order", "output-row-limit"],
     "oracle": "row-limit-max", "input": CR(T(MA, [["A", "2000-01"], ["A", "2833-04"]]), 2),
     "expected": SONUC(SINIR_SATIRLARI)},
    {"id": "row-limit-over", "case": "invalid", "covers": ["output-row-limit"], "oracle": "sozlesme",
     "input": CR(T(MA, [["A", "2000-01"], ["A", "2833-05"]]), 2)},
    {"id": "row-limit-over-sum", "case": "invalid", "covers": ["output-row-limit"], "oracle": "sozlesme",
     "input": CR(T(MA, [["A", "2000-01"], ["B", "2000-02"], ["A", "2416-09"]]), 2)},
    {"id": "year-min", "case": "boundary", "covers": ["foreign-customers", "year-range"], "oracle": "year-min",
     "input": CR(T(MA, [["A", "0001-01"], ["A", "0001-03"], ["B", "0001-02"]]), 1),
     "expected": SONUC([["0001-01", "0", "1", "1", "1.0"], ["0001-01", "1", "1", "0", "0.0"],
                        ["0001-01", "2", "1", "1", "1.0"], ["0001-02", "0", "1", "1", "1.0"],
                        ["0001-02", "1", "1", "0", "0.0"]])},
    {"id": "year-max", "case": "boundary", "covers": ["year-range"], "oracle": "year-max",
     "input": CR(T(MA, [["B", "9999-11"], ["B", "9999-12"], ["C", "9999-12"]]), 1),
     "expected": SONUC([["9999-11", "0", "1", "1", "1.0"], ["9999-11", "1", "1", "1", "1.0"],
                        ["9999-12", "0", "1", "1", "1.0"]])},
    {"id": "year-zero", "case": "invalid", "covers": ["year-range"], "oracle": "sozlesme",
     "input": E2_GIRDI(DONEM("0000-12"))},
    {"id": "month-bounds", "case": "boundary", "covers": ["calendar-gap", "month-range", "numeric-index-order"],
     "oracle": "month-bounds", "input": CR(T(MA, [["A", "2024-01"], ["A", "2024-12"], ["B", "2024-12"]]), 2),
     "expected": SONUC([["2024-01", "0", "1", "1", "1.00"]]
                       + [["2024-01", str(k), "1", "0", "0.00"] for k in range(1, 11)]
                       + [["2024-01", "11", "1", "1", "1.00"], ["2024-12", "0", "1", "1", "1.00"]])},
    {"id": "month-zero", "case": "invalid", "covers": ["month-range"], "oracle": "sozlesme",
     "input": E2_GIRDI(DONEM("2026-00"))},
    {"id": "month-thirteen", "case": "invalid", "covers": ["month-range"], "oracle": "sozlesme",
     "input": E2_GIRDI(DONEM("2026-13"))},
    {"id": "whitespace-lookalike", "case": "boundary", "covers": ["exact-equality", "whitespace-cell"],
     "oracle": "whitespace-lookalike",
     "input": CR(T(MA, [["\u200b", "2026-05"], ["\u00a0x", "2026-05"], ["\u200b", "2026-06"]]), 2),
     "expected": SONUC([["2026-05", "0", "2", "2", "1.00"], ["2026-05", "1", "2", "1", "0.50"]])},
    {"id": "customer-empty", "case": "invalid", "covers": ["whitespace-cell"], "oracle": "sozlesme",
     "input": E2_GIRDI(MUSTERI(""))},
    {"id": "customer-spaces", "case": "invalid", "covers": ["whitespace-cell"], "oracle": "sozlesme",
     "input": E2_GIRDI(MUSTERI("   "))},
    {"id": "customer-nbsp", "case": "invalid", "covers": ["whitespace-cell"], "oracle": "sozlesme",
     "input": E2_GIRDI(MUSTERI("\u00a0"))},
    {"id": "customer-ideographic-space", "case": "invalid", "covers": ["whitespace-cell"], "oracle": "sozlesme",
     "input": E2_GIRDI(MUSTERI("\u3000"))},
    # uçlar
    {"id": "calendar-gap", "case": "edge", "covers": ["calendar-gap", "foreign-customers"], "oracle": "calendar-gap",
     "input": CR(T(MA, [["A", "2026-01"], ["B", "2026-01"], ["A", "2026-04"], ["C", "2026-04"]]), 2),
     "expected": SONUC([["2026-01", "0", "2", "2", "1.00"], ["2026-01", "1", "2", "0", "0.00"],
                        ["2026-01", "2", "2", "0", "0.00"], ["2026-01", "3", "2", "1", "0.50"],
                        ["2026-04", "0", "1", "1", "1.00"]])},
    {"id": "row-order-reversed", "case": "edge", "covers": ["duplicate-rows", "row-order-invariance"],
     "oracle": "row-order-reversed", "input": E1_GIRDI(E1[::-1]), "expected": SONUC(E1_CIKTI)},
    {"id": "reserved-names", "case": "edge", "covers": ["reserved-column-names", "unchecked-columns"],
     "oracle": "reserved-names",
     "input": CR(T(["cohort", "retention", "period_index"],
                   [["a", "2026-02", "x"], ["b", "2026-02", ""], ["a", "2026-03", "1.5"]]), 2, "cohort", "retention"),
     "expected": SONUC([["2026-02", "0", "2", "2", "1.00"], ["2026-02", "1", "2", "1", "0.50"]])},
    {"id": "whitespace-column-name", "case": "edge", "covers": ["whitespace-column-name"],
     "oracle": "whitespace-column-name",
     "input": CR(T([" ", "  "], [["k", "2026-08"], ["k", "2026-09"]]), 2, " ", "  "),
     "expected": SONUC([["2026-08", "0", "1", "1", "1.00"], ["2026-08", "1", "1", "1", "1.00"]])},
    {"id": "exact-equality", "case": "edge", "covers": ["duplicate-rows", "exact-equality"], "oracle": "exact-equality",
     "input": CR(T(MA, [["M1", "2026-05"], ["m1", "2026-05"], [" M1", "2026-05"], ["M1 ", "2026-05"],
                        ["M1", "2026-05"], ["M1", "2026-06"]]), 2),
     "expected": SONUC([["2026-05", "0", "4", "4", "1.00"], ["2026-05", "1", "4", "1", "0.25"]])},
    {"id": "half-up-eighths", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-eighths",
     "input": CR(T(MA, SEKIZDE_BIR), 2),
     "expected": SONUC([["2026-01", "0", "8", "8", "1.00"], ["2026-01", "1", "8", "1", "0.13"],
                        ["2026-01", "2", "8", "3", "0.38"], ["2026-01", "3", "8", "5", "0.63"],
                        ["2026-01", "4", "8", "7", "0.88"]])},
    # dönem deseni, adlar ve şema
    {"id": "period-short-month", "case": "invalid", "oracle": "sozlesme", "input": E2_GIRDI(DONEM("2026-1"))},
    {"id": "period-full-date", "case": "invalid", "oracle": "sozlesme", "input": E2_GIRDI(DONEM("2026-01-15"))},
    {"id": "period-leading-space", "case": "invalid", "oracle": "sozlesme", "input": E2_GIRDI(DONEM(" 2026-01"))},
    {"id": "period-trailing-newline", "case": "invalid", "oracle": "sozlesme",
     "input": E2_GIRDI(DONEM("2026-01\n"))},
    {"id": "period-column-case", "case": "invalid", "covers": ["exact-equality"], "oracle": "sozlesme",
     "input": E2_GIRDI(donem="Period")},
    {"id": "same-column-names", "case": "invalid", "oracle": "sozlesme",
     "input": E2_GIRDI(musteri="period", donem="period")},
    {"id": "number-cell-other-column", "case": "invalid", "covers": ["unchecked-columns"], "oracle": "sozlesme",
     "input": E1_GIRDI(E1[:10] + [["A", "2026-01", 9]])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**E2_GIRDI(), "granularity": "week"}},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in E2_GIRDI().items() if k != "decimals"}},
]
