from fractions import Fraction

from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "life-annuity-pv"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Append survivors l_x, deaths d_x, whole-life annuity-due and whole-life insurance present values per age "
            "from a q_x mortality table, an interest rate and a radix, with exact fractions. Use it for life table math.")
GOVDE = (
    "Yaş başına ölüm olasılığı (q_x) içeren mortalite tablosu, yıllık faiz oranı (i) ve başlangıç nüfusundan (radix) "
    "her yaş için hayatta kalan sayısını (l_x), ölen sayısını (d_x), ömür boyu peşin anüitenin bugünkü değerini (ä_x) "
    "ve ömür boyu sigortanın bugünkü değerini (A_x) hesaplar; dört yeni sütunu `lx_column`, `dx_column`, "
    "`annuity_due_column`, `insurance_column` sırasıyla tablonun sonuna ekler. Diğer sütunlar ve satır sırası "
    "değişmez; girdi hücreleri bayt bayt kopyalanır. Bu beceri aktüer görüşü, rezerv, prim ya da hukuki görüş "
    "değildir; yalnız verilen tablo ve faizle aritmetik yapar.\n\n"
    "Girdi: `table`, `age_column`, `qx_column`, `interest_rate` (ondalık metin), `radix` (tam sayı metni), "
    "`lx_column`, `dx_column`, `annuity_due_column`, `insurance_column`, `decimals` (0–8 JSON tam sayısı), "
    "`factor_decimals` (1–10 JSON tam sayısı); hepsi zorunlu, başka alan yok, `null` yok.\n\n"
    "- `interest_rate` JSON dizgisi, ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, kesir olarak "
    "(`\"0.04\"` = %4) ve 0 < i ≤ 1 (`\"0\"`, `\"-0\"` geçersiz). `radix` deseni `^[1-9][0-9]{0,31}$`.\n"
    "- Adlar boş olmayan dizgi; kırpılmaz, harf duyarlı, birebir eşleşir. `age_column` ve `qx_column` tabloda "
    "bulunur ve farklıdır; dört yeni ad tabloda bulunmaz ve birbirinden farklıdır.\n"
    "- Yaş hücresi `^(0|[1-9][0-9]{0,2})$` ve 0–130; ilk yaş serbest, sonraki her yaş bir öncekinin tam 1 fazlası "
    "(atlama, yineleme, azalma geçersiz; en çok 131 satır). q hücresi ondalık metin, 0 ≤ q ≤ 1 (`-0` sıfırdır). "
    "Son satırın q değeri değerce tam 1'dir; ara satırda q = 1 de geçerlidir. Adı geçmeyen sütunlar denetlenmez.\n"
    "- Hesap kesin kesirle: v = 1 / (1 + i). Yukarıdan aşağı: ilk l = radix, l_(x+1) = l_x × (1 − q_x), "
    "d_x = l_x × q_x. Aşağıdan yukarı: son satırda ä = 1, A = v; önceki satırlarda ä_x = 1 + v × (1 − q_x) × "
    "ä_(x+1) ve A_x = v × q_x + v × (1 − q_x) × A_(x+1). Ara değerler yuvarlanmaz.\n"
    "- Yazım: l ve d tam `decimals`, ä ve A tam `factor_decimals` kesir basamağıyla, kesin değerden tek adımda "
    "`half_up` (tam yarıda sıfırdan uzağa); `decimals` 0 ise nokta yok; negatif sıfır yazılmaz. `factor_decimals` "
    "9 ya da 10 ise ä ve A ortak ondalık deseninin 8 kesir sınırını aşar; aritmetik zincir için ≤ 8 seçilmelidir.\n"
    "- Satırsız tablo: yalnız dört sütun adı eklenir; son satır koşulu aranmaz; istek alanları ve adlar yine "
    "doğrulanır.\n\n"
    "Kurala uymayan tek bir alan ya da hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz. Kapsam "
    "dışı: süreli, sonradan ödemeli, ertelenmiş, yıl içi kesirli anüite ve sigorta, seçim tabloları, çok hayatlı "
    "fonksiyonlar, komütasyon sütunları, prim ve rezerv.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "age_column", "qx_column", "interest_rate", "radix", "lx_column", "dx_column",
                 "annuity_due_column", "insurance_column", "decimals", "factor_decimals"],
    "description": "Mortalite tablosu, yaş ve q sütun adları, faiz, radix, dört yeni sütun adı ve iki kesir basamağı.",
    "properties": {
        "table": TABLO, "age_column": SUTUN_ADI, "qx_column": SUTUN_ADI,
        "interest_rate": {"type": "string", "pattern": ONDALIK},
        "radix": {"type": "string", "pattern": "^[1-9][0-9]{0,31}$"},
        "lx_column": SUTUN_ADI, "dx_column": SUTUN_ADI, "annuity_due_column": SUTUN_ADI,
        "insurance_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "factor_decimals": {"type": "integer", "minimum": 1, "maximum": 10},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-age-table", "single-row-table"]
