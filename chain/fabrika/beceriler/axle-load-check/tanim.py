from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "axle-load-check"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute gross weight and per-axle load of each wagon row exactly, compare it with a user-given line "
            "class limit and append gross, axle load, margin and status columns. Use it for axle load checks.")
GOVDE = (
    "Her satırda (bir vagon) dara ve yükten brüt ağırlığı, bunu dingil sayısına bölerek dingil yükünü hesaplar, "
    "verilen hat sınıfı sınırıyla karşılaştırır ve dört yeni sütunu en sona ekler. Kaynak: genel statik tanım; "
    "brüt = dara + yük, yükün bütün dingillere eşit dağıldığı varsayımıyla dingil yükü = brüt / dingil sayısı. Hat "
    "sınıfı sınırları hiçbir standarttan ya da işletme yönetmeliğinden alınmaz, kodda sabit değildir; istekte "
    "kullanıcı verir. Birim ton kabul edilir; birim dönüşümü yoktur.\n\n"
    "Girdi: `table`, `id_column`, `tare_column`, `load_column`, `axles_column`, `gross_column`, "
    "`axle_load_column`, `margin_column`, `status_column`, `decimals` (0–8 JSON tam sayısı) ve şu iki sınır "
    "biçiminden tam olarak biri: `limits` ile `class_column` birlikte (`limits`: 1–10 öğe, her öğe yalnız `class` "
    "ve `max_axle_t` anahtarlı) ya da tek başına `max_axle_t`; başka alan yoktur. `class_column` `limits` "
    "olmadan, `limits` `class_column` olmadan, iki biçim birlikte ya da hiçbiri verilirse girdi geçersizdir.\n\n"
    "- Sütun adları birebir dizgi eşitliğiyle eşleşir (harf duyarlı, kırpma yok); yalnız boşluktan oluşan ad "
    "birebir kullanılır. Adı geçen girdi sütunları tabloda vardır ve birbirinden farklıdır; dört yeni sütun "
    "tabloda yoktur ve birbirinden farklıdır. Adı geçmeyen sütunlar denetlenmez, aynen korunur.\n"
    "- Kimlik hücresi boş ya da yalnız boşluktan (`str.strip()` sonrası boş) olamaz; yinelenen kimlik serbesttir, "
    "her satır bağımsız hesaplanır.\n"
    "- Dara ondalık metin ve > 0; yük ondalık metin ve ≥ 0. Ondalık metin deseni "
    "`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).\n"
    "- Dingil sayısı `^[1-9][0-9]*$` desenine uyan ve 1 ≤ n ≤ 12 olan tam sayı metnidir.\n"
    "- `class` boş olmayan, yalnız boşluktan oluşmayan metindir; sınıf adları birebir farklıdır (`C` ile `c` "
    "ayrı sınıftır). Her `max_axle_t` (öğede ya da tek) ondalık metin ve > 0. Sınırlar ve `decimals` satır olmasa "
    "da doğrulanır.\n"
    "- Sınıf hücresi `limits` içindeki bir `class` değerine birebir eşit olmalıdır; eşleşmeyen sınıf (boş hücre "
    "dahil) bütün girdiyi geçersiz yapar. Tek sınır biçiminde tablodaki sınıf benzeri sütunlar denetlenmez.\n\n"
    "Hesap (kesin kesir; kayan nokta yok): brüt = dara + yük; dingil yükü = brüt / dingil sayısı; kalan = sınır − "
    "dingil yükü (negatif olabilir). Durum kesin değerlerle: dingil yükü > sınır ise `over`, değilse `ok` (sınıra "
    "tam eşit `ok`). Brüt, dingil yükü ve kalan `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan "
    "uzağa) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). Negatif "
    "sıfır yazılmaz. Yazılan değerlerden biri 32 tam basamağı aşarsa girdi geçersizdir.\n\n"
    "Çıkış: girdi sütunları ve satır sırası aynen korunur; yeni sütunlar en sona `gross_column`, "
    "`axle_load_column`, `margin_column`, `status_column` sırasıyla eklenir. Satırsız tablo: yalnız dört sütun adı "
    "eklenir.\n\n"
    "Kapsam dışı: metre başına ağırlık, dinamik yük, eksantrik yükleme, boji yükü, hız kısıtları ve dingiller arası "
    "eşit olmayan dağılım. Beceri yalnız aritmetik karşılaştırma yapar; işletme onayı, güvenlik kararı ya da hukuki "
    "görüş vermez.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; her hücre JSON metnidir. Kurala uymayan tek bir hücre bütün "
    "girdiyi INVALID_INPUT yapar.")
