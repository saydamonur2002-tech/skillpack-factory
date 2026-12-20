AD = "sentence-split"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Split Turkish or English text into sentences with fixed rules: terminal punctuation with closing quotes, "
            "fixed abbreviation lists, single-letter initials, lowercase continuation and paragraph breaks; returns "
            "each sentence with its code point start offset.")
KISALTMA_TR = "Dr Prof Doç Av Bkz vb vs Sn Yrd Alb No Tel örn St Cad Sok Mah"
KISALTMA_EN = "Mr Mrs Ms Dr Prof Sr Jr St vs etc e.g i.e No Inc Ltd Co Mt"
GOVDE = (
    "Metni cümlelere böler. Kaynak: noktalama ve kısaltma listesine dayalı kural tabanlı cümle bölme "
    "(Grefenstette ve Tapanainen 1994 türü); özgün uygulama.\n\n"
    "Girdi: `text` (metin, boş olabilir) ve `language` (`tr` ya da `en`); ikisi zorunlu, başka alan yok.\n\n"
    "- Boşluk karakteri: Python 3.12 `str.isspace()` kümesi. Satır sonu LF, CRLF, CR.\n"
    "- Bitiş işaretleri `.`, `!`, `?`, `…`. Bir bitiş işaretleri dizisi (art arda bir ya da daha çok) ve hemen "
    "ardından gelen kapanış karakterleri (`\"`, `'`, `)`, `]`, `»`, `”`, `’`) bir aday sınırdır; aday sınırın hemen "
    "ardından boşluk karakteri ya da metin sonu gelmelidir.\n"
    "- Dizide `!`, `?` ya da `…` varsa sınır kesindir. Dizi yalnız `.`'lardan oluşuyorsa: (a) noktadan hemen önceki "
    "sözcük (boşluk karakteri olmayan en uzun dizi, baştaki açılış karakterleri `\"'([«“‘` atılmış) dilin kısaltma "
    "listesindeyse (harf duyarlı, noktasız yazım) ya da tek bir harfse (Unicode L) sınır yoktur; (b) değilse, "
    "sınırdan sonraki ilk boşluk olmayan karakter küçük harfse (Unicode Ll) sınır yoktur; (c) öteki durumlarda "
    "(metin sonu dahil) sınır vardır.\n"
    f"- Kısaltmalar — tr: `{KISALTMA_TR}`; en: `{KISALTMA_EN}`. Kısaltma hiçbir zaman cümle bitirmez.\n"
    "- Bir boşluk dizisi içinde iki ya da daha çok satır sonu varsa (paragraf arası) orada her zaman sınır vardır.\n"
    "- Cümle: iki sınır arasındaki metin, baştaki ve sondaki boşluk karakterleri atılmış; içteki boşluklar (satır "
    "sonları dahil) korunur. Boş kalan cümle yazılmaz. `start`: cümlenin ilk karakterinin 0'dan kod noktası "
    "konumu.\n"
    "- Çıktı: `{\"sentences\": [{\"text\": metin, \"start\": n}, ...]}`.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Aynı girdi her işletim "
    "sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz. Unicode "
    "kategorileri Python 3.12 (Unicode 15.0.0) sürümüne göredir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text", "language"],
    "description": "Bölünecek metin (boş olabilir) ve kısaltma listesini seçen dil.",
    "properties": {"text": {"type": "string"}, "language": {"enum": ["tr", "en"]}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["sentences"],
    "description": "Cümleler metin sırasıyla; her biri kırpılmış metin ve ilk karakterinin kod noktası konumu.",
    "properties": {"sentences": {"type": "array", "items": {
        "type": "object", "additionalProperties": False, "required": ["text", "start"],
        "properties": {"text": {"type": "string", "minLength": 1}, "start": {"type": "integer", "minimum": 0}}}}},
}
BOLUMLER = ["en-prose", "multi-paragraph", "no-terminator", "tr-prose"]
SINIRLAR = ["empty-text", "start-offsets", "text-end"]
UCLAR = ["abbreviations", "abbrev-case-and-language", "closing-quotes", "decimal-numbers", "definite-marks",
         "lowercase-continuation", "opening-strip", "paragraph-break", "single-letter", "whitespace-set"]