SINIRLAR = ["age-range", "decimals-range", "factor-decimals-range", "interest-range", "max-rows", "no-rows",
            "qx-fraction-digits", "qx-range", "radix-digits", "table-closure"]
UCLAR = ["equal-decimal-forms", "half-up-tie", "intermediate-q-one", "name-exact-match", "near-tie",
         "negative-zero-qx"]
KAPSAM = {
    "multi-age-table": "Birkaç yaşlık, q = 1 ile kapanan tablo; adı geçmeyen sütun (boş ve serbest metin hücreli) "
                       "olduğu gibi kopyalanır; sözleşmenin Örnek 1'i de bağımsız hesapla.",
    "single-row-table": "Tek satır (q = 1): l = d = radix, ä = 1, A = v.",
    "age-range": "İlk yaş 0 ve son yaş 130 geçerli; 131 ve -1 INVALID_INPUT.",
    "max-rows": "0–130 arası 131 satır geçerli; 0–131 arası 132 satır INVALID_INPUT.",
    "interest-range": "i = 1 ve i = 0.00000001 geçerli; `0`, `-0` ve `1.00000001` INVALID_INPUT; JSON sayısı "
                      "INVALID_INPUT.",
    "radix-digits": "`1` ve 32 basamaklı radix (3·10^31) geçerli; 33 basamak ve `0` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "factor-decimals-range": "`factor_decimals` 1 ve 10 geçerli; 0 ve 11 INVALID_INPUT.",
    "qx-range": "q = 0 ve ara satırda q = 1 geçerli; `1.00000001` ve `-0.00000001` INVALID_INPUT.",
    "qx-fraction-digits": "8 kesir basamaklı q kesin kullanılır; 9 kesir basamağı INVALID_INPUT.",
    "table-closure": "Son q `1.00000000` (değerce 1) geçerli; `0.99999999` INVALID_INPUT.",
    "no-rows": "Satırsız tablo: dört sütun adı eklenir, `rows` boş; geçersiz faiz satırsızken de INVALID_INPUT.",
    "half-up-tie": "Tam yarılar sıfırdan uzağa: d 0.5 → `1`, ä 1.25 → `1.3`, A 0.25 → `0.3`; 149.985 → `149.99`.",
    "near-tie": "Yarının hemen üstündeki kesin değerler (1.4999999950000000499…, 0.9999999850000001999…) yukarı.",
    "intermediate-q-one": "Ara satırda q = 1: sonraki satırlarda l ve d 0 yazılır, ä ve A yine özyinelemeyle.",
    "negative-zero-qx": "q `-0` ve `-0.00000000` sıfırdır; d `0.00` yazılır, `-0.00` değil.",
    "equal-decimal-forms": "`00.5`, `1.00000000` q ve `0.50` faiz değerce kullanılır; hücreler olduğu gibi kalır.",
    "name-exact-match": "Yalnız boşluktan oluşan yaş sütunu adı ve harf duyarlı ad eşleşmesi; `qx` sütunu adı "
                        "geçmediği için denetlenmez; büyük harfli `QX` adı yalnız `QX` başlığıyla eşleşir.",
}
ORNEK_GECERLI = "multi-age-table"
ORNEK_GECERSIZ = "closure-not-one"
OGRETI = ("l ve d yaşam tablosu yukarıdan aşağı radix'ten başlayarak, ä ve A ise aşağıdan yukarı son satırdan "
          "(ä = 1, A = v) başlayarak özyinelemeyle hesaplanır; hepsi kesin kesirdir ve yalnız yazılırken bir kez "
          "`half_up` yuvarlanır. ä ve A radix'ten bağımsızdır; kesin değerlerde A = 1 − d × ä özdeşliği sağlanır "
          "(d = i / (1 + i)). Tablo son satırda q = 1 ile kapanmalı ve yaşlar birer artmalıdır.")
