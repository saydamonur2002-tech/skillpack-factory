from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "yarn-count-convert"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Convert a yarn count column between Ne, Nm, tex and denier exactly through tex, and append each target "
            "unit as a new column rounded half-up to a fixed number of decimals in the shared table.")
GOVDE = (
    "Her satırda `value_column` sütunundaki iplik numarasını `from_unit` biriminden `to_units` birimlerine çevirir; "
    "her hedef birim, adı birim kodunun kendisi olan yeni bir sütun olarak `to_units` sırasıyla en sona eklenir. "
    "Kaynak: tex = 1000 m ipliğin gramı; denye = 9000 m ipliğin gramı; Nm = 1 g ipliğin metresi; Ne = 1 lb "
    "ipliğin 840 yardlık çile sayısı; 1 yd = 0.9144 m, 1 lb = 0.45359237 kg (NIST SP 811 Ek B).\n\n"
    "Girdi: `table`, `value_column`, `from_unit`, `to_units`, `decimals`; hepsi zorunlu, başka alan yok.\n\n"
    "- Birim kodları tam olarak `Ne`, `Nm`, `tex`, `denier` (birebir, harf duyarlı; `NE`, `ne`, `Tex`, `den`, "
    "`denye`, `dtex`, `Nec` geçersiz).\n"
    "- `to_units` en az 1 öğe, tekrar yok, `from_unit`'i içermez; sıra çıkış sütun sırasıdır.\n"
    "- Hücre değeri ondalık metin ve > 0; katlı gösterim (`30/1`, `2/40`, `Ne 30`) geçersiz. Kat hesabı, kamgarn, "
    "keten numaraları ve dtex kapsam dışıdır.\n"
    "- Hesap tex üzerinden, kesin kesirle; yaklaşık katsayı yok, ara yuvarlama yok. K = 453592.37 / 768.096 = "
    "32399455 / 54864 (≈ 590.54124745). Girişten tex: tex → v; denier → v / 9; Nm → 1000 / v; Ne → K / v. "
    "Tex'ten hedef: tex → t; denier → 9t; Nm → 1000 / t; Ne → K / t.\n"
    "- Yazım: `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `11.1105` → `11.111`), her zaman tam "
    "`decimals` basamakla (`decimals` 0 ise nokta yok); sıfır `0` / `0.00`, `-0` yazılmaz.\n"
    "- `decimals` JSON tam sayısı, 0–8 (`2.0`, `\"2\"`, `true`, `9`, `-1` geçersiz); `decimals`, `from_unit`, "
    "`to_units` satır olmasa da doğrulanır.\n"
    "- Çıkış: girdi sütunları ve hücreleri değişmeden, ardından hedef sütunlar. Satır sayısı ve sırası değişmez; "
    "satırlar bağımsızdır. Hedef sütun adlarından biri girdi tablosunda varsa girdi geçersizdir. Satırsız tablo: "
    "yalnız hedef sütun adları eklenir.\n"
    "- Sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`; `-0` sıfırdır (> 0 olmadığından geçersiz); boş, "
    "boşluklu, `+30`, `.5`, `30.`, `30,5`, `3e1` geçersiz.\n\n"
    "Önkoşullar: ortak tablo (en az bir sütun, boş olmayan benzersiz adlar, her satır başlık genişliğinde); ad "
    "eşleşmesi birebir ve harf duyarlı; `value_column` tabloda vardır; diğer sütunlar denetlenmez ve aynen taşınır. "
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
BIRIM = {"enum": ["Ne", "Nm", "tex", "denier"]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "value_column", "from_unit", "to_units", "decimals"],
    "description": ("İplik tablosu, numara sütunu, kaynak birim, hedef birimler (Ne, Nm, tex, denier) ve kesir "
                    "basamağı (half_up)."),
    "properties": {
        "table": TABLO, "value_column": SUTUN_ADI, "from_unit": BIRIM,
        "to_units": {"type": "array", "minItems": 1, "uniqueItems": True, "items": BIRIM},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["from-Ne", "from-Nm", "from-denier", "from-tex"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "to-units-rules",
            "value-positive"]
UCLAR = ["decimal-forms", "duplicate-rows", "exact-constant", "half-up-tie", "target-name-conflict",
         "unchecked-columns", "whitespace-name", "zero-result"]
KAPSAM = {
    "from-Ne": "Ne 30 → Nm, tex, denier (pamuk ipliği).",
    "from-denier": "Denye 150 → Ne, tex (filament).",
    "from-tex": "Tex 1.2345 ve 20 → denier, Nm.",
    "from-Nm": "Nm 50 → tex, Ne, denier.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT (satırsız tabloda da).",
    "value-positive": "En küçük değer `0.00000001` geçerli (en büyük sonuçlar ≈ 5.3 × 10^11); `0` ve `-0` "
                      "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli (tex 1…1 → denier 9…9); 33 basamaklı sonuç (tex 1…12 → "
                          "denier, Ne 9…9 → Nm) INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı değer kesin çevrilir; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız hedef sütun adları; `decimals`, `from_unit`, `to_units` yine doğrulanır.",
    "to-units-rules": "Tek hedef geçerli; boş liste, tekrar, `from_unit`'i içeren liste ve bilinmeyen kod INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 11.1105 → 11.111, 0.625 → 0.63, 0.125 → 0.13, 0.005 → 0.01, 0.015 → "
                   "0.02; K içeren 1714.5 → 1715.",
    "exact-constant": "Kesin K = 32399455/54864: Ne 1 → tex 590.54124745 (8 basamak), yaklaşık 590.5 değil.",
    "zero-result": "Sıfıra yuvarlanan sonuç `0.00` / `0.00000000` yazılır.",
    "decimal-forms": "`30`, `030`, `30.0`, `30.00000000` aynı sonucu verir; hücreler olduğu gibi kalır.",
    "duplicate-rows": "Aynı değer iki kez: iki satır da ayrı çevrilir.",
    "target-name-conflict": "Yalnız hedef sütun adı çakışması geçersizdir: `Ne` adlı kaynak sütun ve hedeflenmeyen "
                            "`tex` sütunu geçerli; tabloda `Nm` varken `Nm` hedefi INVALID_INPUT.",
    "unchecked-columns": "Diğer sütunlardaki boş ve metin hücreler denetlenmez, aynen taşınır.",
    "whitespace-name": "Yalnız boşluk adı `\" \"` değer sütunu olarak eşlenir.",
}
ORNEK_GECERLI = "from-Ne"
ORNEK_GECERSIZ = "ply-notation"
OGRETI = ("Dört numara sistemi tex üzerinden birbirine çevrilir: tex ve denye doğrusal (denye = 9 × tex), Nm ve Ne "
          "ters orantılıdır (Nm = 1000 / tex, Ne = K / tex). K, 840 yard ve 1 libre tanımlarından gelen kesin "
          "32399455/54864 kesridir; 590.5 gibi yaklaşık katsayı kullanılmaz. Sonuç yalnız sonda bir kez, yarımda "
          "sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Birim tanımları (tex, denye, Nm, Ne) ve NIST SP 811 (2008) Ek B'deki kesin sabitler: 1 yd = 0.9144 m, "
          "1 lb = 0.45359237 kg (ABD hükümeti belgesi, kamu malı). Beklenen değerler beceri koşusundan önce elle "
          "hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile ayrı bir kesin bölme ve yarım "
          "karşılaştırması yapıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: değer önce kesin tex'e çevrildi, sonra hedefe; K = 453592.37 / 768.096 = 32399455 / 54864 =
590.541247448235…; sonuç `decimals` basamakta, atılan kısım yarıyla karşılaştırılarak `half_up` yuvarlandı.

Sözleşmenin sessiz kaldığı ya da çelişen noktalar (bunlar için vektör yazılmadı):
- 32 tam basamak kuralı "sonucun tam kısmı" der; yuvarlamayla 10^32'ye ulaşan sonucu (ör. tex
  11111111111111111111111111111111.11111111 → denier, `decimals` 0) söylemez. Yalnız `decimals` 8 ile kesin 32
  basamaklı hali sınandı.
- Sözleşmedeki "en büyük sonuç ≈ 5.3 × 10^11" notu yalnız küçük girdiler için doğrudur: 32 basamaklı tex → denier
  (× 9) ve Ne → Nm (× 1.69) 33 basamağa çıkar. Bağlayıcı kural (32 basamak) uygulandı.
- `decimals` `2.0` ve yinelenen JSON anahtarı JCS vektör dosyasında ifade edilemez (2.0 → 2).

## from-Ne
Sözleşme Örnek 1. tex = K / 30 = 19.684708248… → 19.68; Nm = 30000 / K = 50.800854521… → 50.80;
denier = 9K / 30 = 177.162374234… → 177.16.

## from-denier
Sözleşme Örnek 2. tex = 150 / 9 = 16.666… → 16.67; Ne = 9K / 150 = 35.432474846… → 35.43.

## from-tex
Sözleşme Örnek 3. C: denier = 9 × 1.2345 = 11.1105 → 11.111 (tam yarı); Nm = 1000 / 1.2345 = 810.044552… →
810.045. D: denier 180 → 180.000; Nm 50 → 50.000.

## from-Nm
Nm 50 → tex = 1000 / 50 = 20 → 20.00; Ne = K / 20 = 29.527062372… → 29.53; denier = 180 → 180.00.

## decimals-range
Ne 30, decimals 0: tex 19.68… → 20; Nm 50.80… → 51; denier 177.16… → 177 (nokta yok).
Ne 30, decimals 8: tex 19.68470824|82… → 19.68470825; Nm 50.80085452|13… → 50.80085452; denier
177.16237423|36… → 177.16237423. Ne 1: tex = K = 590.54124744|82… → 590.54124745; Nm = 1000 / K =
1.69336181|73… → 1.69336182; denier = 9K = 5314.87122703|41… → 5314.87122703.
decimals 9, -1, "2" → INVALID_INPUT.

## value-positive
tex 0.00000001 → Nm = 10^11 → 100000000000.00; Ne = K × 10^8 = 59054124744.823… → 59054124744.82;
denier = 9 × 10^-8 → 0.00.
Ne 0.00000001 → tex = K × 10^8 → 59054124744.82; denier = 9K × 10^8 = 531487122703.41… → 531487122703.41;
Nm = 10^-5 / K → 0.00. Değer 0 ve -0 → INVALID_INPUT.

## integer-digits-max
tex 11111111111111111111111111111111 (32 bir) → denier × 9 = 99999999999999999999999999999999 (32 dokuz), decimals
0 → geçerli. tex 11111111111111111111111111111111.11111111 → denier = 99999999999999999999999999999999.99999999,
decimals 8 → kesin, geçerli. tex 11111111111111111111111111111112 → denier 100000000000000000000000000000008 (33
basamak) → INVALID_INPUT. Ne 99999999999999999999999999999999 → Nm = 1000 × N / K ≈ 1.693 × 10^32 (33 basamak) →
INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı değerler value-positive ve integer-digits-max bölümlerinde. 30.000000001 → INVALID_INPUT.

## no-rows
Satırsız tablo, Ne → [Nm, tex]: columns [iplik, numara, Nm, tex], rows []. Satırsızken decimals 9 ya da
to_units [Ne] (kaynakla aynı) → INVALID_INPUT.

## to-units-rules
denier 75 → [Nm] decimals 1: tex = 75 / 9; Nm = 9000 / 75 = 120 → 120.0. Boş liste, [tex, tex], [Ne] (kaynak Ne),
[dtex] → INVALID_INPUT.

## half-up-tie
tex → Nm, decimals 2: 1600 → 0.625 → 0.63; 8000 → 0.125 → 0.13; 16 → 62.5 → 62.50.
denier → tex, decimals 2: 0.045 → 0.005 → 0.01; 0.135 → 0.015 → 0.02; 0.0405 → 0.0045 → 0.00 (yarının altı).

## exact-constant
Ne 1012.48296875 → Nm = 1000 × 1012.48296875 × 54864 / 32399455. 1012.48296875 = 101248296875 / 10^8 ve
101248296875 = 6479891 × 15625; 32399455 = 5 × 6479891 → Nm = 54864 × 15625 / (5 × 10^5) = 3429 / 2 = 1714.5
(tam yarı) → decimals 0 → 1715. Ayrıca Ne 1 bölümü decimals-range'de.

## zero-result
tex 99999999999999999999999999999999 → Nm = 1000 / N ≈ 10^-29 → 0.00000000; Ne = K / N ≈ 5.9 × 10^-30 →
0.00000000 (decimals 8).

## decimal-forms
Ne 30, 030, 30.0, 30.00000000 ve yine 30 → tex = K / 30 = 19.6847|08… → 19.6847 (decimals 4); hücreler aynen.

## duplicate-rows
decimal-forms vektöründe 30 iki kez gelir; iki satır da 19.6847.

## target-name-conflict
Tablo [Ne, tex, not]; value_column Ne, from Ne, to [Nm, denier], decimals 2: 30 → Nm 50.80, denier 177.16.
`tex` sütunu hedef değil, çakışma yok; `tex` hücresi `x` ve `not` hücresi boş denetlenmez. Tabloda `Nm` varken
hedef Nm → INVALID_INPUT.

## unchecked-columns
target-name-conflict vektöründe.

## whitespace-name
value_column " ", from Nm 34 → [tex, denier] decimals 1: tex = 1000 / 34 = 29.41… → 29.4; denier = 9000 / 34 =
264.70… → 264.7.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, deger, kaynak, hedef, ondalik: {  # noqa: E731
    "table": tablo, "value_column": deger, "from_unit": kaynak, "to_units": hedef, "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
IN = ["iplik", "numara"]
NE30 = lambda hucre="30", **k: B(T(IN, [["A", hucre]]), "numara", k.get("kaynak", "Ne"),  # noqa: E731
                                 k.get("hedef", ["Nm", "tex", "denier"]), k.get("ondalik", 2))
TEXN = lambda satirlar, hedef, ondalik: B(T(IN, satirlar), "numara", "tex", hedef, ondalik)  # noqa: E731
BIR = "1" * 32
DOKUZ = "9" * 32
D8 = [["A", "30"], ["B", "1"]]
FORMLAR = [["A", "30"], ["B", "030"], ["C", "30.0"], ["D", "30.00000000"], ["E", "30"]]
VEKTORLER = [
    {"id": "from-Ne", "case": "typical", "covers": ["from-Ne"], "oracle": "from-Ne",
     "input": NE30(), "expected": SONUC(IN + ["Nm", "tex", "denier"], [["A", "30", "50.80", "19.68", "177.16"]])},
    {"id": "from-denier", "case": "typical", "covers": ["from-denier"], "oracle": "from-denier",
     "input": B(T(["iplik", "den"], [["B", "150"]]), "den", "denier", ["Ne", "tex"], 2),
     "expected": SONUC(["iplik", "den", "Ne", "tex"], [["B", "150", "35.43", "16.67"]])},
    {"id": "from-tex", "case": "typical", "covers": ["from-tex", "half-up-tie"], "oracle": "from-tex",
     "input": B(T(["iplik", "tex_no"], [["C", "1.2345"], ["D", "20"]]), "tex_no", "tex", ["denier", "Nm"], 3),
     "expected": SONUC(["iplik", "tex_no", "denier", "Nm"],
                       [["C", "1.2345", "11.111", "810.045"], ["D", "20", "180.000", "50.000"]])},
    {"id": "from-Nm", "case": "typical", "covers": ["from-Nm"], "oracle": "from-Nm",
     "input": B(T(IN, [["E", "50"]]), "numara", "Nm", ["tex", "Ne", "denier"], 2),
     "expected": SONUC(IN + ["tex", "Ne", "denier"], [["E", "50", "20.00", "29.53", "180.00"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": NE30(hedef=["tex", "Nm", "denier"], ondalik=0),
     "expected": SONUC(IN + ["tex", "Nm", "denier"], [["A", "30", "20", "51", "177"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "exact-constant"],
     "oracle": "decimals-range",
     "input": B(T(IN, D8), "numara", "Ne", ["tex", "Nm", "denier"], 8),
     "expected": SONUC(IN + ["tex", "Nm", "denier"],
                       EK(D8, [("19.68470825", "50.80085452", "177.16237423"),
                               ("590.54124745", "1.69336182", "5314.87122703")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": NE30(ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": NE30(ondalik=-1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": NE30(ondalik="2")},
    {"id": "value-minimum-tex", "case": "boundary",
     "covers": ["fraction-digits-max", "value-positive", "zero-result"], "oracle": "value-positive",
     "input": TEXN([["A", "0.00000001"]], ["Nm", "Ne", "denier"], 2),
     "expected": SONUC(IN + ["Nm", "Ne", "denier"],
                       [["A", "0.00000001", "100000000000.00", "59054124744.82", "0.00"]])},
    {"id": "value-minimum-Ne", "case": "boundary", "covers": ["value-positive", "zero-result"],
     "oracle": "value-positive",
     "input": NE30("0.00000001", hedef=["tex", "denier", "Nm"]),
     "expected": SONUC(IN + ["tex", "denier", "Nm"],
                       [["A", "0.00000001", "59054124744.82", "531487122703.41", "0.00"]])},
    {"id": "value-zero", "case": "invalid", "covers": ["value-positive"], "oracle": "sozlesme",
     "input": B(T(IN, [["A", "30"], ["B", "0"]]), "numara", "Ne", ["tex"], 2)},
    {"id": "value-negative-zero", "case": "invalid", "covers": ["value-positive"], "oracle": "sozlesme",
     "input": NE30("-0")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": TEXN([["A", BIR]], ["denier"], 0), "expected": SONUC(IN + ["denier"], [["A", BIR, DOKUZ]])},
    {"id": "integer-digits-max-fraction", "case": "boundary", "covers": ["fraction-digits-max", "integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": TEXN([["A", BIR + ".11111111"]], ["denier"], 8),
     "expected": SONUC(IN + ["denier"], [["A", BIR + ".11111111", DOKUZ + ".99999999"]])},
    {"id": "integer-digits-over-denier", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": TEXN([["A", "1" * 31 + "2"]], ["denier"], 0)},
    {"id": "integer-digits-over-Nm", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": NE30(DOKUZ, hedef=["Nm"], ondalik=0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": NE30("30.000000001")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(IN, []), "numara", "Ne", ["Nm", "tex"], 2), "expected": SONUC(IN + ["Nm", "tex"], [])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(IN, []), "numara", "Ne", ["Nm", "tex"], 9)},
    {"id": "no-rows-to-includes-from", "case": "invalid", "covers": ["no-rows", "to-units-rules"],
     "oracle": "sozlesme", "input": B(T(IN, []), "numara", "Ne", ["Ne"], 2)},
    {"id": "to-units-single", "case": "boundary", "covers": ["to-units-rules"], "oracle": "to-units-rules",
     "input": B(T(IN, [["F", "75"]]), "numara", "denier", ["Nm"], 1),
     "expected": SONUC(IN + ["Nm"], [["F", "75", "120.0"]])},
    {"id": "to-units-empty", "case": "invalid", "covers": ["to-units-rules"], "oracle": "sozlesme",
     "input": NE30(hedef=[])},
    {"id": "to-units-duplicate", "case": "invalid", "covers": ["to-units-rules"], "oracle": "sozlesme",
     "input": NE30(hedef=["tex", "tex"])},
    {"id": "to-units-includes-from", "case": "invalid", "covers": ["to-units-rules"], "oracle": "sozlesme",
     "input": NE30(hedef=["Ne"])},
    {"id": "to-units-unknown", "case": "invalid", "covers": ["to-units-rules"], "oracle": "sozlesme",
     "input": NE30(hedef=["dtex"])},
    {"id": "from-unit-lowercase", "case": "invalid", "oracle": "sozlesme", "input": NE30(kaynak="ne")},
    # uçlar
    {"id": "half-up-tie-Nm", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": TEXN([["A", "1600"], ["B", "8000"], ["C", "16"]], ["Nm"], 2),
     "expected": SONUC(IN + ["Nm"], [["A", "1600", "0.63"], ["B", "8000", "0.13"], ["C", "16", "62.50"]])},
    {"id": "half-up-tie-tex", "case": "edge", "covers": ["half-up-tie", "zero-result"], "oracle": "half-up-tie",
     "input": B(T(IN, [["A", "0.045"], ["B", "0.135"], ["C", "0.0405"]]), "numara", "denier", ["tex"], 2),
     "expected": SONUC(IN + ["tex"], [["A", "0.045", "0.01"], ["B", "0.135", "0.02"], ["C", "0.0405", "0.00"]])},
    {"id": "exact-constant-tie", "case": "edge", "covers": ["exact-constant", "half-up-tie"],
     "oracle": "exact-constant",
     "input": NE30("1012.48296875", hedef=["Nm"], ondalik=0),
     "expected": SONUC(IN + ["Nm"], [["A", "1012.48296875", "1715"]])},
    {"id": "zero-result", "case": "edge", "covers": ["zero-result"], "oracle": "zero-result",
     "input": TEXN([["A", DOKUZ]], ["Nm", "Ne"], 8),
     "expected": SONUC(IN + ["Nm", "Ne"], [["A", DOKUZ, "0.00000000", "0.00000000"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "duplicate-rows"], "oracle": "decimal-forms",
     "input": B(T(IN, FORMLAR), "numara", "Ne", ["tex"], 4),
     "expected": SONUC(IN + ["tex"], EK(FORMLAR, [("19.6847",)] * 5))},
    {"id": "target-name-conflict", "case": "edge", "covers": ["target-name-conflict", "unchecked-columns"],
     "oracle": "target-name-conflict",
     "input": B(T(["Ne", "tex", "not"], [["30", "x", ""]]), "Ne", "Ne", ["Nm", "denier"], 2),
     "expected": SONUC(["Ne", "tex", "not", "Nm", "denier"], [["30", "x", "", "50.80", "177.16"]])},
    {"id": "whitespace-name", "case": "edge", "covers": ["whitespace-name"], "oracle": "whitespace-name",
     "input": B(T(["iplik", " "], [["G", "34"]]), " ", "Nm", ["tex", "denier"], 1),
     "expected": SONUC(["iplik", " ", "tex", "denier"], [["G", "34", "29.4", "264.7"]])},
    # önkoşullar ve şema
    {"id": "target-exists", "case": "invalid", "covers": ["target-name-conflict"], "oracle": "sozlesme",
     "input": B(T(["iplik", "numara", "Nm"], [["A", "30", ""]]), "numara", "Ne", ["Nm", "tex"], 2)},
    {"id": "ply-notation", "case": "invalid", "oracle": "sozlesme", "input": NE30("30/1")},
    {"id": "unknown-value-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IN, [["A", "30"]]), "Numara", "Ne", ["tex"], 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IN, [["A", "30"], ["B"]]), "numara", "Ne", ["tex"], 2)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in NE30().items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**NE30(), "rounding": "half_up"}},
]
