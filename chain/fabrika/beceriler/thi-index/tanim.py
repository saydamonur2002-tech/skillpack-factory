from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "thi-index"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the livestock temperature-humidity index THI from dry-bulb air temperature (degC) and relative "
            "humidity (%) per row, exactly, and append it rounded half-up as a new column of the shared table.")
GOVDE = (
    "Her satırda hava (kuru termometre) sıcaklığı T (°C) ve bağıl nem RH'den (%) sıcaklık-nem indeksini "
    "THI = (1.8·T + 32) − (0.55 − 0.0055·RH) × (1.8·T − 26) ile hesaplar ve sabit adlı `thi` sütunu olarak "
    "tablonun sonuna ekler. Girdi sütunları ve hücreleri, satır sayısı ve sırası değişmez. Kaynak: NRC 1971 ile "
    "yaygınlaşan genel THI denklemi; °F biçimi THI = Tf − (0.55 − 0.55·RH/100) × (Tf − 58) ile cebirsel olarak "
    "aynıdır (Tf = 1.8·T + 32). Sınıflama ve eşik yoktur; yaş termometre, çiy noktası, rüzgâr/radyasyon düzeltmeli "
    "indeksler ve insan ısı indeksi kapsam dışıdır.\n\n"
    "Girdi: `table`, `temperature_column`, `humidity_column` (iki ad farklı) ve `decimals` (0–8 JSON tam sayısı; "
    "`2.0`, `\"2\"`, `true`, `null` geçersiz) zorunlu; başka alan yoktur.\n\n"
    "- Birimler bağlayıcıdır: T °C, RH yüzde (`65` = %65; `0.65` %0.65 okunur). Beceri birim dönüştürmez ve "
    "sezmez.\n"
    "- T: −60 ≤ T ≤ 60; RH: 0 ≤ RH ≤ 100 (uçlar dahil; `100.0` geçerli, `100.01` geçersiz). `-0` sıfırdır.\n"
    "- Hesap kesin kesirle yapılır (kayan nokta yasak, ara yuvarlama yok); kesin THI `decimals` kesir basamağına "
    "`half_up` (tam yarıda sıfırdan uzağa, eksi değerde de mutlak değerce yukarı) yuvarlanır ve tam `decimals` "
    "kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). Eksi THI `-` ile yazılır; sıfıra yuvarlanan değer "
    "`0`, `0.00` gibi yazılır, `-0` yazılmaz. Yazılacak değer 32 tam basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerli); "
    "adı geçen sütunlar tabloda vardır; `thi` tabloda yoktur (birebir eşitlik, `THI` farklı addır); ad eşleşmesi "
    "birebirdir (kırpma, normalleştirme yok, harf duyarlı); her satır başlık genişliğindedir; adı geçmeyen sütunlar "
    "denetlenmez ve aynen taşınır; satırlar bağımsızdır, teklik denetimi yoktur. Kurala uymayan tek bir hücre ya da "
    "alan bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız `thi` adı eklenir; `decimals`, sütun varlığı ve "
    "ad çakışması yine denetlenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "temperature_column", "humidity_column", "decimals"],
    "description": "Tablo, sıcaklık (°C) ve bağıl nem (%) sütunlarının adları, kesir basamağı.",
    "properties": {
        "table": TABLO, "temperature_column": SUTUN_ADI, "humidity_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["hourly-readings", "poultry-house"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "humidity-range", "integer-digits-max", "no-rows",
            "temperature-range"]
UCLAR = ["carry-rounding", "duplicate-rows", "equal-decimal-forms", "exact-name-match", "half-up-tie",
         "negative-half-up", "negative-zero", "rh-fraction-literal", "untouched-columns"]
KAPSAM = {
    "hourly-readings": "Sözleşmenin Örnek 1'i: saatlik T/RH okumaları, `decimals` 2; sıcak-nemli, doygun, soğuk, "
                       "kuru ve elde taşıyan satırlar.",
    "poultry-house": "Sözleşmenin Örnek 2'si: kümes okumaları, `decimals` 1 ve 4; eksi THI ve adı geçmeyen boş hücre.",
    "temperature-range": "T −60 ve 60 (ve `60.0`, `-60.00000000`) geçerli, THI uçları −76 ve 140; `60.00000001` ve "
                         "`-60.00000001` INVALID_INPUT.",
    "humidity-range": "RH 0, 100, `100.0`, `100.00000000`, `-0`, `-0.0`, `0.00000001`, `99.99999999` geçerli; "
                      "`100.00000001` ve `-0.00000001` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9, -1, `\"2\"` ve eksik alan INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı T ve RH kesin işlenir; 9 kesir basamaklı hücre INVALID_INPUT.",
    "integer-digits-max": "Baştaki sıfırlarla 32 tam basamaklı T ve RH geçerli; 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `thi` eklenir; `decimals` 9, tabloda `thi` ve bilinmeyen sütun yine "
               "INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 32.45 → 32.5, 31.55 → 31.6, 36.5 → 37, 71.88025 → 71.8803.",
    "negative-half-up": "Eksi tam yarıda mutlak değerce yukarı: −13.05 → −13.1, −4.45 → −4.5, −8.5 → −9.",
    "negative-zero": "Sıfıra yuvarlanan eksi THI `0` ve `0.00` yazılır (`-0` değil); `-0` girdi hücresi aynen kalır.",
    "carry-rounding": "Yuvarlamada elde tam kısma geçer: 57.999964 → 58.00, 99.995 → 100.00, "
                      "−2.29999999927 → −2.30000000.",
    "equal-decimal-forms": "`030.0`, `060`, `30.00000000`, `-010`, `050.000`, `-0.0` sayısal değeriyle işlenir; "
                           "hücreler olduğu gibi kalır.",
    "untouched-columns": "Adı geçmeyen sütunlarda boş, sayı olmayan, `1e1`, boşluk hücreleri denetlenmez, aynen "
                         "taşınır.",
    "exact-name-match": "`t` ile `T` farklı; yalnız boşluk adı `\" \"` geçerli ve eşlenir; tabloda `THI`, `Thi` ve "
                        "`thi ` bulunması `thi` ile çakışmaz.",
    "duplicate-rows": "Birebir aynı satırlar ayrı ayrı hesaplanır; teklik denetimi yok.",
    "rh-fraction-literal": "Kesir yazılmış nem `0.65` %0.65 okunur (THI 70.7001), %65 (80.6100) olarak değil.",
}
ORNEK_GECERLI = "hourly-readings"
ORNEK_GECERSIZ = "temperature-above-max"
OGRETI = ("THI, °F'ye çevrilmiş kuru termometre sıcaklığından, nem arttıkça küçülen (0.55 − 0.0055·RH) katsayısıyla "
          "ağırlıklı (Tf − 58) farkı çıkarılarak bulunur; RH 100'de THI yalnız Tf'dir. Hesap kesin kesirle yapılır ve "
          "yalnız sonda bir kez `half_up` ile yuvarlanır. Aralık dışı ya da desene uymayan tek bir hücre bütün "
          "girdiyi reddeder; beceri birim sezmez.")
KAYNAK = ("Denklem: genel hayvan THI denklemi, NRC (1971) \"A Guide to Environmental Research on Animals\" ile "
          "yaygınlaşan; °F biçimi NOAA NWS \"Livestock Weather Safety Index\" ve USDA yayınlarında (kamu malı). "
          "°C biçimi Tf = 1.8·T + 32 konarak cebirle elde edilir. Yuvarlama: ondalık basamağa uygulanmış "
          "roundTiesToAway (IEEE 754-2008). Beklenen değerler beceri koşusundan önce elle (çarpım ve toplama adım "
          "adım) hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile ayrı küçük bir hesap yapıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda: Tf = 1.8·T + 32; a = 0.55 − 0.0055·RH; d = 1.8·T − 26 (= Tf − 58);
THI = Tf − a·d. Kesin değer `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa, eksi değerde mutlak
değerce yukarı) yuvarlanır; tam `decimals` kesir basamağıyla yazılır; sıfır `-0` değil `0` yazılır.
Çıkış: girdi sütunları aynen, sonra `thi`.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- Sonuç `{"table": {...}}` biçimindedir (sözleşmedeki başarı yanıtı).
- `-0.0`, `-0.00000000` desene uyar ve kesin değeri 0'dır; `-0` ile aynı işlenir (kesir çevirmesi gereği).
- 32 tam basamak sınırı desenin tüm rakamlarına (baştaki sıfırlar dahil) uygulanır; bu desenin kendisidir.
- Yazılacak THI'nin 32 tam basamağı aşması verilen aralıklarda olanaksızdır (|THI| ≤ 140); bu kural için vektör
  yazılmadı.
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`, `2`
  olur ve girdi geçerli hâle gelir. Sözleşme `2.0`'ı geçersiz sayar; bu yalnız burada not edilir.
- `true` ve `null` `decimals` değerleri sözleşmede geçersizdir; şema (`integer`) bunları reddeder, ayrıca
  vektör yazılmadı.

## hourly-readings
decimals 2 (sözleşme Örnek 1).
30/60: Tf 86; a 0.55 − 0.33 = 0.22; d 28; a·d 6.16; THI 79.84 → 79.84.
35/80: Tf 95; a 0.11; d 37; 4.07; 90.93 → 90.93.
20/100: Tf 68; a 0; THI 68 → 68.00.
−10/50: Tf 14; a 0.275; d −44; a·d −12.1; 14 + 12.1 = 26.1 → 26.10.
40/0: Tf 104; a 0.55; d 46; 25.3; 78.7 → 78.70.
14.4444/0: 1.8·14.4444 = 25.99992; Tf 57.99992; d −0.00008; a·d −0.000044; THI 57.999964 → 58.00.

## poultry-house
decimals 1 (sözleşme Örnek 2). Adı geçmeyen `not` sütunundaki boş hücre aynen taşınır.
K1 −40/50: Tf −40; a 0.275; d −98; a·d −26.95; THI −40 + 26.95 = −13.05 → tam yarı, mutlak değerce yukarı → −13.1.
K2 26/55: Tf 78.8; a 0.55 − 0.3025 = 0.2475; d 20.8; a·d 5.148; 73.652 → 73.7.
K3 33.3/62.5: Tf 91.94; a 0.55 − 0.34375 = 0.20625; d 33.94; a·d 7.000125; 84.939875 → 84.9.
K4 25.5/45: Tf 77.9; a 0.3025; d 19.9; a·d 6.01975; 71.88025 → 71.9.
decimals 4: K1 −13.0500; K2 73.6520; K3 84.939875 → 5. basamak 7 → 84.9399; K4 71.88025 tam yarı → 71.8803.

## temperature-range
decimals 2.
−60/100: Tf −76; a 0 → −76.00. 60/100: Tf 140 → 140.00 (THI uçları).
60/0: Tf 140; a 0.55; d 82; 45.1; 94.9 → 94.90. −60/0: Tf −76; d −134; a·d −73.7; −76 + 73.7 = −2.3 → −2.30.
`60.0`/`100.0` → 140.00. `-60.00000000`/50: Tf −76; a 0.275; d −134; a·d −36.85; −39.15 → −39.15.
T `60.00000001` (hemen üstü) ve `-60.00000001` (hemen altı) → INVALID_INPUT.

## humidity-range
T 30 (Tf 86, d 28), decimals 1.
RH 0: a 0.55; 15.4; 70.6 → 70.6. RH 100, `100.0`, `100.00000000`: a 0 → 86.0. RH `-0`, `-0.0`: 0 → 70.6.
RH 0.00000001: a 0.549999999945; a·d 15.39999999846; THI 70.60000000154 → 70.6.
RH 99.99999999: a 0.000000000055; a·d 0.00000000154; THI 85.99999999846 → 86.0.
RH `100.00000001` ve `-0.00000001` → INVALID_INPUT.

## decimals-range
decimals 0: 30/60 79.84 → 80; 20/100 68 → 68; 2.5/100: Tf 36.5 (a 0) → tam yarı → 37; −22.5/100: Tf −8.5 →
tam yarı, mutlak değerce yukarı → −9; −10/50 26.1 → 26; −18/100: Tf −0.4 → 0 (`-0` değil). Nokta yazılmaz.
decimals 8 (8 kesir basamaklı hücreler):
12.34567891/33.33333333: 1.8·T 22.222222038; Tf 54.222222038; d −3.777777962; 0.0055·RH 0.183333333315;
a 0.366666666685; a·d −1.38518525280259259597; THI 55.60740729080259259597 → 9. basamak 0 → 55.60740729.
0.00000001/99.99999999: Tf 32.000000018; d −25.999999982; a 0.000000000055; a·d −0.00000000142999999901;
THI 32.00000001942999999901 → 9. basamak 9 → 32.00000002.
−59.99999999/0.00000001: 1.8·T −107.999999982; Tf −75.999999982; d −133.999999982; a 0.549999999945;
a·d −73.69999998273000000099; THI −2.29999999926999999901 → 9. basamak 9, mutlak değerce yukarı, elde →
−2.30000000.
33.3/62.5: 84.939875 → 84.93987500. 14.4444/0: 57.999964 → 57.99996400.
decimals 9, −1, `"2"` ve eksik `decimals` → INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı hücreler decimals-range'in decimals 8 vektöründe işlenir. T `25.123456789` (9 kesir
basamağı) → INVALID_INPUT.

## integer-digits-max
T `00000000000000000000000000000030` (32 basamak = 30), RH `00000000000000000000000000000100` (32 basamak = 100):
Tf 86, a 0 → 86.00. T `-00000000000000000000000000000010` (= −10), RH `00000000000000000000000000000050` (= 50):
26.1 → 26.10. Hücreler aynen kalır. T `000000000000000000000000000000030` (33 basamak) → INVALID_INPUT.

## no-rows
columns [zaman, T, RH], rows [] → columns [zaman, T, RH, thi], rows []. Satırsızken `decimals` 9, tabloda `thi`
adlı sütun, bilinmeyen `temperature_column` → INVALID_INPUT.

## half-up-tie
decimals 1, RH 100 (a 0, THI = Tf):
0.25: Tf 32.45 → tam yarı → 32.5. −0.25: Tf 31.55 → 31.6. −20.25: Tf −4.45 → −4.5.
26/55: 73.652 → 73.7 (yarı değil).

## negative-half-up
poultry-house K1 −13.05 → −13.1; half-up-tie −4.45 → −4.5; decimals-range −8.5 → −9. `half_even` olsaydı
−13.0, −4.4, −8 olurdu.

## negative-zero
decimals 2, RH 100 (THI = Tf):
−17.78: 1.8·T −32.004; Tf −0.004 → 0.00 (`-0.00` değil). −17.7777: −31.99986; Tf 0.00014 → 0.00.
−18: Tf −0.4 → −0.40. −18.5: Tf −1.3 → −1.30.
T `-0`, RH `-0`: Tf 32; a 0.55; d −26; a·d −14.3; THI 46.3 → 46.30; hücreler `-0` olarak kalır.
decimals 0'da −18/100 (−0.4) → 0 (decimals-range vektörü).

## carry-rounding
decimals 2. 37.775/100: 1.8·T 67.995; Tf 99.995 → tam yarı → 100.00 (tam kısım 3 basamağa çıkar).
37.5/100: Tf 99.5 → 99.50. 14.4444/0: 57.999964 → 58.00. Ayrıca decimals 8'de −2.29999999927 → −2.30000000.

## equal-decimal-forms
decimals 2. `030.0`/`060` = 30/60 → 79.84. `30.00000000`/`60.0` → 79.84. `-010`/`050.000` = −10/50 → 26.10.
`-0.0`/`100`: Tf 32, a 0 → 32.00. Hücreler olduğu gibi kalır.

## untouched-columns
decimals 2. Sütunlar id, T, not, RH, x; `not` ve `x` hücreleri (`""`, `abc`, `1e1`, `" "`, `-`) denetlenmez.
22/75: Tf 71.6; a 0.55 − 0.4125 = 0.1375; d 13.6; a·d 1.87; 69.73 → 69.73.
10/20: Tf 50; a 0.44; d −8; a·d −3.52; 53.52 → 53.52.

## exact-name-match
Sütunlar T, t, THI, Thi, " ", "thi "; temperature_column `t`, humidity_column `" "`; decimals 3. `T` sütunundaki
`abc` denetlenmez. `THI`, `Thi`, `thi ` adları `thi` ile çakışmaz; `thi` en sona eklenir.
18.3/47.5: 1.8·T 32.94; Tf 64.94; a 0.55 − 0.26125 = 0.28875; d 6.94; a·d 2.003925; 62.936075 → 62.936.
−40/50: −13.05 → −13.050.

## duplicate-rows
decimals 2. `12:00`, 30, 60 satırı iki kez ve `13:00`, 30, 60 bir kez: her biri ayrı 79.84.

## rh-fraction-literal
decimals 4, T 30 (Tf 86, d 28). RH 0.65: a 0.55 − 0.003575 = 0.546425; a·d 15.2999; THI 70.7001 → 70.7001.
RH 65: a 0.1925; 5.39; 80.61 → 80.6100. Beceri `0.65`'i %65'e çevirmez.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def G(tablo, ondalik, sic="T", nem="RH"):
    return {"table": tablo, "temperature_column": sic, "humidity_column": nem, "decimals": ondalik}


def EK(satirlar, sonuclar):
    return [s + [r] for s, r in zip(satirlar, sonuclar)]


def SONUC(sutunlar, satirlar, sonuclar):
    return {"table": T(sutunlar + ["thi"], EK(satirlar, sonuclar))}


ZTR = ["zaman", "T", "RH"]
TR = ["T", "RH"]
SAAT = [["12:00", "30", "60"], ["13:00", "35", "80"], ["06:00", "20", "100"], ["03:00", "-10", "50"],
        ["14:00", "40", "0"], ["07:00", "14.4444", "0"]]
KUMES_S = ["kumes", "sicaklik", "nem", "not"]
KUMES = [["K1", "-40", "50", ""], ["K2", "26", "55", "a"], ["K3", "33.3", "62.5", ""], ["K4", "25.5", "45", "b"]]
SIC_UC = [["-60", "100"], ["60", "100"], ["60", "0"], ["-60", "0"], ["60.0", "100.0"], ["-60.00000000", "50"]]
NEM_UC = [["30", "0"], ["30", "100"], ["30", "100.0"], ["30", "100.00000000"], ["30", "-0"], ["30", "-0.0"],
          ["30", "0.00000001"], ["30", "99.99999999"]]
ONDALIK0 = [["30", "60"], ["20", "100"], ["2.5", "100"], ["-22.5", "100"], ["-10", "50"], ["-18", "100"]]
ONDALIK8 = [["12.34567891", "33.33333333"], ["0.00000001", "99.99999999"], ["-59.99999999", "0.00000001"],
            ["33.3", "62.5"], ["14.4444", "0"]]
Z32 = "0" * 30
BUYUK = [[Z32 + "30", "0" * 29 + "100"], ["-" + Z32 + "10", Z32 + "50"]]
YARI = [["0.25", "100"], ["-0.25", "100"], ["-20.25", "100"], ["26", "55"]]
SIFIR = [["-17.78", "100"], ["-17.7777", "100"], ["-18", "100"], ["-18.5", "100"], ["-0", "-0"]]
ELDE = [["37.775", "100"], ["37.5", "100"], ["14.4444", "0"]]
BICIM = [["030.0", "060"], ["30.00000000", "60.0"], ["-010", "050.000"], ["-0.0", "100"]]
DIGER_S = ["id", "T", "not", "RH", "x"]
DIGER = [["", "22", "abc", "75", "1e1"], ["r2", "10", " ", "20", "-"]]
AD_S = ["T", "t", "THI", "Thi", " ", "thi "]
AD_R = [["abc", "18.3", "x", "", "47.5", "1"], ["99", "-40", "", "y", "50", ""]]
TEKRAR = [["12:00", "30", "60"], ["12:00", "30", "60"], ["13:00", "30", "60"]]
KESIR = [["30", "0.65"], ["30", "65"]]
BIR = [["12:00", "30", "60"]]

VEKTORLER = [
    {"id": "hourly-readings", "case": "typical", "covers": ["carry-rounding", "hourly-readings"],
     "oracle": "hourly-readings", "input": G(T(ZTR, SAAT), 2),
     "expected": SONUC(ZTR, SAAT, ["79.84", "90.93", "68.00", "26.10", "78.70", "58.00"])},
    {"id": "poultry-house", "case": "typical", "covers": ["negative-half-up", "poultry-house", "untouched-columns"],
     "oracle": "poultry-house", "input": G(T(KUMES_S, KUMES), 1, "sicaklik", "nem"),
     "expected": SONUC(KUMES_S, KUMES, ["-13.1", "73.7", "84.9", "71.9"])},
    {"id": "poultry-house-four-decimals", "case": "typical", "covers": ["half-up-tie", "poultry-house"],
     "oracle": "poultry-house", "input": G(T(KUMES_S, KUMES), 4, "sicaklik", "nem"),
     "expected": SONUC(KUMES_S, KUMES, ["-13.0500", "73.6520", "84.9399", "71.8803"])},
    # sınırlar
    {"id": "temperature-limits", "case": "boundary", "covers": ["temperature-range"], "oracle": "temperature-range",
     "input": G(T(TR, SIC_UC), 2),
     "expected": SONUC(TR, SIC_UC, ["-76.00", "140.00", "94.90", "-2.30", "140.00", "-39.15"])},
    {"id": "temperature-above-max", "case": "invalid", "covers": ["temperature-range"], "oracle": "sozlesme",
     "input": G(T(TR, [["30", "60"], ["60.00000001", "50"]]), 2)},
    {"id": "temperature-below-min", "case": "invalid", "covers": ["temperature-range"], "oracle": "sozlesme",
     "input": G(T(TR, [["-60.00000001", "50"]]), 2)},
    {"id": "humidity-limits", "case": "boundary", "covers": ["humidity-range", "negative-zero"],
     "oracle": "humidity-range", "input": G(T(TR, NEM_UC), 1),
     "expected": SONUC(TR, NEM_UC, ["70.6", "86.0", "86.0", "86.0", "70.6", "70.6", "70.6", "86.0"])},
    {"id": "humidity-above-max", "case": "invalid", "covers": ["humidity-range"], "oracle": "sozlesme",
     "input": G(T(TR, [["30", "100.00000001"]]), 2)},
    {"id": "humidity-below-min", "case": "invalid", "covers": ["humidity-range"], "oracle": "sozlesme",
     "input": G(T(TR, [["30", "-0.00000001"]]), 2)},
    {"id": "decimals-zero", "case": "boundary",
     "covers": ["decimals-range", "half-up-tie", "negative-half-up", "negative-zero"], "oracle": "decimals-range",
     "input": G(T(TR, ONDALIK0), 0), "expected": SONUC(TR, ONDALIK0, ["80", "68", "37", "-9", "26", "0"])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["carry-rounding", "decimals-range", "fraction-digits-max"],
     "oracle": "decimals-range", "input": G(T(TR, ONDALIK8), 8),
     "expected": SONUC(TR, ONDALIK8, ["55.60740729", "32.00000002", "-2.30000000", "84.93987500", "57.99996400"])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(TR, [["30", "60"]]), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(TR, [["30", "60"]]), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(TR, [["30", "60"]]), "2")},
    {"id": "decimals-missing", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": {"table": T(TR, [["30", "60"]]), "temperature_column": "T", "humidity_column": "RH"}},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": G(T(TR, [["25.123456789", "50"]]), 8)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": G(T(TR, BUYUK), 2), "expected": SONUC(TR, BUYUK, ["86.00", "26.10"])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(TR, [["0" * 31 + "30", "60"]]), 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(ZTR, []), 2), "expected": SONUC(ZTR, [], [])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": G(T(ZTR, []), 9)},
    {"id": "no-rows-thi-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(ZTR + ["thi"], []), 2)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(ZTR, []), 2, "sicaklik")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "negative-half-up"], "oracle": "half-up-tie",
     "input": G(T(TR, YARI), 1), "expected": SONUC(TR, YARI, ["32.5", "31.6", "-4.5", "73.7"])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": G(T(TR, SIFIR), 2), "expected": SONUC(TR, SIFIR, ["0.00", "0.00", "-0.40", "-1.30", "46.30"])},
    {"id": "carry-rounding", "case": "edge", "covers": ["carry-rounding"], "oracle": "carry-rounding",
     "input": G(T(TR, ELDE), 2), "expected": SONUC(TR, ELDE, ["100.00", "99.50", "58.00"])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": G(T(TR, BICIM), 2), "expected": SONUC(TR, BICIM, ["79.84", "79.84", "26.10", "32.00"])},
    {"id": "untouched-columns", "case": "edge", "covers": ["untouched-columns"], "oracle": "untouched-columns",
     "input": G(T(DIGER_S, DIGER), 2), "expected": SONUC(DIGER_S, DIGER, ["69.73", "53.52"])},
    {"id": "exact-name-match", "case": "edge", "covers": ["exact-name-match", "untouched-columns"],
     "oracle": "exact-name-match", "input": G(T(AD_S, AD_R), 3, "t", " "),
     "expected": SONUC(AD_S, AD_R, ["62.936", "-13.050"])},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": G(T(ZTR, TEKRAR), 2), "expected": SONUC(ZTR, TEKRAR, ["79.84", "79.84", "79.84"])},
    {"id": "rh-fraction-literal", "case": "edge", "covers": ["rh-fraction-literal"], "oracle": "rh-fraction-literal",
     "input": G(T(TR, KESIR), 4), "expected": SONUC(TR, KESIR, ["70.7001", "80.6100"])},
    # önkoşullar ve şema
    {"id": "thi-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["T", "RH", "thi"], [["30", "60", ""]]), 2)},
    {"id": "same-column-names", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(TR, [["30", "60"]]), 2, "T", "T")},
    {"id": "unknown-humidity-column", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(TR, [["30", "60"]]), 2, "T", "rh")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(T(TR, [["30", "60"]]), 2), "output_column": "THI"}},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(ZTR, BIR + [["13:00", "35", ""]]), 2)},
    {"id": "cell-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(ZTR, BIR + [["13:00", " 30", "60"]]), 2)},
    {"id": "cell-comma", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(ZTR, [["12:00", "30,5", "60"]]), 2)},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(ZTR, [["12:00", "1e1", "60"]]), 2)},
    {"id": "cell-percent", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(ZTR, [["12:00", "30", "65%"]]), 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(ZTR, BIR + [["13:00", "30"]]), 2)},
]
