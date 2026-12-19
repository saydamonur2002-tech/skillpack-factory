from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "hs-code-validate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Check the digit format, allowed length and chapter range of HS or tariff codes per row against a "
            "section-chapter table given in the request, and append five result columns to the shared table.")
GOVDE = (
    "Her satırda GTİP/HS kodu hücresinin hane biçimini, izinli hane uzunluğunu ve fasıl (ilk iki hane) ile "
    "istekte verilen bölüm-fasıl aralıklarını denetler; sonucu `digits_column`, `chapter_column`, "
    "`section_column`, `valid_column`, `reason_column` adlı beş yeni sütun olarak bu sırayla tablonun sonuna "
    "ekler. Satır sayısı ve sırası, girdi sütunları ve hücreleri değişmez.\n\n"
    "Girdi: `table`, `code_column`, `allowed_lengths`, `sections`, `reserved_chapters` ve beş yeni sütun adı; "
    "bütün alanlar zorunludur (`reserved_chapters` boş dizi olabilir); başka alan yoktur.\n\n"
    "- `allowed_lengths`: 1–6 öğe; her öğe JSON tam sayısı, çift, 2 ≤ n ≤ 12; öğeler farklı; sıra önemsiz.\n"
    "- `sections`: 1–30 öğe; her öğe tam olarak `section`, `from`, `to`. `section` boş olmayan ve yalnız boşluk "
    "karakterlerinden (Python `str.isspace()`) oluşmayan metin, çıktıya birebir yazılır; aynı metin birden çok "
    "aralıkta kullanılabilir. `from`, `to` tam iki ASCII rakamlı metin `\"01\"`–`\"99\"`, `from` ≤ `to`. "
    "Aralıklar iki uç dahil kapalıdır ve çakışmaz; bitişik aralıklar ve aralar arasında boşluk serbesttir; "
    "liste sırası önemsizdir.\n"
    "- `reserved_chapters`: 0–20 öğe; her öğe `\"01\"`–`\"99\"` iki ASCII rakamlı metin; öğeler farklı. "
    "Kullanılmayan fasıl bir aralığın içinde olabilir.\n"
    "- Bütün istek alanları satır olmasa da doğrulanır.\n\n"
    "Denetim (her satır, sırayla; ilk tutan kural sonucu belirler): (1) hücre `^[0-9]+([. ][0-9]+)*$` desenine "
    "tam uymalı (gruplar arasında tek nokta ya da tek U+0020 boşluk; karışık serbest; grup uzunlukları serbest); "
    "boş hücre, baştaki/sondaki ayıraç ya da boşluk, art arda iki ayıraç, sekme, satır sonu (sondaki tek `\\n` "
    "dahil), tire, harf ve ASCII dışı rakamlar → `format`. (2) Ayıraçlar atılınca kalan rakam dizisinin "
    "uzunluğu `allowed_lengths` içinde değilse → `length`. (3) Fasıl (ilk iki hane) `reserved_chapters` "
    "içindeyse → `reserved` (fasıl hiçbir aralıkta olmasa da önce gelir). (4) Fasıl hiçbir aralıkta değilse "
    "(`00` dahil) → `chapter`. (5) Aksi hâlde gerekçe `\"\"`.\n\n"
    "Yazılan değerler: `digits_column` biçim geçerliyse ayıraçsız rakam dizisi (baştaki sıfırlar korunur), "
    "değilse `\"\"`; `chapter_column` biçim geçerli ve en az iki haneliyse ilk iki hane, değilse `\"\"`; "
    "`section_column` fasıl boş değil ve bir aralıktaysa o aralığın `section` metni (gerekçe `length` ya da "
    "`reserved` olsa da), değilse `\"\"`; `valid_column` `\"true\"` ya da `\"false\"`; `reason_column` `\"\"`, "
    "`\"format\"`, `\"length\"`, `\"reserved\"`, `\"chapter\"`. Hesap yalnız metin işlemidir.\n\n"
    "Önkoşullar: ortak tablo (sütun adları boş olmayan, farklı metinler; her satır başlık genişliğinde; her hücre "
    "JSON metni, bütün sütunlarda). İstekteki sütun adları boş ya da yalnız boşluktan oluşamaz; adlar birebir, "
    "harf duyarlı karşılaştırılır, kırpılmaz. `code_column` tabloda vardır; beş yeni ad tabloda yoktur ve "
    "birbirinden farklıdır. `code_column` dışındaki sütunlar denetlenmez; aynı kod birden çok satırda "
    "bulunabilir. Geçersiz kod satır hatası değildir; INVALID_INPUT yalnız isteğin ya da tablonun bu sözleşmeye "
    "uymamasıdır. Satırsız tablo: beş sütun adı eklenir, `rows` boş.\n\n"
    "Kapsam dışı: kodun tarife cetvelinde bulunup bulunmadığı, sınıflandırma doğruluğu, eşya tanımları ve vergi "
    "oranları. Beceri tarife sınıflandırma kararı, vergi ya da hukuki görüş vermez; gerçek bölüm-fasıl tablosu "
    "kodda yoktur, istekte verilir.")