KAYNAK = ("Tanımlar: genel aktüerya aritmetiğinin yaşam tablosu ilişkileri (l_(x+1) = l_x(1 − q_x), d_x = l_x q_x) ve "
          "bileşik faizle iskonto; kamu malı başvurular ABD SSA Actuarial Study yaşam tablosu fonksiyon tanımları ve "
          "ABD IRS Publication 1457 (hayat şartlı ödemelerin bugünkü değeri). Mortalite tabloları uydurmadır. "
          "Beklenen sonuçlar beceri koşusundan önce elle kesirle hesaplandı ve yalnız aritmetik denetimi için ayrı "
          "bir kesin kesir hesabıyla (özyineleme ve A = 1 − d × ä özdeşliği, 131 satırda ayrıca geometrik dizi "
          "kapalı biçimi) karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle kesin kesirle hesaplandı: v = 1 / (1 + i), d = i / (1 + i). l ve d yukarıdan aşağı, ä ve A aşağıdan yukarı
(son satırda ä = 1, A = v; ä_x = 1 + v(1 − q_x)ä_(x+1); A_x = v q_x + v(1 − q_x)A_(x+1)). Her satırda kesin
A_x = 1 − d ä_x ayrıca denetlendi. Yazılan değer kesin değerden tek adımda half_up yuvarlanır.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanmadı):
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- `decimals`/`factor_decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile
  yazıldığından `2.0` `2` olur ve girdi geçerli hâle gelir. Sözleşme `2.0`'ı geçersiz sayar; bu yalnız not.
- `interest_rate` için baştaki sıfırlı yazım (`00.04`) sözleşmede tartışılmıyor (desen izin veriyor); sınanmadı.
  Yalnız sondaki sıfırlı `0.50` (değerce 0.5) sınandı.
- Sonuç sınırı (|değer| ≥ 10^32) sözleşmeye göre oluşamaz; vektörü yok.

## multi-age-table
Yaş 70–74, q 0.05, 0.1, 0.2, 0.5, 1; i = 0.05 → v = 20/21, d = 1/21; radix 100000; decimals 2; factor 6.
`not` sütunu (`a`, boş, `abc`, `-`, `x y`) denetlenmez, kopyalanır.
- l: 100000, 95000, 85500, 68400, 34200; d: 5000, 9500, 17100, 34200, 34200 (son satır d = l). `.00` ile yazılır.
- Yaş 74: ä = 1 → 1.000000; A = 20/21 = 0.9523809… → 0.952381.
- Yaş 73: ä = 1 + (20/21)(1/2) = 31/21 = 1.4761904… → 1.476190; A = 1 − 31/441 = 410/441 = 0.9297052… → 0.929705.
- Yaş 72: ä = 1 + (20/21)(4/5)(31/21) = 937/441 = 2.12471655… → 2.124717; A = 1 − 937/9261 = 8324/9261 =
  0.89882302… → 0.898823.
- Yaş 71: ä = 1 + (20/21)(9/10)(937/441) = 2903/1029 = 2.82118561… → 2.821186; A = 1 − 2903/21609 =
  18706/21609 = 0.86565782… → 0.865658.
- Yaş 70: ä = 1 + (20/21)(19/20)(2903/1029) = 76766/21609 = 3.55250127… → 3.552501; A = 1 − 76766/453789 =
  377023/453789 = 0.83083283… → 0.830833.

## contract-example-1
Sözleşme Örnek 1 aynen; ayrı kesir hesabıyla yeniden: v = 25/26. l 1000, 900, 720, 540, 324; d 100, 180, 180, 216,
324. ä: 3005147/913952 = 3.2880796… → 3.288080; 46471/17576 = 2.6440031… → 2.644003; 5779/2704 = 2.1372041… →
2.137204; 41/26 → 1.576923; 1 → 1.000000. A: 20757605/23762752 = 0.8735353… → 0.873535; 410505/456976 = 0.8983075…
→ 0.898308; 64525/70304 = 0.9177998… → 0.917800; 635/676 = 0.9393491… → 0.939349; 25/26 = 0.9615384… → 0.961538.

## single-row-table
Tek satır yaş 99, q 1; i = 0.03 → v = 100/103; radix 1; decimals 0; factor 6. l = d = 1 → `1`; ä = 1 → 1.000000;
A = 100/103 = 0.97087378… → 0.970874.

## age-zero-start
Yaş 0, 1, 2; q 0.01, 0.02, 1; i = 0.03 → v = 100/103, d = 3/103; radix 100; decimals 8; factor 10.
- l: 100 → 100.00000000; 99 → 99.00000000; 99 × 0.98 = 97.02 → 97.02000000. d: 1.00000000; 1.98000000; 97.02000000.
- Yaş 2: ä = 1 → 1.0000000000; A = 100/103 = 0.97087378640776… → 0.9708737864.
- Yaş 1: ä = 1 + (100/103)(0.98) = 201/103 = 1.95145631067961… → 1.9514563107; A = 1 − 603/10609 = 10006/10609 =
  0.94316146668866… → 0.9431614667.
- Yaş 0: ä = 1 + (100/103)(0.99)(201/103) = 30508/10609 = 2.87567159958525… → 2.8756715996; A = 1 − 91524/1092727 =
  1001203/1092727 = 0.9162425747… → 0.9162425748.

## age-130-end
Sözleşme Örnek 2 (yaş 128–130, i = 0.1, radix 1000, decimals 2, factor 4); ayrı kesir hesabıyla yeniden.
l: 1000.00; 9999/10 → 999.90; 169983/200 = 849.915 tam yarı → 849.92. d: 1/10 → 0.10; 29997/200 = 149.985 tam yarı →
149.99; 849.915 → 849.92. ä: 57451/22000 = 2.6114045… → 2.6114; 39/22 = 1.7727272… → 1.7727; 1 → 1.0000.
A: 184549/242000 = 0.76259917… → 0.7626; 203/242 = 0.8388429… → 0.8388; 10/11 → 0.9091.

## max-rows
131 satır, yaş 0–130; yaş 0–129 q = 0, yaş 130 q = 1; i = 0.5 → v = 2/3; radix 1000; decimals 0; factor 4.
l her satırda 1000 (q = 0 kimseyi eksiltmez); d yaş 0–129'da 0, yaş 130'da 1000.
n = 131 − x kalan yıl sayısı: A_x = v^n = (2/3)^n; ä_x = 1 + v + … + v^(n−1) = (1 − v^n)/(1 − v) = 3(1 − (2/3)^n).
Yaş 130 (n = 1): ä 1.0000, A 0.6667. Yaş 129 (n = 2): ä 5/3 → 1.6667, A 4/9 → 0.4444. Yaş 128: ä 19/9 →
2.1111, A 8/27 → 0.2963. Yaş 127: ä 65/27 = 2.4074… → 2.4074, A 16/81 = 0.19753… → 0.1975.
A: n ≤ 24 için en az 0.0001 yazılır (n = 23: 0.0000891… → 0.0001; n = 24: 0.0000594… → 0.0001); n ≥ 25 için (2/3)^n < 0.00005
(n = 25: 0.0000396…) → 0.0000. ä: n = 23: 2.99973… → 2.9997; n = 24: 2.99982… → 2.9998; n = 25: 2.99988… → 2.9999;
n = 27: 3 − 3(2/3)^27 = 2.999947… → 2.9999; n ≥ 28 için 3(2/3)^n < 0.00005 (n = 28: 2.999965…) → 3.0000.
Satırların tamamı aynı kapalı biçimle kesir olarak hesaplanıp yazıldı ve özyinelemeyle karşılaştırıldı.

## interest-one-ties
Yaş 0, 1; q 0.5, 1; i = 1 (üst sınır) → v = 1/2, d = 1/2; radix 1; decimals 0; factor 1.
- l: 1 → `1`; 1 × 0.5 = 0.5 tam yarı → `1`. d: 0.5 → `1`; 0.5 → `1`.
- Yaş 1: ä = 1 → 1.0; A = 1/2 → 0.5.
- Yaş 0: ä = 1 + (1/2)(1/2)(1) = 1.25 tam yarı → 1.3; A = (1/2)(1/2) + (1/2)(1/2)(1/2) = 0.375 → 0.4.
  Özdeşlik: 1 − (1/2)(1.25) = 0.375.

## interest-min
Yaş 40, 41; q 0.5, 1; i = 0.00000001 (en küçük pozitif 8 basamaklı) → v = 100000000/100000001; radix 1000;
decimals 1; factor 8.
- l: 1000.0, 500.0; d: 500.0, 500.0.
- Yaş 41: ä 1.00000000; A = v = 0.99999999000000009999… → 0.99999999.
- Yaş 40: ä = 1 + v/2 = 150000001/100000001 = 1.49999999500000004999… (9. basamak 5, ardından sıfır olmayan) →
  1.50000000. A = v/2 + v²/2 = 0.99999998500000019999… → 0.99999999 (yarının üstü).

## radix-max-digits
Yaş 60, 61; q 0.12345678 (8 kesir), 1; i = 0.1 → v = 10/11; radix 3·10^31 (32 basamak); decimals 8; factor 4.
- l_60 = 3·10^31 → 30000000000000000000000000000000.00000000 (32 tam basamak).
- d_60 = 3·10^31 × 0.12345678 = 37037034·10^23 → 3703703400000000000000000000000.00000000 (31 basamak).
- l_61 = 3·10^31 × 0.87654322 = 262962966·10^23 → 26296296600000000000000000000000.00000000; d_61 = l_61.
- Yaş 61: ä 1.0000; A 10/11 → 0.9091.
- Yaş 60: ä = 1 + (10/11)(0.87654322) = 98827161/55000000 = 1.79685747… → 1.7969;
  A = 1 − ä/11 = 506172839/605000000 = 0.83664932… → 0.8366.

## no-rows
Örnek 1 istekli satırsız tablo: columns [yas, qx, kaynak, lx, dx, a_pesin, A_omur], rows []. Satırsızken faiz `0`
→ INVALID_INPUT.

## intermediate-q-one
Yaş 50–53; q 0.2, 1, 0.3, 1; i = 0.25 → v = 4/5, d = 1/5; radix 1000; decimals 1; factor 3.
- l: 1000.0; 800.0; 800 × 0 = 0.0; 0.0. d: 200.0; 800.0; 0.0; 0.0.
- Yaş 53: ä 1.000; A 0.800. Yaş 52: ä = 1 + 0.8 × 0.7 × 1 = 1.56 → 1.560; A = 0.8 × 0.3 + 0.8 × 0.7 × 0.8 = 0.688.
- Yaş 51 (q = 1): ä = 1 + 0.8 × 0 × 1.56 = 1 → 1.000; A = 0.8 × 1 + 0 = 0.8 → 0.800.
- Yaş 50: ä = 1 + 0.8 × 0.8 × 1 = 1.64 → 1.640; A = 0.8 × 0.2 + 0.8 × 0.8 × 0.8 = 0.672. Özdeşlik: 1 − 0.2 × 1.64.

## negative-zero-qx
Yaş 10–12; q `-0`, `-0.00000000`, `1`; i = 0.5 → v = 2/3; radix 7; decimals 2; factor 4.
l: 7.00 her satırda; d: 0.00, 0.00 (−0 değil), 7.00. ä: 19/9 → 2.1111; 5/3 → 1.6667; 1 → 1.0000.
A: 8/27 = 0.296296… → 0.2963; 4/9 → 0.4444; 2/3 → 0.6667.

## equal-decimal-forms
Yaş 20, 21; q `00.5` (= 0.5), `1.00000000` (= 1, kapanış); i `0.50` (= 0.5) → v = 2/3; radix 1000; decimals 0;
factor 2. l 1000, 500; d 500, 500. ä: 4/3 → 1.33; 1 → 1.00. A: 5/9 = 0.555… → 0.56; 2/3 → 0.67. Hücreler
olduğu gibi kalır.

## name-exact-match
Sütunlar [` `, `qx`, `QX`]; yaş sütunu ` ` (tek boşluk), q sütunu `QX`; `qx` sütunu (`abc`, boş, `9.9.9`) adı
geçmediği için denetlenmez. Yeni adlar `LX`, `lx`, `a x`, `A` (harf duyarlı: `LX` ≠ `lx`). Yaş 40–42; QX 0.3, 0.6,
1; i = 0.2 → v = 5/6; radix 500; decimals 1; factor 5.
l: 500.0, 350.0, 140.0; d: 150.0, 210.0, 140.0. ä: 16/9 → 1.77778; 4/3 → 1.33333; 1 → 1.00000.
A: 19/27 = 0.703703… → 0.70370; 7/9 → 0.77778; 5/6 → 0.83333.
"""

N = 131


def T(sutunlar, satirlar):
    return {"columns": sutunlar, "rows": satirlar}


def B(tablo, faiz="0.04", radix="1000", ondalik=0, faktor=6, yas="yas", q="qx",
      lx="lx", dx="dx", an="a_pesin", sig="A_omur"):
    return {"table": tablo, "age_column": yas, "qx_column": q, "interest_rate": faiz, "radix": radix,
            "lx_column": lx, "dx_column": dx, "annuity_due_column": an, "insurance_column": sig,
            "decimals": ondalik, "factor_decimals": faktor}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


def EK(satirlar, ekler):
    return [s + e for s, e in zip(satirlar, ekler)]


YQ = ["yas", "qx"]
YQ_SONUC = ["yas", "qx", "lx", "dx", "a_pesin", "A_omur"]
TEMEL = [["30", "0.1"], ["31", "1"]]


def hu(x, n):
    """Kesin kesri (x ≥ 0) n kesir basamağına yarımda yukarı yazar; yalnız beklenen değer yazımı için."""
    a = x * 10 ** n
    t, r = divmod(a.numerator, a.denominator)
    if 2 * r >= a.denominator:
        t += 1
    s = str(t).rjust(n + 1, "0")
    return s if n == 0 else s[:-n] + "." + s[-n:]


# 131 satır: yaş 0–129 q = 0, yaş 130 q = 1; i = 0.5. Kapalı biçim: A = (2/3)^n, ä = 3(1 − (2/3)^n), n = 131 − x.
UZUN = [[str(x), "0"] for x in range(130)] + [["130", "1"]]
UZUN_EK = [["1000", "1000" if x == 130 else "0", hu(3 * (1 - Fraction(2, 3) ** (N - x)), 4),
            hu(Fraction(2, 3) ** (N - x), 4)] for x in range(N)]

COK = [["70", "0.05", "a"], ["71", "0.1", ""], ["72", "0.2", "abc"], ["73", "0.5", "-"], ["74", "1", "x y"]]
ORN1 = [["60", "0.1", "t"], ["61", "0.2", "t"], ["62", "0.25", "t"], ["63", "0.4", ""], ["64", "1", "t"]]
ORN1_SUT = ["yas", "qx", "kaynak"]
ORN1_SONUC = ["yas", "qx", "kaynak", "lx", "dx", "a_pesin", "A_omur"]
ORN2 = [["128", "0.0001"], ["129", "0.15"], ["130", "1"]]
SIFIR = [["0", "0.01"], ["1", "0.02"], ["2", "1"]]
BAGLI = [["0", "0.5"], ["1", "1"]]
KUCUK = [["40", "0.5"], ["41", "1"]]
BUYUK = [["60", "0.12345678"], ["61", "1"]]
ARA = [["50", "0.2"], ["51", "1"], ["52", "0.3"], ["53", "1"]]
EKSI = [["10", "-0"], ["11", "-0.00000000"], ["12", "1"]]
BICIM = [["20", "00.5"], ["21", "1.00000000"]]
AD_T = [["40", "abc", "0.3"], ["41", "", "0.6"], ["42", "9.9.9", "1"]]
R31 = "3" + "0" * 31

VEKTORLER = [
    # bölümler
    {"id": "multi-age-table", "case": "typical", "covers": ["multi-age-table"], "oracle": "multi-age-table",
     "input": B(T(["yas", "qx", "not"], COK), "0.05", "100000", 2, 6),
     "expected": SONUC(["yas", "qx", "not", "lx", "dx", "a_pesin", "A_omur"], EK(COK, [
         ["100000.00", "5000.00", "3.552501", "0.830833"], ["95000.00", "9500.00", "2.821186", "0.865658"],
         ["85500.00", "17100.00", "2.124717", "0.898823"], ["68400.00", "34200.00", "1.476190", "0.929705"],
         ["34200.00", "34200.00", "1.000000", "0.952381"]]))},
    {"id": "contract-example-1", "case": "typical", "covers": ["multi-age-table"], "oracle": "contract-example-1",
     "input": B(T(ORN1_SUT, ORN1), "0.04", "1000", 0, 6),
     "expected": SONUC(ORN1_SONUC, EK(ORN1, [
         ["1000", "100", "3.288080", "0.873535"], ["900", "180", "2.644003", "0.898308"],
         ["720", "180", "2.137204", "0.917800"], ["540", "216", "1.576923", "0.939349"],
         ["324", "324", "1.000000", "0.961538"]]))},
    {"id": "single-row-table", "case": "typical", "covers": ["single-row-table"], "oracle": "single-row-table",
     "input": B(T(YQ, [["99", "1"]]), "0.03", "1", 0, 6),
     "expected": SONUC(YQ_SONUC, [["99", "1", "1", "1", "1.000000", "0.970874"]])},
    # sınırlar
    {"id": "age-zero-start", "case": "boundary", "covers": ["age-range", "decimals-range", "factor-decimals-range"],
     "oracle": "age-zero-start", "input": B(T(YQ, SIFIR), "0.03", "100", 8, 10),
     "expected": SONUC(YQ_SONUC, EK(SIFIR, [
         ["100.00000000", "1.00000000", "2.8756715996", "0.9162425748"],
         ["99.00000000", "1.98000000", "1.9514563107", "0.9431614667"],
         ["97.02000000", "97.02000000", "1.0000000000", "0.9708737864"]]))},
    {"id": "age-130-end", "case": "boundary", "covers": ["age-range", "half-up-tie"], "oracle": "age-130-end",
     "input": B(T(["x", "q"], ORN2), "0.1", "1000", 2, 4, yas="x", q="q", lx="l", dx="d", an="a", sig="A"),
     "expected": SONUC(["x", "q", "l", "d", "a", "A"], EK(ORN2, [
         ["1000.00", "0.10", "2.6114", "0.7626"], ["999.90", "149.99", "1.7727", "0.8388"],
         ["849.92", "849.92", "1.0000", "0.9091"]]))},
    {"id": "age-131", "case": "invalid", "covers": ["age-range"], "oracle": "sozlesme",
     "input": B(T(YQ, [["129", "0.1"], ["130", "0.2"], ["131", "1"]]))},
    {"id": "age-minus-one", "case": "invalid", "covers": ["age-range"], "oracle": "sozlesme",
     "input": B(T(YQ, [["-1", "0.1"], ["0", "1"]]))},
    {"id": "max-rows", "case": "boundary", "covers": ["age-range", "max-rows", "qx-range"], "oracle": "max-rows",
     "input": B(T(YQ, UZUN), "0.5", "1000", 0, 4), "expected": SONUC(YQ_SONUC, EK(UZUN, UZUN_EK))},
    {"id": "rows-132", "case": "invalid", "covers": ["max-rows"], "oracle": "sozlesme",
     "input": B(T(YQ, [[str(x), "0"] for x in range(131)] + [["131", "1"]]), "0.5", "1000", 0, 4)},
    {"id": "interest-one-ties", "case": "boundary",
     "covers": ["decimals-range", "factor-decimals-range", "half-up-tie", "interest-range", "radix-digits"],
     "oracle": "interest-one-ties", "input": B(T(YQ, BAGLI), "1", "1", 0, 1),
     "expected": SONUC(YQ_SONUC, EK(BAGLI, [["1", "1", "1.3", "0.4"], ["1", "1", "1.0", "0.5"]]))},
    {"id": "interest-min", "case": "boundary", "covers": ["interest-range", "near-tie"], "oracle": "interest-min",
     "input": B(T(YQ, KUCUK), "0.00000001", "1000", 1, 8),
     "expected": SONUC(YQ_SONUC, EK(KUCUK, [["1000.0", "500.0", "1.50000000", "0.99999999"],
                                            ["500.0", "500.0", "1.00000000", "0.99999999"]]))},
    {"id": "interest-zero", "case": "invalid", "covers": ["interest-range"], "oracle": "sozlesme",
     "input": B(T(YQ, TEMEL), "0")},
    {"id": "interest-over-one", "case": "invalid", "covers": ["interest-range"], "oracle": "sozlesme",
     "input": B(T(YQ, TEMEL), "1.00000001")},
    {"id": "interest-json-number", "case": "invalid", "covers": ["interest-range"], "oracle": "sozlesme",
     "input": B(T(YQ, TEMEL), 0.04)},
    {"id": "radix-max-digits", "case": "boundary", "covers": ["decimals-range", "qx-fraction-digits", "radix-digits"],
     "oracle": "radix-max-digits", "input": B(T(YQ, BUYUK), "0.1", R31, 8, 4),
     "expected": SONUC(YQ_SONUC, EK(BUYUK, [
         [R31 + ".00000000", "37037034" + "0" * 23 + ".00000000", "1.7969", "0.8366"],
         ["262962966" + "0" * 23 + ".00000000", "262962966" + "0" * 23 + ".00000000", "1.0000", "0.9091"]]))},
    {"id": "radix-33-digits", "case": "invalid", "covers": ["radix-digits"], "oracle": "sozlesme",
     "input": B(T(YQ, TEMEL), radix="3" + "0" * 32)},
    {"id": "radix-zero", "case": "invalid", "covers": ["radix-digits"], "oracle": "sozlesme",
     "input": B(T(YQ, TEMEL), radix="0")},
    {"id": "radix-json-number", "case": "invalid", "covers": ["radix-digits"], "oracle": "sozlesme",
     "input": B(T(YQ, TEMEL), radix=1000)},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(YQ, TEMEL), ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(YQ, TEMEL), ondalik=-1)},
    {"id": "factor-decimals-zero", "case": "invalid", "covers": ["factor-decimals-range"], "oracle": "sozlesme",
     "input": B(T(YQ, TEMEL), faktor=0)},
    {"id": "factor-decimals-eleven", "case": "invalid", "covers": ["factor-decimals-range"], "oracle": "sozlesme",
     "input": B(T(YQ, TEMEL), faktor=11)},
    {"id": "qx-over-one", "case": "invalid", "covers": ["qx-range"], "oracle": "sozlesme",
     "input": B(T(YQ, [["30", "1.00000001"], ["31", "1"]]))},
    {"id": "qx-negative", "case": "invalid", "covers": ["qx-range"], "oracle": "sozlesme",
     "input": B(T(YQ, [["30", "-0.00000001"], ["31", "1"]]))},
    {"id": "qx-nine-fraction", "case": "invalid", "covers": ["qx-fraction-digits"], "oracle": "sozlesme",
     "input": B(T(YQ, [["30", "0.123456789"], ["31", "1"]]))},
    {"id": "closure-not-one", "case": "invalid", "covers": ["table-closure"], "oracle": "sozlesme",
     "input": B(T(YQ, [["30", "0.1"], ["31", "0.99999999"]]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(ORN1_SUT, []), "0.04", "1000", 0, 6), "expected": SONUC(ORN1_SONUC, [])},
    {"id": "no-rows-interest-zero", "case": "invalid", "covers": ["interest-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(ORN1_SUT, []), "0")},
    # uçlar
    {"id": "intermediate-q-one", "case": "edge", "covers": ["intermediate-q-one", "qx-range"],
     "oracle": "intermediate-q-one", "input": B(T(YQ, ARA), "0.25", "1000", 1, 3),
     "expected": SONUC(YQ_SONUC, EK(ARA, [
         ["1000.0", "200.0", "1.640", "0.672"], ["800.0", "800.0", "1.000", "0.800"],
         ["0.0", "0.0", "1.560", "0.688"], ["0.0", "0.0", "1.000", "0.800"]]))},
    {"id": "negative-zero-qx", "case": "edge", "covers": ["negative-zero-qx"], "oracle": "negative-zero-qx",
     "input": B(T(YQ, EKSI), "0.5", "7", 2, 4),
     "expected": SONUC(YQ_SONUC, EK(EKSI, [["7.00", "0.00", "2.1111", "0.2963"], ["7.00", "0.00", "1.6667", "0.4444"],
                                           ["7.00", "7.00", "1.0000", "0.6667"]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "table-closure"],
     "oracle": "equal-decimal-forms", "input": B(T(YQ, BICIM), "0.50", "1000", 0, 2),
     "expected": SONUC(YQ_SONUC, EK(BICIM, [["1000", "500", "1.33", "0.56"], ["500", "500", "1.00", "0.67"]]))},
    {"id": "name-exact-match", "case": "edge", "covers": ["name-exact-match"], "oracle": "name-exact-match",
     "input": B(T([" ", "qx", "QX"], AD_T), "0.2", "500", 1, 5, yas=" ", q="QX", lx="LX", dx="lx", an="a x",
                sig="A"),
     "expected": SONUC([" ", "qx", "QX", "LX", "lx", "a x", "A"], EK(AD_T, [
         ["500.0", "150.0", "1.77778", "0.70370"], ["350.0", "210.0", "1.33333", "0.77778"],
         ["140.0", "140.0", "1.00000", "0.83333"]]))},
    {"id": "qx-name-case", "case": "invalid", "covers": ["name-exact-match"], "oracle": "sozlesme",
     "input": B(T(YQ, TEMEL), q="QX")},
    # önkoşullar ve şema
    {"id": "age-gap", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(YQ, [["30", "0.1"], ["32", "1"]]))},
    {"id": "age-repeat", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(YQ, [["30", "0.1"], ["30", "0.2"], ["31", "1"]]))},
    {"id": "age-leading-zero", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(YQ, [["030", "0.1"], ["31", "1"]]))},
    {"id": "new-column-exists", "case": "invalid", "oracle": "sozlesme", "input": B(T(YQ, TEMEL), lx="qx")},
    {"id": "age-equals-qx-column", "case": "invalid", "oracle": "sozlesme", "input": B(T(YQ, TEMEL), yas="qx")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**B(T(YQ, TEMEL)), "term": 10}},
    {"id": "null-field", "case": "invalid", "oracle": "sozlesme", "input": {**B(T(YQ, TEMEL)), "radix": None}},
]
