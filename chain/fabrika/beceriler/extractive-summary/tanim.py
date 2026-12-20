AD = "extractive-summary"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Pick the highest-scoring sentences of a Turkish or English text by Luhn's word-frequency method (exact "
            "fraction scores, fixed stop words, earlier sentence wins ties) and return them in text order with "
            "their indices; the text is never rewritten.")
KISALTMA_TR = "Dr Prof Doç Av Bkz vb vs Sn Yrd Alb No Tel örn St Cad Sok Mah"
KISALTMA_EN = "Mr Mrs Ms Dr Prof Sr Jr St vs etc e.g i.e No Inc Ltd Co Mt"
DURAK_TR = ("ve veya ile bir bu şu o da de ki için gibi çok daha en ama ancak mi mı mu mü ne her ya olarak olan "
            "sonra kadar")
DURAK_EN = "a an the and or of to in on for with is are was were be it this that as at by from but not"
GOVDE = (
    "Metinden en yüksek puanlı cümleleri seçerek çıkarımsal özet verir; metni yeniden yazmaz. Kaynak: H. P. Luhn "
    "(1958) \"The Automatic Creation of Literature Abstracts\" sözcük sıklığı yöntemi; cümle bölme sentence-split "
    "sözleşmesiyle aynı; özgün uygulama.\n\n"
    "Girdi: `text` (metin, boş olabilir), `language` (`tr` ya da `en`) ve `count` (1–20 JSON tam sayısı); üçü "
    "zorunlu, başka alan yok.\n\n"
    "Cümle bölme (sentence-split ile aynı):\n"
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
    "sonları dahil) korunur. Boş kalan cümle yazılmaz.\n\n"
    "Puanlama:\n"
    "- Sözcükleme: metin, Unicode 15.0.0 genel kategorisi L (harf) ya da N (rakam/sayı) olan karakterlerin en uzun "
    "kesintisiz dizilerine bölünür; her sözcüğe Python 3.12 `str.casefold()` uygulanır (yerel ayara bağlı değil).\n"
    f"- Durak sözcükleri — tr: `{DURAK_TR}`; en: `{DURAK_EN}`. Bu sözcükler sayıma girmez.\n"
    "- Sıklık: durak dışı her sözcüğün bütün metindeki geçiş sayısı. Cümle puanı: cümledeki durak dışı sözcüklerin "
    "sıklıkları toplamı ÷ cümledeki durak dışı sözcük sayısı (kesin kesir); hiç yoksa 0.\n"
    "- Seçim: puana göre büyükten küçüğe, eşitlikte metinde önce gelen; ilk `count` cümle (cümle sayısı azsa "
    "hepsi). Seçilenler metin sırasıyla yazılır.\n"
    "- Çıktı: `{\"summary\": seçilen cümleler tek U+0020 ile birleşik, \"selected\": [cümle sırası (0'dan), ...]}`."
    "\n\nKurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Aynı girdi her "
    "işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text", "language", "count"],
    "description": "Özetlenecek metin, dil (kısaltma ve durak sözcüğü listesi) ve seçilecek en çok cümle sayısı.",
    "properties": {
        "text": {"type": "string"},
        "language": {"enum": ["tr", "en"]},
        "count": {"type": "integer", "minimum": 1, "maximum": 20},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["summary", "selected"],
    "description": "Seçilen cümleler metin sırasıyla tek boşlukla birleşik; seçilen cümle sıraları artan.",
    "properties": {
        "summary": {"type": "string"},
        "selected": {"type": "array", "uniqueItems": True, "items": {"type": "integer", "minimum": 0}},
    },
}
BOLUMLER = ["en-text", "multi-select", "tr-text"]
SINIRLAR = ["count-range", "count-over-sentences", "no-sentences"]
UCLAR = ["casefold", "exact-fraction-ties", "internal-whitespace", "shared-splitter", "stop-words",
         "tokenization", "wordless-sentences"]
