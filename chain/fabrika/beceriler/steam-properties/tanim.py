from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "steam-properties"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Look up saturated hf, hfg, hg and vg per row by exact linear interpolation on a saturation table "
            "supplied in the request, keyed by pressure or temperature, and append them as four new columns.")
GOVDE = (
    "Her satırda `key_column` sütunundaki doyma basıncı ya da doyma sıcaklığı değeri için doymuş sıvı entalpisini "
    "(`hf`), buharlaşma entalpisini (`hfg`), doymuş buhar entalpisini (`hg`) ve doymuş buhar özgül hacmini (`vg`), "
    "istekte verilen doyma tablosu (`steam_table`) üzerinde doğrusal aradeğerlemeyle bulur ve bu dört sabit adlı "
    "sütunu bu sırayla tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Buhar verisi beceride "
    "yoktur; sonuç yalnız verilen tablo kadar doğrudur ve birimleri tablonun birimleridir.\n\n"
    "Girdi: `table`, `key_column`, `steam_table`, `steam_columns`, `enthalpy_decimals`, `volume_decimals` "
    "(0–8 tam sayı); altısı zorunlu, başka alan yok. `steam_columns` tam olarak `key`, `hf`, `vg` ve `hg` ile "
    "`hfg`'den biri; değerleri boş olmayan, birbirinden farklı ve doyma tablosunda birebir bulunan adlardır.\n\n"
    "Doyma tablosu: en az 2 satır; anahtar sütunu boşsuz ondalık metin ve satır sırasıyla sayısal değerce kesin "
    "artan (`2` ile `2.0` yinelenen anahtardır); özellik sütunları boşsuz ondalık metin, `vg` > 0. Kullanılmayan "
    "sütunlar denetlenmez. Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).\n\n"
    "Hesap: x < k₀ ya da x > kₙ₋₁ ise dört çıkış hücresi `\"\"`; x bir anahtara sayısal değerce eşitse o satırın "
    "değeri; değilse y = yᵢ + (x − kᵢ)·(yᵢ₊₁ − yᵢ)/(kᵢ₊₁ − kᵢ). Dördüncü özellik aradeğerlenmiş kesin "
    "değerlerden türetilir (hfg = hg − hf ya da hg = hf + hfg). Kesin hesap; entalpiler `enthalpy_decimals`, "
    "`vg` `volume_decimals` kesir basamağına tek adımda `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam "
    "o kadar basamakla yazılır; `-0` yazılmaz. Yuvarlanmış değerin tam kısmı 32 basamağı aşarsa girdi "
    "geçersizdir.\n\n"
    "Önkoşullar: `key_column` tabloda var, hücreleri boşsuz ondalık metin; `hf`, `hfg`, `hg`, `vg` girdi "
    "tablosunda yok. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız girdi tablosu: "
    "yalnız dört sütun adı eklenir; doyma tablosu ve diğer alanlar yine doğrulanır.")
