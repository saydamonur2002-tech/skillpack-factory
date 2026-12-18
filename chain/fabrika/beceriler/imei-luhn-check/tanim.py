from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "imei-luhn-check"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Normalize each IMEI cell of a shared table column, check its 15-digit structure and Luhn check digit, "
            "and append a valid/invalid label (optionally the normalized IMEI and its TAC). Use it for IMEI format checks.")
GOVDE = (
    "Her satırda `imei_column` hücresindeki IMEI dizgisini normalize eder, 15 haneli yapısını ve Luhn kontrol "
    "hanesini denetler ve sonucu `valid_label` ya da `invalid_label` olarak `output_column` adlı yeni sütunla "
    "tablonun sonuna ekler. Kaynak: 3GPP TS 23.003 (IMEI yapısı: 8 haneli TAC, 6 haneli seri, 1 kontrol hanesi) "
    "ve ISO/IEC 7812-1 Ek B Luhn formülü. Bu beceri yalnız biçim ve kontrol hanesi denetimidir: cihazın kayıtlı, "
    "çalıntı ya da kara listede olup olmadığına bakılmaz; TAC'ın gerçek bir üreticiye ya da modele ait olup "
    "olmadığı denetlenmez (gömülü TAC listesi yoktur).\n\n"
    "Girdi: `table`, `imei_column`, `valid_label`, `invalid_label`, `output_column` zorunlu; `normalized_column` "
    "ve `tac_column` isteğe bağlı; başka alan yoktur.\n\n"
    "- Normalizasyon: hücreden yalnız U+002D (tire, `-`) ve U+0020 (boşluk), nerede ve kaç tane olursa olsun, "
    "silinir. Başka hiçbir karakter (sekme, satır sonu, bölünmez boşluk, nokta, eğik çizgi, başka tire türleri) "
    "silinmez ve yok sayılmaz. Harf dönüşümü yapılmaz.\n"
    "- Geçerlilik: normalize dizgi tam 15 karakterdir, her karakter ASCII rakamdır (`0`–`9`; tam genişlikli ya da "
    "başka yazı sistemi rakamları rakam sayılmaz) ve Luhn koşulu tutar; aksi halde geçersizdir. Boş hücre ve "
    "yalnız tire/boşluktan oluşan hücre geçersizdir. 14 haneli (kontrol hanesiz) ve 16 haneli (IMEISV) girdi "
    "geçersizdir; kontrol hanesi tamamlanmaz, ayrı kip yoktur.\n"
    "- Luhn koşulu: rakamlar soldan d1…d15. Çift sıradaki d2, d4, …, d14 ikiyle çarpılır; çarpım 9'dan büyükse 9 "
    "çıkarılır. Bu değerlerle tek sıradaki d1, d3, …, d13 toplanır: S. Geçerlilik d15 = (10 − S mod 10) mod 10 "
    "ise vardır.\n"
    "- Bozuk biçimli ya da kontrol hanesi tutmayan IMEI satırda `invalid_label` ile bildirilir, girdiyi geçersiz "
    "yapmaz. Satırlar bağımsızdır; aynı IMEI'nin birden çok satırda geçmesi denetlenmez.\n"
    "- Çıkış: girdi sütunları ve satırları aynı sırayla, değişmeden; en sona sırasıyla `output_column`, "
    "(verilmişse) `normalized_column`, (verilmişse) `tac_column`. Geçerli satırda `normalized_column` 15 haneli "
    "normalize dizgi, `tac_column` onun ilk 8 hanesidir; geçersiz satırda ikisi de `\"\"`.\n\n"
    "Önkoşullar: `valid_label` ve `invalid_label` boş olmayan, en az bir boşluk dışı karakter içeren ve birbirinden "
    "farklı (birebir) dizgilerdir; hücreye birebir yazılır. İstekteki her sütun adı en az bir boşluk dışı karakter "
    "içerir (bütün karakterleri `str.isspace()` anlamında boşluk olan ad geçersizdir); adlar kırpılmaz, "
    "karşılaştırma birebir ve harf duyarlıdır. `output_column` ve verilmişse `normalized_column` ile `tac_column` "
    "birbirinden farklıdır ve tabloda yoktur; `imei_column` tabloda vardır. Her satır başlık genişliğindedir; her "
    "hücre JSON dizgisidir. Adı geçmeyen sütunların hücreleri denetlenmez ve aynen kopyalanır. İstek alanları "
    "satır olmasa da doğrulanır. Satırsız tablo: yalnız yeni sütun adları eklenir, `rows` boş kalır. Kurala "
    "uymayan istek ya da tablo INVALID_INPUT verir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "imei_column", "valid_label", "invalid_label", "output_column"],
    "description": "IMEI tablosu, IMEI sütununun adı, geçerli ve geçersiz etiketleri, sonuç sütununun adı; "
                   "isteğe bağlı normalize IMEI ve TAC sütun adları.",
    "properties": {
        "table": TABLO, "imei_column": SUTUN_ADI,
        "valid_label": {"type": "string", "minLength": 1}, "invalid_label": {"type": "string", "minLength": 1},
        "output_column": SUTUN_ADI, "normalized_column": SUTUN_ADI, "tac_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-optional-columns", "no-optional-columns", "one-optional-column"]
SINIRLAR = ["ascii-digits", "check-digit-range", "digit-count", "empty-cell", "label-rules", "name-rules",
            "no-rows"]
UCLAR = ["duplicate-imeis", "exact-labels", "exact-names", "luhn-doubling", "non-digit-characters",
         "other-characters-kept", "separator-removal", "transposition-09-90", "unnamed-columns"]
KAPSAM = {
    "all-optional-columns": "Üç yeni sütun (`check`, `imei_norm`, `tac`): düz, tireli, boşluklu geçerli IMEI; "
                            "yanlış kontrol hanesi, 14 hane ve harf geçersiz; geçersiz satırda iki ek sütun `\"\"`.",
    "no-optional-columns": "Yalnız `output_column`: tek yeni sütun, etiketler birebir yazılır.",
    "one-optional-column": "Yalnız `normalized_column` ya da yalnız `tac_column`: verilen tek ek sütun "
                           "`output_column`'dan hemen sonra.",
    "digit-count": "Normalize 15 hane geçerli; 14 ve 16 hane (IMEISV) geçersiz; 15 karakterli ama boşluk silinince "
                   "14 haneli hücre geçersiz; 16 karakterli ama tire silinince 15 haneli hücre geçerli.",
    "check-digit-range": "Kontrol hanesi 0 (`018000000000000`, `000000000000000`) ve 4 (`999999999999994`) "
                         "geçerli; bir fazlası ve eksiği geçersiz.",
    "ascii-digits": "Tam genişlikli, Arap-Hint ve üst simge rakamlar rakam sayılmaz; aynı IMEI ASCII rakamla "
                    "geçerli.",
    "empty-cell": "Boş hücre, yalnız tire, yalnız boşluk ve karışık tire/boşluk hücreleri geçersiz; tek rakam da "
                  "geçersiz.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adları eklenir; eşit etiketler, tabloda var olan "
               "`output_column` ve tabloda olmayan `imei_column` satır olmasa da INVALID_INPUT.",
    "label-rules": "Tek karakterli etiketler (`1`, `0`) geçerli; boş, yalnız boşluk ve birbirine eşit etiketler "
                   "INVALID_INPUT.",
    "name-rules": "Tek karakterli yeni ad geçerli; yalnız U+0020 ya da yalnız U+00A0 (`str.isspace()`) olan ad, "
                  "birbirine eşit yeni adlar, tabloda var olan yeni ad ve tabloda olmayan `imei_column` "
                  "INVALID_INPUT.",
    "separator-removal": "Tire ve boşluk her yerde ve her sayıda silinir: baş, son, çift, her hane arasında.",
    "other-characters-kept": "Sekme, satır sonu, bölünmez boşluk, ince boşluk, nokta, eğik çizgi, alt çizgi, "
                             "U+2010, U+2013, U+2212 silinmez: geçersiz.",
    "non-digit-characters": "Büyük `O`, küçük `a`, büyük `E` ve baştaki `+` geçersiz; harf dönüşümü yok.",
    "luhn-doubling": "Yalnız çift sıradaki haneler ikilenir: tek sıradakileri ikileyen yanlış formülün kabul "
                     "edeceği `010000000000009` geçersiz, `010000000000008` geçerli; 9'dan büyük çarpımlar.",
    "transposition-09-90": "`09` ↔ `90` yer değiştirmesi Luhn toplamını değiştirmez: iki biçim de geçerli; başka "
                           "bir komşu yer değiştirme geçersiz.",
    "duplicate-imeis": "Aynı IMEI üç satırda (biri tireli) ve yanlış IMEI iki satırda: her satır ayrı etiketlenir.",
    "exact-labels": "`OK` ile `ok` farklı etiketlerdir; ` geçerli ` gibi boşluklu etiket hücreye aynen yazılır.",
    "exact-names": "`IMEI`, `imei ` ve ` tac` tablodaki `imei`'den farklı yeni adlardır (kırpma ve harf "
                   "dönüşümü yok).",
    "unnamed-columns": "IMEI sütunu ortada; diğer sütunlardaki boş, boşluk, harf ve IMEI'ye benzeyen hücreler "
                       "denetlenmez, aynen taşınır.",
}
ORNEK_GECERLI = "all-optional-columns"
ORNEK_GECERSIZ = "labels-equal"
OGRETI = ("IMEI 15 hanedir: 8 haneli TAC, 6 haneli seri ve Luhn kontrol hanesi. Önce yalnız tire ve boşluk "
          "silinir; geriye tam 15 ASCII rakam kalmalıdır. Soldan çift sıradaki haneler ikilenir (9'dan büyükse 9 "
          "çıkarılır), tek sıradakilerle toplanır; kontrol hanesi toplamı 10'un katına tamamlar. Tutmayan IMEI bir "
          "bulgudur: satır geçersiz etiketi alır, girdi reddedilmez; girdiyi yalnız istek ve tablo kuralları "
          "geçersiz kılar.")
KAYNAK = ("Yapı: 3GPP TS 23.003 IMEI tanımı (TAC 8, seri 6, kontrol hanesi 1); kontrol hanesi: ISO/IEC 7812-1 Ek B "
          "Luhn formülü, H. P. Luhn ABD patenti 2,950,048 (1960, süresi dolmuş); ikisi de sözleşmedeki atıfla, metin "
          "ya da kod alınmadı. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı: her IMEI için çift sıradaki "
          "haneler ikilenip 9 çıkarıldı, tek sıradakilerle toplandı ve S mod 10'dan kontrol hanesi bulundu; yalnız "
          "aritmetik denetimi için ayrı küçük bir toplama hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her IMEI hücresinden yalnız U+002D ve U+0020 silindi; kalan dizgi tam 15 ASCII rakam değilse
geçersiz. 15 rakamda d2, d4, …, d14 ikilendi (9'dan büyükse 9 çıkarıldı), d1, d3, …, d13 ile toplandı: S;
beklenen kontrol hanesi (10 − S mod 10) mod 10 ve d15 ile karşılaştırıldı. Çıktıda girdi sütunları ve hücreleri
aynen, sonra `output_column`, verilmişse `normalized_column`, verilmişse `tac_column`; geçersiz satırda iki ek
sütun `""`.

Kullanılan Luhn hesapları (ilk 14 hane; çift sıra → ikilenmiş; tek sıra; S; kontrol hanesi):
- 01493287105662: çift 1 9 2 7 0 6 2 → 2 9 4 5 0 3 4 = 27; tek 0 4 3 8 1 5 6 = 27; S 54 → 6.
  `014932871056626` geçerli, TAC `01493287`; `014932871056627` geçersiz.
- 99104027315883: çift 9 0 0 7 1 8 3 → 9 0 0 5 2 7 6 = 29; tek 9 1 4 2 3 5 8 = 32; S 61 → 9.
  `991040273158839` geçerli, TAC `99104027`.
- 99876543210987: çift 9 7 5 3 1 9 7 → 9 5 1 6 2 9 5 = 37; tek 9 8 6 4 2 0 8 = 37; S 74 → 6.
  `998765432109876` geçerli, TAC `99876543`.
- 01800000000000: çift 1 0 0 0 0 0 0 → 2; tek 0 8 0 0 0 0 0 = 8; S 10 → 0. `018000000000000` geçerli,
  `018000000000001` ve `018000000000009` geçersiz.
- 00000000000000: S 0 → 0. `000000000000000` geçerli (TAC `00000000`).
- 99999999999999: çift yedi 9 → 18 − 9 = 9, toplam 63; tek yedi 9 = 63; S 126 → 4. `999999999999994` geçerli,
  `999999999999995` ve `999999999999993` geçersiz.
- 01000000000000: çift 1 → 2; tek 0; S 2 → 8. `010000000000008` geçerli; `010000000000009` geçersiz.
  (Tek sıradakileri ikileyen yanlış formül: d1 0 → 0, çift sıra ikilenmeden 1, toplam 1 → 9; o formül
  `010000000000009`'u kabul ederdi.)
- 01000000000009: çift 1, …, d14 9 → 2 + 9 = 11; tek 0; S 11 → 9. `010000000000099` geçerli.
- 01000000000090: çift 1 → 2, d14 0; tek d13 9 → 9; S 11 → 9. `010000000000909` geçerli (09 ↔ 90).
- 01943287105662 (`014932871056626`'nın d3 ve d4'ü yer değiştirmiş): çift 1 4 2 7 0 6 2 → 2 8 4 5 0 3 4 = 26;
  tek 0 9 3 8 1 5 6 = 32; S 58 → 2 ≠ 6 → `019432871056626` geçersiz.

Notlar ve yorumlar (sözleşmeden çıkarılan, yeni kural değil):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- "Her hücre JSON dizgisidir" maddesi bütün hücrelere uygulanır: adı geçmeyen sütunda `null` da INVALID_INPUT.
- İsteğe bağlı ad alanına `null` yazmak "her sütun adı … dizgidir" maddesine uymaz: INVALID_INPUT.
- Bu becerinin girdisinde tam sayı alanı yoktur; vectors.json JCS ile yazıldığından `2.0` gibi bir değer `2`
  olurdu, bu yüzden böyle bir geçersiz vektör yazılmadı. Metin olmayan IMEI hücresi için JSON sayısı
  `14932871056626` kullanıldı; JCS onu değiştirmez ve metin olmadığından geçersiz kalır.
- Sözleşmenin sessiz kaldığı ve vektör yazılmayan noktalar: etiketlerde "boşluk dışı karakter"in `str.isspace()`
  anlamında mı olduğu (ör. yalnız U+00A0 etiket); istekte adı geçmeyen, tablodaki yalnız boşluktan oluşan sütun
  adı; yinelenen JSON anahtarı (`INVALID_JSON`, nesne vektörüyle ifade edilemez).
- Sır taraması için IMEI'ler 01, 99 ve 00 önekiyle seçildi; 16 haneli dizge 01 ile başlar; tireli ve boşluklu
  yazımlarda 11 ya da 10 haneli ayrı grup yoktur.

## all-optional-columns
Sütunlar device, imei, note; yeni check, imei_norm, tac; etiketler `geçerli` / `geçersiz`.
D1 `014932871056626` → geçerli, `014932871056626`, `01493287`. D2 `014932871056627` → geçersiz (beklenen 6).
D3 `99-104027-315883-9` → `991040273158839` → geçerli, TAC `99104027`. D4 `01493287105662` (14) → geçersiz.
D5 `0149328710566A6` (harf) → geçersiz. D6 `9987 6543 2109 876` → `998765432109876` → geçerli, TAC `99876543`.
note hücreleri denetlenmez.

## no-optional-columns
Etiketler `ok` / `hata`, yeni sütun check. `991040273158839` → ok; `991040273158838` → hata; `018000000000000`
→ ok.

## one-optional-column
Yalnız normalized_column `n`: `01-493287-105662-6` → ok, `014932871056626`; `01493287105662` → hata, `""`.
Yalnız tac_column `t`: aynı satırlar → ok, `01493287`; hata, `""`.

## digit-count
Sütunlar imei; yeni check, n, t; etiketler V / X.
`014932871056626` (15) → V. `01493287105662` (14) → X. `0149328710566260` (16, IMEISV benzeri) → X.
`01493287105662 ` (15 karakter, boşluk silinince 14) → X. `0149328710566-26` (16 karakter, tire silinince 15)
→ V, `014932871056626`.

## check-digit-range
`018000000000000` V; `018000000000001` X; `018000000000009` X; `000000000000000` V (TAC `00000000`);
`999999999999994` V (TAC `99999999`); `999999999999995` X; `999999999999993` X.

## ascii-digits
`０１４９３２８７１０５６６２６` (U+FF10–U+FF19) X; `٠١٤٩٣٢٨٧١٠٥٦٦٢٦` (U+0660–U+0669) X;
`0¹4932871056626` (U+00B9) X; `014932871056626` V.

## empty-cell
`""`, `-`, ` `, `- - -`, `  --  ` → normalize boş → X; `6` (tek rakam) → X.

## no-rows
columns [imei], rows [] → columns [imei, check, n, t], rows []. Satırsızken eşit etiketler, `output_column`
`imei`, `imei_column` `serial` (tabloda yok) → INVALID_INPUT.

## label-rules
Etiketler `1` / `0`: `014932871056626` → `1`; `014932871056627` → `0`. Geçersiz: `valid_label` `""`,
`invalid_label` ` `, iki etiket `ok`.

## name-rules
Yeni adlar `c`, `n`, `t` (tek karakter) geçerli: `991040273158839` → V, `991040273158839`, `99104027`.
Geçersiz: `output_column` ` `; `normalized_column` U+00A0; `output_column` = `normalized_column`;
`normalized_column` = `tac_column`; `tac_column` `device` (tabloda var); `output_column` `imei` (tabloda var);
`imei_column` `IMEI` (tabloda `imei`).

## separator-removal
`01-493287-105662-6`, `01 493287 105662 6`, `  014932871056626  `, `-01--4932-87 1056 62-6-`,
`0-1-4-9-3-2-8-7-1-0-5-6-6-2-6` → hepsi `014932871056626` → V, TAC `01493287`.

## other-characters-kept
`014932871056626` ardından sekme; satır sonu; `01493287` + U+00A0 + `1056626`; `01493287` + U+2009 + `1056626`;
`01.493287.105662.6`; `01/493287/105662/6`; `01_493287_105662_6`; U+2010, U+2013, U+2212 ile
`01?493287?105662?6` → hiçbiri silinmez → X.

## non-digit-characters
`O14932871056626` (büyük O), `0149328710566a6`, `01493287105662E`, `+014932871056626` → X.

## luhn-doubling
`010000000000008` V; `010000000000009` X; `998765432109876` V (18→9, 14→5, 10→1, 12→3); `991040273158839` V
(16→7, 14→5); `014932871056626` V.

## transposition-09-90
`010000000000099` V; `010000000000909` V; `014932871056626` V; `019432871056626` X.

## duplicate-imeis
`014932871056626` (iki kez), `01-493287-105662-6` → üçü V, normalize aynı; `014932871056627` iki kez → X.

## exact-labels
Etiketler `OK` / `ok`: `014932871056626` → `OK`, `014932871056627` → `ok`. Etiketler ` geçerli ` / `geçersiz`:
`991040273158839` → ` geçerli ` (boşluklarıyla).

## exact-names
Tablo sütunları imei; yeni adlar `IMEI`, `imei `, ` tac` → hepsi geçerli ve sırasıyla eklenir.
`014932871056626` → V, `014932871056626`, `01493287`.

## unnamed-columns
Sütunlar a, imei, b. a: `""`, ` `, `abc`; b: `014932871056627`, `x`, `""`. imei: `014932871056626` V,
`998765432109876` V, `991040273158838` X. a ve b aynen.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731


def B(tablo, gecerli="V", gecersiz="X", sonuc="check", norm=None, tac=None, imei="imei"):
    istek = {"table": tablo, "imei_column": imei, "valid_label": gecerli, "invalid_label": gecersiz,
             "output_column": sonuc}
    if norm is not None:
        istek["normalized_column"] = norm
    if tac is not None:
        istek["tac_column"] = tac
    return istek


V1 = "014932871056626"
V1X = "014932871056627"
V2 = "991040273158839"
V3 = "998765432109876"
I = ["imei"]
INT = ["imei", "check", "n", "t"]


def TEK(hucreler):
    return [[h] for h in hucreler]


def UC(satirlar):
    """Tek sütunlu tablo satırları + (etiket, normalize, TAC)."""
    return [[h, e, n, t] for h, (e, n, t) in satirlar]


GV = lambda n: ("V", n, n[:8])  # noqa: E731
GX = ("X", "", "")
TIPIK = [["AB-12", V1, "kutu 3"], ["BZ-14", V1X, ""], ["HT-21", "99-104027-315883-9", "tireli"],
         ["KM-30", "01493287105662", "14 hane"], ["CD-31", "0149328710566A6", "harf"],
         ["MN-40", "9987 6543 2109 876", "boşluklu"]]
AYRAC = ["01-493287-105662-6", "01 493287 105662 6", "  014932871056626  ", "-01--4932-87 1056 62-6-",
         "0-1-4-9-3-2-8-7-1-0-5-6-6-2-6"]
DIGER = [V1 + "\t", V1 + "\n", "01493287\u00a01056626", "01493287\u20091056626", "01.493287.105662.6",
         "01/493287/105662/6", "01_493287_105662_6", "01\u2010493287\u2010105662\u20106",
         "01\u2013493287\u2013105662\u20136", "01\u2212493287\u2212105662\u22126"]
HARF = ["O14932871056626", "0149328710566a6", "01493287105662E", "+014932871056626"]
BOS = ["", "-", " ", "- - -", "  --  ", "6"]
ARA = [["", V1, V1X], [" ", V3, "x"], ["abc", "991040273158838", ""]]
VEKTORLER = [
    # bölümler
    {"id": "all-optional-columns", "case": "typical", "covers": ["all-optional-columns"],
     "oracle": "all-optional-columns",
     "input": B(T(["device", "imei", "note"], TIPIK), "geçerli", "geçersiz", "check", "imei_norm", "tac"),
     "expected": SONUC(["device", "imei", "note", "check", "imei_norm", "tac"], [
         ["AB-12", V1, "kutu 3", "geçerli", V1, "01493287"], ["BZ-14", V1X, "", "geçersiz", "", ""],
         ["HT-21", "99-104027-315883-9", "tireli", "geçerli", V2, "99104027"],
         ["KM-30", "01493287105662", "14 hane", "geçersiz", "", ""],
         ["CD-31", "0149328710566A6", "harf", "geçersiz", "", ""],
         ["MN-40", "9987 6543 2109 876", "boşluklu", "geçerli", V3, "99876543"]])},
    {"id": "no-optional-columns", "case": "typical", "covers": ["no-optional-columns"],
     "oracle": "no-optional-columns",
     "input": B(T(I, TEK([V2, "991040273158838", "018000000000000"])), "ok", "hata"),
     "expected": SONUC(["imei", "check"], [[V2, "ok"], ["991040273158838", "hata"], ["018000000000000", "ok"]])},
    {"id": "only-normalized-column", "case": "typical", "covers": ["one-optional-column"],
     "oracle": "one-optional-column",
     "input": B(T(I, TEK(["01-493287-105662-6", "01493287105662"])), "ok", "hata", norm="n"),
     "expected": SONUC(["imei", "check", "n"], [["01-493287-105662-6", "ok", V1], ["01493287105662", "hata", ""]])},
    {"id": "only-tac-column", "case": "typical", "covers": ["one-optional-column"],
     "oracle": "one-optional-column",
     "input": B(T(I, TEK(["01-493287-105662-6", "01493287105662"])), "ok", "hata", tac="t"),
     "expected": SONUC(["imei", "check", "t"],
                       [["01-493287-105662-6", "ok", "01493287"], ["01493287105662", "hata", ""]])},
    # sınırlar
    {"id": "digit-count", "case": "boundary", "covers": ["digit-count"], "oracle": "digit-count",
     "input": B(T(I, TEK([V1, "01493287105662", "0149328710566260", "01493287105662 ", "0149328710566-26"])),
                norm="n", tac="t"),
     "expected": SONUC(INT, UC([(V1, GV(V1)), ("01493287105662", GX), ("0149328710566260", GX),
                                ("01493287105662 ", GX), ("0149328710566-26", GV(V1))]))},
    {"id": "check-digit-range", "case": "boundary", "covers": ["check-digit-range"], "oracle": "check-digit-range",
     "input": B(T(I, TEK(["018000000000000", "018000000000001", "018000000000009", "000000000000000",
                          "999999999999994", "999999999999995", "999999999999993"])), norm="n", tac="t"),
     "expected": SONUC(INT, UC([("018000000000000", GV("018000000000000")), ("018000000000001", GX),
                                ("018000000000009", GX), ("000000000000000", GV("000000000000000")),
                                ("999999999999994", GV("999999999999994")), ("999999999999995", GX),
                                ("999999999999993", GX)]))},
    {"id": "ascii-digits", "case": "boundary", "covers": ["ascii-digits"], "oracle": "ascii-digits",
     "input": B(T(I, TEK(["\uff10\uff11\uff14\uff19\uff13\uff12\uff18\uff17\uff11\uff10\uff15\uff16\uff16\uff12\uff16",
                          "\u0660\u0661\u0664\u0669\u0663\u0662\u0668\u0667\u0661\u0660\u0665\u0666\u0666\u0662\u0666",
                          "0\u00b94932871056626", V1])), norm="n", tac="t"),
     "expected": SONUC(INT, UC([
         ("\uff10\uff11\uff14\uff19\uff13\uff12\uff18\uff17\uff11\uff10\uff15\uff16\uff16\uff12\uff16", GX),
         ("\u0660\u0661\u0664\u0669\u0663\u0662\u0668\u0667\u0661\u0660\u0665\u0666\u0666\u0662\u0666", GX),
         ("0\u00b94932871056626", GX), (V1, GV(V1))]))},
    {"id": "empty-cell", "case": "boundary", "covers": ["empty-cell"], "oracle": "empty-cell",
     "input": B(T(I, TEK(BOS)), norm="n", tac="t"), "expected": SONUC(INT, UC([(h, GX) for h in BOS]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(I, []), norm="n", tac="t"), "expected": SONUC(INT, [])},
    {"id": "no-rows-labels-equal", "case": "invalid", "covers": ["label-rules", "no-rows"], "oracle": "sozlesme",
     "input": B(T(I, []), "ok", "ok")},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["name-rules", "no-rows"], "oracle": "sozlesme",
     "input": B(T(I, []), sonuc="imei")},
    {"id": "no-rows-imei-absent", "case": "invalid", "covers": ["name-rules", "no-rows"], "oracle": "sozlesme",
     "input": B(T(I, []), imei="serial")},
    {"id": "label-rules", "case": "boundary", "covers": ["label-rules"], "oracle": "label-rules",
     "input": B(T(I, TEK([V1, V1X])), "1", "0"), "expected": SONUC(["imei", "check"], [[V1, "1"], [V1X, "0"]])},
    {"id": "label-empty", "case": "invalid", "covers": ["label-rules"], "oracle": "sozlesme",
     "input": B(T(I, TEK([V1])), "", "X")},
    {"id": "label-whitespace", "case": "invalid", "covers": ["label-rules"], "oracle": "sozlesme",
     "input": B(T(I, TEK([V1])), "V", " ")},
    {"id": "labels-equal", "case": "invalid", "covers": ["label-rules"], "oracle": "sozlesme",
     "input": B(T(I, TEK([V1])), "ok", "ok")},
    {"id": "name-rules", "case": "boundary", "covers": ["name-rules"], "oracle": "name-rules",
     "input": B(T(I, TEK([V2])), sonuc="c", norm="n", tac="t"),
     "expected": SONUC(["imei", "c", "n", "t"], [[V2, "V", V2, "99104027"]])},
    {"id": "output-name-space", "case": "invalid", "covers": ["name-rules"], "oracle": "sozlesme",
     "input": B(T(I, TEK([V1])), sonuc=" ")},
    {"id": "normalized-name-nbsp", "case": "invalid", "covers": ["name-rules"], "oracle": "sozlesme",
     "input": B(T(I, TEK([V1])), norm="\u00a0")},
    {"id": "output-equals-normalized", "case": "invalid", "covers": ["name-rules"], "oracle": "sozlesme",
     "input": B(T(I, TEK([V1])), norm="check")},
    {"id": "normalized-equals-tac", "case": "invalid", "covers": ["name-rules"], "oracle": "sozlesme",
     "input": B(T(I, TEK([V1])), norm="n", tac="n")},
    {"id": "tac-exists", "case": "invalid", "covers": ["name-rules"], "oracle": "sozlesme",
     "input": B(T(["device", "imei"], [["AB-12", V1]]), tac="device")},
    {"id": "imei-column-case", "case": "invalid", "covers": ["name-rules"], "oracle": "sozlesme",
     "input": B(T(I, TEK([V1])), imei="IMEI")},
    # uçlar
    {"id": "separator-removal", "case": "edge", "covers": ["separator-removal"], "oracle": "separator-removal",
     "input": B(T(I, TEK(AYRAC)), norm="n", tac="t"), "expected": SONUC(INT, UC([(h, GV(V1)) for h in AYRAC]))},
    {"id": "other-characters-kept", "case": "edge", "covers": ["other-characters-kept"],
     "oracle": "other-characters-kept",
     "input": B(T(I, TEK(DIGER)), norm="n", tac="t"), "expected": SONUC(INT, UC([(h, GX) for h in DIGER]))},
    {"id": "non-digit-characters", "case": "edge", "covers": ["non-digit-characters"],
     "oracle": "non-digit-characters",
     "input": B(T(I, TEK(HARF)), norm="n", tac="t"), "expected": SONUC(INT, UC([(h, GX) for h in HARF]))},
    {"id": "luhn-doubling", "case": "edge", "covers": ["luhn-doubling"], "oracle": "luhn-doubling",
     "input": B(T(I, TEK(["010000000000008", "010000000000009", V3, V2, V1]))),
     "expected": SONUC(["imei", "check"], [["010000000000008", "V"], ["010000000000009", "X"], [V3, "V"], [V2, "V"],
                                           [V1, "V"]])},
    {"id": "transposition-09-90", "case": "edge", "covers": ["transposition-09-90"], "oracle": "transposition-09-90",
     "input": B(T(I, TEK(["010000000000099", "010000000000909", V1, "019432871056626"]))),
     "expected": SONUC(["imei", "check"], [["010000000000099", "V"], ["010000000000909", "V"], [V1, "V"],
                                           ["019432871056626", "X"]])},
    {"id": "duplicate-imeis", "case": "edge", "covers": ["duplicate-imeis"], "oracle": "duplicate-imeis",
     "input": B(T(I, TEK([V1, V1X, "01-493287-105662-6", V1X, V1])), norm="n", tac="t"),
     "expected": SONUC(INT, UC([(V1, GV(V1)), (V1X, GX), ("01-493287-105662-6", GV(V1)), (V1X, GX),
                                (V1, GV(V1))]))},
    {"id": "exact-labels", "case": "edge", "covers": ["exact-labels"], "oracle": "exact-labels",
     "input": B(T(I, TEK([V1, V1X])), "OK", "ok"), "expected": SONUC(["imei", "check"], [[V1, "OK"], [V1X, "ok"]])},
    {"id": "exact-labels-spaces", "case": "edge", "covers": ["exact-labels"], "oracle": "exact-labels",
     "input": B(T(I, TEK([V2])), " geçerli ", "geçersiz"),
     "expected": SONUC(["imei", "check"], [[V2, " geçerli "]])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(I, TEK([V1])), sonuc="IMEI", norm="imei ", tac=" tac"),
     "expected": SONUC(["imei", "IMEI", "imei ", " tac"], [[V1, "V", V1, "01493287"]])},
    {"id": "unnamed-columns", "case": "edge", "covers": ["unnamed-columns"], "oracle": "unnamed-columns",
     "input": B(T(["a", "imei", "b"], ARA)),
     "expected": SONUC(["a", "imei", "b", "check"], [["", V1, V1X, "V"], [" ", V3, "x", "V"],
                                                     ["abc", "991040273158838", "", "X"]])},
    # şema ve tablo kuralları
    {"id": "imei-cell-number", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(I, [[V1], [14932871056626]]))},
    {"id": "other-cell-null", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["device", "imei"], [["AB-12", V1], [None, V2]]))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["device", "imei"], [["AB-12", V1], [V2]]))},
    {"id": "optional-name-null", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(I, TEK([V1]))), "normalized_column": None}},
    {"id": "label-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(I, TEK([V1]))), "valid_label": 1}},
    {"id": "missing-output-column", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(T(I, TEK([V1]))).items() if k != "output_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(I, TEK([V1]))), "mode": "imeisv"}},
]
