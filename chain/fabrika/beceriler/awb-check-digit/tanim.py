from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "awb-check-digit"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Split the 8-digit serial from each air waybill (AWB) number in a shared table column and check its "
            "mod 7 check digit, appending the serial and a true/false result. Use it for AWB format checks.")
GOVDE = (
    "Her satırda hava yolu konşimentosu (AWB) numarasından 8 haneli seriyi ayırır, son hanenin mod 7 kontrol "
    "hanesi olup olmadığını doğrular ve seri ile sonucu `serial_column` ve `valid_column` adlarıyla bu sırayla "
    "tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır sırası değişmez. Bu beceri yalnız biçim ve "
    "kontrol hanesi doğrulamasıdır; konşimentonun gerçekliği ya da hukuki geçerliliği hakkında görüş vermez.\n\n"
    "Girdi: `table`, `awb_column`, `serial_column`, `valid_column`; hepsi zorunlu, başka alan yok. `awb_column` "
    "tabloda bulunur; `serial_column` ve `valid_column` boş olmayan, tabloda bulunmayan ve birbirinden farklı "
    "adlardır. Ad karşılaştırmaları birebir ve harf duyarlıdır, kırpma yoktur (yalnız boşluktan oluşan ad "
    "geçerlidir).\n\n"
    "- Geçerli hücre biçimi tam olarak `ddd-dddddddd` (3 önek, tek ASCII tire, 8 seri) ya da tiresiz "
    "`ddddddddddd` (11 hane); d yalnız ASCII `0`–`9`. Kırpma yapılmaz.\n"
    "- Başka her hücre girdiyi geçersiz yapmaz: o satırda seri `\"\"`, sonuç `\"false\"` yazılır.\n"
    "- Geçerli biçimde seri = son 8 hane (baştaki sıfırlar korunur) ve her zaman yazılır. n = serinin ilk 7 "
    "hanesinin tam sayı değeri, c = 8. hane; n mod 7 = c ise `\"true\"`, değilse `\"false\"` (c 7, 8, 9 ise "
    "her zaman `\"false\"`). Yalnız tam sayı aritmetiği.\n"
    "- Önek denetlenmez (`000` kabul), havayolu adı yazılmaz. Satırlar bağımsızdır; mükerrerlik işaretlenmez.\n"
    "- Adı geçmeyen sütunların hücre içeriği denetlenmez; bütün hücreler JSON metnidir (`awb_column` hücresinin "
    "metin olmaması girdiyi geçersiz yapar).\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; sütun adları boş değil ve benzersizdir. Satırsız tablo: yalnız "
    "iki sütun adı eklenir; ad koşulları satır olmasa da denetlenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "awb_column", "serial_column", "valid_column"],
    "description": "Konşimento tablosu, AWB sütununun adı ve eklenecek seri ile doğrulama sütunlarının adları.",
    "properties": {
        "table": TABLO, "awb_column": SUTUN_ADI, "serial_column": SUTUN_ADI, "valid_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["hyphen-form", "malformed-form", "plain-form"]
SINIRLAR = ["ascii-digits", "check-digit-range", "digit-count", "no-rows", "serial-extremes"]
UCLAR = ["case-sensitive-names", "column-order", "duplicate-numbers", "leading-zeros", "no-trim",
         "prefix-not-checked", "separator-variants", "space-names"]
KAPSAM = {
    "hyphen-form": "`ddd-dddddddd` biçimi: kontrol hanesi tutan ve tutmayan numaralar; seri her zaman yazılır.",
    "plain-form": "Tiresiz 11 hane: önek ilk 3 hane, seri son 8 hane.",
    "malformed-form": "Boşluk ayraç, boş hücre, eksik hane, yanlış yerde tire, harf, sondaki boşluk, alt çizgi: "
                      "satır hatası değil, `\"\"` ve `\"false\"`.",
    "digit-count": "Önek 3 (2 ve 4 değil), seri 8 (7 ve 9 değil), tiresiz 11 hane (10 ve 12 değil).",
    "check-digit-range": "Kalan 6 ve son hane 6 `true`, son hane 7 `false`; kalan 0 ve son hane 0 `true`; son "
                         "hane 7, 8, 9 her zaman `false`.",
    "serial-extremes": "Seri `00000000`–`99999999` uçları: `00000000`, `00000011`, `99999992` `true`; "
                       "`00000006`, `00000010`, `99999993`, `99999999` `false`.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir; aynı iki ad, var olan ad ya da tabloda olmayan "
               "`awb_column` satır olmasa da INVALID_INPUT.",
    "ascii-digits": "Tam genişlikli, Arap-Hint ve üst simge rakamlar hane sayılmaz: `\"\"`, `\"false\"`.",
    "leading-zeros": "Seride ve önekte baştaki sıfırlar korunur ve değeri değiştirmez (`00123454`).",
    "duplicate-numbers": "Aynı numara üç satırda, aynı seri başka önekle tiresiz: her satır ayrı doğrulanır.",
    "no-trim": "Baştaki, sondaki ya da tireden sonraki boşluk, sekme, satır sonu, bölünmez boşluk: kırpılmaz, "
               "`false`.",
    "prefix-not-checked": "Önek `000` ve `999` kabul; sonucu yalnız kontrol hanesi belirler.",
    "separator-variants": "Bölü, nokta, çift tire, baş/son tire, ikinci tire, Unicode tire ve eksi işaretleri "
                          "geçersiz biçimdir.",
    "case-sensitive-names": "`AWB` ile `awb`, `Serial` ile `serial` ayrı adlardır; `AWB` sütunu denetlenmez.",
    "space-names": "Yalnız boşluktan oluşan adlar (`\" \"`, `\"  \"`, `\"   \"`) geçerli ve birbirinden farklıdır.",
    "column-order": "AWB sütunu ilk sütun; diğer sütunlardaki herhangi bir metin denetlenmez, iki yeni sütun en "
                    "sona.",
}
ORNEK_GECERLI = "hyphen-form"
ORNEK_GECERSIZ = "awb-column-absent"
OGRETI = ("AWB numarası 3 haneli önek ve 8 haneli seridir; serinin ilk 7 hanesinin 7'ye bölümünden kalan 8. "
          "haneye eşitse kontrol hanesi tutar. Kalan 0–6 olduğundan son hane 7, 8 ya da 9 olan numara hiç tutmaz. "
          "Biçimi bozuk hücre bir bulgudur: seri boş, sonuç `false` yazılır; girdiyi yalnız ad ve tablo kuralları "
          "geçersiz kılar.")
KAYNAK = ("Kural: hava kargoda genel bilinen mod 7 kontrol hanesi kuralı, sözleşmedeki tanımla (seri ilk 7 "
          "hanenin 7'ye bölümünden kalan = 8. hane); IATA yayınlarından ya da ticari yazılımlardan metin, tablo veya "
          "kod alınmadı. Beklenen sonuçlar beceri koşusundan önce elle, her seri için n = 7 × q + r bölmesiyle "
          "hesaplandı; yalnız aritmetik denetimi için ayrı bir küçük tam sayı bölme hesabıyla karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her geçerli biçimli hücrede seri = son 8 hane; n = serinin ilk 7 hanesi (tam sayı), c = 8. hane;
n = 7 × q + r yazılıp r = c ise `true`, değilse `false`. Biçimi bozuk hücrede seri `""`, sonuç `"false"`.
Çıktıda girdi sütunları ve hücreleri aynen, sonra `serial_column`, sonra `valid_column`.

Kullanılan bölmeler (her biri elle uzun bölmeyle, sonra ayrı küçük hesapla denetlendi):
- 4187209 = 7 × 598172 + 5
- 3045112 = 7 × 435016 + 0
- 6180437 = 7 × 882919 + 4
- 1762958 = 7 × 251851 + 1
- 2004811 = 7 × 286401 + 4
- 3141592 = 7 × 448798 + 6
- 2718281 = 7 × 388325 + 6
- 6543210 = 7 × 934744 + 2
- 7777777 = 7 × 1111111 + 0
- 9999999 = 7 × 1428571 + 2
- 0012345 → 12345 = 7 × 1763 + 4
- 0000000 → 0 = 7 × 0 + 0; 0000001 → 1 = 7 × 0 + 1

Notlar ve yorumlar (sözleşmeden çıkarılan, yeni kural değil):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Sözleşme "bütün hücreler ortak tablo kuralı gereği JSON metnidir" dediği için AWB dışındaki bir sütunda `null`
  hücre de INVALID_INPUT sayıldı (`other-cell-null`).
- Satırsız tabloda da `awb_column` tabloda bulunmalıdır ("`awb_column` tabloda bulunur" maddesi satır sayısına
  bağlı değil); `no-rows-awb-absent` bu yüzden INVALID_INPUT.
- Bu becerinin girdisinde tam sayı alanı yoktur; vectors.json JCS ile yazıldığından `2.0` gibi bir değer `2`
  olurdu, bu yüzden böyle bir geçersiz vektör yazılmadı. Metin olmayan AWB hücresi için JSON sayısı `41872095`
  kullanıldı; JCS onu değiştirmez ve metin olmadığından geçersiz kalır.
- Sır taraması için 11 haneli tiresiz numaralar kimlik numarası sağlamasına uymayacak, telefon ve kart desenine
  benzemeyecek biçimde seçildi.

## hyphen-form
Sütunlar shipment, awb, weight_kg. K1 235-41872095: r 5 = c 5 → true. K2 157-30451120: r 0 = c 0 → true.
K3 618-61804374: r 4 = c 4 → true. K4 176-17629583: r 1 ≠ 3 → false (seri 17629583 yine yazılır).
K5 020-20048119: c 9 → false (r 4). weight_kg hücreleri (boş dahil) denetlenmez.

## plain-form
P1 23541872095: önek 235, seri 41872095, r 5 = 5 → true. P2 15730451126: seri 30451126, r 0 ≠ 6 → false.
P3 61961804374: r 4 = 4 → true. P4 17631415926: seri 31415926, r 6 = 6 → true. P5 07427182816: seri
27182816, r 6 = 6 → true. P6 99965432105: seri 65432105, r 2 ≠ 5 → false.

## malformed-form
M1 `235 41872095` (boşluk ayraç), M2 boş, M3 `235-4187209` (seri 7), M4 `2354-1872095` (tire yanlış yerde),
M5 `XX5-41872095` (harf), M6 `235-41872095 ` (sondaki boşluk), M7 `235_41872095`, M9 `abc` → `""`, `false`.
M8 `23541872095` geçerli tiresiz → 41872095, true.

## digit-count
Tireli: `35-41872095` (önek 2), `2350-41872095` (önek 4), `235-4187209` (seri 7), `235-418720950` (seri 9) →
`""`, false; `235-41872095` → 41872095, true.
Tiresiz: `2354187209` (10), `235418720950` (12), `023541872095` (12), `41872095` (8) → `""`, false;
`23541872095` (11) → 41872095, true.

## check-digit-range
176-31415926: r 6 = 6 → true. 176-31415927: c 7 → false. 176-31415925: r 6 ≠ 5 → false. 176-77777770: r 0 = 0
→ true. 176-77777777, 176-77777778, 176-77777779: c 7, 8, 9 → false. Seriler her satırda yazılır.

## serial-extremes
074-00000000: n 0, r 0 = 0 → true. 074-00000006: r 0 ≠ 6 → false. 074-00000010: n 1, r 1 ≠ 0 → false.
074-00000011: r 1 = 1 → true. 074-99999992: r 2 = 2 → true. 074-99999993: r 2 ≠ 3 → false. 074-99999999: c 9
→ false. 07400000000 (tiresiz): seri 00000000 → true.

## no-rows
columns [awb, note], rows [] → columns [awb, note, serial, valid], rows []. Satırsızken valid_column = serial
→ INVALID_INPUT; valid_column = awb (tabloda var) → INVALID_INPUT; awb_column `AWB` (tabloda yok) →
INVALID_INPUT.

## ascii-digits
`235-41872095` → true. `２35-41872095` (U+FF12), `235-4187209５` (U+FF15), `٢٣٥-٤١٨٧٢٠٩٥` (U+0660–0669),
`²35-41872095` (U+00B2) → `""`, false.

## leading-zeros
001-00123454: n 12345, r 4 = 4 → seri `00123454`, true. 001-00123450: r 4 ≠ 0 → false. 00100123454 (tiresiz) →
`00123454`, true. 00100000007: seri `00000007`, c 7 → false.

## duplicate-numbers
D1, D2, D5 618-61804374 → true (her biri ayrı). D3 61961804374 (aynı seri, önek 619, tiresiz) → true. D4 618-61804375: r 4 ≠ 5 → false.
Mükerrerlik işaretlenmez.

## no-trim
Başta boşluk, sonda boşluk, tireden sonra boşluk, sonda `\\n`, başta `\\t`, sonda U+00A0 → `""`, false.
`235-41872095` → true.

## prefix-not-checked
000-41872095 → true; 999-41872095 → true; 00041872095 → true; 999-41872096: r 5 ≠ 6 → false.

## separator-variants
`235/41872095`, `235.41872095`, `235--41872095`, `-23541872095`, `23541872095-`, `235-4187-2095`, U+2010,
U+2013, U+2212, U+FF0D tireli → `""`, false. `235-41872095` → true.

## case-sensitive-names
columns [AWB, awb, serial, valid]; awb_column awb, serial_column Serial, valid_column Valid → iki yeni sütun
Serial, Valid. Satır 1 awb 235-41872095 → 41872095, true. Satır 2 awb 176-31415925 → 31415925, false (AWB
hücresi 235-41872095 dikkate alınmaz).

## space-names
columns [" ", awb]; serial_column "  " (iki boşluk), valid_column "   " (üç boşluk). 235-41872095 → true;
157-30451126 → false.

## column-order
columns [awb, origin, dest, pieces]. 618-61804374 → true; 176-17629583 → false; `61961804374` → true. origin,
dest, pieces hücreleri (`""`, `İST`, `null` metni, `235-XYZ`) değişmeden kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, awb="awb", seri="serial", gecerli="valid": {  # noqa: E731
    "table": tablo, "awb_column": awb, "serial_column": seri, "valid_column": gecerli}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
TEK = lambda hucreler: [[h] for h in hucreler]  # noqa: E731
A = ["awb"]
ASV = ["awb", "serial", "valid"]
BOZUK = ("", "false")
DOGRU = ("41872095", "true")

KONS = [["K1", "235-41872095", "12.5"], ["K2", "157-30451120", "3"], ["K3", "618-61804374", ""],
        ["K4", "176-17629583", "120.75"], ["K5", "020-20048119", "8"]]
DUZ = [["P1", "23541872095"], ["P2", "15730451126"], ["P3", "61961804374"], ["P4", "17631415926"],
       ["P5", "07427182816"], ["P6", "99965432105"]]
BOZ = [["M1", "235 41872095"], ["M2", ""], ["M3", "235-4187209"], ["M4", "2354-1872095"], ["M5", "XX5-41872095"],
       ["M6", "235-41872095 "], ["M7", "235_41872095"], ["M8", "23541872095"], ["M9", "abc"]]
HANE_TIRE = TEK(["35-41872095", "2350-41872095", "235-4187209", "235-418720950", "235-41872095"])
HANE_DUZ = TEK(["2354187209", "235418720950", "023541872095", "41872095", "23541872095"])
KONTROL = TEK(["176-31415926", "176-31415927", "176-31415925", "176-77777770", "176-77777777", "176-77777778",
               "176-77777779"])
UC = TEK(["074-00000000", "074-00000006", "074-00000010", "074-00000011", "074-99999992", "074-99999993",
          "074-99999999", "07400000000"])
RAKAM = TEK(["235-41872095", "\uff1235-41872095", "235-4187209\uff15",
             "\u0662\u0663\u0665-\u0664\u0661\u0668\u0667\u0662\u0660\u0669\u0665", "\u00b235-41872095"])
SIFIR = TEK(["001-00123454", "001-00123450", "00100123454", "00100000007"])
MUK = [["D1", "618-61804374"], ["D2", "618-61804374"], ["D3", "61961804374"], ["D4", "618-61804375"],
       ["D5", "618-61804374"]]
KIRP = TEK([" 235-41872095", "235-41872095 ", "235- 41872095", "235-41872095\n", "\t235-41872095",
            "235-41872095\u00a0", "235-41872095"])
ONEK = TEK(["000-41872095", "999-41872095", "00041872095", "999-41872096"])
AYRAC = TEK(["235/41872095", "235.41872095", "235--41872095", "-23541872095", "23541872095-", "235-4187-2095",
             "235\u201041872095", "235\u201341872095", "235\u221241872095", "235\uff0d41872095", "235-41872095"])
HARF = [["235-41872095", "235-41872095", "s", "v"], ["X", "176-31415925", "", ""]]
BOSLUK = [["a", "235-41872095"], ["b", "157-30451126"]]
SIRA = [["618-61804374", "", "İST", "3"], ["176-17629583", "FRA", "null", ""], ["61961804374", "235-XYZ", "JFK", "x"]]
TEMEL = T(A, [["235-41872095"]])

VEKTORLER = [
    {"id": "hyphen-form", "case": "typical", "covers": ["hyphen-form"], "oracle": "hyphen-form",
     "input": B(T(["shipment", "awb", "weight_kg"], KONS)),
     "expected": SONUC(["shipment", "awb", "weight_kg", "serial", "valid"],
                       EK(KONS, [("41872095", "true"), ("30451120", "true"), ("61804374", "true"),
                                 ("17629583", "false"), ("20048119", "false")]))},
    {"id": "plain-form", "case": "typical", "covers": ["plain-form"], "oracle": "plain-form",
     "input": B(T(["ref", "awb"], DUZ), seri="seri", gecerli="gecerli"),
     "expected": SONUC(["ref", "awb", "seri", "gecerli"],
                       EK(DUZ, [("41872095", "true"), ("30451126", "false"), ("61804374", "true"),
                                ("31415926", "true"), ("27182816", "true"), ("65432105", "false")]))},
    {"id": "malformed-form", "case": "typical", "covers": ["malformed-form"], "oracle": "malformed-form",
     "input": B(T(["id", "awb"], BOZ), gecerli="ok"),
     "expected": SONUC(["id", "awb", "serial", "ok"], EK(BOZ, [BOZUK] * 7 + [DOGRU, BOZUK]))},
    # sınırlar
    {"id": "digit-count-hyphen", "case": "boundary", "covers": ["digit-count"], "oracle": "digit-count",
     "input": B(T(A, HANE_TIRE)), "expected": SONUC(ASV, EK(HANE_TIRE, [BOZUK] * 4 + [DOGRU]))},
    {"id": "digit-count-plain", "case": "boundary", "covers": ["digit-count"], "oracle": "digit-count",
     "input": B(T(A, HANE_DUZ)), "expected": SONUC(ASV, EK(HANE_DUZ, [BOZUK] * 4 + [DOGRU]))},
    {"id": "check-digit-range", "case": "boundary", "covers": ["check-digit-range"], "oracle": "check-digit-range",
     "input": B(T(A, KONTROL)),
     "expected": SONUC(ASV, EK(KONTROL, [("31415926", "true"), ("31415927", "false"), ("31415925", "false"),
                                         ("77777770", "true"), ("77777777", "false"), ("77777778", "false"),
                                         ("77777779", "false")]))},
    {"id": "serial-extremes", "case": "boundary", "covers": ["serial-extremes"], "oracle": "serial-extremes",
     "input": B(T(A, UC)),
     "expected": SONUC(ASV, EK(UC, [("00000000", "true"), ("00000006", "false"), ("00000010", "false"),
                                    ("00000011", "true"), ("99999992", "true"), ("99999993", "false"),
                                    ("99999999", "false"), ("00000000", "true")]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(["awb", "note"], [])), "expected": SONUC(["awb", "note", "serial", "valid"], [])},
    {"id": "no-rows-same-names", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(["awb", "note"], []), gecerli="serial")},
    {"id": "no-rows-valid-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(["awb", "note"], []), gecerli="awb")},
    {"id": "no-rows-awb-absent", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(["awb", "note"], []), awb="AWB")},
    {"id": "ascii-digits", "case": "boundary", "covers": ["ascii-digits"], "oracle": "ascii-digits",
     "input": B(T(A, RAKAM)), "expected": SONUC(ASV, EK(RAKAM, [DOGRU] + [BOZUK] * 4))},
    # uçlar
    {"id": "leading-zeros", "case": "edge", "covers": ["leading-zeros"], "oracle": "leading-zeros",
     "input": B(T(A, SIFIR)),
     "expected": SONUC(ASV, EK(SIFIR, [("00123454", "true"), ("00123450", "false"), ("00123454", "true"),
                                       ("00000007", "false")]))},
    {"id": "duplicate-numbers", "case": "edge", "covers": ["duplicate-numbers"], "oracle": "duplicate-numbers",
     "input": B(T(["shipment", "awb"], MUK)),
     "expected": SONUC(["shipment", "awb", "serial", "valid"],
                       EK(MUK, [("61804374", "true")] * 3 + [("61804375", "false"), ("61804374", "true")]))},
    {"id": "no-trim", "case": "edge", "covers": ["no-trim"], "oracle": "no-trim",
     "input": B(T(A, KIRP)), "expected": SONUC(ASV, EK(KIRP, [BOZUK] * 6 + [DOGRU]))},
    {"id": "prefix-not-checked", "case": "edge", "covers": ["prefix-not-checked"], "oracle": "prefix-not-checked",
     "input": B(T(A, ONEK)),
     "expected": SONUC(ASV, EK(ONEK, [DOGRU, DOGRU, DOGRU, ("41872096", "false")]))},
    {"id": "separator-variants", "case": "edge", "covers": ["separator-variants"], "oracle": "separator-variants",
     "input": B(T(A, AYRAC)), "expected": SONUC(ASV, EK(AYRAC, [BOZUK] * 10 + [DOGRU]))},
    {"id": "case-sensitive-names", "case": "edge", "covers": ["case-sensitive-names"],
     "oracle": "case-sensitive-names",
     "input": B(T(["AWB", "awb", "serial", "valid"], HARF), seri="Serial", gecerli="Valid"),
     "expected": SONUC(["AWB", "awb", "serial", "valid", "Serial", "Valid"],
                       EK(HARF, [DOGRU, ("31415925", "false")]))},
    {"id": "space-names", "case": "edge", "covers": ["space-names"], "oracle": "space-names",
     "input": B(T([" ", "awb"], BOSLUK), seri="  ", gecerli="   "),
     "expected": SONUC([" ", "awb", "  ", "   "], EK(BOSLUK, [DOGRU, ("30451126", "false")]))},
    {"id": "column-order", "case": "edge", "covers": ["column-order"], "oracle": "column-order",
     "input": B(T(["awb", "origin", "dest", "pieces"], SIRA)),
     "expected": SONUC(["awb", "origin", "dest", "pieces", "serial", "valid"],
                       EK(SIRA, [("61804374", "true"), ("17629583", "false"), ("61804374", "true")]))},
    # önkoşullar ve şema
    {"id": "awb-column-absent", "case": "invalid", "oracle": "sozlesme", "input": B(TEMEL, awb="awb_no")},
    {"id": "awb-column-case", "case": "invalid", "oracle": "sozlesme", "input": B(TEMEL, awb="AWB")},
    {"id": "serial-empty", "case": "invalid", "oracle": "sozlesme", "input": B(TEMEL, seri="")},
    {"id": "valid-empty", "case": "invalid", "oracle": "sozlesme", "input": B(TEMEL, gecerli="")},
    {"id": "serial-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["awb", "serial"], [["235-41872095", "x"]]))},
    {"id": "valid-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["awb", "valid"], [["235-41872095", "x"]]))},
    {"id": "serial-is-awb", "case": "invalid", "oracle": "sozlesme", "input": B(TEMEL, seri="awb")},
    {"id": "serial-equals-valid", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEMEL, seri="check", gecerli="check")},
    {"id": "awb-cell-number", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(A, [["235-41872095"], [41872095]]))},
    {"id": "awb-cell-null", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(A, [[None], ["235-41872095"]]))},
    {"id": "other-cell-null", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["awb", "note"], [["235-41872095", None]]))},
    {"id": "name-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": TEMEL, "awb_column": "awb", "serial_column": 1, "valid_column": "valid"}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["awb", "note"], [["235-41872095", "a"], ["235-41872095"]]))},
    {"id": "duplicate-columns", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["awb", "awb"], [["235-41872095", "235-41872095"]]))},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": TEMEL, "awb_column": "awb", "serial_column": "serial"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(TEMEL), "prefix_check": True}},
]
