from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cbam-embedded-emissions"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute CBAM specific embedded emissions (direct, indirect, total) per product row from attributed "
            "emissions, production level and optional precursors, exactly, and append them to the shared table.")
GOVDE = (
    "Her satırda bir üretim sürecinin doğrudan ve dolaylı emisyonu, üretim miktarı (AL) ve isteğe bağlı öncül "
    "malzemelerinden özgül gömülü emisyonu (SEE) hesaplar ve `see_direct`, `see_indirect`, `see_total` "
    "sütunlarını (bu sırayla) tablonun sonuna ekler. Kaynak: Tüzük (AB) 2023/956 Ek IV SEE tanımı ve Uygulama "
    "Tüzüğü (AB) 2023/1773 Ek III basit ve karmaşık mal formülleri. AB varsayılan değerleri gömülü değildir; "
    "öncül SEE değerleri tabloda gelir. Atama, ısı akışı, atık gaz, elektrik ihracatı, karbon fiyatı düşümü, birim "
    "dönüşümü ve döneme toplama yapılmaz.\n\n"
    "Girdi: `table`, `direct_column`, `indirect_column`, `production_column`, `decimals` (0–8 JSON tam sayı) "
    "zorunlu; `precursors` isteğe bağlı (yoksa `[]`), 0–20 öğe, her öğe tam olarak `mass_column`, "
    "`see_direct_column`, `see_indirect_column` taşır; başka alan yoktur.\n\n"
    "- Adı geçen 3 + 3k sütun adı birbirinden farklıdır ve tabloda birebir (harf duyarlı, kırpmasız) bulunur. "
    "`see_direct`, `see_indirect` ya da `see_total` tabloda zaten varsa girdi geçersizdir.\n"
    "- Adı geçen hücreler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). "
    "Emisyonlar, öncül kütleleri ve öncül SEE'leri ≥ 0, üretim > 0. Kullanılmayan öncülün kütlesi `0` yazılır; "
    "SEE hücreleri yine geçerli olmalıdır. Adı geçmeyen sütunlar denetlenmez, olduğu gibi aktarılır.\n"
    "- `see_direct` = (doğrudan + Σ Mᵢ·SEEᵢ,d) / AL; `see_indirect` = (dolaylı + Σ Mᵢ·SEEᵢ,i) / AL; "
    "`see_total` = kesin `see_direct` + kesin `see_indirect`.\n"
    "- Hesap kesin kesirle yapılır; her çıkış değeri bir kez `decimals` basamağına yarımda sıfırdan uzağa "
    "yuvarlanır ve tam o kadar kesir basamağıyla yazılır (`decimals` 0 ise noktasız). `see_total` yuvarlanmışların "
    "toplamı değildir. Yuvarlanmış değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n"
    "- Satır sırası korunur; yinelenen satırlar ayrı hesaplanır. Satırsız tablo: yalnız üç sütun adı eklenir; "
    "`decimals`, `precursors` ve sütun adları yine doğrulanır.\n\n"
    "Birimler: emisyon tCO2e, miktar ve kütle t, SEE tCO2e/t; birim denetlenmez. Kurala uymayan tek bir hücre ya "
    "da alan bütün girdiyi INVALID_INPUT yapar.")