KAPSAM = {
    "tr-text": "Türkçe metin, tek cümle seçimi (sözleşme örneği: puanlar 4/3, 3/2, 1).",
    "en-text": "İngilizce metin ve İngilizce durak sözcükleri.",
    "multi-select": "Birden çok cümle seçilir, metin sırasıyla yazılır (`selected` artan).",
    "count-range": "`count` 1 ve 20 geçerli; 0, 21, −1, `\"3\"`, 1.5, `true`, `null` INVALID_INPUT.",
    "count-over-sentences": "`count` cümle sayısından büyükse bütün cümleler; 21 cümlede count 20 ilk 20'yi seçer.",
    "no-sentences": "Boş ya da yalnız boşluklu metin: `summary` boş metin, `selected` boş dizi.",
    "stop-words": "Durak sözcükleri sıklığa ve sözcük sayısına girmez; büyük harfli `Bu`, `The`, `Ve` casefold "
                  "sonrası duraktır.",
    "exact-fraction-ties": "Eşit kesirler (6/4 = 3/2, 2/2 = 1/1) eşittir; eşitlikte metinde önce gelen seçilir.",
    "wordless-sentences": "Sözcüksüz (`?!`) ya da yalnız durak sözcüklü cümlenin puanı 0; 0'lar arasında da önce "
                          "gelen.",
    "casefold": "`str.casefold()`: `ISTANBUL` = `istanbul`, `İstanbul` (i + U+0307) ayrı sözcük; `Straße` = "
                "`STRASSE`.",
    "tokenization": "Sözcük L/N kategorisi dizisidir: kesme işareti, kısa çizgi, alt çizgi ve ondalık nokta "
                    "sözcüğü böler.",
    "shared-splitter": "Cümle bölme sentence-split kurallarıyla: `Dr.`, `Mr.` kısaltmaları cümle bitirmez.",
    "internal-whitespace": "Cümle içindeki satır sonu özette korunur; cümleler tek U+0020 ile birleşir.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "count-zero"
OGRETI = ("Metin sentence-split kurallarıyla cümlelere bölünür. Sözcükler harf ve rakam dizileridir, casefold "
          "edilir; durak sözcükleri atılır. Her sözcüğün bütün metindeki sıklığı sayılır; cümle puanı cümlenin durak "
          "dışı sözcüklerinin sıklık ortalamasıdır (kesin kesir). En yüksek `count` cümle, eşitlikte önce gelen, "
          "seçilir ve metin sırasıyla birleştirilir.")
KAYNAK = ("H. P. Luhn, \"The Automatic Creation of Literature Abstracts\", IBM Journal of Research and Development "
          "2(2), 1958: sözcük sıklığına dayalı cümle seçimi. Bu sözleşmenin puanı sıklık ortalamasıdır. Beklenen "
          "sonuçlar beceri koşusundan önce elle, cümle cümle sözcük ve sıklık sayılarak kesin kesirle yazıldı; yalnız "
          "denetim için sözleşme metninden yazılmış ayrı, küçük bir karşı betikle karşılaştırıldı (beceri kodu "
          "değil).")

MEYVE = ["Elma", "Armut", "Kiraz", "Üzüm", "Erik", "Ayva", "İncir", "Nar", "Muz", "Kavun", "Karpuz", "Limon",
         "Portakal", "Mandalina", "Çilek", "Dut", "Vişne", "Kayısı", "Şeftali", "Hurma", "Ananas"]
MEYVE_METNI = " ".join(m + "." for m in MEYVE)
MEYVE_20 = " ".join(m + "." for m in MEYVE[:20])

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her cümle için durak dışı sözcükler (casefold) yazıldı, bütün metindeki sıklıklar sayıldı,
puan = sıklık toplamı / sözcük sayısı kesin kesir. Gösterim: s0, s1, … cümle sırası.

Varsayımlar ve notlar (sözleşmeden doğrudan okunan):
- Durak sözcüğü karşılaştırması casefold edilmiş sözcükle yapılır (`Bu` → `bu` duraktır).
- Cümle içinde yinelenen durak dışı sözcük içeren cümle vektöre konmadı: "cümledeki durak dışı sözcük sayısı"
  geçişleri mi, ayrı sözcükleri mi saydığı sözleşmede açık değil.
- Cümle yoksa `summary` boş metin, `selected` boş dizidir (seçilecek cümle yok).
- `count` için `2.0` gibi tam sayı değerli ondalık JCS yazımında `2` olduğundan vektöre konmadı.

## tr-text
Sözleşme örneği: `Kedi süt içti. Kedi uyudu. Hava güzel.` → kedi 2, süt 1, içti 1, uyudu 1, hava 1, güzel 1;
s0 (2+1+1)/3 = 4/3, s1 (2+1)/2 = 3/2, s2 (1+1)/2 = 1. count 1 → s1 → `Kedi uyudu.`, [1].

## multi-select
Aynı metin count 2 → s1 (3/2), s0 (4/3) → metin sırasıyla [0, 1] → `Kedi süt içti. Kedi uyudu.`.

## count-over-sentences
Aynı metin count 5 ve count 20 → üç cümlenin hepsi → `Kedi süt içti. Kedi uyudu. Hava güzel.`, [0, 1, 2].
21 meyve adı cümlesi (`Elma. Armut. … Ananas.`, her biri tek sözcük, sıklık 1, puan 1): count 20 → eşitlikte önce
gelen ilk 20 → `Elma. … Hurma.`, [0 … 19].

## count-range
count 1: tr-text. count 20: count-over-sentences. 0, 21, −1, `"3"`, 1.5, `true`, `null` → INVALID_INPUT.

## no-sentences
`` → `summary` ``, `selected` []. `␠\\n\\t` → aynı.

## stop-words
tr: `Bu kitap ve o defter. Kitap çok güzel. Defter de ince. Kalem.` → s0 {kitap, defter} (bu, ve, o durak),
s1 {kitap, güzel} (çok), s2 {defter, ince} (de), s3 {kalem}; kitap 2, defter 2, güzel 1, ince 1, kalem 1;
s0 4/2 = 2, s1 3/2, s2 3/2, s3 1. count 2 → s0, sonra s1 = s2 eşit → s1 → [0, 1] →
`Bu kitap ve o defter. Kitap çok güzel.`.
en: `The cat and the dog. A cat is here. Dogs bark at night.` → s0 {cat, dog}, s1 {cat, here}, s2 {dogs, bark,
night}; cat 2, öteki 1; s0 3/2, s1 3/2, s2 1. count 1 → eşitlikte s0 → `The cat and the dog.`, [0].

## exact-fraction-ties
`Rüzgar esti. Deniz mavi geniş derin. Rüzgar deniz. Dalgalı deniz.` → rüzgar 2, deniz 3, öteki 1;
s0 (2+1)/2 = 3/2, s1 (3+1+1+1)/4 = 6/4 = 3/2, s2 (2+3)/2 = 5/2, s3 (1+3)/2 = 2. count 3 → s2, s3, sonra
s0 = s1 → s0 → [0, 2, 3] → `Rüzgar esti. Rüzgar deniz. Dalgalı deniz.`.
Sıra değişik: `Deniz mavi geniş derin. Rüzgar esti. Rüzgar deniz. Dalgalı deniz.` → s0 6/4, s1 3/2 → s0 önce →
[0, 2, 3] → `Deniz mavi geniş derin. Rüzgar deniz. Dalgalı deniz.`.
`Ali geldi. Veli gitti.` → hepsi 1, count 1 → [0] → `Ali geldi.`.

## wordless-sentences
`Kar yağdı! ?! Ve bu da. Kar.` → `yağdı!` kesin; `?!` kesin ve sözcüksüz cümle; `da.` + `K` sınır →
s0 {kar, yağdı}, s1 {} → 0, s2 {} (ve, bu, da durak) → 0, s3 {kar}; kar 2, yağdı 1; s0 3/2, s3 2.
count 3 → s3, s0, sonra s1 = s2 = 0 → s1 → [0, 1, 3] → `Kar yağdı! ?! Kar.`. count 4 → hepsi →
`Kar yağdı! ?! Ve bu da. Kar.`, [0, 1, 2, 3].

## casefold
`istanbul güzel. İstanbul büyük. ISTANBUL eski. Straße lang. STRASSE kurz.` (tr) → `güzel.` + `İ`, `büyük.` +
`I`, `eski.` + `S`, `lang.` + `S` sınır. casefold: `İstanbul` → `i̇stanbul` (i + U+0307), `ISTANBUL` →
`istanbul`, `Straße` → `strasse`, `STRASSE` → `strasse`. istanbul 2, strasse 2, öteki 1. s0 3/2, s1 1, s2 3/2,
s3 3/2, s4 3/2. count 4 → [0, 2, 3, 4] → `istanbul güzel. ISTANBUL eski. Straße lang. STRASSE kurz.`.

## tokenization
`Ali'nin e-posta adresi_yok 3.5 kez. Ali nin posta.` (tr) → s0 {ali, nin, e, posta, adresi, yok, 3, 5, kez}
(9 sözcük), s1 {ali, nin, posta}; ali 2, nin 2, posta 2, öteki 1. s0 (2+2+1+2+1+1+1+1+1)/9 = 12/9 = 4/3,
s1 6/3 = 2. count 1 → [1] → `Ali nin posta.`.

## shared-splitter
`Dr. Smith saw Mr. Brown. Smith left. Rain fell.` (en) → `Dr.`, `Mr.` kısaltma; s0 {dr, smith, saw, mr, brown},
s1 {smith, left}, s2 {rain, fell}; smith 2, öteki 1. s0 6/5, s1 3/2, s2 1. count 1 → [1] → `Smith left.`.

## internal-whitespace
`Birinci satır\\ndevam ediyor. Kısa.\\n\\nSon paragraf burada.` → tek LF sınır değil; s0 {birinci, satır, devam,
ediyor}, s1 {kısa}, s2 {son, paragraf, burada}; hepsi sıklık 1, puan 1. count 2 → [0, 1] →
`Birinci satır\\ndevam ediyor. Kısa.`.
"""


def basari(kimlik, case, covers, oracle, metin, dil, sayi, ozet, secilen):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle,
            "input": {"text": metin, "language": dil, "count": sayi},
            "expected": {"summary": ozet, "selected": secilen}}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


KEDI = "Kedi süt içti. Kedi uyudu. Hava güzel."


def G(sayi, metin=KEDI, dil="tr"):
    return {"text": metin, "language": dil, "count": sayi}


VEKTORLER = [
    basari("ornek", "typical", ["count-range", "tr-text"], "tr-text", KEDI, "tr", 1, "Kedi uyudu.", [1]),
    basari("kedi-count-2", "typical", ["multi-select", "tr-text"], "multi-select", KEDI, "tr", 2,
           "Kedi süt içti. Kedi uyudu.", [0, 1]),
    basari("en-stop-words", "typical", ["en-text", "exact-fraction-ties", "stop-words"], "stop-words",
           "The cat and the dog. A cat is here. Dogs bark at night.", "en", 1, "The cat and the dog.", [0]),
    basari("tr-stop-words", "typical", ["multi-select", "stop-words", "tr-text"], "stop-words",
           "Bu kitap ve o defter. Kitap çok güzel. Defter de ince. Kalem.", "tr", 2,
           "Bu kitap ve o defter. Kitap çok güzel.", [0, 1]),
    basari("en-shared-splitter", "typical", ["en-text", "shared-splitter"], "shared-splitter",
           "Dr. Smith saw Mr. Brown. Smith left. Rain fell.", "en", 1, "Smith left.", [1]),
    # sınırlar
    basari("count-5-over", "boundary", ["count-over-sentences"], "count-over-sentences", KEDI, "tr", 5,
           "Kedi süt içti. Kedi uyudu. Hava güzel.", [0, 1, 2]),
    basari("count-20-max", "boundary", ["count-over-sentences", "count-range"], "count-over-sentences", KEDI, "tr",
           20, "Kedi süt içti. Kedi uyudu. Hava güzel.", [0, 1, 2]),
    basari("count-20-of-21", "boundary", ["count-over-sentences", "count-range", "exact-fraction-ties"],
           "count-over-sentences", MEYVE_METNI, "tr", 20, MEYVE_20, list(range(20))),
    basari("empty-text", "boundary", ["no-sentences"], "no-sentences", "", "tr", 3, "", []),
    basari("whitespace-only", "boundary", ["no-sentences"], "no-sentences", " \n\t", "en", 1, "", []),
    # uçlar
    basari("fraction-tie-short-first", "edge", ["exact-fraction-ties", "multi-select"], "exact-fraction-ties",
           "Rüzgar esti. Deniz mavi geniş derin. Rüzgar deniz. Dalgalı deniz.", "tr", 3,
           "Rüzgar esti. Rüzgar deniz. Dalgalı deniz.", [0, 2, 3]),
    basari("fraction-tie-long-first", "edge", ["exact-fraction-ties", "multi-select"], "exact-fraction-ties",
           "Deniz mavi geniş derin. Rüzgar esti. Rüzgar deniz. Dalgalı deniz.", "tr", 3,
           "Deniz mavi geniş derin. Rüzgar deniz. Dalgalı deniz.", [0, 2, 3]),
    basari("all-equal-first", "edge", ["exact-fraction-ties"], "exact-fraction-ties", "Ali geldi. Veli gitti.",
           "tr", 1, "Ali geldi.", [0]),
    basari("wordless-count-3", "edge", ["stop-words", "wordless-sentences"], "wordless-sentences",
           "Kar yağdı! ?! Ve bu da. Kar.", "tr", 3, "Kar yağdı! ?! Kar.", [0, 1, 3]),
    basari("wordless-count-4", "edge", ["count-over-sentences", "wordless-sentences"], "wordless-sentences",
           "Kar yağdı! ?! Ve bu da. Kar.", "tr", 4, "Kar yağdı! ?! Ve bu da. Kar.", [0, 1, 2, 3]),
    basari("casefold", "edge", ["casefold", "multi-select"], "casefold",
           "istanbul güzel. İstanbul büyük. ISTANBUL eski. Straße lang. STRASSE kurz.", "tr", 4,
           "istanbul güzel. ISTANBUL eski. Straße lang. STRASSE kurz.", [0, 2, 3, 4]),
    basari("tokenization", "edge", ["tokenization"], "tokenization",
           "Ali'nin e-posta adresi_yok 3.5 kez. Ali nin posta.", "tr", 1, "Ali nin posta.", [1]),
    basari("internal-newline", "edge", ["internal-whitespace", "multi-select"], "internal-whitespace",
           "Birinci satır\ndevam ediyor. Kısa.\n\nSon paragraf burada.", "tr", 2,
           "Birinci satır\ndevam ediyor. Kısa.", [0, 1]),
    # sözleşmedeki geçersizler
    gecersiz("count-zero", G(0), ["count-range"]),
    gecersiz("count-21", G(21), ["count-range"]),
    gecersiz("language-missing", {"text": KEDI, "count": 1}),
    # şema
    gecersiz("count-negative", G(-1), ["count-range"]),
    gecersiz("count-string", G("3"), ["count-range"]),
    gecersiz("count-fraction", G(1.5), ["count-range"]),
    gecersiz("count-bool", G(True), ["count-range"]),
    gecersiz("count-null", G(None), ["count-range"]),
    gecersiz("count-missing", {"text": KEDI, "language": "tr"}),
    gecersiz("text-missing", {"language": "tr", "count": 1}),
    gecersiz("text-number", {"text": 5, "language": "tr", "count": 1}),
    gecersiz("language-de", G(1, dil="de")),
    gecersiz("language-upper", G(1, dil="EN")),
    gecersiz("extra-field", {"text": KEDI, "language": "tr", "count": 1, "ratio": 0.5}),
]