_SINIR = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "tare_column", "load_column", "axles_column", "gross_column",
                 "axle_load_column", "margin_column", "status_column", "decimals"],
    "description": "Vagon tablosu, girdi sütun adları, sınıf sınırları (limits + class_column) ya da tek sınır "
                   "(max_axle_t), dört yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "tare_column": SUTUN_ADI, "load_column": SUTUN_ADI,
        "axles_column": SUTUN_ADI, "class_column": SUTUN_ADI,
        "limits": {"type": "array", "minItems": 1, "maxItems": 10, "items": {
            "type": "object", "additionalProperties": False, "required": ["class", "max_axle_t"],
            "properties": {"class": {"type": "string", "minLength": 1}, "max_axle_t": _SINIR}}},
        "max_axle_t": _SINIR,
        "gross_column": SUTUN_ADI, "axle_load_column": SUTUN_ADI, "margin_column": SUTUN_ADI,
        "status_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
    "oneOf": [
        {"required": ["limits", "class_column"], "not": {"required": ["max_axle_t"]}},
        {"required": ["max_axle_t"],
         "not": {"anyOf": [{"required": ["limits"]}, {"required": ["class_column"]}]}},
    ],
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["class-limits", "single-limit"]
SINIRLAR = ["axles-range", "decimals-range", "fraction-digits-max", "integer-digits-max", "limit-equality",
            "limit-positive", "limits-count", "load-zero", "no-rows", "tare-positive"]
UCLAR = ["class-case-sensitive", "decimal-forms", "duplicate-id", "exact-status", "half-up-tie", "literal-names",
         "negative-zero", "not-a-tie", "untouched-columns"]
KAPSAM = {
    "class-limits": "Sınıf sınırları (`limits` + `class_column`): sözleşme örneği 1, sınıra eşit `ok`, sınırı "
                    "aşan `over`.",
    "single-limit": "Tek `max_axle_t`: sözleşme örneği 2, yazılan değerler sınıra eşit görünse de kesin değerle "
                    "`over`.",
    "no-rows": "Satırsız tablo iki biçimde de yalnız dört sütun adı ekler; satırsızken sınır `0` ve `decimals` "
               "-1 INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "axles-range": "Dingil sayısı 1 ve 12 geçerli; `0`, `13` ve baştaki sıfırlı `04` INVALID_INPUT.",
    "limit-equality": "Dingil yükü sınıra tam eşit `ok`; 0.00000001 fazlası `over`, 0.00000001 eksiği `ok`.",
    "tare-positive": "Dara 0.00000001 geçerli; dara `0` INVALID_INPUT.",
    "load-zero": "Yük `0` ve `-0` geçerli; -0.00000001 INVALID_INPUT.",
    "limits-count": "`limits` 10 öğe geçerli; boş dizi ve 11 öğe INVALID_INPUT.",
    "limit-positive": "Sınır 0.00000001 geçerli; tek sınır `0` ve öğedeki `-0` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı brüt, dingil yükü ve kalan geçerli; 33 tam basamaklı brüt (dingil "
                          "yükü 32 basamak olsa da) INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre kesin hesaplanır; 9 kesir basamaklı dara INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 10.125 → 10.13, -0.125 → -0.13, 2.505 → 2.51, 7.495 → 7.50, "
                   "22.5 → 23 (`decimals` 0).",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değerler en yakına: 10.12499999 → 10.12, 10.12500001 → 10.13.",
    "exact-status": "Durum yuvarlanmamış değerle: 10.004 ve 10.0000000025 dingil yükü yazımda sınıra (10) eşit "
                    "görünür ama `over`; 9.996 `ok`.",
    "negative-zero": "Sıfıra yuvarlanan negatif kalan `0`, `0.00`, `0.00000000` yazılır, durum `over` kalır; "
                     "-0.5 → `-1`.",
    "class-case-sensitive": "`C` ile `c` iki ayrı sınıf ve ayrı sınırlar; sınıf hücresi ` C` (kırpma yok) "
                            "INVALID_INPUT.",
    "duplicate-id": "Aynı kimlikli iki satır ayrı hesaplanır; ` W2 ` kimliği geçerli ve aynen korunur.",
    "literal-names": "Sütun adı ` ` birebir kullanılır; `Tare` ile `tare`, `status` ile `Status` ayrı adlardır.",
    "untouched-columns": "Tek sınır biçiminde `line_class` sütunundaki `E` ve boş hücre, not sütunundaki metinler "
                         "denetlenmez ve aynen korunur; yeni sütunlar en sona eklenir.",
    "decimal-forms": "`023.50`, `56.500`, `-0`, `0010`, `10.0000` hücreleri ve `020.0` sınırı sayısal değeriyle "
                     "hesaplanır; hücreler olduğu gibi kalır.",
}
ORNEK_GECERLI = "class-limits"
ORNEK_GECERSIZ = "limits-and-max"
OGRETI = ("Brüt ağırlık dara ile yükün toplamıdır; dingil yükü, yükün bütün dingillere eşit dağıldığı varsayımıyla "
          "brütün dingil sayısına bölümüdür. Kalan, satırın sınırından dingil yükünün çıkarılmasıyla bulunur. Karar "
          "yuvarlanmamış değerlerle verilir: sınıra eşit dingil yükü `ok`, sınırı en küçük farkla aşan `over`. "
          "Sınırları kullanıcı verir; beceri hiçbir hat sınıfı sınırını kendisi bilmez.")