_FASIL = {"type": "string", "pattern": "^(0[1-9]|[1-9][0-9])$"}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "code_column", "allowed_lengths", "sections", "reserved_chapters", "digits_column",
                 "chapter_column", "section_column", "valid_column", "reason_column"],
    "description": "Tablo, kod sütunu, izinli hane uzunlukları, bölüm-fasıl aralıkları, kullanılmayan fasıllar ve "
                   "beş yeni sütun adı.",
    "properties": {
        "table": TABLO, "code_column": SUTUN_ADI,
        "allowed_lengths": {"type": "array", "minItems": 1, "maxItems": 6, "uniqueItems": True,
                            "items": {"type": "integer", "minimum": 2, "maximum": 12, "multipleOf": 2}},
        "sections": {"type": "array", "minItems": 1, "maxItems": 30, "items": {
            "type": "object", "additionalProperties": False, "required": ["section", "from", "to"],
            "properties": {"section": {"type": "string", "minLength": 1}, "from": _FASIL, "to": _FASIL}}},
        "reserved_chapters": {"type": "array", "maxItems": 20, "uniqueItems": True, "items": _FASIL},
        "digits_column": SUTUN_ADI, "chapter_column": SUTUN_ADI, "section_column": SUTUN_ADI,
        "valid_column": SUTUN_ADI, "reason_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["invalid-reasons", "valid-codes"]
SINIRLAR = ["allowed-lengths-count", "allowed-lengths-values", "chapter-range-edges", "chapter-two-digits",
            "code-length", "no-rows", "range-adjacency", "reserved-count", "sections-count"]
UCLAR = ["chapter-zero", "duplicate-codes", "exact-column-names", "format-violations", "leading-zeros",
         "reserved-precedence", "rule-order", "section-text-verbatim", "separator-forms", "unchecked-columns",
         "unsorted-lists"]
KAPSAM = {
    "valid-codes": "Sözleşme Örnek 1: noktalı, ayıraçsız, boşluklu ve baştaki sıfırlı geçerli kodlar.",
    "invalid-reasons": "Sözleşme Örnek 2: `format`, `length`, `reserved`, `chapter` gerekçelerinin her biri.",
    "no-rows": "Satırsız tablo: beş sütun adı eklenir, `rows` boş; geçersiz istek alanı satırsız tabloda da "
               "INVALID_INPUT.",
    "allowed-lengths-count": "`allowed_lengths` 1 ve 6 öğe geçerli; boş dizi ve 7 öğe INVALID_INPUT.",
    "allowed-lengths-values": "2 ve 12 geçerli; 0, 14, tek sayı 7, metin `\"8\"` ve yinelenen 6 INVALID_INPUT.",
    "code-length": "Hane sayısı izinli uzunluğun bir altı ve bir üstü `length`; 12 hane geçerli, 13 hane `length`.",
    "chapter-two-digits": "1 haneli kodda fasıl ve bölüm boş; 2 haneli kodda fasıl yazılır (izinliyse geçerli).",
    "sections-count": "1 ve 30 aralık geçerli; boş `sections` ve 31 aralık INVALID_INPUT.",
    "chapter-range-edges": "Aralık uçları dahil (`01`, `09`, `10`, `20`, `99`); hemen dışı (`21`, `98`) "
                           "`chapter`; `from` `\"00\"`, `to` `\"100\"`, `from` JSON sayısı INVALID_INPUT.",
    "range-adjacency": "Bitişik ve tek fasıllık aralıklar geçerli; tek fasılda çakışan aralıklar ve `from` > `to` "
                       "INVALID_INPUT.",
    "reserved-count": "0 ve 20 kullanılmayan fasıl geçerli; 21 öğe, yinelenen öğe ve `\"00\"` INVALID_INPUT.",
    "separator-forms": "Nokta ve boşluk karışık, tek haneli gruplar, düzensiz grup uzunlukları ve tek grup geçerli.",
    "format-violations": "Sondaki/baştaki ayıraç ya da boşluk, çift ayıraç, sekme, sondaki `\\n`, tire, virgül, "
                         "harf, U+00A0, Arap-Hint ve tam genişlikli rakamlar `format`.",
    "reserved-precedence": "Kullanılmayan fasıl, aralık içinde (bölüm yazılır) ve hiçbir aralıkta değilken "
                           "(bölüm boş) `reserved`.",
    "rule-order": "Uzunluk denetimi kullanılmayan fasıl ve aralık denetiminden önce gelir.",
    "leading-zeros": "Baştaki sıfırlar hane ve fasılda korunur (`0101 21` → `010121`).",
    "chapter-zero": "Fasıl `00` hiçbir aralıkta olamaz: `chapter`.",
    "duplicate-codes": "Aynı kod ve aynı satır birden çok kez: her satır ayrı değerlendirilir.",
    "unchecked-columns": "Kod dışındaki sütunlarda boş, boşluk ya da sayı benzeri metin denetlenmez, aynen kalır.",
    "exact-column-names": "Adlar harf duyarlı ve kırpılmadan karşılaştırılır: tablodaki `Hane` varken yeni "
                          "`hane` geçerli; `\" gtip\"` adlı kod sütunu `gtip` ile eşleşmez (INVALID_INPUT).",
    "section-text-verbatim": "Baştaki/sondaki boşluklu ve Türkçe harfli `section` metni birebir yazılır; aynı "
                             "metin iki aralıkta.",
    "unsorted-lists": "Sırasız `allowed_lengths` ve `sections` listeleri sonucu değiştirmez.",
}
ORNEK_GECERLI = "valid-codes"
ORNEK_GECERSIZ = "allowed-length-odd"
OGRETI = ("Denetim yalnız metin işlemidir: önce hücrenin biçimi, sonra ayıraçsız hane sayısı, sonra kullanılmayan "
          "fasıl, en son fasılın bölüm aralığı sınanır; ilk tutan kural gerekçeyi verir. Geçersiz kod satırın "
          "hatası değildir, satır `false` ve bir gerekçeyle yazılır. Fasıl ve bölüm, gerekçe uzunluk ya da "
          "kullanılmayan fasıl olsa da yazılır.")
KAYNAK = ("Armonize Sistem tabanlı tarife kodlarının genel yapısı (ilk iki hane fasıl, ilk altı hane uluslararası "
          "ortak, sonraki haneler ulusal ayrıntı; fasıllar bölümler altında; bazı fasıl numaraları kullanılmaz); "
          "kamu malı karşılığı ABD Uluslararası Ticaret Komisyonu'nun (USITC) Harmonized Tariff Schedule of the "
          "United States genel notları ve fasıl düzeni. Gerçek bölüm-fasıl tablosu, kullanılmayan fasıllar ve "
          "izinli uzunluklar kodda yoktur, istekte verilir; vektörlerdeki bölüm adları ve aralıklar uydurmadır. "
          "Beklenen sonuçlar beceri koşusundan önce sözleşmeden elle çıkarıldı (beceri kodu çalıştırılmadı). "
          "Sözleşmenin üç elle hesaplanmış örneği aynen vektördür. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle çıkarıldı. Her satırda sırayla: (1) hücre `^[0-9]+([. ][0-9]+)*$` desenine tam uymuyorsa `format` (hane,
fasıl, bölüm boş); (2) ayıraçsız hane sayısı `allowed_lengths` içinde değilse `length`; (3) fasıl (ilk iki hane)
`reserved_chapters` içindeyse `reserved`; (4) fasıl hiçbir aralıkta değilse `chapter`; (5) geçerli. Fasıl yalnız
en az iki hanede yazılır; bölüm, fasıl bir aralıktaysa gerekçe ne olursa olsun yazılır. Yeni sütunlar en sona:
hane, fasil, bolum, gecerli, neden (vektörlerdeki adlar).

Ortak istek (aksi yazılmadıkça): `allowed_lengths` [6, 8, 10, 12]; `sections` Grup-1 01–24, Grup-2 25–83,
Grup-3 84–89; `reserved_chapters` ["77"]. Satır gösterimi: kod → hane | fasıl | bölüm | gecerli | neden.

Notlar ve varsayımlar:
- `allowed_lengths` için JSON `8.0` değeri sözleşmeye göre geçersizdir; ama vectors.json JCS ile yazıldığından
  `8.0` `8` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı; yalnız burada
  not edildi. Aynı nedenle sözleşmedeki `from` JSON sayısı örneği `1` tam sayısıyla sınandı.
- 7 öğeli `allowed_lengths` yalnız sayıyla geçersiz kılınamaz (izinli farklı değer yalnız altı tanedir: 2, 4, 6,
  8, 10, 12); vektördeki yedinci öğe 14'tür, liste hem sayıca hem değerce geçersizdir.
- Bölüm adları ve aralıklar uydurmadır; gerçek tarife tablosu değildir.

## valid-codes
Sözleşme Örnek 1 aynen.
8471.30.00.00 → 8471300000 (10) | 84 | Grup-3 | true. 847130 → 847130 (6) | 84 | Grup-3 | true.
8471 30 00 → 84713000 (8) | 84 | Grup-3 | true. 0101.21 → 010121 (6, baştaki sıfır korunur) | 01 | Grup-1 | true.

## invalid-reasons
Sözleşme Örnek 2 aynen.
8471..30 → art arda iki nokta → format. ` 847130` → baştaki boşluk → format. 84713 → 5 hane → length, fasıl
84, Grup-3. 8 → 1 hane → length, fasıl ve bölüm boş. 7701.10 → 770110, fasıl 77 kullanılmayan → reserved,
77 ∈ 25–83 → Grup-2. 9503.00 → 950300, 95 hiçbir aralıkta değil → chapter, bölüm boş. "" → format.

## no-rows
Sözleşme Örnek 3 aynen: columns [kalem, gtip, hane, fasil, bolum, gecerli, neden], rows [].

## allowed-lengths-single
`allowed_lengths` [6] (1 öğe, alt sınır); `sections` tek aralık Grup-3 84–89 (1 öğe, alt sınır).
847130 → 6 hane → Grup-3, true. 84713 → 5 hane (bir altı) → length, 84, Grup-3. 8471300 → 7 hane (bir üstü) →
length, 84, Grup-3. 8471.30.00 → 84713000 (8, bu istekte izinli değil) → length, 84, Grup-3. 0101.21 → 010121
(6) → fasıl 01 kullanılmayan değil, tek aralık 84–89 dışında → chapter, bölüm boş.

## allowed-lengths-six
`allowed_lengths` [12, 2, 10, 4, 8, 6] (6 öğe, üst sınır; sırasız; 2 ve 12 değer uçları).
84 → 2 hane izinli → fasıl 84, Grup-3, true. 8 → 1 hane → length, fasıl boş, bölüm boş. 847 → 3 hane → length,
84, Grup-3. 8471.30.00.00.00 → 847130000000 (12) → true, Grup-3. 8471.30.00.00.001 → 13 hane → length, 84,
Grup-3. 2501 → 4 hane → 25, Grup-2, true. 0101.21.10.00 → 0101211000 (10) → 01, Grup-1, true.

## sections-thirty
30 tek fasıllık aralık: B01 = 01–01, …, B30 = 30–30 (sırayla); `reserved_chapters` [].
010000 → fasıl 01 → B01, true. 300000 → B30, true. 150000 → B15, true. 310000 → 31 hiçbir aralıkta değil →
chapter, bölüm boş.

## chapter-range-edges
`sections` (bu sırayla, sırasız): Son 99–99, " Bölüm İ " 10–10, İlk 01–09, " Bölüm İ " 11–20;
`reserved_chapters` []. İlk ile 10–10 bitişik, 10–10 ile 11–20 bitişik; aynı metin iki aralıkta.
010000 → İlk. 090000 → İlk. 100000 → " Bölüm İ " (boşluklar korunur). 110000 → " Bölüm İ ". 200000 →
" Bölüm İ ". 210000 → hemen dışı → chapter. 980000 → chapter. 990000 → Son. Geçerli olanlar true.

## reserved-twenty
`reserved_chapters` 70, 71, …, 89 (20 öğe, üst sınır); ortak aralıklar.
700000 → 70 kullanılmayan → reserved, 70 ∈ 25–83 → Grup-2. 890000 → reserved, Grup-3. 690000 → Grup-2, true.
900000 → 90 kullanılmayan değil, aralık dışı → chapter, bölüm boş.

## separator-forms
Ortak istek. 8471.30 00 (nokta ve boşluk karışık) → 84713000 → Grup-3, true. 8.4.7.1.3.0 → 847130 → true.
84713 0 → 847130 → true. 8 4713.0 → 847130 → true. 847130000000 (tek grup, 12) → true, Grup-3.
2.5.0.1.0.0 → 250100 → 25, Grup-2, true.

## format-violations
Ortak istek; hepsi format, hane/fasıl/bölüm boş, false:
`8471.30.` (sondaki ayıraç), `.847130` (baştaki ayıraç), `847130 ` (sondaki boşluk), `8471  30` (iki boşluk),
`8471. 30` (nokta ardından boşluk), `8471<TAB>30` (sekme), `847130<LF>` (sondaki tek satır sonu),
`8471-30` (tire), `8471,30` (virgül: desende yok), `84A130` (harf), `8471<U+00A0>30` (bölünmez boşluk
U+0020 değil), Arap-Hint rakamları `٨٤٧١٣٠`, tam genişlikli rakamlar `８４７１３０`.

## reserved-precedence
`reserved_chapters` ["77", "95"]; ortak aralıklar ve uzunluklar.
7701.10 → 770110 → reserved, Grup-2. 9503.00 → 950300 → 95 aralık dışı ama kullanılmayan; kural 3 kural 4'ten
önce → reserved, bölüm boş. 77011 → 5 hane → kural 2 önce → length, 77, Grup-2. 950 → length, 95, bölüm boş.
9603.00 → 960300 → chapter. 7801.10 → 780110 → Grup-2, true.

## leading-zeros
Ortak istek. 0000.00 → 000000, fasıl 00 → kullanılmayan değil, hiçbir aralıkta değil → chapter. 0101 21 →
010121 → 01, Grup-1, true. 00 → 2 hane izinli değil → length, fasıl 00, bölüm boş. 0 → length, hane 0, fasıl
boş. 000101 → fasıl 00 → chapter. 0901.11.00.00 → 0901110000 → 09, Grup-1, true.

## duplicate-codes
Tablo sütunları [Hane, gtip, not]; yeni sütunlar hane (tablodaki Hane'den harfçe farklı), fasil, bolum,
gecerli, neden. `not` ve `Hane` sütunları denetlenmez.
[x, 847130, ""] → true. [x, 847130, " "] → true (aynı satır iki kez, ayrı değerlendirilir). ["", 847130, 1e5]
→ true. [Hane, 84713, abc] → length, 84, Grup-3.
"""

KOLON = ["kalem", "gtip"]
YENI = ["hane", "fasil", "bolum", "gecerli", "neden"]
CIKIS = KOLON + YENI
UZ = [6, 8, 10, 12]
G1 = {"section": "Grup-1", "from": "01", "to": "24"}
G2 = {"section": "Grup-2", "from": "25", "to": "83"}
G3 = {"section": "Grup-3", "from": "84", "to": "89"}
BOL = [G1, G2, G3]
AY = ["77"]


def B(satirlar, sutunlar=KOLON, kod="gtip", uzunluk=UZ, bolumler=BOL, ayrik=AY, adlar=YENI):
    return {"table": {"columns": sutunlar, "rows": satirlar}, "code_column": kod, "allowed_lengths": uzunluk,
            "sections": bolumler, "reserved_chapters": ayrik, "digits_column": adlar[0],
            "chapter_column": adlar[1], "section_column": adlar[2], "valid_column": adlar[3],
            "reason_column": adlar[4]}


S = lambda sutunlar, satirlar: {"table": {"columns": sutunlar, "rows": satirlar}}  # noqa: E731
OK = lambda hane, fasil, bolum: [hane, fasil, bolum, "true", ""]  # noqa: E731
NO = lambda hane, fasil, bolum, neden: [hane, fasil, bolum, "false", neden]  # noqa: E731
FMT = ["", "", "", "false", "format"]


def K(kodlar):
    """Kodlardan [sıra, kod] satırları."""
    return [[str(i + 1), k] for i, k in enumerate(kodlar)]


def E(satirlar, sonuclar):
    assert len(satirlar) == len(sonuclar)
    return [s + r for s, r in zip(satirlar, sonuclar)]


R_ORN1 = [["1", "8471.30.00.00"], ["2", "847130"], ["3", "8471 30 00"], ["4", "0101.21"]]
R_ORN2 = [["5", "8471..30"], ["6", " 847130"], ["7", "84713"], ["8", "8"], ["9", "7701.10"], ["10", "9503.00"],
          ["11", ""]]
R_TEK = K(["847130", "84713", "8471300", "8471.30.00", "0101.21"])
R_ALTI = K(["84", "8", "847", "8471.30.00.00.00", "8471.30.00.00.001", "2501", "0101.21.10.00"])
OTUZ = [{"section": f"B{i:02d}", "from": f"{i:02d}", "to": f"{i:02d}"} for i in range(1, 31)]
R_OTUZ = K(["010000", "300000", "150000", "310000"])
UC_BOL = [{"section": "Son", "from": "99", "to": "99"}, {"section": " Bölüm İ ", "from": "10", "to": "10"},
          {"section": "İlk", "from": "01", "to": "09"}, {"section": " Bölüm İ ", "from": "11", "to": "20"}]
R_UC = K(["010000", "090000", "100000", "110000", "200000", "210000", "980000", "990000"])
YIRMI = [str(i) for i in range(70, 90)]
R_YIRMI = K(["700000", "890000", "690000", "900000"])
R_AYIRAC = K(["8471.30 00", "8.4.7.1.3.0", "84713 0", "8 4713.0", "847130000000", "2.5.0.1.0.0"])
BOZUK = ["8471.30.", ".847130", "847130 ", "8471  30", "8471. 30", "8471\t30", "847130\n", "8471-30", "8471,30",
         "84A130", "8471\u00a030", "\u0668\u0664\u0667\u0661\u0663\u0660", "\uff18\uff14\uff17\uff11\uff13\uff10"]
R_BOZUK = K(BOZUK)
R_ONCE = K(["7701.10", "9503.00", "77011", "950", "9603.00", "7801.10"])
R_SIFIR = K(["0000.00", "0101 21", "00", "0", "000101", "0901.11.00.00"])
R_TEKRAR = [["x", "847130", ""], ["x", "847130", " "], ["", "847130", "1e5"], ["Hane", "84713", "abc"]]
TEKRAR_KOLON = ["Hane", "gtip", "not"]
TEKSATIR = [["1", "847130"]]

VEKTORLER = [
    {"id": "valid-codes", "case": "typical", "covers": ["valid-codes"], "oracle": "valid-codes",
     "input": B(R_ORN1),
     "expected": S(CIKIS, E(R_ORN1, [OK("8471300000", "84", "Grup-3"), OK("847130", "84", "Grup-3"),
                                     OK("84713000", "84", "Grup-3"), OK("010121", "01", "Grup-1")]))},
    {"id": "invalid-reasons", "case": "typical", "covers": ["invalid-reasons"], "oracle": "invalid-reasons",
     "input": B(R_ORN2),
     "expected": S(CIKIS, E(R_ORN2, [FMT, FMT, NO("84713", "84", "Grup-3", "length"), NO("8", "", "", "length"),
                                     NO("770110", "77", "Grup-2", "reserved"), NO("950300", "95", "", "chapter"),
                                     FMT]))},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B([]), "expected": S(CIKIS, [])},
    {"id": "no-rows-reserved-00", "case": "invalid", "covers": ["no-rows", "reserved-count"], "oracle": "sozlesme",
     "input": B([], ayrik=["00"])},
    {"id": "allowed-lengths-single", "case": "boundary",
     "covers": ["allowed-lengths-count", "code-length", "sections-count"], "oracle": "allowed-lengths-single",
     "input": B(R_TEK, uzunluk=[6], bolumler=[G3]),
     "expected": S(CIKIS, E(R_TEK, [OK("847130", "84", "Grup-3"), NO("84713", "84", "Grup-3", "length"),
                                    NO("8471300", "84", "Grup-3", "length"), NO("84713000", "84", "Grup-3", "length"),
                                    NO("010121", "01", "", "chapter")]))},
    {"id": "allowed-lengths-six", "case": "boundary",
     "covers": ["allowed-lengths-count", "allowed-lengths-values", "chapter-two-digits", "code-length",
                "unsorted-lists"], "oracle": "allowed-lengths-six",
     "input": B(R_ALTI, uzunluk=[12, 2, 10, 4, 8, 6]),
     "expected": S(CIKIS, E(R_ALTI, [OK("84", "84", "Grup-3"), NO("8", "", "", "length"),
                                     NO("847", "84", "Grup-3", "length"), OK("847130000000", "84", "Grup-3"),
                                     NO("8471300000001", "84", "Grup-3", "length"), OK("2501", "25", "Grup-2"),
                                     OK("0101211000", "01", "Grup-1")]))},
    {"id": "allowed-lengths-empty", "case": "invalid", "covers": ["allowed-lengths-count"], "oracle": "sozlesme",
     "input": B(TEKSATIR, uzunluk=[])},
    {"id": "allowed-lengths-seven", "case": "invalid", "covers": ["allowed-lengths-count"], "oracle": "sozlesme",
     "input": B(TEKSATIR, uzunluk=[2, 4, 6, 8, 10, 12, 14])},
    {"id": "allowed-length-zero", "case": "invalid", "covers": ["allowed-lengths-values"], "oracle": "sozlesme",
     "input": B(TEKSATIR, uzunluk=[0])},
    {"id": "allowed-length-fourteen", "case": "invalid", "covers": ["allowed-lengths-values"], "oracle": "sozlesme",
     "input": B(TEKSATIR, uzunluk=[14])},
    {"id": "allowed-length-odd", "case": "invalid", "covers": ["allowed-lengths-values"], "oracle": "sozlesme",
     "input": B(TEKSATIR, uzunluk=[7])},
    {"id": "allowed-length-string", "case": "invalid", "covers": ["allowed-lengths-values"], "oracle": "sozlesme",
     "input": B(TEKSATIR, uzunluk=["8"])},
    {"id": "allowed-length-duplicate", "case": "invalid", "covers": ["allowed-lengths-values"],
     "oracle": "sozlesme", "input": B(TEKSATIR, uzunluk=[6, 6])},
    {"id": "sections-thirty", "case": "boundary", "covers": ["sections-count"], "oracle": "sections-thirty",
     "input": B(R_OTUZ, bolumler=OTUZ, ayrik=[]),
     "expected": S(CIKIS, E(R_OTUZ, [OK("010000", "01", "B01"), OK("300000", "30", "B30"),
                                     OK("150000", "15", "B15"), NO("310000", "31", "", "chapter")]))},
    {"id": "sections-thirty-one", "case": "invalid", "covers": ["sections-count"], "oracle": "sozlesme",
     "input": B(TEKSATIR, bolumler=OTUZ + [{"section": "B31", "from": "31", "to": "31"}], ayrik=[])},
    {"id": "sections-empty", "case": "invalid", "covers": ["sections-count"], "oracle": "sozlesme",
     "input": B(TEKSATIR, bolumler=[])},
    {"id": "chapter-range-edges", "case": "boundary",
     "covers": ["chapter-range-edges", "range-adjacency", "section-text-verbatim", "unsorted-lists"],
     "oracle": "chapter-range-edges", "input": B(R_UC, bolumler=UC_BOL, ayrik=[]),
     "expected": S(CIKIS, E(R_UC, [OK("010000", "01", "İlk"), OK("090000", "09", "İlk"),
                                   OK("100000", "10", " Bölüm İ "), OK("110000", "11", " Bölüm İ "),
                                   OK("200000", "20", " Bölüm İ "), NO("210000", "21", "", "chapter"),
                                   NO("980000", "98", "", "chapter"), OK("990000", "99", "Son")]))},
    {"id": "from-00", "case": "invalid", "covers": ["chapter-range-edges"], "oracle": "sozlesme",
     "input": B(TEKSATIR, bolumler=[{"section": "A", "from": "00", "to": "24"}, G2, G3])},
    {"id": "to-100", "case": "invalid", "covers": ["chapter-range-edges"], "oracle": "sozlesme",
     "input": B(TEKSATIR, bolumler=[G1, G2, {"section": "C", "from": "84", "to": "100"}])},
    {"id": "from-json-number", "case": "invalid", "covers": ["chapter-range-edges"], "oracle": "sozlesme",
     "input": B(TEKSATIR, bolumler=[{"section": "A", "from": 1, "to": "24"}, G2, G3])},
    {"id": "from-after-to", "case": "invalid", "covers": ["range-adjacency"], "oracle": "sozlesme",
     "input": B(TEKSATIR, bolumler=[{"section": "A", "from": "10", "to": "05"}, G3])},
    {"id": "ranges-overlap", "case": "invalid", "covers": ["range-adjacency"], "oracle": "sozlesme",
     "input": B(TEKSATIR, bolumler=[{"section": "A", "from": "01", "to": "10"},
                                    {"section": "B", "from": "10", "to": "20"}, G3])},
    {"id": "reserved-twenty", "case": "boundary", "covers": ["reserved-count"], "oracle": "reserved-twenty",
     "input": B(R_YIRMI, ayrik=YIRMI),
     "expected": S(CIKIS, E(R_YIRMI, [NO("700000", "70", "Grup-2", "reserved"),
                                      NO("890000", "89", "Grup-3", "reserved"), OK("690000", "69", "Grup-2"),
                                      NO("900000", "90", "", "chapter")]))},
    {"id": "reserved-twenty-one", "case": "invalid", "covers": ["reserved-count"], "oracle": "sozlesme",
     "input": B(TEKSATIR, ayrik=YIRMI + ["90"])},
    {"id": "reserved-duplicate", "case": "invalid", "covers": ["reserved-count"], "oracle": "sozlesme",
     "input": B(TEKSATIR, ayrik=["77", "77"])},
    # uçlar
    {"id": "separator-forms", "case": "edge", "covers": ["separator-forms"], "oracle": "separator-forms",
     "input": B(R_AYIRAC),
     "expected": S(CIKIS, E(R_AYIRAC, [OK("84713000", "84", "Grup-3"), OK("847130", "84", "Grup-3"),
                                       OK("847130", "84", "Grup-3"), OK("847130", "84", "Grup-3"),
                                       OK("847130000000", "84", "Grup-3"), OK("250100", "25", "Grup-2")]))},
    {"id": "format-violations", "case": "edge", "covers": ["format-violations"], "oracle": "format-violations",
     "input": B(R_BOZUK), "expected": S(CIKIS, E(R_BOZUK, [FMT] * len(R_BOZUK)))},
    {"id": "reserved-precedence", "case": "edge", "covers": ["reserved-precedence", "rule-order"],
     "oracle": "reserved-precedence", "input": B(R_ONCE, ayrik=["77", "95"]),
     "expected": S(CIKIS, E(R_ONCE, [NO("770110", "77", "Grup-2", "reserved"), NO("950300", "95", "", "reserved"),
                                     NO("77011", "77", "Grup-2", "length"), NO("950", "95", "", "length"),
                                     NO("960300", "96", "", "chapter"), OK("780110", "78", "Grup-2")]))},
    {"id": "leading-zeros", "case": "edge", "covers": ["chapter-two-digits", "chapter-zero", "leading-zeros"],
     "oracle": "leading-zeros", "input": B(R_SIFIR),
     "expected": S(CIKIS, E(R_SIFIR, [NO("000000", "00", "", "chapter"), OK("010121", "01", "Grup-1"),
                                      NO("00", "00", "", "length"), NO("0", "", "", "length"),
                                      NO("000101", "00", "", "chapter"), OK("0901110000", "09", "Grup-1")]))},
    {"id": "duplicate-codes", "case": "edge", "covers": ["duplicate-codes", "exact-column-names", "unchecked-columns"],
     "oracle": "duplicate-codes", "input": B(R_TEKRAR, sutunlar=TEKRAR_KOLON),
     "expected": S(TEKRAR_KOLON + YENI, E(R_TEKRAR, [OK("847130", "84", "Grup-3"), OK("847130", "84", "Grup-3"),
                                                    OK("847130", "84", "Grup-3"),
                                                    NO("84713", "84", "Grup-3", "length")]))},
    # önkoşullar ve şema
    {"id": "section-whitespace", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEKSATIR, bolumler=[{"section": " ", "from": "01", "to": "24"}, G2, G3])},
    {"id": "section-extra-key", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEKSATIR, bolumler=[{"section": "Grup-1", "from": "01", "to": "24", "title": "x"}, G2, G3])},
    {"id": "code-column-not-trimmed", "case": "invalid", "covers": ["exact-column-names"], "oracle": "sozlesme",
     "input": B(TEKSATIR, kod=" gtip")},
    {"id": "new-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEKSATIR, adlar=["hane", "fasil", "bolum", "gecerli", "kalem"])},
    {"id": "new-columns-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEKSATIR, adlar=["hane", "fasil", "fasil", "gecerli", "neden"])},
    {"id": "new-column-blank", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEKSATIR, adlar=["hane", "fasil", "bolum", " ", "neden"])},
    {"id": "reserved-missing", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(TEKSATIR).items() if k != "reserved_chapters"}},
    {"id": "numeric-cell", "case": "invalid", "covers": ["unchecked-columns"], "oracle": "sozlesme",
     "input": B([[1, "847130"]])},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B([["1", "847130"], ["2"]])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(TEKSATIR), "strict": "yes"}},
]
