from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "rfm-score"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute per-customer recency in days, frequency and exact monetary total from order rows, score each "
            "against explicit threshold lists and return a new RFM table. Use it for customer value reports.")
GOVDE = (
    "Sipariş satırlarından müşteri başına yenilik (`recency_days`, gün), sıklık (`frequency`, satır sayısı) ve "
    "parasal değeri (`monetary`, tutar toplamı) hesaplar; her birini girdideki eşik listesine göre 1'den başlayan "
    "puana çevirir ve sonucu yeni bir tablo olarak döndürür. Kaynak: doğrudan pazarlamadaki kamuya açık RFM "
    "(Recency, Frequency, Monetary) yönteminin genel tanımı; beşte birlik bölme yerine eşikler açıkça verilir.\n\n"
    "Girdi: `table`, `customer_column`, `date_column`, `amount_column`, `as_of`, `r_edges`, `f_edges`, `m_edges`, "
    "`decimals`; dokuzu da zorunludur, başka alan yoktur. Üç sütun adı tabloda bulunur ve birbirinden farklıdır "
    "(satır olmasa da). Ad eşleşmesi birebirdir (harf duyarlı, kırpma yok).\n\n"
    "- Müşteri hücresi boş ya da yalnız boşluk karakterlerinden (`str.isspace()`) oluşamaz; müşteriler birebir "
    "karşılaştırılır (`B` ile `b`, `A` ile ` A` ayrı müşteridir) ve çıkışa birebir yazılır.\n"
    "- Tarih hücresi ve `as_of`: `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` tam eşleşmesi ve proleptik Gregoryen takvimde "
    "`0001-01-01` ile `9999-12-31` arasında geçerli gün (4'e bölünen yıl artık; 100'e bölünüp 400'e bölünmeyen "
    "artık değil). Her tarih ≤ `as_of`; sonraki tek bir tarih bütün girdiyi geçersiz kılar.\n"
    "- Tutar hücresi ve eşik öğeleri ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç, baştaki "
    "sıfırlar geçerli). Tutar ≥ 0 (`-0` sıfırdır); boş ya da yalnız boşluklu tutar geçersizdir.\n"
    "- `r_edges`, `f_edges`, `m_edges`: 1–8 öğeli, sayısal değerce kesin artan metin dizileri; eksi ve kesirli "
    "eşik geçerlidir. `decimals`: 0–8 tam sayı, yalnız `monetary` yazımını etkiler.\n\n"
    "Hesap (kesin; kayan nokta yok): `recency_days` = `as_of` − en geç tarih (gün); `frequency` = satır sayısı "
    "(yinelenen satır iki alımdır); M = tutarların kesin toplamı; `monetary` = M'nin `decimals` basamağına "
    "`half_up` yuvarlanmış, tam `decimals` kesir basamağıyla yazımı (`decimals` 0'da nokta yok). "
    "`r_score` = 1 + (recency ≤ eşik sayısı); `f_score` = 1 + (frequency ≥ eşik sayısı); `m_score` = 1 + "
    "(kesin M ≥ eşik sayısı; yuvarlanmış değer değil). `rfm` = üç puan rakamının birleşimi. Yuvarlanmış "
    "`monetary`'nin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Çıkış: sütunlar `customer`, `recency_days`, `frequency`, `monetary`, `r_score`, `f_score`, `m_score`, `rfm`; "
    "her farklı müşteri bir satır; satırlar `customer` Unicode kod noktası sırasıyla artan. Girdi sütunları "
    "taşınmaz; adı geçmeyen sütunlar denetlenmez. Satırsız tablo: sekiz sütunlu satırsız sonuç. Kurala uymayan "
    "tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
_TARIH = {"type": "string", "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"}
_ESIK = {"type": "array", "minItems": 1, "maxItems": 8, "items": {"type": "string", "pattern": ONDALIK}}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "customer_column", "date_column", "amount_column", "as_of", "r_edges", "f_edges",
                 "m_edges", "decimals"],
    "description": "Sipariş tablosu, müşteri/tarih/tutar sütun adları, referans tarih, üç eşik listesi ve kesir "
                   "basamağı.",
    "properties": {
        "table": TABLO, "customer_column": SUTUN_ADI, "date_column": SUTUN_ADI, "amount_column": SUTUN_ADI,
        "as_of": _TARIH, "r_edges": _ESIK, "f_edges": _ESIK, "m_edges": _ESIK,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-customer", "single-customer"]
SINIRLAR = ["as-of-bound", "date-range", "decimals-range", "edge-equality", "edges-count", "fraction-digits-max",
            "integer-digits-max", "month-lengths", "no-rows", "strictly-increasing", "zero-amount"]
UCLAR = ["case-sensitive-customer", "codepoint-order", "decimal-forms", "duplicate-rows", "exact-vs-rounded-m",
         "fractional-r-edge", "half-up-tie", "leap-year-rule", "negative-edges", "output-name-collision",
         "unnamed-columns", "whitespace-customer"]
KAPSAM = {
    "multi-customer": "Birden çok müşteri, satırlar karışık sırada; her müşteri bir çıkış satırı.",
    "single-customer": "Tek müşterinin sırasız dört satırı; en geç tarih, satır sayısı ve kesin toplam.",
    "as-of-bound": "`as_of`'a eşit tarih geçerli (recency 0); bir gün sonrası INVALID_INPUT.",
    "date-range": "`0001-01-01` ve `9999-12-31` geçerli (en büyük recency 3652058); yıl `0000` ve 5 haneli yıl "
                  "INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; -1 ve 9 INVALID_INPUT.",
    "edge-equality": "Eşiğe eşit recency, frequency ve M eşiği geçmiş sayılır; bir gün, bir satır, 0.00000001 "
                     "geride kalan geçmemiş.",
    "edges-count": "1 ve 8 öğeli eşik listeleri geçerli (en büyük puan 9, `999`); 0 ve 9 öğe INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı tutar ve eşik geçerli; 9 kesir basamağı tutarda ya da eşikte "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı `monetary` geçerli (tek hücre ya da toplam); toplamla ya da yuvarlamayla "
                          "33 basamak INVALID_INPUT.",
    "month-lengths": "31, 30 ve 28 günlü ayların son günü ve artık 29 Şubat geçerli; 31 Nisan, artık olmayan yılda "
                     "29 Şubat INVALID_INPUT.",
    "no-rows": "Satırsız tablo: sekiz sütunlu satırsız sonuç; sütun adı, `as_of` ve eşikler yine denetlenir.",
    "strictly-increasing": "0.00000001 aralıklı eşikler geçerli; sayısal değerce eşit (`0`, `-0`) öğeler "
                           "INVALID_INPUT.",
    "zero-amount": "`0`, `-0`, `-0.0` tutar geçerli sıfırdır; `-0.00000001` ve yalnız boşluklu tutar INVALID_INPUT.",
    "case-sensitive-customer": "`B` ile `b`, `A` ile ` A` ve `A ` ayrı müşteridir; çıkışa birebir yazılır.",
    "codepoint-order": "Satırlar kod noktası sırasıyla: önek önce, büyük harf küçükten önce, U+FF21 < U+1F600.",
    "decimal-forms": "`0100`, `1.50000000`, `-0.0` tutarları ve `009`, `03`, `0101.5` eşikleri sayısal değerle.",
    "duplicate-rows": "Birebir aynı iki satır iki alımdır: sıklığa ve tutara iki kez katılır.",
    "exact-vs-rounded-m": "M puanı yuvarlanmamış toplamla: 99.995 `100.00` yazılır ama 100 eşiğini geçmez.",
    "fractional-r-edge": "Kesirli gün eşiği 7.5: recency 7 geçer, 8 geçmez; kesirli sıklık eşiği 1.5.",
    "half-up-tie": "`monetary` tam yarıda yukarı: 500.625 → 500.63, 999.5 → 1000, 0.5 → 1.",
    "leap-year-rule": "Gün sayımı artık yıl kuralıyla: 2024 ve 2000 artık, 1900 değil.",
    "negative-edges": "Eksi eşikler: recency ≥ 0 eksi r eşiğini hiç geçmez; sıfır tutar ve tek satır eksi F/M "
                      "eşiklerinin hepsini geçer.",
    "output-name-collision": "Girdi sütun adları `rfm`, `customer`, `monetary` olabilir; çıkış yine sabit "
                             "sekiz sütundur.",
    "unnamed-columns": "Adı geçmeyen sütunlardaki `abc`, boş hücreler denetlenmez ve çıkışa taşınmaz.",
    "whitespace-customer": "Başında boşluk olan müşteri geçerli ve ayrı; yalnız U+00A0'dan oluşan müşteri "
                           "INVALID_INPUT.",
}
ORNEK_GECERLI = "example-1"
ORNEK_GECERSIZ = "date-after-as-of"
OGRETI = ("Her müşteri için üç ölçü kesin hesaplanır: referans tarihten en geç alıma gün sayısı, satır sayısı ve "
          "tutarların kesin toplamı. Puan, ölçünün geçtiği eşik sayısının bir fazlasıdır; yenilikte küçük değer, "
          "sıklık ve parada büyük değer eşiği geçer ve eşiğe eşitlik geçmek sayılır. Para puanı yuvarlanmamış "
          "toplamla verilir; `decimals` yalnız yazımı belirler.")
KAYNAK = ("RFM yönteminin genel tanımı (doğrudan pazarlamada yaygın, kamuya açık): son alımın yakınlığı, alım "
          "sıklığı ve harcama tutarıyla puanlama; eşikler girdide açıkça verilir. Gün sayımı proleptik Gregoryen "
          "takvim (ISO 8601 takvim tarihi). Beklenen sonuçlar beceri koşusundan önce elle, gün-yıl sırası ve ay "
          "uzunlukları toplanarak hesaplandı; yalnız aritmetik denetimi için ayrı bir `datetime.date` gün farkı ve "
          "`fractions.Fraction` toplamıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. recency: `as_of`'un yıl içi gün sırası eksi tarihin yıl içi gün sırası (yıllar arası tam yılların
gün sayısı eklenerek; artık yıl 366). Puanlar: r = 1 + #(recency ≤ eşik), f = 1 + #(frequency ≥ eşik),
m = 1 + #(kesin M ≥ eşik). monetary: kesin toplam `decimals` basamağına yarımda yukarı.
Çıkış sütunları her vektörde customer, recency_days, frequency, monetary, r_score, f_score, m_score, rfm.
Satırlarda bu sırayla yazıldı.

Varsayımlar ve notlar (sözleşmenin açıkça söylemediği ya da vektöre dökülemeyen noktalar):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `decimals` için JSON `2.0` ya da `-0` gibi yazımlar geçersiz vektör olarak yazılmadı: vectors.json JCS ile
  yazıldığından `2.0` → `2`, `-0` → `0` olur ve girdi geçerli hâle gelir. Bu kurallar yalnız ham JSON
  çağrısında sınanabilir.
- Girdi JSON'undaki yinelenen anahtar standart §5.2'nin `INVALID_JSON` kuralıdır; vektör nesnesinde ifade
  edilemez.
- `str.isspace()` sonucunun Unicode sürümüne göre değiştiği karakterler (ör. U+180E) için vektör yazılmadı;
  sözleşme yalnız "paketin sabitlenmiş Python sürümü" der, sürümü adlandırmaz. Yalnız U+00A0 ve ASCII boşluk
  sınandı (sözleşmede adıyla geçen).
- Eşleşmemiş vekil (lone surrogate, ör. `\\ud800`) içeren müşteri değeri için sözleşme sessizdir; vektör yok.
- "Tam eşleşme" ifadesi sondaki satır sonunu da dışlar (`$` satır sonundan önce eşleşmez sayıldı):
  `"2026-03-31\\n"` INVALID_INPUT.

## example-1
Sözleşmenin Örnek 1'i. A: en geç 2026-03-20 → 31 − 20 = 11; f 3; M = 120.50 + 80 + 300.125 = 500.625 → 500.63
(tam yarı, yukarı); r 11 ≤ 30, ≤ 90 → 3; f 3 ≥ 2, < 4 → 2; m ≥ 100, ≥ 500 → 3 → 323.
B: 2026-01-01 → 2026-03-31: 31 + 28 + 30 = 89; f 1; M 99.995 → 100.00; r 89 > 30, ≤ 90 → 2; f 1; m kesin
99.995 < 100 → 1 → 211. C: iki birebir aynı satır iki alım; en geç 2026-03-31 = as_of → 0; f 4;
M = 250 + 250 + 10 + 0.5 = 510.5 → 510.50; 3, 3, 3 → 333. b: 2025-12-31 → 2026-03-31: 90 (eşit, dahil) → r 2;
f 1; M 0 → 0.00; m 1 → 211. Sıra A (41) < B (42) < C (43) < b (62).

## example-2
Sözleşmenin Örnek 2'si; `kanal` sütunu denetlenmez. x: 2024-02-28 → 2024-03-01 = 2 (29 Şubat arada); f 1;
M 999.5 → `decimals` 0, tam yarı → 1000; r 2 > 0 → 1; f 1 < 2 → 1; m kesin 999.5 < 1000 → 1 → 111.
y: en geç 2024-03-01 → 0; f 2; M = 600 + 400.4 = 1000.4 → 1000; r 0 ≤ 0 → 2; f 2 ≥ 2 → 2; m ≥ 1000 → 2 → 222.

## example-3
Sözleşmenin Örnek 3'ü: satırsız tablo → sekiz sütun, rows [].

## single-customer
K1 satırları: 2026-06-10 10.10, 2026-01-05 5, 2026-06-30 0.004, 2026-03-15 84.9; as_of 2026-07-15.
En geç 2026-06-30 → 1 (30 Haziran → 1 Temmuz) + 14 = 15. f 4. M = 10.10 + 5 + 0.004 + 84.9 = 100.004 → 100.00.
r_edges 14, 30, 60: 15 > 14, ≤ 30, ≤ 60 → 3. f_edges 2, 4, 8: 4 ≥ 2, ≥ 4, < 8 → 3.
m_edges 50, 100.004: ≥ 50, = 100.004 → 3. → 333.

## edge-equality
as_of 2026-01-31; r [10], f [3], m [100], decimals 2.
r10: 2026-01-21 → 10 (eşit) → r 2; f 1; M 1 → 1.00, m 1 → 211. r11: 2026-01-20 → 11 → r 1 → 111.
f3: üç satır 2026-01-31, tutar 0 → recency 0, r 2; f 3 (eşit) → 2; M 0 → 0.00, m 1 → 221.
f2: iki satır → f 1 → 211. m100: 2026-01-01 → 30 → r 1; M 100 (eşit) → 100.00, m 2 → 112.
m99: 2026-01-01; M 99.99999999 → 100.00 yazılır, kesin < 100 → m 1 → 111.
Sıra: f2 < f3 < m100 < m99 ('1' 31 < '9' 39) < r10 < r11.

## fractional-r-edge
as_of 2026-02-01; r [7.5], f [1.5], m [0.00000001], decimals 8.
a: 2026-01-25 → 6 + 1 = 7 ≤ 7.5 → r 2; f 1 < 1.5 → 1; M 0.00000001 (eşit) → m 2; monetary 0.00000001 → 212.
b: iki satır 2026-01-24, tutar 0 → 8 > 7.5 → r 1; f 2 ≥ 1.5 → 2; M 0 → 0.00000000, m 1 → 121.

## negative-edges
as_of 2026-05-05; r [-1], f [-3, 0], m [-5, -0.5, 0], decimals 0.
N: 2026-05-05, tutar `-0` → recency 0 > -1 → r 1; f 1 ≥ -3, ≥ 0 → 3; M 0 ≥ -5, -0.5, 0 → 4; monetary 0 → 134.
P: 2026-05-04, 0.5 → recency 1 → r 1; f 3; M 0.5 → m 4; monetary 0.5 tam yarı → 1 → 134.

## edges-count-max
as_of 2026-03-09; r [0..7], f [1..8], m [1..8] (8 öğe), decimals 0.
Z: 8 satır 2026-03-09, her biri 1 → recency 0 ≤ 8 eşiğin hepsi → 9; f 8 ≥ 8 eşik → 9; M 8 → 9; 8 → 999.
Y: 2026-03-01 → 8 > 7 → r 1; f 1 ≥ 1 → 2; M 0.99999999 < 1 → m 1; monetary 1 (yukarı) → 121.

## date-range-max
as_of 9999-12-31; r [3652057, 3652058], f [2], m [1], decimals 1.
0001-01-01 → 9999-12-31: 9998 tam yıl (0001–9998) + 364 gün. 9998 yılda artık yıl: ⌊9998/4⌋ − ⌊9998/100⌋ +
⌊9998/400⌋ = 2499 − 99 + 24 = 2424 → 9998 × 365 + 2424 = 3649270 + 2424 = 3651694; + 364 = 3652058.
eski: 3652058 > 3652057, ≤ 3652058 → r 2; f 1; M 1 → 1.0, m 2 → 212.
yeni: 9999-12-31 → 0 → r 3; M 0 → 0.0, m 1 → 311.

## date-min
as_of 0001-01-01, A 0001-01-01 tutar 5; r [0], f [1], m [5], decimals 0 → 0, 1, 5; 2, 2, 2 → 222.

## month-lengths
as_of 2026-12-31 (gün sırası 365); r [245, 306], f [1], m [1], decimals 0, her tutar 1 → f 2, m 2.
aralik31: 0 → r 3 → 322. ocak31: 365 − 31 = 334 → r 1 → 122. nisan30: 365 − (31+28+31+30 = 120) = 245 → r 3 →
322. subat28: 365 − 59 = 306 → r 2 → 222. artik2024: 2024-02-29 (gün sırası 60/366) → 306 + 365 (2025) + 365 =
1036 → r 1 → 122. artik2000: 2000-02-29 → 306 + (2001–2025: 25 × 365 + 6 artık = 9131) + 365 = 9802 → r 1 → 122.
Sıra: aralik31 < artik2000 < artik2024 < nisan30 < ocak31 < subat28.

## leap-century
as_of 2000-03-01; r [1, 2], f [1], m [1], decimals 0, tutar 1 → f 2, m 2.
c29: 2000-02-29 → 1 → r 3 → 322. c2000: 2000-02-28 → 2 (2000 artık) → r 2 → 222.
c1900: 1900-02-28 → 2000-02-28: 100 × 365 + 24 (1904…1996 arasındaki 29 Şubatlar; 1900 artık değil) = 36524;
+ 2 = 36526 → r 1 → 122. Sıra c1900 < c2000 < c29.

## leap-1900
as_of 1900-03-01; r [0, 1], f [2], m [2], decimals 1.
x: 1900-02-28 → 1 (1900 artık değil) → r 2; f 1; M 1.5 → 1.5, m 1 → 211.
y: 1900-01-31 → 28 (31 Ocak → 28 Şubat) + 1 = 29 → r 1; M 2 → 2.0, m 2 → 112.

## decimal-forms
D: 2026-09-01 `0100`, 2026-09-01 `1.50000000`, 2026-08-31 `-0.0`; as_of 2026-09-10 → 9.
r [009, 010] = 9, 10: 9 ≤ 9, ≤ 10 → 3. f [03]: 3 ≥ 3 → 2. M = 100 + 1.5 + 0 = 101.5;
m [0101.5, 101.50000001]: ≥ 101.5, < 101.50000001 → 2. decimals 3 → 101.500 → 322.

## integer-digits-max
N = 32 dokuz. as_of 2026-01-01, tarihler 2026-01-01 → recency 0, r [0] → 2; f [2]; m [N.1]; decimals 0.
K: tek satır N → monetary N (32 basamak); f 1; kesin N < N.1 → m 1 → 211.
L: 5·10^31 + 49999999999999999999999999999999.4 = N.4 → monetary N (0.4 < 0.5); f 2; N.4 ≥ N.1 → m 2 → 222.

## codepoint-order
as_of 2026-05-01, bütün tarihler 2026-05-01, tutar 1; r [0], f [2], m [1], decimals 0.
A iki satır: 0, 2, 2; 2, 2, 2 → 222. Diğerleri tek satır: 0, 1, 1; 2, 1, 2 → 212.
Sıra (kod noktası): ` A` (20) < `A` (41) < `A ` (41 20) < `AB` (41 42) < `B` (42) < `a` (61) < `Ç` (C7) <
`Ａ` (FF21) < `😀` (1F600). UTF-16 birim sırası olsaydı 😀 (D83D) Ａ'dan önce gelirdi.

## unnamed-columns
Sütunlar rfm, customer, monetary, not; customer_column `rfm`, date_column `customer`, amount_column
`monetary`. k: 2026-02-10 3.333, 2026-02-01 1.111 (not: `abc`, boş). as_of 2026-02-10 → 0; r [0, 5] → 3;
f [2] → 2; M 4.444 → 4.44; m [4.444, 4.4441]: = 4.444, < 4.4441 → 2 → 322.

## Geçersiz girdiler (sözleşme)
Her biri INVALID_INPUT, çıkış 2: tarih as_of'tan bir gün sonra; `as_of` sonunda satır sonu; 1900-02-29;
2026-04-31; satırsız tabloda as_of 2100-02-29; yıl 0000; 5 haneli yıl; tutar -0.00000001, 0.000000001, " ";
müşteri U+00A0; f_edges [0, -0]; 9 öğeli ve boş eşik listesi; 9 kesir basamaklı eşik; decimals 9 ve -1;
toplam N + 1 = 10^32 (33 basamak); N.5 → yuvarlamayla 10^32; amount_column = date_column; fazla alan; eksik
`as_of`; satırsız tabloda tabloda olmayan date_column.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C3 = ["musteri", "tarih", "tutar"]
O8 = ["customer", "recency_days", "frequency", "monetary", "r_score", "f_score", "m_score", "rfm"]


def B(satirlar, as_of, r, f, m, d, sutunlar=C3, cc="musteri", dc="tarih", ac="tutar"):
    return {"table": T(sutunlar, satirlar), "customer_column": cc, "date_column": dc, "amount_column": ac,
            "as_of": as_of, "r_edges": r, "f_edges": f, "m_edges": m, "decimals": d}


SONUC = lambda satirlar: {"table": T(O8, satirlar)}  # noqa: E731
N = "9" * 32
SIFIR = B([["A", "2026-03-01", "1"]], "2026-03-31", ["30"], ["2"], ["100"], 2)
ORN1 = [["A", "2026-03-01", "120.50"], ["B", "2026-01-01", "99.995"], ["C", "2026-03-31", "250"],
        ["A", "2026-03-20", "80"], ["b", "2025-12-31", "0"], ["C", "2026-03-31", "250"],
        ["A", "2026-01-15", "300.125"], ["C", "2026-02-28", "10"], ["C", "2025-11-30", "0.5"]]
ORN2 = [["x", "2024-02-28", "999.5", ""], ["y", "2024-03-01", "600", "web"], ["y", "2024-02-29", "400.4", "app"]]
ORN2_B = lambda satirlar: B(satirlar, "2024-03-01", ["0"], ["2"], ["1000"], 0,  # noqa: E731
                            ["id", "d", "amt", "kanal"], "id", "d", "amt")
BOS = lambda **k: {**B([], "2026-03-31", ["30"], ["2"], ["100"], 2), **k}  # noqa: E731
TEK = lambda **k: {**SIFIR, **k}  # noqa: E731
TEKT = lambda satir: TEK(table=T(C3, [satir]))  # noqa: E731
KOD = [["😀", "2026-05-01", "1"], ["a", "2026-05-01", "1"], ["A", "2026-05-01", "1"], ["Ａ", "2026-05-01", "1"],
       ["AB", "2026-05-01", "1"], [" A", "2026-05-01", "1"], ["Ç", "2026-05-01", "1"], ["B", "2026-05-01", "1"],
       ["A ", "2026-05-01", "1"], ["A", "2026-05-01", "1"]]
AY = [["ocak31", "2026-01-31", "1"], ["nisan30", "2026-04-30", "1"], ["subat28", "2026-02-28", "1"],
      ["artik2024", "2024-02-29", "1"], ["artik2000", "2000-02-29", "1"], ["aralik31", "2026-12-31", "1"]]
SEKIZ = [str(i) for i in range(8)]
SEKIZ1 = [str(i) for i in range(1, 9)]
VEKTORLER = [
    {"id": "example-1", "case": "typical", "oracle": "example-1",
     "covers": ["as-of-bound", "case-sensitive-customer", "duplicate-rows", "edge-equality", "exact-vs-rounded-m",
                "half-up-tie", "multi-customer", "zero-amount"],
     "input": B(ORN1, "2026-03-31", ["30", "90"], ["2", "4"], ["100", "500"], 2),
     "expected": SONUC([["A", "11", "3", "500.63", "3", "2", "3", "323"],
                        ["B", "89", "1", "100.00", "2", "1", "1", "211"],
                        ["C", "0", "4", "510.50", "3", "3", "3", "333"],
                        ["b", "90", "1", "0.00", "2", "1", "1", "211"]])},
    {"id": "example-2", "case": "typical", "oracle": "example-2",
     "covers": ["decimals-range", "edges-count", "exact-vs-rounded-m", "half-up-tie", "leap-year-rule",
                "multi-customer", "unnamed-columns"],
     "input": ORN2_B(ORN2),
     "expected": SONUC([["x", "2", "1", "1000", "1", "1", "1", "111"],
                        ["y", "0", "2", "1000", "2", "2", "2", "222"]])},
    {"id": "single-customer", "case": "typical", "oracle": "single-customer",
     "covers": ["edge-equality", "single-customer"],
     "input": B([["K1", "2026-06-10", "10.10"], ["K1", "2026-01-05", "5"], ["K1", "2026-06-30", "0.004"],
                 ["K1", "2026-03-15", "84.9"]], "2026-07-15", ["14", "30", "60"], ["2", "4", "8"],
                ["50", "100.004"], 2),
     "expected": SONUC([["K1", "15", "4", "100.00", "3", "3", "3", "333"]])},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "example-3",
     "input": BOS(), "expected": SONUC([])},
    {"id": "edge-equality", "case": "boundary", "covers": ["edge-equality", "exact-vs-rounded-m"],
     "oracle": "edge-equality",
     "input": B([["r11", "2026-01-20", "1"], ["f3", "2026-01-31", "0"], ["m99", "2026-01-01", "99.99999999"],
                 ["f2", "2026-01-31", "0"], ["f3", "2026-01-31", "0"], ["r10", "2026-01-21", "1"],
                 ["m100", "2026-01-01", "100"], ["f3", "2026-01-31", "0"], ["f2", "2026-01-31", "0"]],
                "2026-01-31", ["10"], ["3"], ["100"], 2),
     "expected": SONUC([["f2", "0", "2", "0.00", "2", "1", "1", "211"],
                        ["f3", "0", "3", "0.00", "2", "2", "1", "221"],
                        ["m100", "30", "1", "100.00", "1", "1", "2", "112"],
                        ["m99", "30", "1", "100.00", "1", "1", "1", "111"],
                        ["r10", "10", "1", "1.00", "2", "1", "1", "211"],
                        ["r11", "11", "1", "1.00", "1", "1", "1", "111"]])},
    {"id": "edges-count-max", "case": "boundary", "covers": ["edges-count"], "oracle": "edges-count-max",
     "input": B([["Z", "2026-03-09", "1"]] * 4 + [["Y", "2026-03-01", "0.99999999"]] + [["Z", "2026-03-09", "1"]] * 4,
                "2026-03-09", SEKIZ, SEKIZ1, SEKIZ1, 0),
     "expected": SONUC([["Y", "8", "1", "1", "1", "2", "1", "121"],
                        ["Z", "0", "8", "8", "9", "9", "9", "999"]])},
    {"id": "date-range-max", "case": "boundary", "covers": ["date-range", "decimals-range"],
     "oracle": "date-range-max",
     "input": B([["yeni", "9999-12-31", "0"], ["eski", "0001-01-01", "1"]], "9999-12-31",
                ["3652057", "3652058"], ["2"], ["1"], 1),
     "expected": SONUC([["eski", "3652058", "1", "1.0", "2", "1", "2", "212"],
                        ["yeni", "0", "1", "0.0", "3", "1", "1", "311"]])},
    {"id": "date-min", "case": "boundary", "covers": ["date-range"], "oracle": "date-min",
     "input": B([["A", "0001-01-01", "5"]], "0001-01-01", ["0"], ["1"], ["5"], 0),
     "expected": SONUC([["A", "0", "1", "5", "2", "2", "2", "222"]])},
    {"id": "month-lengths", "case": "boundary", "covers": ["leap-year-rule", "month-lengths"],
     "oracle": "month-lengths",
     "input": B(AY, "2026-12-31", ["245", "306"], ["1"], ["1"], 0),
     "expected": SONUC([["aralik31", "0", "1", "1", "3", "2", "2", "322"],
                        ["artik2000", "9802", "1", "1", "1", "2", "2", "122"],
                        ["artik2024", "1036", "1", "1", "1", "2", "2", "122"],
                        ["nisan30", "245", "1", "1", "3", "2", "2", "322"],
                        ["ocak31", "334", "1", "1", "1", "2", "2", "122"],
                        ["subat28", "306", "1", "1", "2", "2", "2", "222"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["exact-vs-rounded-m", "integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": B([["L", "2026-01-01", "5" + "0" * 31], ["K", "2026-01-01", N],
                 ["L", "2026-01-01", "4" + "9" * 31 + ".4"]], "2026-01-01", ["0"], ["2"], [N + ".1"], 0),
     "expected": SONUC([["K", "0", "1", N, "2", "1", "1", "211"],
                        ["L", "0", "2", N, "2", "2", "2", "222"]])},
    # uçlar
    {"id": "fractional-r-edge", "case": "edge",
     "covers": ["decimals-range", "edge-equality", "fraction-digits-max", "fractional-r-edge"],
     "oracle": "fractional-r-edge",
     "input": B([["b", "2026-01-24", "0"], ["a", "2026-01-25", "0.00000001"], ["b", "2026-01-24", "0"]],
                "2026-02-01", ["7.5"], ["1.5"], ["0.00000001"], 8),
     "expected": SONUC([["a", "7", "1", "0.00000001", "2", "1", "2", "212"],
                        ["b", "8", "2", "0.00000000", "1", "2", "1", "121"]])},
    {"id": "negative-edges", "case": "edge", "covers": ["half-up-tie", "negative-edges", "zero-amount"],
     "oracle": "negative-edges",
     "input": B([["P", "2026-05-04", "0.5"], ["N", "2026-05-05", "-0"]], "2026-05-05", ["-1"], ["-3", "0"],
                ["-5", "-0.5", "0"], 0),
     "expected": SONUC([["N", "0", "1", "0", "1", "3", "4", "134"],
                        ["P", "1", "1", "1", "1", "3", "4", "134"]])},
    {"id": "leap-century", "case": "edge", "covers": ["leap-year-rule", "month-lengths"], "oracle": "leap-century",
     "input": B([["c29", "2000-02-29", "1"], ["c1900", "1900-02-28", "1"], ["c2000", "2000-02-28", "1"]],
                "2000-03-01", ["1", "2"], ["1"], ["1"], 0),
     "expected": SONUC([["c1900", "36526", "1", "1", "1", "2", "2", "122"],
                        ["c2000", "2", "1", "1", "2", "2", "2", "222"],
                        ["c29", "1", "1", "1", "3", "2", "2", "322"]])},
    {"id": "leap-1900", "case": "edge", "covers": ["leap-year-rule"], "oracle": "leap-1900",
     "input": B([["y", "1900-01-31", "2"], ["x", "1900-02-28", "1.5"]], "1900-03-01", ["0", "1"], ["2"], ["2"], 1),
     "expected": SONUC([["x", "1", "1", "1.5", "2", "1", "1", "211"],
                        ["y", "29", "1", "2.0", "1", "1", "2", "112"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "strictly-increasing", "zero-amount"],
     "oracle": "decimal-forms",
     "input": B([["D", "2026-09-01", "0100"], ["D", "2026-08-31", "-0.0"], ["D", "2026-09-01", "1.50000000"]],
                "2026-09-10", ["009", "010"], ["03"], ["0101.5", "101.50000001"], 3),
     "expected": SONUC([["D", "9", "3", "101.500", "3", "2", "2", "322"]])},
    {"id": "codepoint-order", "case": "edge",
     "covers": ["case-sensitive-customer", "codepoint-order", "whitespace-customer"], "oracle": "codepoint-order",
     "input": B(KOD, "2026-05-01", ["0"], ["2"], ["1"], 0),
     "expected": SONUC([[" A", "0", "1", "1", "2", "1", "2", "212"],
                        ["A", "0", "2", "2", "2", "2", "2", "222"],
                        ["A ", "0", "1", "1", "2", "1", "2", "212"],
                        ["AB", "0", "1", "1", "2", "1", "2", "212"],
                        ["B", "0", "1", "1", "2", "1", "2", "212"],
                        ["a", "0", "1", "1", "2", "1", "2", "212"],
                        ["Ç", "0", "1", "1", "2", "1", "2", "212"],
                        ["Ａ", "0", "1", "1", "2", "1", "2", "212"],
                        ["😀", "0", "1", "1", "2", "1", "2", "212"]])},
    {"id": "unnamed-columns", "case": "edge", "covers": ["output-name-collision", "unnamed-columns"],
     "oracle": "unnamed-columns",
     "input": B([["k", "2026-02-10", "3.333", "abc"], ["k", "2026-02-01", "1.111", ""]], "2026-02-10",
                ["0", "5"], ["2"], ["4.444", "4.4441"], 2, ["rfm", "customer", "monetary", "not"],
                "rfm", "customer", "monetary"),
     "expected": SONUC([["k", "0", "2", "4.44", "3", "2", "2", "322"]])},
    # geçersiz girdiler
    {"id": "date-after-as-of", "case": "invalid", "covers": ["as-of-bound"], "oracle": "sozlesme",
     "input": ORN2_B([ORN2[0], ["y", "2024-03-02", "600", "web"], ORN2[2]])},
    {"id": "as-of-trailing-newline", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": BOS(as_of="2026-03-31\n")},
    {"id": "date-1900-02-29", "case": "invalid", "covers": ["leap-year-rule", "month-lengths"],
     "oracle": "sozlesme", "input": TEK(table=T(C3, [["A", "1900-02-29", "1"]]), as_of="1900-03-01")},
    {"id": "date-april-31", "case": "invalid", "covers": ["month-lengths"], "oracle": "sozlesme",
     "input": TEK(table=T(C3, [["A", "2026-04-31", "1"]]), as_of="2026-05-31")},
    {"id": "as-of-2100-02-29", "case": "invalid", "covers": ["leap-year-rule", "no-rows"], "oracle": "sozlesme",
     "input": BOS(as_of="2100-02-29")},
    {"id": "date-year-zero", "case": "invalid", "covers": ["date-range"], "oracle": "sozlesme",
     "input": TEK(table=T(C3, [["A", "0000-12-31", "1"]]), as_of="0001-01-01")},
    {"id": "as-of-five-digit-year", "case": "invalid", "covers": ["date-range"], "oracle": "sozlesme",
     "input": TEK(table=T(C3, [["A", "9999-12-31", "1"]]), as_of="10000-01-01")},
    {"id": "amount-negative-tiny", "case": "invalid", "covers": ["zero-amount"], "oracle": "sozlesme",
     "input": TEKT(["A", "2026-03-01", "-0.00000001"])},
    {"id": "amount-nine-fraction", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": TEKT(["A", "2026-03-01", "0.000000001"])},
    {"id": "amount-blank", "case": "invalid", "covers": ["zero-amount"], "oracle": "sozlesme",
     "input": TEKT(["A", "2026-03-01", " "])},
    {"id": "customer-nbsp", "case": "invalid", "covers": ["whitespace-customer"], "oracle": "sozlesme",
     "input": TEK(table=T(C3, [["A", "2026-03-01", "1"], ["\u00a0", "2026-03-01", "1"]]))},
    {"id": "edges-equal-zero", "case": "invalid", "covers": ["strictly-increasing"], "oracle": "sozlesme",
     "input": TEK(f_edges=["0", "-0"])},
    {"id": "edges-nine", "case": "invalid", "covers": ["edges-count"], "oracle": "sozlesme",
     "input": TEK(r_edges=[str(i) for i in range(9)])},
    {"id": "edges-empty", "case": "invalid", "covers": ["edges-count"], "oracle": "sozlesme",
     "input": TEK(m_edges=[])},
    {"id": "edge-nine-fraction", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": TEK(m_edges=["0.000000001"])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TEK(decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TEK(decimals=-1)},
    {"id": "sum-33-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": TEK(table=T(C3, [["K", "2026-03-01", N], ["K", "2026-03-02", "1"]]))},
    {"id": "rounding-33-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": TEK(table=T(C3, [["K", "2026-03-01", N + ".5"]]), decimals=0)},
    {"id": "same-column", "case": "invalid", "oracle": "sozlesme", "input": TEK(amount_column="tarih")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**SIFIR, "weights": ["1", "1", "1"]}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in SIFIR.items() if k != "as_of"}},
    {"id": "no-rows-missing-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": BOS(date_column="date")},
]