KAYNAK = ("Genel statik tanım: brüt = dara + yük, eşit dağılım varsayımıyla dingil yükü = brüt / dingil sayısı. "
          "Hat sınıfı sınırları hiçbir standarttan (ör. EN 15528) ya da yönetmelikten alınmaz; vektörlerdeki "
          "sınırlar örnek değerdir. `half_up` yuvarlama IEEE 754-2008 roundTiesToAway tanımının ondalık basamağa "
          "uygulanmasıdır. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi "
          "için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: brüt = dara + yük; dingil yükü = brüt / dingil sayısı; kalan = sınır − dingil yükü. Durum
kesin değerle (dingil yükü > sınır → over). Yazım `half_up`, tam `decimals` kesir basamağı, negatif sıfır yok.
Yeni sütunlar en sona gross, axle_load, margin, status sırasıyla.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız not):
- `limits` içinde tabloda hiç kullanılmayan sınıf bulunabilir (sözleşme yalnız hücre → `limits` yönünü
  ister); `limits-ten` ve `no-rows-class` vektörleri buna dayanır.
- Sınıf için "yalnız boşluk" tanımı (kimlikteki gibi `str.strip()` mi) yazılı değil; yalnız ASCII boşluk
  (` `) sınandı, başka boşluk karakteri sınanmadı.