ONCUL = {
    "type": "object", "additionalProperties": False,
    "required": ["mass_column", "see_direct_column", "see_indirect_column"],
    "properties": {"mass_column": SUTUN_ADI, "see_direct_column": SUTUN_ADI, "see_indirect_column": SUTUN_ADI},
}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "direct_column", "indirect_column", "production_column", "decimals"],
    "description": "Tablo, doğrudan/dolaylı emisyon ve üretim sütunları, isteğe bağlı öncüller, kesir basamağı.",
    "properties": {
        "table": TABLO, "direct_column": SUTUN_ADI, "indirect_column": SUTUN_ADI, "production_column": SUTUN_ADI,
        "precursors": {"type": "array", "maxItems": 20, "items": ONCUL},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["complex-one-precursor", "multiple-precursors", "simple-goods"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "non-negative-values",
            "precursors-count", "production-positive"]
UCLAR = ["equal-decimal-forms", "exact-column-names", "half-up-tie", "not-a-tie", "pass-through-columns",
         "total-from-exact", "zero-mass-precursor"]
KAPSAM = {
    "simple-goods": "Öncülsüz basit mal (`precursors` alanı yok): SEE = emisyon / üretim.",
    "complex-one-precursor": "Tek öncüllü karmaşık mal: öncül kütlesi × öncül SEE'si sürecin emisyonuna eklenir.",
    "multiple-precursors": "Üç öncüllü karmaşık mal; ikinci satırda iki öncülün kütlesi 0.",
    "decimals-range": "`decimals` 0 (noktasız, `precursors` boş dizi) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamaklı kütle INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı SEE geçerli; bölmeyle, yuvarlamayla ya da yalnız toplamda 33 basamak "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç sütun adı eklenir; tabloda `see_indirect` varsa yine INVALID_INPUT.",
    "non-negative-values": "Emisyon, kütle ve SEE için `0`, `-0`, `0.0` geçerli; `-0.00000001` INVALID_INPUT.",
    "precursors-count": "20 öncül geçerli; 21 öncül INVALID_INPUT.",
    "production-positive": "Üretim `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: `0.5725` → `0.573`, `0.0005` → `0.001`, `2.425` → `2.43`.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değerler (`0.57249999`, `0.57250001`, 2/3) en yakına.",
    "total-from-exact": "`see_total` kesin toplamın yuvarlanmışıdır: 0.28 → `0.3` (0.1 + 0.1 değil), 0.52 → `0.5`.",
    "zero-mass-precursor": "Kütlesi 0 (ya da `-0`) olan öncülün SEE'si katkı vermez ama hücresi geçerli olmalıdır; "
                           "boş SEE INVALID_INPUT.",
    "equal-decimal-forms": "`010.50`, `0005`, `002.0`, `-0.0` sayısal değeriyle hesaplanır; hücreler değişmez.",
    "exact-column-names": "Ad eşitliği birebir: `Uretim` ≠ `uretim`, yalnız boşluk `\" \"` geçerli ad, "
                          "`SEE_total` çakışma değil.",
    "pass-through-columns": "Adı geçmeyen sütunda boş, `1,5`, ` 12` hücreleri denetlenmez; yinelenen satırlar ayrı "
                            "yazılır, sıra korunur.",
}
ORNEK_GECERLI = "complex-one-precursor"
ORNEK_GECERSIZ = "production-zero"
OGRETI = ("Özgül gömülü emisyon, sürecin kendi emisyonuna öncüllerin kütle × SEE katkısı eklenip üretim miktarına "
          "bölünerek, doğrudan ve dolaylı için ayrı ayrı bulunur; toplam, bu iki kesin değerin toplamıdır. Hesap "
          "kesin kesirle yapılır ve her çıkış değeri yalnız yazarken bir kez yarımda sıfırdan uzağa yuvarlanır; bu "
          "yüzden `see_total` yuvarlanmış iki değerin toplamından farklı çıkabilir. Üretim sıfır, eksi değer ya da "
          "bozuk tek bir hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("SEE tanımı: Tüzük (AB) 2023/956 Ek IV; basit ve karmaşık mallar için SEE formülleri: Uygulama Tüzüğü "
          "(AB) 2023/1773 Ek III (AB belgeleri Komisyon Kararı 2011/833/AB ile yeniden kullanılabilir; metin ve "
          "tablo kopyalanmadı). Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi "
          "için tek tek ifadeler `fractions.Fraction` ile yeniden hesaplanıp yarım farkı karşılaştırıldı (beceri "
          "kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her satırda pay = süreç emisyonu + Σ kütle × öncül SEE (doğrudan ve dolaylı ayrı), bölüm = pay /
üretim kesin kesir olarak; `see_total` = iki kesin bölümün toplamı. Her değer bir kez `decimals` basamağına,
kesilen kısım yarıyla karşılaştırılarak yuvarlandı (tam yarıda yukarı; değerler ≥ 0). Çıkış sütunları girdi
sütunları + `see_direct`, `see_indirect`, `see_total`.

Varsayımlar ve yorumlar (sözleşmenin açık maddelerinden çıkarılan):
- Sonuç `{"table": {...}}` biçimindedir; yazılan değerlerde tam kısım baştaki sıfırsızdır (`0.33`, `14.6680`).
- "Yuvarlanmış değerin tam kısmı 32 basamağı aşarsa" her yazılan değere, `see_total` dahil, uygulanır:
  `see_direct` ve `see_indirect` 32 basamakta kalıp kesin toplam 10^32 olursa girdi geçersizdir.
- Eksi değer yasağı kütlesi sıfırdan büyük öncülün SEE hücresine de uygulanır (`negative-precursor-see`).
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`, `2`
  olur ve girdi geçerli hâle gelir. Sözleşmede `2.0` geçersizdir ama bu vektörle sınanamaz; yalnız `"2"` sınandı.
- Sözleşmenin sessiz bıraktığı noktalar için vektör yazılmadı (bkz. rapor).

## simple-goods
decimals 3, `precursors` yok. Klinker: 8400/10000 = 0.84 → 0.840; 120/10000 = 0.012 → 0.012; 8520/10000 = 0.852 →
0.852. Kireç: 950.5/1250 = 0.7604 → 0.760; 33.25/1250 = 0.0266 → 0.027; 983.75/1250 = 0.787 → 0.787.
Hidrojen: 10/3 = 3.333… → 3.333; 0/3 → 0.000; 10/3 → 3.333.

## complex-one-precursor
decimals 4, öncül (m, sd, si). Çelik tel: 210·1.9 = 399, (300 + 399)/200 = 3.495 → 3.4950; 210·0.35 = 73.5,
(45 + 73.5)/200 = 0.5925 → 0.5925; 817.5/200 = 4.0875 → 4.0875.
Cıvata: 1.6·2.05 = 3.28, (2.75 + 3.28)/1.5 = 6.03/1.5 = 4.02 → 4.0200; 1.6·0.41 = 0.656, (0.6 + 0.656)/1.5 =
1.256/1.5 = 0.837333… → 0.8373; 7.286/1.5 = 4.857333… → 4.8573.
Alüminyum profil: 26.5·1.6 = 42.4, (40 + 42.4)/25 = 3.296 → 3.2960; 26.5·6.2 = 164.3, (120 + 164.3)/25 = 11.372 →
11.3720; 366.7/25 = 14.668 → 14.6680.

## multiple-precursors
decimals 2, üç öncül A, B, C. R1: doğrudan 500 + 300·1.2 + 50·2 + 20·0.5 = 500 + 360 + 100 + 10 = 970, /400 =
2.425 → tam yarı → 2.43; dolaylı 80 + 300·0.1 + 50·0.5 + 20·3 = 80 + 30 + 25 + 60 = 195, /400 = 0.4875 → 0.49;
toplam 1165/400 = 2.9125 → 2.91 (yuvarlanmışların toplamı 2.92 olurdu).
R2: 0 + 10·1 + 0·7 + 0·0 = 10, /10 = 1 → 1.00; 0 + 10·0 + 0·7 + 0·0 = 0 → 0.00; toplam 1.00.

## decimals-range
decimals 0, `precursors` []: a: 7/2 = 3.5 → 4; 2/2 = 1 → 1; 9/2 = 4.5 → 5. b: 5/4 = 1.25 → 1; 1.25 → 1; 10/4 = 2.5
→ 3 (1 + 1 = 2 değil). c: 1/3 → 0; 0 → 0; 1/3 → 0. Nokta yazılmaz.
decimals 8: a: 1/7 = 0.14285714|2857… → 0.14285714; 2/7 = 0.28571428|5714… → 0.28571429; 3/7 = 0.42857142|857… →
0.42857143. b: 0.00000001/2 = 0.000000005 → tam yarı → 0.00000001 (iki değer); toplam 0.00000002/2 = 0.00000001 →
0.00000001 (yuvarlanmışların toplamı 0.00000002 olurdu).
decimals 9, -1 ve `"2"` → INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı hücreler: decimals-range b satırı ve production-positive vektörü. Kütle `1.000000001` (9 kesir
basamağı) → INVALID_INPUT.

## precursors-count
20 öncül, öncül j için kütle j, SEE d 1, SEE i 0.1. Σ j = 210, Σ 0.1·j = 21. Doğrudan (15 + 210)/100 = 2.25 → 2.25;
dolaylı (4 + 21)/100 = 0.25 → 0.25; toplam 2.5 → 2.50. 21 öncül (bütün sütunlar tabloda) → INVALID_INPUT.

## production-positive
decimals 2. a: 0.00000001/0.00000001 = 1 → 1.00; 0.00000003/0.00000001 = 3 → 3.00; toplam 4.00. b:
0.00000001/0.00000002 = 0.5 → 0.50; 0 → 0.00; 0.50. Üretim `0` (ikinci satırda) ve `-0` → INVALID_INPUT.

## non-negative-values
decimals 2, bir öncül. z1: bütün hücreler sıfır biçimleri (`0`, `-0`, `0.0`) → 0.00, 0.00, 0.00. z2: kütle 0,
SEE 999 ve 12.5 katkı vermez: 3/2 = 1.5 → 1.50; 1/2 = 0.5 → 0.50; 2.00. z3: kütle `-0` = 0: 0/4 → 0.00 (üçü).
Doğrudan `-0.00000001` ve öncül dolaylı SEE `-0.00000001` (kütle 1) → INVALID_INPUT.

## integer-digits-max
N = 32 tane 9. decimals 0, bir öncül. big1: doğrudan N, kütle 0, üretim 1 → see_direct N, see_indirect 0,
see_total N (32 basamak, geçerli). big2: kütle 8·10^15, SEE d 10^16, üretim 1 → 8·10^31 (`8` ve 31 sıfır, 32
basamak); dolaylı 0; toplam 8·10^31.
Aşım: N / 0.00000001 = N·10^8 (40 basamak) → INVALID_INPUT. N.5 / 1, decimals 0 → tam yarı → 10^32 (33 basamak) →
INVALID_INPUT. Doğrudan 5·10^31 ve dolaylı 5·10^31, üretim 1: iki değer 32 basamak, toplam 10^32 (33 basamak) →
INVALID_INPUT (yorum: kural `see_total` için de geçer).

## no-rows
İki öncüllü istek, rows [] → columns + see_direct, see_indirect, see_total; rows []. Satırsız tabloda
`see_indirect` sütunu varsa → INVALID_INPUT.

## half-up-tie
decimals 3. t1: 1/10 = 0.1 → 0.100; 5.725/10 = 0.5725 → tam yarı → 0.573; 6.725/10 = 0.6725 → 0.673. t2: 0.0005
→ 0.001; 0 → 0.000; 0.0005 → 0.001. t3: 2.4995 → 2.500; 0.000; 2.500.

## not-a-tie
decimals 3. n1: 0.57249999 → 0.572 (yarının altı); 0.000; 0.572. n2: 0.57250001 → 0.573 (yarının üstü); 0.000;
0.573. n3: 2/3 = 0.666… → 0.667; 1/3 = 0.333… → 0.333; 3/3 = 1 → 1.000.

## total-from-exact
decimals 1. x: 0.14 → 0.1; 0.14 → 0.1; kesin toplam 0.28 → 0.3 (0.1 + 0.1 = 0.2 değil). y: 0.26 → 0.3; 0.3;
0.52 → 0.5 (0.3 + 0.3 = 0.6 değil).

## zero-mass-precursor
non-negative-values vektörünün z2 ve z3 satırları. Kütle 0 iken SEE d hücresi `""` → INVALID_INPUT.

## equal-decimal-forms
decimals 2, bir öncül. e: D `010.50` = 10.5, I `-0.0` = 0, AL `0005` = 5, m `002.0` = 2, sd `1.50`, si `0.000`:
(10.5 + 2·1.5)/5 = 13.5/5 = 2.7 → 2.70; 0/5 → 0.00; 2.70. f: aynı sayılar sade yazımla → 2.70, 0.00, 2.70.
Hücreler olduğu gibi aktarılır.

## exact-column-names
Sütunlar `Uretim`, ` `, `dolayli`, `uretim`, `SEE_total`; doğrudan ` `, dolaylı `dolayli`, üretim `uretim`.
`Uretim` hücresi `abc` denetlenmez. decimals 2: 6/4 = 1.5 → 1.50; 3/4 = 0.75 → 0.75; 9/4 = 2.25 → 2.25.
`SEE_total` çakışma sayılmaz. Tabloda yalnız `Uretim` varken üretim `uretim` → INVALID_INPUT.

## pass-through-columns
decimals 2; `not` sütunu (`""`, `1,5`, ` 12`) denetlenmez. A (iki kez): 4/2 = 2 → 2.00; 1/2 = 0.5 → 0.50; 5/2 =
2.5 → 2.50. B: 0/1 → 0.00, 0.00, 0.00. C: 1/8 = 0.125 → tam yarı → 0.13; 0.13; 2/8 = 0.25 → 0.25 (0.13 + 0.13 =
0.26 değil). Sıra A, A, B, C korunur.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
SEE = ["see_direct", "see_indirect", "see_total"]


def ON(m, d, i):
    return {"mass_column": m, "see_direct_column": d, "see_indirect_column": i}


def B(tablo, d, i, q, ondalik, onculler=None, **ek):
    istek = {"table": tablo, "direct_column": d, "indirect_column": i, "production_column": q, "decimals": ondalik}
    if onculler is not None:
        istek["precursors"] = onculler
    istek.update(ek)
    return istek


# basit mal: urun, d, i, q
S = ["urun", "d", "i", "q"]
BS = lambda satirlar, ondalik, onculler=None: B(T(S, satirlar), "d", "i", "q", ondalik, onculler)  # noqa: E731
# tek öncül: urun, D, I, AL, m, sd, si
C1 = ["urun", "D", "I", "AL", "m", "sd", "si"]
O1 = [ON("m", "sd", "si")]
BC = lambda satirlar, ondalik: B(T(C1, satirlar), "D", "I", "AL", ondalik, O1)  # noqa: E731
GECERLI_C1 = [["g1", "1", "1", "2", "1", "1", "1"]]

N = "9" * 32
BES31 = "5" + "0" * 31
SEKIZ31 = "8" + "0" * 31
SEKIZ15 = "8" + "0" * 15
ON16 = "1" + "0" * 16

GOODS = [["Klinker", "8400", "120", "10000"], ["Kireç", "950.5", "33.25", "1250"], ["Hidrojen", "10", "0", "3"]]
TEL = [["Çelik tel", "300", "45", "200", "210", "1.9", "0.35"],
       ["Cıvata", "2.75", "0.6", "1.5", "1.6", "2.05", "0.41"],
       ["Alüminyum profil", "40", "120", "25", "26.5", "1.6", "6.2"]]
C3 = ["urun", "dir", "ind", "ton", "m_a", "d_a", "i_a", "m_b", "d_b", "i_b", "m_c", "d_c", "i_c"]
O3 = [ON("m_a", "d_a", "i_a"), ON("m_b", "d_b", "i_b"), ON("m_c", "d_c", "i_c")]
UC = [["R1", "500", "80", "400", "300", "1.2", "0.1", "50", "2", "0.5", "20", "0.5", "3"],
      ["R2", "0", "0", "10", "10", "1", "0", "0", "7", "7", "0", "0", "0"]]
ONDALIK0 = [["a", "7", "2", "2"], ["b", "5", "5", "4"], ["c", "1", "0", "3"]]
ONDALIK8 = [["a", "1", "2", "7"], ["b", "0.00000001", "0.00000001", "2"]]
C20 = ["urun", "d", "i", "q"] + [f"{k}{j}" for j in range(1, 22) for k in ("m", "sd", "si")]
O20 = [ON(f"m{j}", f"sd{j}", f"si{j}") for j in range(1, 22)]
SATIR20 = ["P", "15", "4", "100"] + [x for j in range(1, 21) for x in (str(j), "1", "0.1")]
SATIR21 = ["P", "15", "4", "100"] + [x for j in range(1, 22) for x in (str(j), "1", "0.1")]
KUCUK = [["a", "0.00000001", "0.00000003", "0.00000001"], ["b", "0.00000001", "0", "0.00000002"]]
SIFIR = [["z1", "0", "-0", "1", "0.0", "-0", "0"], ["z2", "3", "1", "2", "0", "999", "12.5"],
         ["z3", "0", "0", "4", "-0", "0.5", "0.5"]]
BUYUK = [["big1", N, "0", "1", "0", "0", "0"], ["big2", "0", "0", "1", SEKIZ15, ON16, "0"]]
C2 = ["urun", "D", "I", "AL", "m1", "d1", "i1", "m2", "d2", "i2"]
O2 = [ON("m1", "d1", "i1"), ON("m2", "d2", "i2")]
YARI = [["t1", "1", "5.725", "10"], ["t2", "0.0005", "0", "1"], ["t3", "2.4995", "0", "1"]]
YAKIN = [["n1", "0.57249999", "0", "1"], ["n2", "0.57250001", "0", "1"], ["n3", "2", "1", "3"]]
KESIN = [["x", "0.14", "0.14", "1"], ["y", "0.26", "0.26", "1"]]
BICIM = [["e", "010.50", "-0.0", "0005", "002.0", "1.50", "0.000"], ["f", "10.5", "0", "5", "2", "1.5", "0"]]
ADLAR = ["Uretim", " ", "dolayli", "uretim", "SEE_total"]
AKTAR_S = ["urun", "not", "d", "i", "q"]
AKTAR = [["A", "", "4", "1", "2"], ["A", "", "4", "1", "2"], ["B", "1,5", "0", "0", "1"], ["C", " 12", "1", "1", "8"]]

VEKTORLER = [
    # girdi sınıfları
    {"id": "simple-goods", "case": "typical", "covers": ["simple-goods"], "oracle": "simple-goods",
     "input": B(T(["urun", "dogrudan", "dolayli", "uretim"], GOODS), "dogrudan", "dolayli", "uretim", 3),
     "expected": SONUC(["urun", "dogrudan", "dolayli", "uretim"] + SEE,
                       EK(GOODS, [("0.840", "0.012", "0.852"), ("0.760", "0.027", "0.787"),
                                  ("3.333", "0.000", "3.333")]))},
    {"id": "complex-one-precursor", "case": "typical", "covers": ["complex-one-precursor"],
     "oracle": "complex-one-precursor", "input": BC(TEL, 4),
     "expected": SONUC(C1 + SEE, EK(TEL, [("3.4950", "0.5925", "4.0875"), ("4.0200", "0.8373", "4.8573"),
                                          ("3.2960", "11.3720", "14.6680")]))},
    {"id": "multiple-precursors", "case": "typical", "covers": ["half-up-tie", "multiple-precursors",
                                                                "total-from-exact", "zero-mass-precursor"],
     "oracle": "multiple-precursors", "input": B(T(C3, UC), "dir", "ind", "ton", 2, O3),
     "expected": SONUC(C3 + SEE, EK(UC, [("2.43", "0.49", "2.91"), ("1.00", "0.00", "1.00")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "simple-goods",
                                                           "total-from-exact"],
     "oracle": "decimals-range", "input": BS(ONDALIK0, 0, []),
     "expected": SONUC(S + SEE, EK(ONDALIK0, [("4", "1", "5"), ("1", "1", "3"), ("0", "0", "0")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max", "half-up-tie",
                                                            "total-from-exact"],
     "oracle": "decimals-range", "input": BS(ONDALIK8, 8),
     "expected": SONUC(S + SEE, EK(ONDALIK8, [("0.14285714", "0.28571429", "0.42857143"),
                                              ("0.00000001", "0.00000001", "0.00000001")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": BS([["a", "1", "1", "3"]], 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": BS([["a", "1", "1", "3"]], -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": BS([["a", "1", "1", "3"]], "2")},
    {"id": "precursors-twenty", "case": "boundary", "covers": ["multiple-precursors", "precursors-count"],
     "oracle": "precursors-count", "input": B(T(C20[:64], [SATIR20]), "d", "i", "q", 2, O20[:20]),
     "expected": SONUC(C20[:64] + SEE, [SATIR20 + ["2.25", "0.25", "2.50"]])},
    {"id": "precursors-twenty-one", "case": "invalid", "covers": ["precursors-count"], "oracle": "sozlesme",
     "input": B(T(C20, [SATIR21]), "d", "i", "q", 2, O20)},
    {"id": "production-tiny", "case": "boundary", "covers": ["fraction-digits-max", "production-positive"],
     "oracle": "production-positive", "input": BS(KUCUK, 2),
     "expected": SONUC(S + SEE, EK(KUCUK, [("1.00", "3.00", "4.00"), ("0.50", "0.00", "0.50")]))},
    {"id": "production-zero", "case": "invalid", "covers": ["production-positive"], "oracle": "sozlesme",
     "input": BS([["a", "1", "1", "2"], ["b", "1", "1", "0"]], 2)},
    {"id": "production-negative-zero", "case": "invalid", "covers": ["production-positive"], "oracle": "sozlesme",
     "input": BS([["a", "1", "1", "-0"]], 2)},
    {"id": "zero-values", "case": "boundary", "covers": ["non-negative-values", "zero-mass-precursor"],
     "oracle": "non-negative-values", "input": BC(SIFIR, 2),
     "expected": SONUC(C1 + SEE, EK(SIFIR, [("0.00", "0.00", "0.00"), ("1.50", "0.50", "2.00"),
                                            ("0.00", "0.00", "0.00")]))},
    {"id": "negative-direct", "case": "invalid", "covers": ["non-negative-values"], "oracle": "sozlesme",
     "input": BS([["a", "1", "1", "2"], ["b", "-0.00000001", "1", "2"]], 2)},
    {"id": "negative-precursor-see", "case": "invalid", "covers": ["non-negative-values"], "oracle": "sozlesme",
     "input": BC([["a", "1", "1", "2", "1", "1", "-0.00000001"]], 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": BC(BUYUK, 0),
     "expected": SONUC(C1 + SEE, EK(BUYUK, [(N, "0", N), (SEKIZ31, "0", SEKIZ31)]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BS([["a", N, "0", "0.00000001"]], 2)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": BS([["a", N + ".5", "0", "1"]], 0)},
    {"id": "integer-digits-over-in-total", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BS([["a", BES31, BES31, "1"]], 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": BC([["a", "1", "1", "2", "1.000000001", "1", "1"]], 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(C2, []), "D", "I", "AL", 3, O2), "expected": SONUC(C2 + SEE, [])},
    {"id": "no-rows-output-column-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(S + ["see_indirect"], []), "d", "i", "q", 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": BS(YARI, 3),
     "expected": SONUC(S + SEE, EK(YARI, [("0.100", "0.573", "0.673"), ("0.001", "0.000", "0.001"),
                                          ("2.500", "0.000", "2.500")]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": BS(YAKIN, 3),
     "expected": SONUC(S + SEE, EK(YAKIN, [("0.572", "0.000", "0.572"), ("0.573", "0.000", "0.573"),
                                           ("0.667", "0.333", "1.000")]))},
    {"id": "total-from-exact", "case": "edge", "covers": ["total-from-exact"], "oracle": "total-from-exact",
     "input": BS(KESIN, 1),
     "expected": SONUC(S + SEE, EK(KESIN, [("0.1", "0.1", "0.3"), ("0.3", "0.3", "0.5")]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": BC(BICIM, 2),
     "expected": SONUC(C1 + SEE, EK(BICIM, [("2.70", "0.00", "2.70"), ("2.70", "0.00", "2.70")]))},
    {"id": "exact-column-names", "case": "edge", "covers": ["exact-column-names"], "oracle": "exact-column-names",
     "input": B(T(ADLAR, [["abc", "6", "3", "4", "x"]]), " ", "dolayli", "uretim", 2),
     "expected": SONUC(ADLAR + SEE, [["abc", "6", "3", "4", "x", "1.50", "0.75", "2.25"]])},
    {"id": "pass-through-columns", "case": "edge", "covers": ["half-up-tie", "pass-through-columns",
                                                              "total-from-exact"],
     "oracle": "pass-through-columns", "input": B(T(AKTAR_S, AKTAR), "d", "i", "q", 2),
     "expected": SONUC(AKTAR_S + SEE, EK(AKTAR, [("2.00", "0.50", "2.50"), ("2.00", "0.50", "2.50"),
                                                 ("0.00", "0.00", "0.00"), ("0.13", "0.13", "0.25")]))},
    # hücre ve ad kuralları
    {"id": "zero-mass-see-empty", "case": "invalid", "covers": ["zero-mass-precursor"], "oracle": "sozlesme",
     "input": BC([["a", "1", "1", "2", "0", "", "0"]], 2)},
    {"id": "mass-empty", "case": "invalid", "oracle": "sozlesme",
     "input": BC([["a", "1", "1", "2", "", "1", "1"]], 2)},
    {"id": "mass-comma", "case": "invalid", "oracle": "sozlesme",
     "input": BC([["a", "1", "1", "2", "1,5", "1", "1"]], 2)},
    {"id": "production-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": BC([["a", "1", "1", " 12", "1", "1", "1"]], 2)},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S + ["see_total"], [["a", "1", "1", "2", "x"]]), "d", "i", "q", 2)},
    {"id": "duplicate-precursor-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C2, [["a", "1", "1", "2", "1", "1", "1", "1", "1", "1"]]), "D", "I", "AL", 2,
                [ON("m1", "d1", "i1"), ON("m1", "d2", "i2")])},
    {"id": "direct-equals-indirect", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S, [["a", "1", "1", "2"]]), "d", "d", "q", 2)},
    {"id": "precursor-column-collides", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C1, GECERLI_C1), "D", "I", "AL", 2, [ON("m", "D", "si")])},
    {"id": "precursor-missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C1, GECERLI_C1), "D", "I", "AL", 2, [{"mass_column": "m", "see_direct_column": "sd"}])},
    {"id": "precursor-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C1, GECERLI_C1), "D", "I", "AL", 2, [{**ON("m", "sd", "si"), "unit": "t"}])},
    {"id": "column-case-mismatch", "case": "invalid", "covers": ["exact-column-names"], "oracle": "sozlesme",
     "input": B(T(["Uretim", "d", "i"], [["4", "1", "1"]]), "d", "i", "uretim", 2)},
]
