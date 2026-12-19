from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "icd10-validate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Check that each diagnosis code cell has the ICD-10 code format and that its first three characters fall "
            "in one of the ICD-10-CM chapter code ranges; append a validity column and a range label column.")
GOVDE = (
    "Her satırda `code_column` hücresinin ICD-10 kod biçimine uyup uymadığını ve ilk üç karakterinin (anahtar) "
    "bölüm aralıklarından birine düşüp düşmediğini denetler; sonucu iki yeni sütun olarak en sona ekler: "
    "`valid_column` (`\"true\"` ya da `\"false\"`) ve `chapter_column` (aralık etiketi ya da `\"\"`). Kaynak: "
    "ICD-10 kodlarının kamuya açık genel yapısı ve NCHS/CDC ICD-10-CM bölüm kod aralıkları; yalnız harf-rakam "
    "aralıklarından oluşan kendi tablosu kullanılır, sınıflandırma metni, kod listesi ve tanı adları gömülmez.\n\n"
    "Girdi: `table`, `code_column`, `valid_column`, `chapter_column`; dört alan zorunludur, başka alan yoktur.\n\n"
    "- Biçim (bütün hücre, `re.fullmatch` anlamında; sondaki satır sonu da eşleşmeyi bozar): noktalı "
    "`^[A-Z][0-9]{2}\\.[0-9A-Z]{1,4}$` ya da noktasız `^[A-Z][0-9]{2}[0-9A-Z]{0,4}$`. Harf ve rakam yalnız "
    "ASCII; kırpma, harf dönüşümü ve Unicode normalleştirmesi yoktur. Üçüncü karakteri harf olan yazım "
    "(`C4A.0`) `\"false\"` alır.\n"
    "- Aralıklar (anahtar ASCII dizgi sırasıyla, iki uç dahil; etiket aralık metnidir): `A00-B99`, `C00-D49`, "
    "`D50-D89`, `E00-E89`, `F01-F99`, `G00-G99`, `H00-H59`, `H60-H95`, `I00-I99`, `J00-J99`, `K00-K95`, "
    "`L00-L99`, `M00-M99`, `N00-N99`, `O00-O99`, `P00-P96`, `Q00-Q99`, `R00-R99`, `S00-T88`, `U00-U85`, "
    "`V00-Y99`, `Z00-Z99`. Aralık dışı anahtarlar: `D90`–`D99`, `E90`–`E99`, `F00`, `H96`–`H99`, `K96`–`K99`, "
    "`P97`–`P99`, `T89`–`T99`, `U86`–`U99`.\n"
    "- `valid_column` `\"true\"` ancak ve ancak biçim geçerli ve anahtar bir aralıktadır; o zaman "
    "`chapter_column` etikettir. Aksi halde `\"false\"` ve `\"\"`. Kodun gerçekten var olup olmadığı "
    "denetlenmez.\n"
    "- Geçersiz kod hücresi girdiyi düşürmez, yalnız satır düzeyindedir. Satır sayısı ve sırası, bütün girdi "
    "hücreleri (kodun özgün yazımı dahil) değişmez; diğer sütunlar denetlenmez. Satırsız tablo: yalnız iki "
    "sütun adı eklenir.\n\n"
    "Önkoşullar: ortak tablo kuralı (bütün hücreler JSON metni, her satır başlık genişliğinde, başlıklar boş "
    "olmayan ve birebir farklı); `code_column` tabloda bulunur; `valid_column` ve `chapter_column` tabloda "
    "bulunmaz ve birbirinden farklıdır. Ad eşlemesi birebirdir (harf duyarlı, kırpma yok; yalnız boşluklu ad "
    "sıradan addır). Bunlara uymayan girdi INVALID_INPUT verir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "code_column", "valid_column", "chapter_column"],
    "description": "Tablo, tanı kodu sütununun adı ve eklenecek geçerlik ile bölüm aralığı sütunlarının adları.",
    "properties": {
        "table": TABLO, "code_column": SUTUN_ADI, "valid_column": SUTUN_ADI, "chapter_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["dotless-form", "dotted-form", "row-level-invalid"]
SINIRLAR = ["chapter-gaps", "chapter-range-ends", "no-rows", "subchar-count"]
UCLAR = ["case-sensitive", "char-classes", "column-names", "dot-placement", "duplicate-codes", "existence-unchecked",
         "letters-i-o-u", "non-ascii", "other-columns-unchecked", "subchar-letters", "whitespace-strict"]
KAPSAM = {
    "dotted-form": "Noktalı yazımlar (`J45.909`, `S72.001A`, `T40.2X1A`); her aralık etiketi ilk üç karakterden.",
    "dotless-form": "Noktasız yazımlar (`E119`, `I10`, `S72001A`); özgün yazım değiştirilmez, nokta eklenmez.",
    "row-level-invalid": "Geçerli ve geçersiz kodlar karışık, kod sütunu ortada: geçersiz satır `false` ve `\"\"` "
                         "alır, girdi düşmez.",
    "chapter-range-ends": "22 aralığın her alt ve üst ucu `true` ve kendi etiketi; komşu aralık uçları (`B99`/`C00`, "
                          "`D49`/`D50`, `H59`/`H60`, `R99`/`S00`) ayrı etiket alır.",
    "chapter-gaps": "Aralıkların hemen dışı (`D90`, `E90`, `F00`, `H96`, `K96`, `P97`, `T89`, `U86`) ve boşlukların "
                    "öbür ucu (`D99`, `E99`, `H99`, `K99`, `P99`, `T99`, `U99`) `false`; hemen ardındaki alt uç "
                    "`true`.",
    "subchar-count": "Noktalıda 1 ve 4 alt karakter geçerli, 0 ve 5 `false`; noktasızda 0 ve 4 geçerli, 5 `false`; "
                     "iki ve bir karakterlik kod `false`.",
    "no-rows": "Satırsız tablo: yalnız iki sütun adı eklenir; kod sütununun varlığı ve ad çakışması yine "
               "denetlenir.",
    "case-sensitive": "Küçük harf ilk karakter ya da alt karakter (`e11.9`, `E11.x`) `false`; harf dönüşümü yok.",
    "whitespace-strict": "Baştaki, sondaki, içteki boşluk, sekme, sondaki satır sonu, U+00A0, boş ve yalnız boşluk "
                         "hücre `false`; kırpma yok.",
    "dot-placement": "Yanlış yerde, iki kez, başta, sonda nokta ya da noktasız harf sonrası nokta `false`.",
    "char-classes": "İkinci ya da üçüncü karakter harf, rakamla başlama, tire, eğik çizgi, alt çizgi, virgül, yıldız "
                    "`false`.",
    "non-ascii": "`Ç`, `İ`, Yunan büyük epsilon, tam genişlikli harf ve rakam, Arapça-Hint rakam, orta nokta `false`.",
    "letters-i-o-u": "`I`, `O` ve `U` harfleri kabul edilir; `U` yalnız `U00`–`U85`.",
    "existence-unchecked": "Biçime uyan ve aralığa düşen uydurma kodlar (`X99.9Z`, `W00ZZZZ`) `true`.",
    "subchar-letters": "Alt karakterde büyük harf kabul edilir (`A00X`, `A00.X`, `S72.XXXA`, `A00XXXX`).",
    "duplicate-codes": "Aynı geçerli ya da geçersiz kod birden çok satırda: her satır ayrı denetlenir ve yazılır.",
    "column-names": "Ad eşlemesi birebir: `Kod`, `kod`, `KOD ` ayrı adlar; tabloda olmayan `kod ` yeni sütun "
                    "olabilir; yalnız boşluklu ad kod sütunu ve yeni sütun olabilir.",
    "other-columns-unchecked": "Kod dışı sütunlardaki boş ya da kod gibi görünen metinler denetlenmez, aynen "
                               "kopyalanır.",
}
ORNEK_GECERLI = "dotted-form"
ORNEK_GECERSIZ = "code-column-missing"
OGRETI = ("Kod önce biçimce denetlenir: bir büyük ASCII harf, iki ASCII rakam, isteğe bağlı nokta ve en çok dört "
          "alt karakter. Biçim tutarsa ilk üç karakter 22 aralıklık tabloda ASCII dizgi sırasıyla aranır; ikisi de "
          "tutarsa `true` ve aralık etiketi, aksi halde `false` ve boş etiket yazılır. Geçersiz kod yalnız kendi "
          "satırını etkiler; girdi yalnız tablo, ad ve şema kurallarında reddedilir.")
KAYNAK = ("Kod yapısı: ICD-10 kodlarının kamuya açık genel yapısı (bir harf, iki rakam, isteğe bağlı nokta ve alt "
          "karakterler); bölüm aralıkları: ABD Ulusal Sağlık İstatistikleri Merkezi (NCHS/CDC) ICD-10-CM bölüm kod "
          "aralıkları, sözleşmedeki 22 aralıklık tablo olarak. Sınıflandırma metni, kod listesi ve tanı adları "
          "kullanılmadı. Beklenen satırlar beceri koşusundan önce elle, her hücre iki desen ve aralık tablosuyla "
          "karakter karakter denetlenerek yazıldı; ayrıca yalnız denetim için ayrı bir küçük betikle "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu. Her kod hücresi için: (1) biçim: 1. karakter `A`–`Z`, 2.–3. karakter `0`–`9`, sonra ya hiçbir şey,
ya nokta + 1–4 alt karakter, ya noktasız 1–4 alt karakter (alt karakter `0`–`9` ya da `A`–`Z`); (2) biçim tutarsa
ilk üç karakter (anahtar) sözleşmedeki 22 aralıkla karşılaştırıldı (ASCII dizgi sırası, iki uç dahil). İkisi de
tutarsa `true` + etiket, aksi halde `false` + `""`. Sonuç sütunları girdi sütunlarından sonra `valid_column`,
`chapter_column` sırasıyla.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız dolaylı söylüyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `code_column` dışındaki sütunlarda boş hücre de serbesttir (sözleşme: "boş dahil, herhangi bir metin").
- Bu becerinin girdisinde tam sayı alanı yoktur; JCS'de `2.0`'ın `2` yazılması sorunu burada doğmaz.
- Satır ya da hücre sayısı için sözleşmede sınır yoktur; yalnız sarmalayıcının 65536 bayt sınırı geçerlidir.
  Bu yüzden satır sayısı sınırını sınayan vektör yazılmadı.

Aralık tablosu (anahtar → etiket): A00–B99 `A00-B99`; C00–D49 `C00-D49`; D50–D89 `D50-D89`; E00–E89 `E00-E89`;
F01–F99 `F01-F99`; G00–G99 `G00-G99`; H00–H59 `H00-H59`; H60–H95 `H60-H95`; I00–I99 `I00-I99`; J00–J99 `J00-J99`;
K00–K95 `K00-K95`; L00–L99 `L00-L99`; M00–M99 `M00-M99`; N00–N99 `N00-N99`; O00–O99 `O00-O99`; P00–P96
`P00-P96`; Q00–Q99 `Q00-Q99`; R00–R99 `R00-R99`; S00–T88 `S00-T88`; U00–U85 `U00-U85`; V00–Y99 `V00-Y99`;
Z00–Z99 `Z00-Z99`.

## dotted-form
Sütunlar kayit, kod. `J45.909`: J,4,5 + nokta + `909` (3) → anahtar J45 → `J00-J99`. `S72.001A`: `001A` (4) →
S72, S00 ≤ S72 ≤ T88 → `S00-T88`. `T40.2X1A`: `2X1A` (4, harfli) → T40 ≤ T88 → `S00-T88`. `E11.9` → E11 →
`E00-E89`. `M54.5` → `M00-M99`. `N18.30` → `N00-N99`. `G43.A0` (harf alt karakter) → `G00-G99`. `K21.0` → K21 ≤
K95 → `K00-K95`. `L40.50` → `L00-L99`. Hepsi `true`.

## dotless-form
`E119`: E11 + `9` → `E00-E89`. `I10`: alt karakter yok → `I00-I99`. `S72001A`: S72 + `001A` (4) → `S00-T88`.
`F329` → F32, F01 ≤ F32 → `F01-F99`. `R0602` → `R00-R99`. `Z23` → `Z00-Z99`. `C509` → C50 ≤ D49 → `C00-D49`.
`H6690` → H66, H60 ≤ H66 ≤ H95 → `H60-H95`. Hepsi `true`; kod hücreleri noktasız kalır.

## row-level-invalid
Sütunlar hasta, tani, not (kod ortada). `A09` → `A00-B99` true. `a09` küçük harf → false. `B20 ` sondaki boşluk →
false. `D63.1` → D50 ≤ D63 ≤ D89 → `D50-D89` true. `T90.1` T90 > T88 ve < U00 → false. `""` → false. `Q21.0` →
`Q00-Q99` true. `P07.3` → `P00-P96` true. `K97` K97 > K95, < L00 → false. Girdi geçerli; dokuz satır korunur.

## chapter-range-ends
Alt uçlar (22): A00 `A00-B99`, C00 `C00-D49`, D50 `D50-D89`, E00, F01, G00, H00 `H00-H59`, H60 `H60-H95`, I00,
J00, K00, L00, M00, N00, O00, P00, Q00, R00, S00 `S00-T88`, U00 `U00-U85`, V00 `V00-Y99`, Z00 → hepsi true.
Üst uçlar (22): `B99.9` `A00-B99`, `D49` `C00-D49`, `D89` `D50-D89`, `E89`, `F99`, `G99.8`, `H59`, `H95`, `I99`,
`J99`, `K95.89`, `L99`, `M99`, `N99`, `O99.89`, `P96.9`, `Q99`, `R99`, `T88.9XXA` (alt karakter `9XXA`, 4)
`S00-T88`, `U85`, `Y99.8` `V00-Y99`, `Z99` → hepsi true. Komşu uçlar farklı etiket alır: B99 `A00-B99` / C00
`C00-D49`; D49 `C00-D49` / D50 `D50-D89`; H59 / H60; R99 `R00-R99` / S00 `S00-T88`; Y99 `V00-Y99` / Z00.

## chapter-gaps
Hemen dışı: `D90` (> D89), `E90` (> E89), `F00` (< F01, > E89), `H96` (> H95), `K96` (> K95), `P97` (> P96),
`T89` (> T88), `U86` (> U85) → hepsi false, `""`.
Boşlukların öbür ucu ve hemen ardı: `D99` false / `E00` true `E00-E89`; `E99` false / `F00` false / `F01` true
`F01-F99`; `H99` false / `I00` true; `K99` false / `L00` true; `P99` false / `Q00` true; `T99` false / `U00` true
`U00-U85`; `U99` false / `V00` true `V00-Y99`. Boşluk içi alt karakterli: `D95.1` false, `T95.0XXA` false,
`H97.0` false, `U90` false.

## subchar-count
Noktalı: `R10.1` (1) true `R00-R99`; `R10.1234` (4) true; `R10.` (0) false; `R10.12345` (5) false.
Noktasız: `R10` (0) true; `R101234` (4, 7 karakter) true; `R1012345` (5, 8 karakter) false; `R1` (2 karakter) false;
`R` false.

## no-rows
Sütunlar kod, not; rows [] → sütunlar kod, not, gecerli, bolum; rows []. Geçersiz: satırsızken `code_column`
`tani` tabloda yok; satırsızken `chapter_column` `not` tabloda var.

## case-sensitive
`E11.9` true `E00-E89`. `e11.9`, `e119` (ilk harf küçük), `E11.x`, `E11.9a` (alt karakter küçük), `j45.9` → false.

## whitespace-strict
`I10` true `I00-I99`. ` I10`, `I10 `, `I10 9` (iç boşluk), sekme + `I10`, `I10` + satır sonu (U+000A), `I10` +
U+00A0, tek boşluk ` `, boş `""` → false.

## dot-placement
`A00.1` true `A00-B99`. `A0.01` (nokta 2. karakterden sonra), `A001.2` (nokta 4. karakterden sonra), `A00.1.2`
(iki nokta), `.A00` (başta), `A00..1` (çift nokta), `A00.` (sonda, alt karakter yok), `A.001`, `A00.1.` → false.

## char-classes
`C40.0` true `C00-D49`. `AB1.2` (2. karakter harf), `C4A.0` ve `C4A` (3. karakter harf), `110` (rakamla başlar),
`A00-1`, `A00/1`, `A00_1`, `A00,1`, `A00*` → false.

## non-ascii
`E11.9` true. `Ç10` (U+00C7), `İ10` (U+0130), Yunan büyük epsilon (U+0395) + `11.9`, tam genişlikli
U+FF25 U+FF11 U+FF11, `E` + U+FF11 U+FF11, `E` + U+0661 U+0661 (Arapça-Hint), `E11.` + U+FF19, `E11` + U+00B7 +
`9` → false.

## letters-i-o-u
`I10` `I00-I99`; `I99.9` `I00-I99`; `O80` `O00-O99`; `O99.89` `O00-O99`; `U07.1` `U00-U85`; `U85.0` `U00-U85` →
true. `U86` ve `U99.9` → false (U86–U99 aralık dışı).

## existence-unchecked
`X99.9Z` (X99, V00 ≤ X99 ≤ Y99) `V00-Y99`; `W00ZZZZ` (W00 + 4 harf) `V00-Y99`; `Q99.ABCD` `Q00-Q99`; `A00.0000`
`A00-B99`; `Z99.ZZZZ` `Z00-Z99` → hepsi true (gerçek kod olup olmadıkları denetlenmez).

## subchar-letters
`A00X` (noktasız, 1 harf), `A00.X` (noktalı, 1 harf), `A00XXXX` (noktasız, 4 harf) → `A00-B99`; `S72.XXXA` →
`S00-T88`; `Z00.00Z` → `Z00-Z99`; hepsi true. Karşılaştırma için `M1A`: harf 3. karakterde (alt karakter değil)
→ false.

## duplicate-codes
Sütunlar kayit, kod. `J45.909` üç satırda → her biri true `J00-J99`; `j45` iki satırda → her biri false;
`J45909` → true. Altı satır, sıra korunur.

## column-names
(1) Sütunlar `Kod`, `kod`, `KOD ` (sondaki boşluk). `code_column` `kod`, `valid_column` `Gecerli`, `chapter_column`
`kod ` (tabloda yok: `KOD ` büyük harfli, `kod` boşluksuz). `kod` hücreleri `I10` → true `I00-I99`, `i10` →
false. `Kod` sütunundaki `e11`, `Z99` denetlenmez. Sonuç sütunları `Kod`, `kod`, `KOD `, `Gecerli`, `kod `.
(2) Sütunlar ` ` (tek boşluk), `  ` (iki boşluk). `code_column` ` `, `valid_column` `   ` (üç boşluk),
`chapter_column` `bolum`. ` ` hücresi `N39.0` → true `N00-N99`; `N39 0` → false. İkinci sütundaki `I10` denetlenmez.

## other-columns-unchecked
Sütunlar kod, a, b. (`I10`, `""`, `e11..9`) → true `I00-I99`; (`k`, `1e5`, `I10`) → `k` false; (`Z00.0`, ` `, `-`)
→ true `Z00-Z99`. `a` ve `b` hücreleri aynen kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def IST(tablo, kod="kod", gecerli="gecerli", bolum="bolum"):
    return {"table": tablo, "code_column": kod, "valid_column": gecerli, "chapter_column": bolum}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


def EK(satirlar, sonuclar):
    return [s + list(r) for s, r in zip(satirlar, sonuclar)]


Y = ("false", "")


def D(etiket):
    return ("true", etiket)


def TEK(kodlar, sonuclar):
    """Tek sütunlu (kod) tablo: girdi ve beklenen."""
    satirlar = [[k] for k in kodlar]
    return IST(T(["kod"], satirlar)), SONUC(["kod", "gecerli", "bolum"], EK(satirlar, sonuclar))


def V(vid, case, covers, oracle, kodlar, sonuclar):
    girdi, beklenen = TEK(kodlar, sonuclar)
    return {"id": vid, "case": case, "covers": covers, "oracle": oracle, "input": girdi, "expected": beklenen}


NOKTALI = [["1", "J45.909"], ["2", "S72.001A"], ["3", "T40.2X1A"], ["4", "E11.9"], ["5", "M54.5"], ["6", "N18.30"],
           ["7", "G43.A0"], ["8", "K21.0"], ["9", "L40.50"]]
NOKTASIZ = [["1", "E119"], ["2", "I10"], ["3", "S72001A"], ["4", "F329"], ["5", "R0602"], ["6", "Z23"],
            ["7", "C509"], ["8", "H6690"]]
KARISIK = [["P-1", "A09", ""], ["P-2", "a09", ""], ["P-3", "B20 ", ""], ["P-4", "D63.1", "x"], ["P-5", "T90.1", ""],
           ["P-6", "", ""], ["P-7", "Q21.0", "y"], ["P-8", "P07.3", ""], ["P-9", "K97", ""]]
ALT_UC = ["A00", "C00", "D50", "E00", "F01", "G00", "H00", "H60", "I00", "J00", "K00", "L00", "M00", "N00", "O00",
          "P00", "Q00", "R00", "S00", "U00", "V00", "Z00"]
UST_UC = ["B99.9", "D49", "D89", "E89", "F99", "G99.8", "H59", "H95", "I99", "J99", "K95.89", "L99", "M99", "N99",
          "O99.89", "P96.9", "Q99", "R99", "T88.9XXA", "U85", "Y99.8", "Z99"]
ETIKET = ["A00-B99", "C00-D49", "D50-D89", "E00-E89", "F01-F99", "G00-G99", "H00-H59", "H60-H95", "I00-I99",
          "J00-J99", "K00-K95", "L00-L99", "M00-M99", "N00-N99", "O00-O99", "P00-P96", "Q00-Q99", "R00-R99",
          "S00-T88", "U00-U85", "V00-Y99", "Z00-Z99"]
KAYIT_KOD = ["kayit", "kod"]
KAYIT_SONUC = ["kayit", "kod", "gecerli", "bolum"]
CIFT = [["1", "J45.909"], ["2", "j45"], ["3", "J45.909"], ["4", "J45909"], ["5", "j45"], ["6", "J45.909"]]
ADLAR1 = [["e11", "I10", "x"], ["Z99", "i10", "y"]]
ADLAR2 = [["N39.0", "I10"], ["N39 0", ""]]
DIGER = [["I10", "", "e11..9"], ["k", "1e5", "I10"], ["Z00.0", " ", "-"]]
VEKTORLER = [
    # bölümler
    {"id": "dotted-form", "case": "typical", "covers": ["dotted-form"], "oracle": "dotted-form",
     "input": IST(T(KAYIT_KOD, NOKTALI)),
     "expected": SONUC(KAYIT_SONUC, EK(NOKTALI, [D("J00-J99"), D("S00-T88"), D("S00-T88"), D("E00-E89"),
                                                 D("M00-M99"), D("N00-N99"), D("G00-G99"), D("K00-K95"),
                                                 D("L00-L99")]))},
    {"id": "dotless-form", "case": "typical", "covers": ["dotless-form"], "oracle": "dotless-form",
     "input": IST(T(KAYIT_KOD, NOKTASIZ)),
     "expected": SONUC(KAYIT_SONUC, EK(NOKTASIZ, [D("E00-E89"), D("I00-I99"), D("S00-T88"), D("F01-F99"),
                                                  D("R00-R99"), D("Z00-Z99"), D("C00-D49"), D("H60-H95")]))},
    {"id": "row-level-invalid", "case": "typical", "covers": ["row-level-invalid"], "oracle": "row-level-invalid",
     "input": IST(T(["hasta", "tani", "not"], KARISIK), kod="tani", gecerli="sonuc", bolum="aralik"),
     "expected": SONUC(["hasta", "tani", "not", "sonuc", "aralik"],
                       EK(KARISIK, [D("A00-B99"), Y, Y, D("D50-D89"), Y, Y, D("Q00-Q99"), D("P00-P96"), Y]))},
    # sınırlar
    V("range-lower-ends", "boundary", ["chapter-range-ends"], "chapter-range-ends", ALT_UC, [D(e) for e in ETIKET]),
    V("range-upper-ends", "boundary", ["chapter-range-ends"], "chapter-range-ends", UST_UC, [D(e) for e in ETIKET]),
    V("range-just-outside", "boundary", ["chapter-gaps", "chapter-range-ends"], "chapter-gaps",
      ["D89", "D90", "E89", "E90", "F00", "F01", "H95", "H96", "K95", "K96", "P96", "P97", "T88", "T89", "U85",
       "U86"],
      [D("D50-D89"), Y, D("E00-E89"), Y, Y, D("F01-F99"), D("H60-H95"), Y, D("K00-K95"), Y, D("P00-P96"), Y,
       D("S00-T88"), Y, D("U00-U85"), Y]),
    V("gap-far-ends", "boundary", ["chapter-gaps"], "chapter-gaps",
      ["D99", "E00", "E99", "F00", "F01", "H99", "I00", "K99", "L00", "P99", "Q00", "T99", "U00", "U99", "V00",
       "D95.1", "T95.0XXA", "H97.0", "U90"],
      [Y, D("E00-E89"), Y, Y, D("F01-F99"), Y, D("I00-I99"), Y, D("L00-L99"), Y, D("Q00-Q99"), Y, D("U00-U85"),
       Y, D("V00-Y99"), Y, Y, Y, Y]),
    V("subchar-dotted", "boundary", ["subchar-count"], "subchar-count",
      ["R10.1", "R10.1234", "R10.", "R10.12345"], [D("R00-R99"), D("R00-R99"), Y, Y]),
    V("subchar-dotless", "boundary", ["subchar-count"], "subchar-count",
      ["R10", "R101234", "R1012345", "R1", "R"], [D("R00-R99"), D("R00-R99"), Y, Y, Y]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": IST(T(["kod", "not"], [])), "expected": SONUC(["kod", "not", "gecerli", "bolum"], [])},
    {"id": "no-rows-code-missing", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": IST(T(["kod", "not"], []), kod="tani")},
    {"id": "no-rows-name-clash", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": IST(T(["kod", "not"], []), bolum="not")},
    # uçlar
    V("case-sensitive", "edge", ["case-sensitive"], "case-sensitive",
      ["E11.9", "e11.9", "e119", "E11.x", "E11.9a", "j45.9"], [D("E00-E89"), Y, Y, Y, Y, Y]),
    V("whitespace-strict", "edge", ["whitespace-strict"], "whitespace-strict",
      ["I10", " I10", "I10 ", "I10 9", "\tI10", "I10\n", "I10\u00a0", " ", ""], [D("I00-I99")] + [Y] * 8),
    V("dot-placement", "edge", ["dot-placement"], "dot-placement",
      ["A00.1", "A0.01", "A001.2", "A00.1.2", ".A00", "A00..1", "A00.", "A.001", "A00.1."], [D("A00-B99")] + [Y] * 8),
    V("char-classes", "edge", ["char-classes"], "char-classes",
      ["C40.0", "AB1.2", "C4A.0", "C4A", "110", "A00-1", "A00/1", "A00_1", "A00,1", "A00*"],
      [D("C00-D49")] + [Y] * 9),
    V("non-ascii", "edge", ["non-ascii"], "non-ascii",
      ["E11.9", "\u00c710", "\u013010", "\u039511.9", "\uff25\uff11\uff11", "E\uff11\uff11", "E\u0661\u0661",
       "E11.\uff19", "E11\u00b79"], [D("E00-E89")] + [Y] * 8),
    V("letters-i-o-u", "edge", ["letters-i-o-u"], "letters-i-o-u",
      ["I10", "I99.9", "O80", "O99.89", "U07.1", "U85.0", "U86", "U99.9"],
      [D("I00-I99"), D("I00-I99"), D("O00-O99"), D("O00-O99"), D("U00-U85"), D("U00-U85"), Y, Y]),
    V("existence-unchecked", "edge", ["existence-unchecked"], "existence-unchecked",
      ["X99.9Z", "W00ZZZZ", "Q99.ABCD", "A00.0000", "Z99.ZZZZ"],
      [D("V00-Y99"), D("V00-Y99"), D("Q00-Q99"), D("A00-B99"), D("Z00-Z99")]),
    V("subchar-letters", "edge", ["subchar-letters"], "subchar-letters",
      ["A00X", "A00.X", "A00XXXX", "S72.XXXA", "Z00.00Z", "M1A"],
      [D("A00-B99"), D("A00-B99"), D("A00-B99"), D("S00-T88"), D("Z00-Z99"), Y]),
    {"id": "duplicate-codes", "case": "edge", "covers": ["duplicate-codes"], "oracle": "duplicate-codes",
     "input": IST(T(KAYIT_KOD, CIFT)),
     "expected": SONUC(KAYIT_SONUC, EK(CIFT, [D("J00-J99"), Y, D("J00-J99"), D("J00-J99"), Y, D("J00-J99")]))},
    {"id": "column-names-exact", "case": "edge", "covers": ["column-names"], "oracle": "column-names",
     "input": IST(T(["Kod", "kod", "KOD "], ADLAR1), gecerli="Gecerli", bolum="kod "),
     "expected": SONUC(["Kod", "kod", "KOD ", "Gecerli", "kod "], EK(ADLAR1, [D("I00-I99"), Y]))},
    {"id": "column-names-whitespace", "case": "edge", "covers": ["column-names"], "oracle": "column-names",
     "input": IST(T([" ", "  "], ADLAR2), kod=" ", gecerli="   ", bolum="bolum"),
     "expected": SONUC([" ", "  ", "   ", "bolum"], EK(ADLAR2, [D("N00-N99"), Y]))},
    {"id": "other-columns-unchecked", "case": "edge", "covers": ["other-columns-unchecked"],
     "oracle": "other-columns-unchecked", "input": IST(T(["kod", "a", "b"], DIGER)),
     "expected": SONUC(["kod", "a", "b", "gecerli", "bolum"], EK(DIGER, [D("I00-I99"), Y, D("Z00-Z99")]))},
    # geçersiz
    {"id": "code-column-missing", "case": "invalid", "oracle": "sozlesme",
     "input": IST(T(["kod"], [["I10"]]), kod="KOD")},
    {"id": "code-column-empty", "case": "invalid", "oracle": "sozlesme",
     "input": IST(T(["kod"], [["I10"]]), kod="")},
    {"id": "valid-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": IST(T(["kod"], [["I10"]]), gecerli="kod")},
    {"id": "chapter-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": IST(T(["kod", "bolum"], [["I10", "x"]]))},
    {"id": "same-new-names", "case": "invalid", "oracle": "sozlesme",
     "input": IST(T(["kod"], [["I10"]]), gecerli="sonuc", bolum="sonuc")},
    {"id": "missing-chapter-column", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in IST(T(["kod"], [["I10"]])).items() if k != "chapter_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**IST(T(["kod"], [["I10"]])), "strict": True}},
    {"id": "code-column-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": {**IST(T(["kod"], [["I10"]])), "code_column": 1}},
    {"id": "number-cell-code", "case": "invalid", "oracle": "sozlesme",
     "input": IST(T(["kod"], [["I10"], [10]]))},
    {"id": "null-cell-code", "case": "invalid", "oracle": "sozlesme",
     "input": IST(T(["kod"], [["I10"], [None]]))},
    {"id": "number-cell-other", "case": "invalid", "oracle": "sozlesme",
     "input": IST(T(["kod", "not"], [["I10", "x"], ["E11.9", 3]]))},
    {"id": "bool-cell-other", "case": "invalid", "oracle": "sozlesme",
     "input": IST(T(["kod", "not"], [["I10", True]]))},
    {"id": "row-short", "case": "invalid", "oracle": "sozlesme",
     "input": IST(T(["kod", "not"], [["I10", "x"], ["E11.9"]]))},
    {"id": "row-long", "case": "invalid", "oracle": "sozlesme",
     "input": IST(T(["kod"], [["I10"], ["E11.9", "x"]]))},
    {"id": "duplicate-header", "case": "invalid", "oracle": "sozlesme",
     "input": IST(T(["kod", "kod"], [["I10", "E11.9"]]))},
    {"id": "columns-empty", "case": "invalid", "oracle": "sozlesme", "input": IST(T([], []))},
]