- Farklı sınıfların aynı `max_axle_t` değerini taşıması yasak değil ama sınanmadı (vektörlerde değerler ayrı).
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`,
  `2` olur ve girdi geçerli hâle gelir. Sözleşmeye göre `2.0` geçersizdir; bu yalnız buradaki nottur.
- Dingil deseni `^[1-9][0-9]*$` için sondaki satır sonu (`"4\\n"`) gibi `$` yorum farkı sınanmadı.

## class-limits
Sözleşme örneği 1, `decimals` 2. W1: 23.5 + 56.5 = 80 → 80.00; 80 / 4 = 20 → 20.00; 20 − 20 = 0 → 0.00; eşit →
ok. W2 (D, 22.5): 24 + 66.3 = 90.3 → 90.30; 90.3 / 4 = 22.575 → tam yarı → 22.58; 22.5 − 22.575 = −0.075 →
−0.08; over. W3 (C): 12.8 → 12.80; 6.4 → 6.40; 13.6 → 13.60; ok.

## single-limit
Sözleşme örneği 2, sınır 22.5, `decimals` 1. X1: 22.5 + 67.504 = 90.004 → 90.0; /4 = 22.501 → 22.5;
22.5 − 22.501 = −0.001 → 0.0 (negatif sıfır yok); kesin 22.501 > 22.5 → over. X2: 20 → 20.0; 20/3 = 6.666… → 6.7;
22.5 − 6.666… = 15.833… → 15.8; ok.

## no-rows
Tek sınır (örnek 3): columns id, dara, yuk, dingil + brut, dingil_yuku, kalan, durum; rows []. Sınıf biçimi
(`no-rows-class`): columns wagon, tare_t, load_t, axles, line_class + gross_t, axle_load_t, margin_t, status;
rows []; `limits` [C 20], `class_column` tabloda var. Satırsızken tek sınır `0` ve `decimals` -1 →
INVALID_INPUT.

## decimals-range
`decimals` 0, sınır 22.5. A1: 23.5 + 56.5 = 80 → `80`; 20 → `20`; 22.5 − 20 = 2.5 → tam yarı → `3`; ok.
A2: 24 + 66.3 = 90.3 → `90`; 22.575 → `23`; −0.075 → `0` (negatif sıfır yok); over. A3: 21 + 69 = 90 → `90`;
22.5 → tam yarı → `23`; kalan 0 → `0`; 22.5 = sınır → ok.
`decimals` 8, sınır 20 (`decimals-eight`). B1: 23.5 + 56.5 = 80 → 80.00000000; 20.00000000; 0.00000000; ok.
B2: 23.5 + 56.50000004 = 80.00000004; /4 = 20.00000001; kalan −0.00000001; over. B3: 23.5 + 56.49999996 =
79.99999996; 19.99999999; 0.00000001; ok. B4: 23.5 + 56.50000001 = 80.00000001; /4 = 20.0000000025 →
20.00000000 (9. basamak 2); kalan −0.0000000025 → 0.00000000; kesin > 20 → over. B5: 20 + 0 = 20 →
20.00000000; 20/3 = 6.66666666|66… → 6.66666667; 20 − 6.666… = 13.33333333|33… → 13.33333333; ok.
`decimals` 9 ve -1 (satırsız) → INVALID_INPUT.

## axles-range
Sınır 20, `decimals` 8. C1: dara 0.00000001, yük 0, 1 dingil → brüt 0.00000001; dingil yükü 0.00000001;
kalan 19.99999999; ok. C2: 30 + (−0) = 30 → 30.00000000; /12 = 2.5 → 2.50000000; 17.5 → 17.50000000; ok.
C3: 120 + 120 = 240 → 240.00000000; /12 = 20 → 20.00000000; 0.00000000; eşit → ok. C4: 12 + 0.00000001 =
12.00000001; /1 aynı; 20 − 12.00000001 = 7.99999999; ok. Dingil `0`, `13`, `04` → INVALID_INPUT. Dara `0`,
yük −0.00000001 → INVALID_INPUT.

## limits-ten
`limits` 10 öğe: A 10, B 12.5, C 20, c 21.5, D 22.5, E 25, F 18, G 16, H 14, I 17.5; `decimals` 2.
L1 (C): 24 + 66 = 90 → 90.00; /4 = 22.5 → 22.50; 20 − 22.5 = −2.5 → −2.50; over. L2 (c): aynı değerler; 21.5 −
22.5 = −1 → −1.00; over. L3 (I): 14 + 56 = 70 → 70.00; 17.5 → 17.50; 17.5 − 17.5 = 0 → 0.00; ok. L4 (A):
12 + 30 = 42 → 42.00; 10.5 → 10.50; 10 − 10.5 = −0.5 → −0.50; over. L5 (c): 20 + 60 = 80 → 80.00; 20 → 20.00;
21.5 − 20 = 1.5 → 1.50; ok. Boş `limits` ve 11 öğe → INVALID_INPUT.

## limit-min
Tek sınır 0.00000001, `decimals` 8. M1: dara 0.00000001, yük 0, 1 dingil → 0.00000001; 0.00000001; kalan
0.00000000; eşit → ok. M2: 1 + 0 = 1 → 1.00000000; /2 = 0.5 → 0.50000000; 0.00000001 − 0.5 = −0.49999999;
over. Tek sınır `0` (satırsız) ve öğede `-0` → INVALID_INPUT.

## integer-digits-max
N = 32 tane 9. Tek sınır 1, `decimals` 0. G1: N + 0 = N (32 basamak); N / 1 = N; 1 − N =
−99999999999999999999999999999998 (32 basamak); over. G2: 70000000000000000000000000000000 +
29999999999999999999999999999999.4 = N.4 → `decimals` 0 → N (0.4 < 0.5); dingil yükü N.4 → N; kalan
1 − N.4 = −99999999999999999999999999999998.4 → −99999999999999999999999999999998; over.
Geçersiz: 60000000000000000000000000000000 + 50000000000000000000000000000000 = 1.1·10^32 (33 basamak) brüt;
dingil yükü /2 = 5.5·10^31 (32 basamak) olsa da yazılan brüt 33 basamak → INVALID_INPUT.
Dara 1.123456789 (9 kesir basamağı) → INVALID_INPUT.

## half-up-tie
Tek sınır 10, `decimals` 2. H1: 10.125 + 0 → 10.125 → 10.13; /1 → 10.13; 10 − 10.125 = −0.125 → −0.13; over.
H2: 8 + 1.005 = 9.005 → 9.01; 9.01; 10 − 9.005 = 0.995 → 1.00; ok. H3: 20 + 0.04 = 20.04 → 20.04; /8 = 2.505 →
2.51; 10 − 2.505 = 7.495 → 7.50; ok. H4: 10.12499999 → 10.12 (yarının altı); 10.12; −0.12499999 → −0.12; over.
H5: 10.12500001 → 10.13; 10.13; −0.12500001 → −0.13; over.
Aynı vektörde `exact-status` satırları (sınır 10): E1: 10.004 → 10.00; 10.00; −0.004 → 0.00; kesin 10.004 > 10 →
over. E2: 9.996 → 10.00; 10.00; 0.004 → 0.00; ok. E3: 40.00000001 / 4 = 10.0000000025 → brüt 40.00, dingil yükü
10.00, kalan −0.0000000025 → 0.00; over.

## negative-zero
Tek sınır 20, `decimals` 0. Z1: 20.4 + 0 → `20`; `20`; 20 − 20.4 = −0.4 → `0` (negatif sıfır yok); kesin
20.4 > 20 → over. Z2: 20.5 → tam yarı → `21`; `21`; −0.5 → sıfırdan uzağa → `-1`; over. Z3: 19.5 → `20`; `20`;
0.5 → `1`; ok. Z4: 20.004 + 0 → `20`; `20`; −0.004 → `0`; over.

## duplicate-id
Sütunlar ` `, Tare, tare, load, axles, status; `id_column` ` `, `tare_column` tare, yeni sütunlar gross, axle,
margin, Status (tablodaki `status`tan farklı). Tare ve status sütunları denetlenmez. Tek sınır 22.5,
`decimals` 2. W1: 20 + 60 = 80 → 80.00; 20.00; 2.50; ok. W1 (ikinci): 25 + 75 = 100 → 100.00; 25.00; −2.50;
over. ` W2 `: 22.5 + 0 = 22.5 → 22.50; /1 → 22.50; 0.00; ok.

## untouched-columns
Tek sınır `020.0` (= 20), `decimals` 2; `line_class` sütunu (E, boş, C) ve `note` sütunu (abc, boş, -)
denetlenmez. W1: 023.50 + 56.500 = 80 → 80.00; 20.00; 0.00; ok. W2: 24.0 + (−0) = 24 → 24.00; 6.00; 14.00; ok.
W3: 0010 + 10.0000 = 20 → 20.00; /2 = 10 → 10.00; 10.00; ok. Yeni sütunlar `note`tan sonra.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S4 = ["id", "tare", "load", "axles"]
YENI = ["gross", "axle_load", "margin", "status"]
SINIF5 = ["wagon", "tare_t", "load_t", "axles", "line_class"]
YENI1 = ["gross_t", "axle_load_t", "margin_t", "status"]


def TEK(satirlar, sinir="22.5", ondalik=2, sutunlar=S4, **ek):
    g = {"table": T(sutunlar, satirlar), "id_column": "id", "tare_column": "tare", "load_column": "load",
         "axles_column": "axles", "max_axle_t": sinir, "gross_column": "gross", "axle_load_column": "axle_load",
         "margin_column": "margin", "status_column": "status", "decimals": ondalik}
    g.update(ek)
    return g


def SINIF(satirlar, limits, ondalik=2, sutunlar=SINIF5, **ek):
    g = {"table": T(sutunlar, satirlar), "id_column": "wagon", "tare_column": "tare_t", "load_column": "load_t",
         "axles_column": "axles", "class_column": "line_class", "limits": limits, "gross_column": "gross_t",
         "axle_load_column": "axle_load_t", "margin_column": "margin_t", "status_column": "status",
         "decimals": ondalik}
    g.update(ek)
    return g


def CIKAR(g, *anahtarlar):
    return {k: v for k, v in g.items() if k not in anahtarlar}


def SONUC(sutunlar, satirlar, ekler):
    return {"table": T(sutunlar, [s + e for s, e in zip(satirlar, ekler)])}


LIM = lambda sinif, deger: {"class": sinif, "max_axle_t": deger}  # noqa: E731
CD = [LIM("C", "20"), LIM("D", "22.5")]
N = "9" * 32
ORNEK1 = [["W1", "23.5", "56.5", "4", "C"], ["W2", "24", "66.3", "4", "D"], ["W3", "12.8", "0", "2", "C"]]
ORNEK2_S = ["id", "dara", "yuk", "dingil"]
ORNEK2 = [["X1", "22.5", "67.504", "4"], ["X2", "20", "0", "3"]]


def ORNEK2_G(satirlar):
    return {"table": T(ORNEK2_S, satirlar), "id_column": "id", "tare_column": "dara", "load_column": "yuk",
            "axles_column": "dingil", "max_axle_t": "22.5", "gross_column": "brut", "axle_load_column": "dingil_yuku",
            "margin_column": "kalan", "status_column": "durum", "decimals": 1}


ORNEK2_C = ORNEK2_S + ["brut", "dingil_yuku", "kalan", "durum"]
A0 = [["A1", "23.5", "56.5", "4"], ["A2", "24", "66.3", "4"], ["A3", "21", "69", "4"]]
B8 = [["B1", "23.5", "56.5", "4"], ["B2", "23.5", "56.50000004", "4"], ["B3", "23.5", "56.49999996", "4"],
      ["B4", "23.5", "56.50000001", "4"], ["B5", "20", "0", "3"]]
C8 = [["C1", "0.00000001", "0", "1"], ["C2", "30", "-0", "12"], ["C3", "120", "120", "12"],
      ["C4", "12", "0.00000001", "1"]]
ON = [LIM("A", "10"), LIM("B", "12.5"), LIM("C", "20"), LIM("c", "21.5"), LIM("D", "22.5"), LIM("E", "25"),
      LIM("F", "18"), LIM("G", "16"), LIM("H", "14"), LIM("I", "17.5")]
L10 = [["L1", "24", "66", "4", "C"], ["L2", "24", "66", "4", "c"], ["L3", "14", "56", "4", "I"],
       ["L4", "12", "30", "4", "A"], ["L5", "20", "60", "4", "c"]]
M8 = [["M1", "0.00000001", "0", "1"], ["M2", "1", "0", "2"]]
G0 = [["G1", N, "0", "1"], ["G2", "70000000000000000000000000000000", "29999999999999999999999999999999.4", "1"]]
H2 = [["H1", "10.125", "0", "1"], ["H2", "8", "1.005", "1"], ["H3", "20", "0.04", "8"], ["H4", "10.12499999", "0", "1"],
      ["H5", "10.12500001", "0", "1"], ["E1", "10.004", "0", "1"], ["E2", "9.996", "0", "1"],
      ["E3", "40.00000001", "0", "4"]]
Z0 = [["Z1", "20.4", "0", "1"], ["Z2", "20.5", "0", "1"], ["Z3", "19.5", "0", "1"], ["Z4", "20.004", "0", "1"]]
AD_S = [" ", "Tare", "tare", "load", "axles", "status"]
AD_R = [["W1", "x", "20", "60", "4", "old"], ["W1", "", "25", "75", "4", ""], [" W2 ", "-5", "22.5", "0", "1", "?"]]
DK_S = ["wagon", "line_class", "tare_t", "load_t", "axles", "note"]
DK_R = [["W1", "E", "023.50", "56.500", "4", "abc"], ["W2", "", "24.0", "-0", "4", ""],
        ["W3", "C", "0010", "10.0000", "2", "-"]]
TEK_OK = [["T1", "20", "60", "4"]]

VEKTORLER = [
    # bölümler
    {"id": "class-limits", "case": "typical", "covers": ["class-limits", "half-up-tie", "limit-equality"],
     "oracle": "class-limits", "input": SINIF(ORNEK1, CD),
     "expected": SONUC(SINIF5 + YENI1, ORNEK1, [["80.00", "20.00", "0.00", "ok"], ["90.30", "22.58", "-0.08", "over"],
                                                ["12.80", "6.40", "13.60", "ok"]])},
    {"id": "single-limit", "case": "typical", "covers": ["exact-status", "negative-zero", "single-limit"],
     "oracle": "single-limit", "input": ORNEK2_G(ORNEK2),
     "expected": SONUC(ORNEK2_C, ORNEK2, [["90.0", "22.5", "0.0", "over"], ["20.0", "6.7", "15.8", "ok"]])},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": ORNEK2_G([]),
     "expected": {"table": T(ORNEK2_C, [])}},
    {"id": "no-rows-class", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": SINIF([], [LIM("C", "20")]), "expected": {"table": T(SINIF5 + YENI1, [])}},
    {"id": "decimals-zero", "case": "boundary",
     "covers": ["decimals-range", "exact-status", "half-up-tie", "limit-equality", "negative-zero"],
     "oracle": "decimals-range", "input": TEK(A0, "22.5", 0),
     "expected": SONUC(S4 + YENI, A0, [["80", "20", "3", "ok"], ["90", "23", "0", "over"], ["90", "23", "0", "ok"]])},
    {"id": "decimals-eight", "case": "boundary",
     "covers": ["decimals-range", "exact-status", "fraction-digits-max", "limit-equality", "negative-zero"],
     "oracle": "decimals-range", "input": TEK(B8, "20", 8),
     "expected": SONUC(S4 + YENI, B8, [["80.00000000", "20.00000000", "0.00000000", "ok"],
                                       ["80.00000004", "20.00000001", "-0.00000001", "over"],
                                       ["79.99999996", "19.99999999", "0.00000001", "ok"],
                                       ["80.00000001", "20.00000000", "0.00000000", "over"],
                                       ["20.00000000", "6.66666667", "13.33333333", "ok"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TEK(TEK_OK, "22.5", 9)},
    {"id": "decimals-negative-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": TEK([], "22.5", -1)},
    {"id": "axles-range", "case": "boundary", "covers": ["axles-range", "load-zero", "tare-positive"],
     "oracle": "axles-range", "input": TEK(C8, "20", 8),
     "expected": SONUC(S4 + YENI, C8, [["0.00000001", "0.00000001", "19.99999999", "ok"],
                                       ["30.00000000", "2.50000000", "17.50000000", "ok"],
                                       ["240.00000000", "20.00000000", "0.00000000", "ok"],
                                       ["12.00000001", "12.00000001", "7.99999999", "ok"]])},
    {"id": "axles-zero", "case": "invalid", "covers": ["axles-range"], "oracle": "sozlesme",
     "input": TEK([["T1", "20", "60", "4"], ["T2", "20", "60", "0"]])},
    {"id": "axles-thirteen", "case": "invalid", "covers": ["axles-range"], "oracle": "sozlesme",
     "input": TEK([["T1", "20", "60", "13"]])},
    {"id": "axles-leading-zero", "case": "invalid", "covers": ["axles-range"], "oracle": "sozlesme",
     "input": TEK([["T1", "20", "60", "04"]])},
    {"id": "tare-zero", "case": "invalid", "covers": ["tare-positive"], "oracle": "sozlesme",
     "input": TEK([["T1", "20", "60", "4"], ["T2", "0", "60", "4"]])},
    {"id": "load-negative", "case": "invalid", "covers": ["load-zero"], "oracle": "sozlesme",
     "input": TEK([["T1", "20", "-0.00000001", "4"]])},
    {"id": "limits-ten", "case": "boundary", "covers": ["class-case-sensitive", "limits-count"],
     "oracle": "limits-ten", "input": SINIF(L10, ON),
     "expected": SONUC(SINIF5 + YENI1, L10, [["90.00", "22.50", "-2.50", "over"], ["90.00", "22.50", "-1.00", "over"],
                                             ["70.00", "17.50", "0.00", "ok"], ["42.00", "10.50", "-0.50", "over"],
                                             ["80.00", "20.00", "1.50", "ok"]])},
    {"id": "limits-empty", "case": "invalid", "covers": ["limits-count"], "oracle": "sozlesme",
     "input": SINIF(ORNEK1, [])},
    {"id": "limits-eleven", "case": "invalid", "covers": ["limits-count"], "oracle": "sozlesme",
     "input": SINIF(ORNEK1, CD + [LIM(k, "20") for k in "ABEFGHIJK"])},
    {"id": "limit-min", "case": "boundary", "covers": ["limit-equality", "limit-positive"], "oracle": "limit-min",
     "input": TEK(M8, "0.00000001", 8),
     "expected": SONUC(S4 + YENI, M8, [["0.00000001", "0.00000001", "0.00000000", "ok"],
                                       ["1.00000000", "0.50000000", "-0.49999999", "over"]])},
    {"id": "limit-zero-no-rows", "case": "invalid", "covers": ["limit-positive", "no-rows"], "oracle": "sozlesme",
     "input": TEK([], "0")},
    {"id": "limit-negative-zero-in-limits", "case": "invalid", "covers": ["limit-positive"], "oracle": "sozlesme",
     "input": SINIF(ORNEK1, [LIM("C", "20"), LIM("D", "-0")])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": TEK(G0, "1", 0),
     "expected": SONUC(S4 + YENI, G0, [[N, N, "-99999999999999999999999999999998", "over"],
                                       [N, N, "-99999999999999999999999999999998", "over"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": TEK([["T1", "60000000000000000000000000000000", "50000000000000000000000000000000", "2"]], "22.5", 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": TEK([["T1", "1.123456789", "60", "4"]], "22.5", 8)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["exact-status", "half-up-tie", "negative-zero", "not-a-tie"],
     "oracle": "half-up-tie",
     "input": TEK(H2, "10", 2),
     "expected": SONUC(S4 + YENI, H2, [["10.13", "10.13", "-0.13", "over"], ["9.01", "9.01", "1.00", "ok"],
                                       ["20.04", "2.51", "7.50", "ok"], ["10.12", "10.12", "-0.12", "over"],
                                       ["10.13", "10.13", "-0.13", "over"], ["10.00", "10.00", "0.00", "over"],
                                       ["10.00", "10.00", "0.00", "ok"], ["40.00", "10.00", "0.00", "over"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["exact-status", "half-up-tie", "negative-zero"],
     "oracle": "negative-zero", "input": TEK(Z0, "20", 0),
     "expected": SONUC(S4 + YENI, Z0, [["20", "20", "0", "over"], ["21", "21", "-1", "over"], ["20", "20", "1", "ok"],
                                       ["20", "20", "0", "over"]])},
    {"id": "duplicate-id", "case": "edge", "covers": ["duplicate-id", "literal-names"], "oracle": "duplicate-id",
     "input": TEK(AD_R, "22.5", 2, AD_S, id_column=" ", gross_column="gross", axle_load_column="axle",
                  margin_column="margin", status_column="Status"),
     "expected": SONUC(AD_S + ["gross", "axle", "margin", "Status"], AD_R,
                       [["80.00", "20.00", "2.50", "ok"], ["100.00", "25.00", "-2.50", "over"],
                        ["22.50", "22.50", "0.00", "ok"]])},
    {"id": "untouched-columns", "case": "edge", "covers": ["decimal-forms", "untouched-columns"],
     "oracle": "untouched-columns",
     "input": TEK(DK_R, "020.0", 2, DK_S, id_column="wagon", tare_column="tare_t", load_column="load_t"),
     "expected": SONUC(DK_S + YENI, DK_R, [["80.00", "20.00", "0.00", "ok"], ["24.00", "6.00", "14.00", "ok"],
                                           ["20.00", "10.00", "10.00", "ok"]])},
    {"id": "class-cell-unmatched", "case": "invalid", "covers": ["class-case-sensitive"], "oracle": "sozlesme",
     "input": SINIF([["W1", "23.5", "56.5", "4", "C"], ["W2", "24", "66.3", "4", " C"]], CD)},
    # sınır biçimi ve şema
    {"id": "limits-and-max", "case": "invalid", "oracle": "sozlesme", "input": SINIF(ORNEK1, CD, max_axle_t="20")},
    {"id": "no-limit-form", "case": "invalid", "oracle": "sozlesme", "input": CIKAR(TEK(TEK_OK), "max_axle_t")},
    {"id": "class-column-with-max", "case": "invalid", "oracle": "sozlesme",
     "input": CIKAR(SINIF(ORNEK1, CD, max_axle_t="20"), "limits")},
    {"id": "limits-without-class-column", "case": "invalid", "oracle": "sozlesme",
     "input": CIKAR(SINIF(ORNEK1, CD), "class_column")},
    {"id": "class-whitespace", "case": "invalid", "oracle": "sozlesme",
     "input": SINIF(ORNEK1, CD + [LIM(" ", "25")])},
    {"id": "duplicate-class", "case": "invalid", "oracle": "sozlesme",
     "input": SINIF(ORNEK1, CD + [LIM("C", "21")])},
    {"id": "id-whitespace", "case": "invalid", "oracle": "sozlesme",
     "input": TEK([["T1", "20", "60", "4"], [" ", "20", "60", "4"]])},
    {"id": "new-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": TEK([["T1", "20", "60", "4", "80"]], sutunlar=S4 + ["gross"])},
    {"id": "input-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": TEK(TEK_OK, load_column="tare")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": TEK([["T1", "20", "60", "4"], ["T2", "20", "60"]])},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme", "input": CIKAR(TEK(TEK_OK), "decimals")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**TEK(TEK_OK), "unit": "t"}},
]