_OZ = lambda turetilen: {  # noqa: E731
    "type": "object", "additionalProperties": False, "required": ["key", "hf", turetilen, "vg"],
    "properties": {"key": SUTUN_ADI, "hf": SUTUN_ADI, turetilen: SUTUN_ADI, "vg": SUTUN_ADI}}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "key_column", "steam_table", "steam_columns", "enthalpy_decimals", "volume_decimals"],
    "description": "Tablo, anahtar sütunu, doyma tablosu ve kullanılan sütunlarının adları (hg ya da hfg ile), "
                   "entalpi ve özgül hacim kesir basamakları.",
    "properties": {
        "table": TABLO, "key_column": SUTUN_ADI, "steam_table": TABLO,
        "steam_columns": {"oneOf": [_OZ("hg"), _OZ("hfg")]},
        "enthalpy_decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "volume_decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["hfg-given", "hg-given"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "key-strictly-increasing", "no-rows",
            "steam-table-min-rows", "table-range-ends", "vg-positive"]
UCLAR = ["equal-decimal-forms", "exact-derived", "half-up-tie", "negative-values", "negative-zero",
         "non-monotonic-property", "repeated-values", "steam-name-collision", "unused-columns", "whitespace-names"]
KAPSAM = {
    "hg-given": "Basınç anahtarlı tablo, `hg` verilmiş, hfg = hg − hf; tam eşleşme, aradeğerleme, tablo dışı, tam "
                "yarı (sözleşme Örnek 1).",
    "hfg-given": "Sıcaklık anahtarlı tablo, `hfg` verilmiş, hg = hf + hfg; alt sınır tam eşleşme, tablo dışı "
                 "(sözleşme Örnek 2).",
    "decimals-range": "`enthalpy_decimals` ve `volume_decimals` 0 (noktasız) ve 8 geçerli; `enthalpy_decimals` 9 "
                      "ve `volume_decimals` -1 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı anahtar ve özellikler kesin aradeğerlenir; 9 kesir basamaklı "
                           "`key_column` hücresi INVALID_INPUT.",
    "integer-digits-max": "32 basamaklı ±N ve tam yarıda 5·10^31'e yuvarlanan sonuç, türetilen 9·10^31 geçerli; "
                          "yuvarlamayla ya da türetmeyle 10^32 INVALID_INPUT.",
    "key-strictly-increasing": "0.00000001 adımlı anahtarlar geçerli; `2`/`2.0`, `-0`/`0` yinelenen ve `1`, `5`, "
                               "`2` sırası INVALID_INPUT.",
    "no-rows": "Satırsız girdi tablosu: yalnız dört sütun adı; doyma tablosu satırsızsa yine INVALID_INPUT.",
    "steam-table-min-rows": "Tam 2 satırlı doyma tablosu geçerli; satırsız doyma tablosu INVALID_INPUT.",
    "table-range-ends": "k₀ ve kₙ₋₁ tam eşleşir, 0.00000001 içerisi aradeğerlenir; 0.00000001 dışarısı dört boş "
                        "hücre.",
    "vg-positive": "`vg` 0.00000001 geçerli; `0` INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: -1.25 → -1.3, 0.75 → 0.8, `vg` 0.0005 → 0.001.",
    "negative-zero": "Sıfıra yuvarlanan eksi değer ve `-0` hücre `0.0` yazılır; `0` anahtarı `-0` anahtarına "
                     "eşleşir.",
    "negative-values": "Eksi anahtarlar ve eksi `hf`; işaret sınırı yok.",
    "exact-derived": "Türetilen değer yuvarlanmamış değerlerden: hf `0.3` + hfg `0.3` iken hg `0.5`.",
    "equal-decimal-forms": "`001`, `2.0`, `05`, `0400.0`, `02700.00` gibi yazımlar sayısal değeriyle eşleşir ve "
                           "yeniden biçimlenir; girdi hücreleri aynen kalır.",
    "unused-columns": "Doyma tablosunun kullanılmayan sütunları (boş, `0,001`, `abc`) ve girdi tablosunun diğer "
                      "sütunları (boş, `1e3`) denetlenmez, doyma tablosu sütunları taşınmaz.",
    "whitespace-names": "Yalnız boşluktan oluşan `key_column` ve doyma tablosu sütun adları birebir eşlenir.",
    "repeated-values": "Aynı anahtar değeri birden çok satırda: her satır ayrı ve aynı hesaplanır.",
    "non-monotonic-property": "`hg` önce artıp sonra azalır, `vg` azalır; tekdüzelik aranmaz.",
    "steam-name-collision": "Doyma tablosunda `hf`, `hfg`, `hg`, `vg` adlı sütunlar ve çapraz eşleme "
                            "(`hf` → `hg` sütunu); girdide `HF` ve `Vg` adları sorun değildir.",
}
ORNEK_GECERLI = "hg-given"
ORNEK_GECERSIZ = "key-duplicate"
OGRETI = ("Doyma tablosunun anahtar sütunu kesin artan bir dizidir; değer ya bir anahtara tam eşleşir ya da iki "
          "ardışık anahtarın kesin arasındadır ve özellikler o iki satır arasında doğrusal aradeğerlenir. Tablo "
          "dışında dört hücre boş kalır. Verilmeyen dördüncü özellik (hfg ya da hg), aradeğerlenmiş kesin "
          "değerlerden toplama ya da çıkarmayla türetilir. Her değer yalnız sonda bir kez yarımda sıfırdan uzağa "
          "yuvarlanır.")
KAYNAK = ("Doğrusal aradeğerleme: y = y₀ + (x − x₀)·(y₁ − y₀)/(x₁ − x₀), genel matematik tanımı; hfg = hg − hf, "
          "genel termodinamik tanımı. Bütün doyma tabloları uydurma sayılardır, gerçek buhar tablosu değeri "
          "değildir; IAPWS-IF97 ya da yayımlanmış buhar tablolarından değer alınmadı. Beklenen sonuçlar beceri "
          "koşusundan önce sözleşmeden elle hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile "
          "kesin değer ve yarım farkı karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: anahtar sütununda x'i çevreleyen ardışık iki satır bulundu, y = yᵢ + (x − kᵢ)·(yᵢ₊₁ − yᵢ)/
(kᵢ₊₁ − kᵢ) her verilen özellik için kesir olarak hesaplandı; dördüncü özellik bu kesin değerlerden türetildi
(hfg = hg − hf ya da hg = hf + hfg); sonra her değer kendi basamağında kalan kısım yarımla karşılaştırılarak
yuvarlandı (tam yarıda sıfırdan uzağa). Çıkış sırası hf, hfg, hg, vg. Bütün doyma tabloları uydurmadır.

Varsayımlar (sözleşme açıkça söylemiyor ya da örtük):
- 32 tam basamak sınırı yalnız gerçekten hesaplanan (tablo içi) satırların yuvarlanmış değerlerine uygulanır;
  hiçbir girdi satırının değmediği doyma tablosu satırlarında aşırı büyük türetilen değer vektörlenmedi.
- `key_column` 9 kesir basamaklı olduğunda tablo dışı olsa da desen kuralıyla geçersizdir.

## hg-given
Sözleşme Örnek 1: P_bar 1, 2, 5; hf 400, 500, 650; hg 2600, 2700, 2750; vg 1.6, 0.9, 0.4; enthalpy 1, volume 3.
H1 1 → 400.0, 2200.0, 2600.0, 1.600. H2 1.5 → hf 450, hg 2650, hfg 2200, vg 1.25 → 450.0, 2200.0, 2650.0, 1.250.
H3 4: hf 500 + 2·150/3 = 600; hg 2700 + 100/3 = 2733.333… → 2733.3; hfg 2133.333… → 2133.3; vg 0.9 − 1/3 =
0.5666… → 0.567. H4 0.5 ve H6 6 tablo dışı → dört "". H5 5.0 → 650.0, 2100.0, 2750.0, 0.400.
H7 2.005: hf 500.25 → 500.3 (tam yarı); hg 2700.08333… → 2700.1; hfg 2199.83333… → 2199.8; vg 0.89916… → 0.899.

## hfg-given
Sözleşme Örnek 2: T_C 100, 120, 150; h_f 420, 500, 630; h_fg 2250, 2200, 2110; v_g 1.7, 0.9, 0.4; enthalpy 0,
volume 4. 100 → 420, 2250, 2670, 1.7000. 101 → hf 424; hfg 2247.5 → 2248; hg 2671.5 → 2672; vg 1.6600.
99.99 ve 150.5 → dört "". 135 → 565, 2155, 2720, 0.6500. 120.0 → 500, 2200, 2700, 0.9000.
141 → 591, 2137, 2728, 0.5500.

## decimals-range
Tablo k 0, 3; hf 0, 1; hg 3, 4; vg 1, 2 (2 satır). x 1: hf 1/3, hg 10/3, hfg 3, vg 4/3. x 2: hf 2/3, hg 11/3,
hfg 3, vg 5/3.
enthalpy 8, volume 0: x 1 → 0.33333333, 3.00000000, 3.33333333, 1; x 2 → 0.66666667, 3.00000000, 3.66666667, 2.
enthalpy 0, volume 8: x 1 → 0, 3, 3, 1.33333333; x 2 → 1, 3, 4, 1.66666667 (hf 0.666… → 1, hg 3.666… → 4).
enthalpy 9 ve volume -1 → INVALID_INPUT.

## table-range-ends
Örnek 1 doyma tablosu, enthalpy 1, volume 3. 1 → 400.0, 2200.0, 2600.0, 1.600. 5 → 650.0, 2100.0, 2750.0, 0.400.
4.99999999: hf = 500 + 2.99999999·50 = 649.9999995 → 650.0; hg = 2700 + 2.99999999·50/3 = 2749.9999998333… →
2750.0; hfg = 2099.9999998333… → 2100.0; vg = 0.9 − 2.99999999/6 = 0.4000000016… → 0.400.
0.99999999 ve 5.00000001 → dört "".

## steam-table-min-rows
decimals-range tabloları tam 2 satırlıdır ve geçerlidir. Satırsız doyma tablosu (girdi de satırsız) → INVALID_INPUT.

## vg-positive
Tablo k 0, 1; hf 0, 0; hg 1, 1; vg 0.00000001, 0.00000003; enthalpy 0, volume 8.
0 → 0, 1, 1, 0.00000001. 0.5 → 0, 1, 1, 0.00000002. 1 → 0, 1, 1, 0.00000003.
İkinci satırda vg 0 → INVALID_INPUT.

## key-strictly-increasing
Tablo k 1, 1.00000001; hf 10, 20; hg 30, 50; vg 2, 1; enthalpy 0, volume 0. 1 → 10, 20, 30, 2.
1.00000001 → 20, 30, 50, 1. Anahtarlar 1, 2, 2.0; -0, 0; 1, 5, 2 → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. Tablo k 0, 1; hf -N, 0; hg 0, N.4; vg 1, 2; enthalpy 0, volume 0.
0 → hf -N; hfg = 0 − (−N) = N; hg 0; vg 1. 1 → hf 0; hfg N.4 → N; hg N.4 → N; vg 2.
0.5 → hf = −N/2 = −4999…9.5 (31 dokuz) → sıfırdan uzağa −5·10^31 (32 basamak); hg = N.4/2 = 4999…9.7 → 5·10^31;
hfg = (N.4 + N)/2 = N + 0.2 → N; vg 1.5 → 2.
hfg verilmiş tablo k 0, 1; hf 3·10^31, 0; hfg 6·10^31, 0; vg 1, 1: 0 → hg 9·10^31 (32 basamak); 0.5 → hf
1.5·10^31, hfg 3·10^31, hg 4.5·10^31, vg 1.
hf N.5 tam eşleşme, enthalpy 0 → 10^32 (33 basamak) → INVALID_INPUT.
hf -N, hg 1 tam eşleşme → hfg = N + 1 = 10^32 → INVALID_INPUT.

## fraction-digits-max
Tablo k 0, 0.00000004; hf 0.00000001, 0.00000005; hg 1.00000001, 1.00000009; vg 0.00000004, 0.00000008;
enthalpy 8, volume 8. 0.00000001 (t = 1/4) → hf 0.00000002, hg 1.00000003, hfg 1.00000001, vg 0.00000005.
0.00000003 (t = 3/4) → hf 0.00000004, hg 1.00000007, hfg 1.00000003, vg 0.00000007.
key_column hücresi 1.000000001 → INVALID_INPUT.

## no-rows
Sözleşme Örnek 3: Örnek 2, rows [] → columns T, hf, hfg, hg, vg; rows []. Doyma tablosu da satırsızsa →
INVALID_INPUT.

## half-up-tie
Tablo k 0, 2; hf -2.5, 0; hg -1, 0; vg 0.0009, 0.0001; enthalpy 1, volume 3.
0 → hf -2.5; hfg = −1 + 2.5 = 1.5; hg -1.0; vg 0.0009 → 0.001.
1 → hf -1.25 → -1.3 (tam yarı, sıfırdan uzağa); hg -0.5; hfg 0.75 → 0.8 (tam yarı); vg 0.0005 → 0.001 (tam yarı).
2 → 0.0, 0.0, 0.0, vg 0.0001 → 0.000.

## negative-zero
Tablo k -0, 1; hf -0.08, -0; hg 0, 0.1; vg 1, 1; enthalpy 1, volume 1.
0 (= -0 anahtarı) → hf -0.08 → -0.1; hg 0.0; hfg 0.08 → 0.1; vg 1.0.
0.5 → hf -0.04 → 0.0 (-0.0 değil); hg 0.05 → 0.1; hfg 0.09 → 0.1; vg 1.0.
1 → hf -0 → 0.0; hg 0.1; hfg 0.1; vg 1.0.

## negative-values
Tablo k -10, 10; hf -40, 40; hg 2500, 2540; vg 200, 100; enthalpy 2, volume 2.
-5 → hf -20.00; hg 2510; hfg 2530.00; vg 175.00. -10 → -40.00, 2540.00, 2500.00, 200.00. -10.5 → dört "".
0 → hf 0.00; hg 2520; hfg 2520.00; vg 150.00.

## exact-derived
hfg verilmiş; tablo k 0, 2; hf 0, 0.5; hfg 0, 0.5; vg 1, 1; enthalpy 1, volume 0.
1 → hf 0.25 → 0.3; hfg 0.25 → 0.3; hg 0.5 → 0.5 (yazılı 0.3 + 0.3 = 0.6 değil); vg 1.
2 → 0.5, 0.5, 1.0, 1.

## equal-decimal-forms
Örnek 1 tablosu yazım farklarıyla: anahtar 001, 2.0, 05; hf 0400.0; hg 02700.00; vg 1.60, 0.400; enthalpy 1,
volume 3. 1.00 → 400.0, 2200.0, 2600.0, 1.600. 05.0 → 650.0, 2100.0, 2750.0, 0.400. 002 → 500.0, 2200.0,
2700.0, 0.900. 1.5 → 450.0, 2200.0, 2650.0, 1.250.

## unused-columns
hfg verilmiş; doyma tablosu vf ("", 0,001), T 100, 120, h1 420, 500, h2 2250, 2200, v 1.7, 0.9, aciklama (abc, "");
enthalpy 0, volume 2. Girdi etiket, T, bos ("", 1e3).
110 → hf 420 + 10·4 = 460; hfg 2250 − 10·2.5 = 2225; hg 2685; vg 1.7 − 10·0.04 = 1.3 → 460, 2225, 2685, 1.30.
100 → 420, 2250, 2670, 1.70.

## whitespace-names
Doyma tablosu sütunları " ", "  ", "   ", "    " (key, hf, hg, vg): k 1, 2; hf 400, 500; hg 2600, 2700;
vg 1.6, 0.9. key_column " ". 1.5 → 450.0, 2200.0, 2650.0, 1.250.

## repeated-values
Örnek 1 tablosu; girdi 4, 1.5, 4 → 4 iki kez 600.0, 2133.3, 2733.3, 0.567; 1.5 → 450.0, 2200.0, 2650.0, 1.250.

## non-monotonic-property
Tablo T 100, 200, 300; hf 400, 850, 1340; hg 2670, 2790, 2750; vg 1.7, 0.13, 0.02; enthalpy 0, volume 3.
150 → hf 625; hg 2730; hfg 2105; vg 0.915. 250 → hf 1095; hg 2770; hfg 1675; vg 0.075.
200 → 850, 1940, 2790, 0.130.

## steam-name-collision
Doyma tablosu sütunları hf, hfg, hg, vg, p; eşleme key p, hf → "hg" sütunu, hg → "hf" sütunu, vg → "vg";
"hfg" sütunu kullanılmaz (abc, ""). p 1, 3; "hg" 100, 300; "hf" 2000, 2200; vg 2, 1; enthalpy 0, volume 1.
Girdi HF, Vg, P; P 2 → hf 200; hg 2100; hfg 1900; vg 1.5.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, anahtar, buhar, eslem, ent, hac: {  # noqa: E731
    "table": tablo, "key_column": anahtar, "steam_table": buhar, "steam_columns": eslem,
    "enthalpy_decimals": ent, "volume_decimals": hac}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
CIK = ["hf", "hfg", "hg", "vg"]
BOS = ("", "", "", "")
N = "9" * 32
HG = lambda k="k", hf="hf", hg="hg", vg="vg": {"key": k, "hf": hf, "hg": hg, "vg": vg}  # noqa: E731
HFG = lambda k="k", hf="hf", hfg="hfg", vg="vg": {"key": k, "hf": hf, "hfg": hfg, "vg": vg}  # noqa: E731
KHG = ["k", "hf", "hg", "vg"]
KHFG = ["k", "hf", "hfg", "vg"]
X = lambda *degerler: [[d] for d in degerler]  # noqa: E731
XB = lambda xs, buhar, eslem, ent, hac: B(T(["x"], xs), "x", buhar, eslem, ent, hac)  # noqa: E731

# sözleşme Örnek 1
E1_SUT = ["hat", "p"]
E1_SAT = [["H1", "1"], ["H2", "1.5"], ["H3", "4"], ["H4", "0.5"], ["H5", "5.0"], ["H6", "6"], ["H7", "2.005"]]
ST1_SUT = ["P_bar", "hf", "hg", "vg", "not"]
ST1_SAT = [["1", "400", "2600", "1.6", "a"], ["2", "500", "2700", "0.9", ""], ["5", "650", "2750", "0.4", "x"]]
ST1 = T(ST1_SUT, ST1_SAT)
SC1 = HG("P_bar")
E1 = lambda satirlar, buhar=ST1, eslem=SC1, ent=1, hac=3, sutunlar=E1_SUT: B(  # noqa: E731
    T(sutunlar, satirlar), "p", buhar, eslem, ent, hac)
ST1_DEG = lambda *satirlar: T(ST1_SUT, list(satirlar))  # noqa: E731
H3 = ("600.0", "2133.3", "2733.3", "0.567")
H15 = ("450.0", "2200.0", "2650.0", "1.250")
# sözleşme Örnek 2
E2_SAT = X("100", "101", "99.99", "135", "120.0", "150.5", "141")
ST2 = T(["T_C", "h_f", "h_fg", "v_g"], [["100", "420", "2250", "1.7"], ["120", "500", "2200", "0.9"],
                                       ["150", "630", "2110", "0.4"]])
SC2 = HFG("T_C", "h_f", "h_fg", "v_g")
E2 = lambda satirlar, buhar=ST2: B(T(["T"], satirlar), "T", buhar, SC2, 0, 4)  # noqa: E731

D = T(KHG, [["0", "0", "3", "1"], ["3", "1", "4", "2"]])
RE_SAT = [["1"], ["5"], ["4.99999999"], ["0.99999999"], ["5.00000001"]]
VG = lambda ikinci: T(KHG, [["0", "0", "1", "0.00000001"], ["1", "0", "1", ikinci]])  # noqa: E731
KS = lambda ilk, ikinci: T(KHG, [[ilk, "10", "30", "2"], [ikinci, "20", "50", "1"]])  # noqa: E731
FD = T(KHG, [["0", "0.00000001", "1.00000001", "0.00000004"],
             ["0.00000004", "0.00000005", "1.00000009", "0.00000008"]])
EQ_ST = ST1_DEG(["001", "0400.0", "2600", "1.60", "a"], ["2.0", "500", "02700.00", "0.9", ""],
                ["05", "650", "2750", "0.400", "x"])
EQ_SAT = [["Q1", "1.00"], ["Q2", "05.0"], ["Q3", "002"], ["Q4", "1.5"]]
UC_ST = T(["vf", "T", "h1", "h2", "v", "aciklama"], [["", "100", "420", "2250", "1.7", "abc"],
                                                    ["0,001", "120", "500", "2200", "0.9", ""]])
UC_SAT = [["a", "110", ""], ["b", "100", "1e3"]]
NM_ST = T(KHG, [["100", "400", "2670", "1.7"], ["200", "850", "2790", "0.13"], ["300", "1340", "2750", "0.02"]])
NC_ST = T(["hf", "hfg", "hg", "vg", "p"], [["2000", "abc", "100", "2", "1"], ["2200", "", "300", "1", "3"]])

VEKTORLER = [
    # bölümler
    {"id": "hg-given", "case": "typical", "covers": ["half-up-tie", "hg-given", "table-range-ends",
                                                     "unused-columns"],
     "oracle": "hg-given", "input": E1(E1_SAT),
     "expected": SONUC(E1_SUT + CIK, EK(E1_SAT, [
         ("400.0", "2200.0", "2600.0", "1.600"), H15, H3, BOS, ("650.0", "2100.0", "2750.0", "0.400"), BOS,
         ("500.3", "2199.8", "2700.1", "0.899")]))},
    {"id": "hfg-given", "case": "typical", "covers": ["half-up-tie", "hfg-given", "table-range-ends"],
     "oracle": "hfg-given", "input": E2(E2_SAT),
     "expected": SONUC(["T"] + CIK, EK(E2_SAT, [
         ("420", "2250", "2670", "1.7000"), ("424", "2248", "2672", "1.6600"), BOS, ("565", "2155", "2720", "0.6500"),
         ("500", "2200", "2700", "0.9000"), BOS, ("591", "2137", "2728", "0.5500")]))},
    # sınırlar
    {"id": "enthalpy-decimals-eight", "case": "boundary", "covers": ["decimals-range", "steam-table-min-rows"],
     "oracle": "decimals-range", "input": XB(X("1", "2"), D, HG(), 8, 0),
     "expected": SONUC(["x"] + CIK, EK(X("1", "2"), [("0.33333333", "3.00000000", "3.33333333", "1"),
                                                     ("0.66666667", "3.00000000", "3.66666667", "2")]))},
    {"id": "volume-decimals-eight", "case": "boundary", "covers": ["decimals-range", "steam-table-min-rows"],
     "oracle": "decimals-range", "input": XB(X("1", "2"), D, HG(), 0, 8),
     "expected": SONUC(["x"] + CIK, EK(X("1", "2"), [("0", "3", "3", "1.33333333"), ("1", "3", "4", "1.66666667")]))},
    {"id": "enthalpy-decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": XB(X("1"), D, HG(), 9, 0)},
    {"id": "volume-decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": XB(X("1"), D, HG(), 0, -1)},
    {"id": "table-range-ends", "case": "boundary", "covers": ["table-range-ends"], "oracle": "table-range-ends",
     "input": E1(RE_SAT, sutunlar=["p"]),
     "expected": SONUC(["p"] + CIK, EK(RE_SAT, [("400.0", "2200.0", "2600.0", "1.600"),
                                                ("650.0", "2100.0", "2750.0", "0.400"),
                                                ("650.0", "2100.0", "2750.0", "0.400"), BOS, BOS]))},
    {"id": "steam-table-no-rows", "case": "invalid", "covers": ["no-rows", "steam-table-min-rows"],
     "oracle": "sozlesme", "input": E2([], T(["T_C", "h_f", "h_fg", "v_g"], []))},
    {"id": "vg-tiny", "case": "boundary", "covers": ["vg-positive"], "oracle": "vg-positive",
     "input": XB(X("0", "0.5", "1"), VG("0.00000003"), HG(), 0, 8),
     "expected": SONUC(["x"] + CIK, EK(X("0", "0.5", "1"), [("0", "1", "1", "0.00000001"),
                                                            ("0", "1", "1", "0.00000002"),
                                                            ("0", "1", "1", "0.00000003")]))},
    {"id": "vg-zero", "case": "invalid", "covers": ["vg-positive"], "oracle": "sozlesme",
     "input": XB(X("0"), VG("0"), HG(), 0, 8)},
    {"id": "key-tiny-step", "case": "boundary", "covers": ["key-strictly-increasing"],
     "oracle": "key-strictly-increasing", "input": XB(X("1", "1.00000001"), KS("1", "1.00000001"), HG(), 0, 0),
     "expected": SONUC(["x"] + CIK, EK(X("1", "1.00000001"), [("10", "20", "30", "2"), ("20", "30", "50", "1")]))},
    {"id": "key-duplicate", "case": "invalid", "covers": ["key-strictly-increasing"], "oracle": "sozlesme",
     "input": E1(E1_SAT, ST1_DEG(ST1_SAT[0], ST1_SAT[1], ["2.0", "650", "2750", "0.4", "x"]))},
    {"id": "key-negative-zero-duplicate", "case": "invalid", "covers": ["key-strictly-increasing"],
     "oracle": "sozlesme", "input": XB(X("0"), KS("-0", "0"), HG(), 0, 0)},
    {"id": "key-not-increasing", "case": "invalid", "covers": ["key-strictly-increasing"], "oracle": "sozlesme",
     "input": E1(E1_SAT, ST1_DEG(ST1_SAT[0], ST1_SAT[2], ["2", "500", "2700", "0.9", ""]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "negative-values"],
     "oracle": "integer-digits-max",
     "input": XB(X("0", "1", "0.5"), T(KHG, [["0", "-" + N, "0", "1"], ["1", "0", N + ".4", "2"]]), HG(), 0, 0),
     "expected": SONUC(["x"] + CIK, EK(X("0", "1", "0.5"), [
         ("-" + N, N, "0", "1"), ("0", N, N, "2"), ("-5" + "0" * 31, N, "5" + "0" * 31, "2")]))},
    {"id": "integer-digits-derived-max", "case": "boundary", "covers": ["hfg-given", "integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": XB(X("0", "0.5"), T(KHFG, [["0", "3" + "0" * 31, "6" + "0" * 31, "1"], ["1", "0", "0", "1"]]),
                 HFG(), 0, 0),
     "expected": SONUC(["x"] + CIK, EK(X("0", "0.5"), [
         ("3" + "0" * 31, "6" + "0" * 31, "9" + "0" * 31, "1"),
         ("15" + "0" * 30, "3" + "0" * 31, "45" + "0" * 30, "1")]))},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme",
     "input": XB(X("0"), T(KHG, [["0", N + ".5", N + ".5", "1"], ["1", "0", "0", "1"]]), HG(), 0, 0)},
    {"id": "integer-digits-over-derived", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": XB(X("0"), T(KHG, [["0", "-" + N, "1", "1"], ["1", "0", "1", "1"]]), HG(), 0, 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": XB(X("0.00000001", "0.00000003"), FD, HG(), 8, 8),
     "expected": SONUC(["x"] + CIK, EK(X("0.00000001", "0.00000003"), [
         ("0.00000002", "1.00000001", "1.00000003", "0.00000005"),
         ("0.00000004", "1.00000003", "1.00000007", "0.00000007")]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": E1([["H1", "1.000000001"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["hfg-given", "no-rows"], "oracle": "no-rows",
     "input": E2([]), "expected": SONUC(["T"] + CIK, [])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "negative-values"], "oracle": "half-up-tie",
     "input": XB(X("0", "1", "2"), T(KHG, [["0", "-2.5", "-1", "0.0009"], ["2", "0", "0", "0.0001"]]), HG(), 1, 3),
     "expected": SONUC(["x"] + CIK, EK(X("0", "1", "2"), [("-2.5", "1.5", "-1.0", "0.001"),
                                                          ("-1.3", "0.8", "-0.5", "0.001"),
                                                          ("0.0", "0.0", "0.0", "0.000")]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": XB(X("0", "0.5", "1"), T(KHG, [["-0", "-0.08", "0", "1"], ["1", "-0", "0.1", "1"]]), HG(), 1, 1),
     "expected": SONUC(["x"] + CIK, EK(X("0", "0.5", "1"), [("-0.1", "0.1", "0.0", "1.0"),
                                                            ("0.0", "0.1", "0.1", "1.0"),
                                                            ("0.0", "0.1", "0.1", "1.0")]))},
    {"id": "negative-values", "case": "edge", "covers": ["negative-values"], "oracle": "negative-values",
     "input": XB(X("-5", "-10", "-10.5", "0"),
                 T(KHG, [["-10", "-40", "2500", "200"], ["10", "40", "2540", "100"]]), HG(), 2, 2),
     "expected": SONUC(["x"] + CIK, EK(X("-5", "-10", "-10.5", "0"), [
         ("-20.00", "2530.00", "2510.00", "175.00"), ("-40.00", "2540.00", "2500.00", "200.00"), BOS,
         ("0.00", "2520.00", "2520.00", "150.00")]))},
    {"id": "exact-derived", "case": "edge", "covers": ["exact-derived", "hfg-given"], "oracle": "exact-derived",
     "input": XB(X("1", "2"), T(KHFG, [["0", "0", "0", "1"], ["2", "0.5", "0.5", "1"]]), HFG(), 1, 0),
     "expected": SONUC(["x"] + CIK, EK(X("1", "2"), [("0.3", "0.3", "0.5", "1"), ("0.5", "0.5", "1.0", "1")]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": E1(EQ_SAT, EQ_ST),
     "expected": SONUC(E1_SUT + CIK, EK(EQ_SAT, [("400.0", "2200.0", "2600.0", "1.600"),
                                                 ("650.0", "2100.0", "2750.0", "0.400"),
                                                 ("500.0", "2200.0", "2700.0", "0.900"), H15]))},
    {"id": "unused-columns", "case": "edge", "covers": ["hfg-given", "unused-columns"], "oracle": "unused-columns",
     "input": B(T(["etiket", "T", "bos"], UC_SAT), "T", UC_ST, HFG("T", "h1", "h2", "v"), 0, 2),
     "expected": SONUC(["etiket", "T", "bos"] + CIK, EK(UC_SAT, [("460", "2225", "2685", "1.30"),
                                                                 ("420", "2250", "2670", "1.70")]))},
    {"id": "whitespace-names", "case": "edge", "covers": ["whitespace-names"], "oracle": "whitespace-names",
     "input": B(T([" "], [["1.5"]]), " ", T([" ", "  ", "   ", "    "], [["1", "400", "2600", "1.6"],
                                                                          ["2", "500", "2700", "0.9"]]),
                HG(" ", "  ", "   ", "    "), 1, 3),
     "expected": SONUC([" "] + CIK, [["1.5"] + list(H15)])},
    {"id": "repeated-values", "case": "edge", "covers": ["repeated-values"], "oracle": "repeated-values",
     "input": E1([["A", "4"], ["B", "1.5"], ["C", "4"]]),
     "expected": SONUC(E1_SUT + CIK, EK([["A", "4"], ["B", "1.5"], ["C", "4"]], [H3, H15, H3]))},
    {"id": "non-monotonic-property", "case": "edge", "covers": ["non-monotonic-property"],
     "oracle": "non-monotonic-property", "input": XB(X("150", "250", "200"), NM_ST, HG(), 0, 3),
     "expected": SONUC(["x"] + CIK, EK(X("150", "250", "200"), [("625", "2105", "2730", "0.915"),
                                                                ("1095", "1675", "2770", "0.075"),
                                                                ("850", "1940", "2790", "0.130")]))},
    {"id": "steam-name-collision", "case": "edge", "covers": ["steam-name-collision"],
     "oracle": "steam-name-collision",
     "input": B(T(["HF", "Vg", "P"], [["x", "y", "2"]]), "P", NC_ST, HG("p", "hg", "hf", "vg"), 0, 1),
     "expected": SONUC(["HF", "Vg", "P"] + CIK, [["x", "y", "2", "200", "1900", "2100", "1.5"]])},
    # önkoşullar ve şema (sözleşme Örnek 4)
    {"id": "steam-columns-both", "case": "invalid", "oracle": "sozlesme",
     "input": E1(E1_SAT, eslem={**SC1, "hfg": "not"})},
    {"id": "steam-columns-same-column", "case": "invalid", "oracle": "sozlesme",
     "input": E1(E1_SAT, eslem=HG("P_bar", "hf", "hg", "hf"))},
    {"id": "steam-columns-missing-column", "case": "invalid", "oracle": "sozlesme",
     "input": E1(E1_SAT, eslem=HG("P_bar", "hf", "HG", "vg"))},
    {"id": "hg-cell-whitespace", "case": "invalid", "oracle": "sozlesme",
     "input": E1(E1_SAT, ST1_DEG(ST1_SAT[0], ["2", "500", " 2700", "0.9", ""], ST1_SAT[2]))},
    {"id": "key-cell-comma", "case": "invalid", "oracle": "sozlesme", "input": E1([["H1", "1"], ["H2", "1,5"]])},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": E1([["H1", "1", ""]], sutunlar=["hat", "p", "vg"])},
    {"id": "key-column-missing", "case": "invalid", "oracle": "sozlesme",
     "input": {**E1(E1_SAT), "key_column": "P"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**E1(E1_SAT), "units": "bar"}},
]