KAPSAM = {
    "tr-prose": "Türkçe düz metin (sözleşme örneği: `Dr.`, `3.5`, `!`, `?`, metin sonu).",
    "en-prose": "İngilizce düz metin: `Mr.`, `Dr.`, `e.g.`, `9.30`, `a.m.` ardından küçük harf.",
    "multi-paragraph": "Başlık ve paragraflar: paragraf arası ve tek satır sonundan sonra büyük harf.",
    "no-terminator": "Bitiş işareti olmayan metin tek cümledir.",
    "empty-text": "Boş ya da yalnız boşluk karakterlerinden oluşan metin: cümle yok.",
    "text-end": "Metin sonundaki nokta, sondaki boşluklar, metin sonunda kısaltma ve tek harf.",
    "start-offsets": "`start` kod noktası konumudur: baştaki boşluklar atlanır, 4 baytlık emoji bir sayılır.",
    "abbreviations": "Listedeki her kısaltma (tr ve en) ardından büyük harf gelse de cümle bitirmez.",
    "abbrev-case-and-language": "Kısaltma harf duyarlı ve dile özgü: `dr.`, `DR.`, `Örn.` tr'de; `Mr.` tr'de, "
                                "`Doç.` en'de kısaltma sayılmaz.",
    "single-letter": "Tek harf (Unicode L: `J`, `A`, `ı`, `Ç`) ardından nokta sınır değildir; tek rakam harf "
                     "değildir.",
    "lowercase-continuation": "Yalnız noktadan sonra küçük harf (Ll: `ı`, `s`, `t`) gelirse sınır yok; `İ`, rakam "
                              "ve büyük harf sınırdır; `...` de yalnız nokta sayılır.",
    "definite-marks": "`!`, `?`, `…` ve karışık diziler (`?!`, `??`, `.?`) küçük harften önce de kesin sınırdır.",
    "closing-quotes": "Bitiş dizisinden sonra `\"`, `)`, `]`, `»`, `”`, `’` kapanışları cümleye dahildir; kapanıştan "
                      "sonra boşluk yoksa aday sınır yoktur.",
    "opening-strip": "Noktadan önceki sözcüğün başındaki açılış karakterleri (`(\"`, `«`) atılır: `(\"Dr.` "
                     "kısaltmadır.",
    "paragraph-break": "Boşluk dizisinde iki satır sonu (LF LF, CRLF CRLF, CR CR, LF CR, LF boşluk sekme LF) her "
                       "zaman sınır; tek CRLF ve U+2029 U+2029 değil; kısaltmadan sonra da sınır.",
    "decimal-numbers": "`3.50`, `0.5`, `1.2.3` içinde sınır yok; `5.` ardından küçük harf sınır değil, ardından "
                       "büyük harf sınır.",
    "whitespace-set": "U+00A0, U+3000, U+2003 aday sınır sağlar, U+0085 ve U+2028 kırpılır; U+200B boşluk "
                      "değildir.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "language-de"
OGRETI = ("Metin soldan sağa taranır; her bitiş işareti dizisi ve ardından gelen kapanışlar, ardında boşluk ya da "
          "metin sonu varsa aday sınırdır. `!`, `?`, `…` içeren dizi kesin sınırdır. Yalnız noktalı dizi, önceki "
          "sözcük kısaltma ya da tek harf değilse ve sonraki ilk karakter küçük harf değilse sınırdır. İki satır "
          "sonu içeren boşluk dizisi her zaman sınırdır. Cümleler kırpılır, konum kod noktasıyla verilir.")
KAYNAK = ("Kural tabanlı cümle bölme (G. Grefenstette, P. Tapanainen, 1994, \"What is a word, what is a sentence?\"). "
          "Kısaltma listeleri sözleşmede sabit. Beklenen cümleler ve `start` konumları beceri koşusundan önce elle, "
          "karakter karakter sayılarak yazıldı; yalnız denetim için sözleşme metninden yazılmış ayrı, küçük bir "
          "karşı betikle karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bölündü ve sayıldı. Gösterim: [metin, start]. `\\n` LF, `\\r` CR, `␠` U+0020. Konumlar 0'dan kod noktası.

Varsayımlar ve notlar (sözleşmeden doğrudan okunan):
- "Noktadan hemen önceki sözcük", dizinin ilk noktasının hemen solunda biten boşluksuz en uzun dizidir; `e.g.`
  ve `i.e.` içteki noktalardan sonra boşluk olmadığından aday değildir, son noktanın sözcüğü `e.g` / `i.e`'dir.
- Açılış karakterleri yalnız sözcüğün başından ve birden çok olabilir (`("Dr` → `Dr`).
- (b) kuralındaki "ilk boşluk olmayan karakter" tırnak ya da ayraç olabilir; o zaman küçük harf değildir.
- Boş sözcük (nokta boşluktan sonra) ve titlecase (Lt) harf vektöre konmadı.

## tr-prose
Sözleşme örneği: `Dr. Ayşe geldi. Toplantı 3.5 saat sürdü! Sonra ne oldu? bilmiyorum.` → `Dr.` kısaltma;
`geldi.` + `T` sınır; `3.5` ardında boşluk yok; `!`, `?` kesin (ardında küçük `b` olsa da); metin sonu →
[`Dr. Ayşe geldi.`, 0], [`Toplantı 3.5 saat sürdü!`, 16], [`Sonra ne oldu?`, 41], [`bilmiyorum.`, 56].

## en-prose
`Mr. Smith arrived at 9.30 a.m. on Monday. He met Dr. Jones, e.g. about the plan. It went well!` → `Mr.`, `Dr.`,
`e.g.` kısaltma; `a.m.` kısaltma değil ama ardından küçük `o`; `Monday.` + `H`, `plan.` + `I` sınır.
1. cümle 41 karakter (0–40), 2. cümle 42'de başlar, 38 karakter (42–79), 3. cümle 81'de →
[`Mr. Smith arrived at 9.30 a.m. on Monday.`, 0], [`He met Dr. Jones, e.g. about the plan.`, 42],
[`It went well!`, 81].
`It cost approx. ten dollars. ok then.` (en) → `approx.` ve `dollars.` ardından küçük harf: tek cümle, 0.

## multi-paragraph
`Başlık\\n\\nBirinci paragraf burada. İkinci cümle.\\nAynı paragraf devam\\n\\n\\nSon.` → `Başlık` (0–5), LF LF
paragraf; `burada.` + `İ` sınır; `cümle.` + LF + `A` sınır; `devam` + 3 LF paragraf →
[`Başlık`, 0], [`Birinci paragraf burada.`, 8], [`İkinci cümle.`, 33], [`Aynı paragraf devam`, 47], [`Son.`, 69].

## no-terminator
`hello world` (en) → [`hello world`, 0]. `Dedi."Sonra geldi.` (tr): kapanıştan sonra boşluk yok →
[`Dedi."Sonra geldi.`, 0].

## empty-text
`` → []. `␠\\n\\n\\t` → [] (paragraf arası var ama iki yanı boş).

## start-offsets
`␠␠Selam. Merhaba.` → [`Selam.`, 2], [`Merhaba.`, 9].
`😀 Ok. Yes.` (en): 😀 bir kod noktası → [`😀 Ok.`, 0], [`Yes.`, 6].
`\\u0085Merhaba.\\u2028` → U+0085 ve U+2028 boşluktur, kırpılır → [`Merhaba.`, 1].

## text-end
`Bitti.␠␠` → [`Bitti.`, 0]. `son.` → [`son.`, 0]. `Bkz.` → [`Bkz.`, 0].
`J. K. Rowling yazdı. Plan A. Sonra B.`: `J.`, `K.` tek harf; `yazdı.` + `P` sınır; `A.` tek harf (ardında büyük
`S` olsa da sınır yok); `B.` metin sonu → [`J. K. Rowling yazdı.`, 0], [`Plan A. Sonra B.`, 21].

## abbreviations
tr: `Sn. Ali, Yrd. Doç. Veli ve Prof. Dr. Can geldi. Av. Ece, Alb. Kaya vs. Tel. Ver.` → kısaltmalardan sonra
büyük harf gelse de sınır yok; `geldi.` + `A` sınır; 1. cümle 47 karakter →
[`Sn. Ali, Yrd. Doç. Veli ve Prof. Dr. Can geldi.`, 0], [`Av. Ece, Alb. Kaya vs. Tel. Ver.`, 48].
tr: `Adres Atatürk Cad. Gül Sok. Çiçek Mah. No. 5 St. Paul örn. Bkz. Ek. Bitti.` → `Ek.` kısaltma değil, + `B`
sınır; 1. cümle 67 karakter → [`Adres Atatürk Cad. Gül Sok. Çiçek Mah. No. 5 St. Paul örn. Bkz. Ek.`, 0],
[`Bitti.`, 68].
en: `Mrs. Brown, Ms. Lee, Sr. Diaz and Jr. Kim met Prof. Ito at Mt. Fuji. It rained.` → 1. cümle 68 karakter →
[`Mrs. Brown, Ms. Lee, Sr. Diaz and Jr. Kim met Prof. Ito at Mt. Fuji.`, 0], [`It rained.`, 69].
en: `Acme Inc. Sold Globex Ltd. To Foo Co. With fees etc. Then No. 5 St. Ann i.e. Main vs. Side. End.` →
`Side.` + `E` sınır; 1. cümle 91 karakter → [... `vs. Side.`, 0], [`End.`, 92].

## abbrev-case-and-language
tr: `Gel dr. Ali bekler. Ya DR. Veli? Hayır.` → `dr`, `DR` listede değil (harf duyarlı), ardından büyük harf →
[`Gel dr.`, 0], [`Ali bekler.`, 8], [`Ya DR.`, 20], [`Veli?`, 27], [`Hayır.`, 33].
tr: `Bir araç, örn. Kalem. Örn. Silgi.` → `örn` listede, `Örn` değil → [`Bir araç, örn. Kalem.`, 0], [`Örn.`, 22],
[`Silgi.`, 27].
tr: `Mr. Smith geldi.` → `Mr` tr listesinde yok → [`Mr.`, 0], [`Smith geldi.`, 4].
en: `Visit Doç. Ali today.` → `Doç` en listesinde yok → [`Visit Doç.`, 0], [`Ali today.`, 11].

## single-letter
`Sıra 3. Sonra ı. Sonra Ç. Bitti.` → `3` harf değil, + `S` sınır; `ı.`, `Ç.` tek harf → [`Sıra 3.`, 0],
[`Sonra ı. Sonra Ç. Bitti.`, 8]. (`J.`, `K.`, `A.`, `B.` text-end bölümünde.)

## lowercase-continuation
`Ali geldi. ılık bir gün. Veli geldi. İyi oldu. Saat 5. sonra 6. Dedim.` → `geldi.` + `ı` (Ll) sınır yok; `gün.`
+ `V`, `geldi.` + `İ` (Lu), `oldu.` + `S` sınır; `5.` + `s` sınır yok; `6.` + `D` sınır →
[`Ali geldi. ılık bir gün.`, 0], [`Veli geldi.`, 25], [`İyi oldu.`, 37], [`Saat 5. sonra 6.`, 47], [`Dedim.`, 64].

## definite-marks
`Ne! dedi. Gerçekten mi?! evet… Peki?? Tamam... tamam. Bekle… sonra.? bitti.` → `!`, `?!`, `…`, `??`, `.?`
kesin; `Tamam...` yalnız nokta, ardından küçük `t` → sınır yok →
[`Ne!`, 0], [`dedi.`, 4], [`Gerçekten mi?!`, 10], [`evet…`, 25], [`Peki??`, 31], [`Tamam... tamam.`, 38],
[`Bekle…`, 54], [`sonra.?`, 61], [`bitti.`, 69].

## closing-quotes
`Ali "Geldim." Dedi. (Bitti.) Ve [son.] Bu «tamam.» Şu “evet.” O ‘peki.’ Son.` → her kapanış cümleye dahil,
ardından boşluk ve büyük harf ya da `(` → [`Ali "Geldim."`, 0], [`Dedi.`, 14], [`(Bitti.)`, 20], [`Ve [son.]`, 29],
[`Bu «tamam.»`, 39], [`Şu “evet.”`, 51], [`O ‘peki.’`, 62], [`Son.`, 72].

## opening-strip
`Bu ("Dr. Ali") geldi. Şu «Prof. Can» da.` → `("Dr` → `Dr`, `«Prof` → `Prof` kısaltma; `geldi.` + `Ş` sınır →
[`Bu ("Dr. Ali") geldi.`, 0], [`Şu «Prof. Can» da.`, 22].

## paragraph-break
`Dr.\\n\\nAli geldi` → paragraf arası kısaltmaya karşın sınır → [`Dr.`, 0], [`Ali geldi`, 5].
`satır bir\\nsatır iki.\\r\\nsatır üç\\r\\n\\r\\nyeni paragraf\\r\\rCR paragraf\\n␠\\t\\nboşluklu\\u2029\\u2029aynı` →
tek LF ve tek CRLF sınır değil (`iki.` + `s` küçük); CRLF CRLF, CR CR, LF␠\\tLF paragraf; U+2029 satır sonu değil →
[`satır bir\\nsatır iki.\\r\\nsatır üç`, 0], [`yeni paragraf`, 34], [`CR paragraf`, 49],
[`boşluklu\\u2029\\u2029aynı`, 64].
`a\\n\\rb` → LF ve CR iki satır sonu → [`a`, 0], [`b`, 3].

## decimal-numbers
`Fiyat 3.50 TL. Oran 0.5 oldu. Sürüm 1.2.3 çıktı. 5. madde geçerli. Toplam 12. Sonra.` → sayı içindeki noktalar
aday değil; `çıktı.` + `5` sınır; `5.` + `m` sınır yok; `12.` + `S` sınır →
[`Fiyat 3.50 TL.`, 0], [`Oran 0.5 oldu.`, 15], [`Sürüm 1.2.3 çıktı.`, 30], [`5. madde geçerli.`, 49],
[`Toplam 12.`, 67], [`Sonra.`, 78].

## whitespace-set
`Bitti.\\u00a0Sonra.\\u3000Yine.\\u2003Son.` → [`Bitti.`, 0], [`Sonra.`, 7], [`Yine.`, 14], [`Son.`, 20].
`Bitti.\\u200bSonra.` → U+200B boşluk değil → [`Bitti.\\u200bSonra.`, 0].
"""


def C(*ciftler):
    return {"sentences": [{"text": t, "start": s} for t, s in ciftler]}


def basari(kimlik, case, covers, oracle, metin, dil, beklenen):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle,
            "input": {"text": metin, "language": dil}, "expected": beklenen}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    basari("ornek", "typical", ["abbreviations", "decimal-numbers", "definite-marks", "text-end", "tr-prose"],
           "tr-prose", "Dr. Ayşe geldi. Toplantı 3.5 saat sürdü! Sonra ne oldu? bilmiyorum.", "tr",
           C(("Dr. Ayşe geldi.", 0), ("Toplantı 3.5 saat sürdü!", 16), ("Sonra ne oldu?", 41),
             ("bilmiyorum.", 56))),
    basari("en-prose", "typical", ["abbreviations", "decimal-numbers", "en-prose", "lowercase-continuation"],
           "en-prose", "Mr. Smith arrived at 9.30 a.m. on Monday. He met Dr. Jones, e.g. about the plan. It went well!",
           "en", C(("Mr. Smith arrived at 9.30 a.m. on Monday.", 0), ("He met Dr. Jones, e.g. about the plan.", 42),
                   ("It went well!", 81))),
    basari("en-lowercase-run", "typical", ["en-prose", "lowercase-continuation"], "en-prose",
           "It cost approx. ten dollars. ok then.", "en", C(("It cost approx. ten dollars. ok then.", 0))),
    basari("multi-paragraph", "typical", ["multi-paragraph", "paragraph-break"], "multi-paragraph",
           "Başlık\n\nBirinci paragraf burada. İkinci cümle.\nAynı paragraf devam\n\n\nSon.", "tr",
           C(("Başlık", 0), ("Birinci paragraf burada.", 8), ("İkinci cümle.", 33), ("Aynı paragraf devam", 47),
             ("Son.", 69))),
    basari("no-terminator", "typical", ["no-terminator"], "no-terminator", "hello world", "en",
           C(("hello world", 0))),
    basari("closer-no-space", "typical", ["closing-quotes", "no-terminator"], "no-terminator",
           "Dedi.\"Sonra geldi.", "tr", C(("Dedi.\"Sonra geldi.", 0))),
    # sınırlar
    basari("empty-text", "boundary", ["empty-text"], "empty-text", "", "tr", C()),
    basari("whitespace-only", "boundary", ["empty-text", "paragraph-break"], "empty-text", " \n\n\t", "en", C()),
    basari("leading-spaces", "boundary", ["start-offsets"], "start-offsets", "  Selam. Merhaba.", "tr",
           C(("Selam.", 2), ("Merhaba.", 9))),
    basari("astral-offset", "boundary", ["start-offsets"], "start-offsets", "\U0001F600 Ok. Yes.", "en",
           C(("\U0001F600 Ok.", 0), ("Yes.", 6))),
    basari("trim-nel-ls", "boundary", ["start-offsets", "whitespace-set"], "start-offsets",
           "\u0085Merhaba.\u2028", "tr", C(("Merhaba.", 1))),
    basari("trailing-spaces", "boundary", ["text-end"], "text-end", "Bitti.  ", "tr", C(("Bitti.", 0))),
    basari("end-lowercase", "boundary", ["text-end"], "text-end", "son.", "tr", C(("son.", 0))),
    basari("end-abbreviation", "boundary", ["abbreviations", "text-end"], "text-end", "Bkz.", "tr",
           C(("Bkz.", 0))),
    basari("initials", "boundary", ["single-letter", "text-end"], "text-end", "J. K. Rowling yazdı. Plan A. Sonra B.",
           "tr", C(("J. K. Rowling yazdı.", 0), ("Plan A. Sonra B.", 21))),
    # uçlar
    basari("abbrev-tr-titles", "edge", ["abbreviations"], "abbreviations",
           "Sn. Ali, Yrd. Doç. Veli ve Prof. Dr. Can geldi. Av. Ece, Alb. Kaya vs. Tel. Ver.", "tr",
           C(("Sn. Ali, Yrd. Doç. Veli ve Prof. Dr. Can geldi.", 0), ("Av. Ece, Alb. Kaya vs. Tel. Ver.", 48))),
    basari("abbrev-tr-address", "edge", ["abbreviations"], "abbreviations",
           "Adres Atatürk Cad. Gül Sok. Çiçek Mah. No. 5 St. Paul örn. Bkz. Ek. Bitti.", "tr",
           C(("Adres Atatürk Cad. Gül Sok. Çiçek Mah. No. 5 St. Paul örn. Bkz. Ek.", 0), ("Bitti.", 68))),
    basari("abbrev-en-titles", "edge", ["abbreviations"], "abbreviations",
           "Mrs. Brown, Ms. Lee, Sr. Diaz and Jr. Kim met Prof. Ito at Mt. Fuji. It rained.", "en",
           C(("Mrs. Brown, Ms. Lee, Sr. Diaz and Jr. Kim met Prof. Ito at Mt. Fuji.", 0), ("It rained.", 69))),
    basari("abbrev-en-business", "edge", ["abbreviations"], "abbreviations",
           "Acme Inc. Sold Globex Ltd. To Foo Co. With fees etc. Then No. 5 St. Ann i.e. Main vs. Side. End.", "en",
           C(("Acme Inc. Sold Globex Ltd. To Foo Co. With fees etc. Then No. 5 St. Ann i.e. Main vs. Side.", 0),
             ("End.", 92))),
    basari("abbrev-case", "edge", ["abbrev-case-and-language", "definite-marks"], "abbrev-case-and-language",
           "Gel dr. Ali bekler. Ya DR. Veli? Hayır.", "tr",
           C(("Gel dr.", 0), ("Ali bekler.", 8), ("Ya DR.", 20), ("Veli?", 27), ("Hayır.", 33))),
    basari("abbrev-orn-case", "edge", ["abbrev-case-and-language", "abbreviations"], "abbrev-case-and-language",
           "Bir araç, örn. Kalem. Örn. Silgi.", "tr", C(("Bir araç, örn. Kalem.", 0), ("Örn.", 22), ("Silgi.", 27))),
    basari("abbrev-en-in-tr", "edge", ["abbrev-case-and-language"], "abbrev-case-and-language",
           "Mr. Smith geldi.", "tr", C(("Mr.", 0), ("Smith geldi.", 4))),
    basari("abbrev-tr-in-en", "edge", ["abbrev-case-and-language"], "abbrev-case-and-language",
           "Visit Doç. Ali today.", "en", C(("Visit Doç.", 0), ("Ali today.", 11))),
    basari("single-letter-tr", "edge", ["decimal-numbers", "single-letter"], "single-letter",
           "Sıra 3. Sonra ı. Sonra Ç. Bitti.", "tr", C(("Sıra 3.", 0), ("Sonra ı. Sonra Ç. Bitti.", 8))),
    basari("lowercase-continuation", "edge", ["decimal-numbers", "lowercase-continuation"], "lowercase-continuation",
           "Ali geldi. ılık bir gün. Veli geldi. İyi oldu. Saat 5. sonra 6. Dedim.", "tr",
           C(("Ali geldi. ılık bir gün.", 0), ("Veli geldi.", 25), ("İyi oldu.", 37), ("Saat 5. sonra 6.", 47),
             ("Dedim.", 64))),
    basari("definite-marks", "edge", ["definite-marks", "lowercase-continuation"], "definite-marks",
           "Ne! dedi. Gerçekten mi?! evet… Peki?? Tamam... tamam. Bekle… sonra.? bitti.", "tr",
           C(("Ne!", 0), ("dedi.", 4), ("Gerçekten mi?!", 10), ("evet…", 25), ("Peki??", 31),
             ("Tamam... tamam.", 38), ("Bekle…", 54), ("sonra.?", 61), ("bitti.", 69))),
    basari("closing-quotes", "edge", ["closing-quotes", "opening-strip"], "closing-quotes",
           "Ali \"Geldim.\" Dedi. (Bitti.) Ve [son.] Bu «tamam.» Şu “evet.” O ‘peki.’ Son.", "tr",
           C(("Ali \"Geldim.\"", 0), ("Dedi.", 14), ("(Bitti.)", 20), ("Ve [son.]", 29), ("Bu «tamam.»", 39),
             ("Şu “evet.”", 51), ("O ‘peki.’", 62), ("Son.", 72))),
    basari("opening-strip", "edge", ["abbreviations", "opening-strip"], "opening-strip",
           "Bu (\"Dr. Ali\") geldi. Şu «Prof. Can» da.", "tr",
           C(("Bu (\"Dr. Ali\") geldi.", 0), ("Şu «Prof. Can» da.", 22))),
    basari("paragraph-after-abbrev", "edge", ["abbreviations", "paragraph-break"], "paragraph-break",
           "Dr.\n\nAli geldi", "tr", C(("Dr.", 0), ("Ali geldi", 5))),
    basari("paragraph-line-ends", "edge", ["lowercase-continuation", "paragraph-break", "whitespace-set"],
           "paragraph-break",
           "satır bir\nsatır iki.\r\nsatır üç\r\n\r\nyeni paragraf\r\rCR paragraf\n \t\nboşluklu\u2029\u2029aynı",
           "tr", C(("satır bir\nsatır iki.\r\nsatır üç", 0), ("yeni paragraf", 34), ("CR paragraf", 49),
                   ("boşluklu\u2029\u2029aynı", 64))),
    basari("paragraph-lf-cr", "edge", ["paragraph-break"], "paragraph-break", "a\n\rb", "en",
           C(("a", 0), ("b", 3))),
    basari("decimal-numbers", "edge", ["decimal-numbers"], "decimal-numbers",
           "Fiyat 3.50 TL. Oran 0.5 oldu. Sürüm 1.2.3 çıktı. 5. madde geçerli. Toplam 12. Sonra.", "tr",
           C(("Fiyat 3.50 TL.", 0), ("Oran 0.5 oldu.", 15), ("Sürüm 1.2.3 çıktı.", 30), ("5. madde geçerli.", 49),
             ("Toplam 12.", 67), ("Sonra.", 78))),
    basari("unicode-spaces", "edge", ["whitespace-set"], "whitespace-set",
           "Bitti.\u00a0Sonra.\u3000Yine.\u2003Son.", "tr",
           C(("Bitti.", 0), ("Sonra.", 7), ("Yine.", 14), ("Son.", 20))),
    basari("zero-width-space", "edge", ["whitespace-set"], "whitespace-set", "Bitti.\u200bSonra.", "tr",
           C(("Bitti.\u200bSonra.", 0))),
    # sözleşmedeki geçersizler ve şema
    gecersiz("language-de", {"text": "Hallo. Welt.", "language": "de"}),
    gecersiz("text-number", {"text": 5, "language": "tr"}),
    gecersiz("text-null", {"text": None, "language": "tr"}),
    gecersiz("text-array", {"text": ["a."], "language": "en"}),
    gecersiz("text-missing", {"language": "tr"}),
    gecersiz("language-missing", {"text": "Bir. İki."}),
    gecersiz("language-upper", {"text": "Bir. İki.", "language": "TR"}),
    gecersiz("language-empty", {"text": "Bir. İki.", "language": ""}),
    gecersiz("extra-field", {"text": "Bir. İki.", "language": "tr", "count": 1}),
]
