from fabrika.sema import TABLO_SONUC

AD = "text-extract-amounts"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Find money amounts (a number next to ₺, TL, TRY, $, USD, €, EUR, £ or GBP) in a text, read thousands "
            "and decimal separators by fixed rules and return each amount as plain decimal text with its ISO 4217 "
            "code and code point position in the shared table, without currency conversion.")
GOVDE = (
    "Metindeki para tutarlarını (sayı ve para birimi birlikte) bulur, tutarı ondalık metne, birimi ISO 4217 koduna "
    "çevirip ortak tablo olarak verir. Kur çevrimi yapılmaz.\n\n"
    "Girdi: `text` (metin, boş olabilir); zorunlu, başka alan yok.\n\n"
    "Para birimleri: `₺`, `TL`, `TRY` → `TRY`; `$`, `USD` → `USD`; `€`, `EUR` → `EUR`; `£`, `GBP` → `GBP`. Harfli "
    "kodlar büyük harfle ve tam sözcük olarak (hemen öncesinde ve sonrasında ASCII harf yok) tanınır.\n\n"
    "Sayı adayı: `[0-9]+(?:[.,][0-9]+)*` kalıbının en uzun eşleşmesi, yani bütün sayı dizisi. Okunuş: hem `.` hem "
    "`,` varsa en sağdaki ayırıcının türü ondalık işaretidir ve yalnız bir kez geçer, öteki tür binlik "
    "ayırıcıdır; tek tür iki ya da daha çok kez geçiyorsa binlik ayırıcıdır; tek tür bir kez geçiyorsa öncesinde "
    "1–3 rakam ve sonrasında tam 3 rakam varsa binlik, değilse ondalık işaretidir. Binlik ayırıcılı sayıda ilk grup "
    "1–3, sonraki her grup tam 3 rakamdır; uymayan aday yazılmaz.\n\n"
    "Tutar: sayı ile birim arasında en çok bir U+0020 ya da U+00A0 olabilir. Önce sayının ardındaki birim aranır, "
    "yoksa önündeki. Birimi olmayan sayı yazılmaz. İşaret yoktur: `-` tutara girmez.\n\n"
    "Çıktı tablosu `text`, `amount`, `currency`, `start` sütunlarıdır: birim ve sayıyı aradaki boşlukla birlikte "
    "kapsayan metin; ondalık işareti `.` olan, binlik ayırıcısız, rakamları olduğu gibi (baştaki ve sondaki sıfırlar "
    "korunur) tutar; ISO 4217 kodu; bulgunun ilk karakterinin 0'dan sayılan Unicode kod noktası konumu (ondalık "
    "metin). Satırlar metindeki sıradadır; aynı değer birden çok kez geçerse her biri ayrı satırdır. Bulgu yoksa "
    "tablo satırsızdır. Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text"],
    "description": "Taranacak metin; boş olabilir.",
    "properties": {"text": {"type": "string"}},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["letter-codes", "mixed", "no-amount", "prefix-unit", "suffix-unit", "symbols"]
SINIRLAR = ["empty-text", "group-width", "thousands-once-width", "unit-gap"]
UCLAR = ["both-separators", "code-point-positions", "invalid-grouping", "minus-sign", "mixed-invalid", "nbsp",
         "no-space", "non-ascii-digit", "prefix-fallback", "repeated-separator", "repeats", "suffix-before-prefix",
         "word-boundary-codes", "zeros-preserved"]
KAPSAM = {
    "letter-codes": "`TL`, `TRY`, `USD`, `EUR`, `GBP` birer boşlukla sayıdan sonra.",
    "mixed": "Binlik ve ondalıklı TL, önde `$`, birimsiz sayı ve bitişik `€` bir arada (sözleşme örneği).",
    "no-amount": "Birimsiz sayılar (`3 adet`, `12,5 kg`, `2026`, `1.500 kişi`): satırsız tablo.",
    "prefix-unit": "Birim önde: `$1,234.56`, `TL 50`, `USD 7,5`, `£3`.",
    "suffix-unit": "Birim sonda: `100 TL`, `250,50 €`.",
    "symbols": "`₺`, `$`, `€`, `£` hem önde hem sonda, boşluksuz.",
    "empty-text": "Boş metin satırsız tablo verir.",
    "group-width": "Binlik gruplar: ilk grup 1–3, sonrakiler tam 3 rakam geçerli; 4 rakamlı ilk grup, 2 ya da 4 "
                   "rakamlı sonraki grup aday yazılmaz.",
    "thousands-once-width": "Tek ayırıcı bir kez: öncesi 1–3 ve sonrası tam 3 rakam binlik (`1.500`, `1,500`, "
                            "`999.999`, `123.456`); sonrası 2 ya da 4 rakam ya da öncesi 4 rakam ondalık.",
    "unit-gap": "Sayı ile birim arasında 0 ya da 1 U+0020 ya da U+00A0 olur (önde ve sonda); iki boşluk, sekme, "
                "U+202F olmaz.",
    "both-separators": "Hem `.` hem `,`: en sağdaki ondalık, öteki binlik; `1,250.000` ondalıklı okunur.",
    "code-point-positions": "`start` kod noktasıyla sayılır: emoji, bayrak (iki kod noktası) ve birleşen işaret önce.",
    "invalid-grouping": "Tek tür ayırıcı çok kez ama grup kuralına uymuyor (`12.50.00`, `1.2.3`, `19.12.2026`, "
                        "`1,23,456`): yazılmaz.",
    "minus-sign": "`-` ve U+2212 tutara girmez; `$-8` birimle sayı arasında `-` olduğu için yazılmaz.",
    "mixed-invalid": "Hem `.` hem `,` ama en sağdaki tür iki kez geçiyor ya da binlik gruplar uymuyor: yazılmaz.",
    "nbsp": "U+00A0 sayı ile birim arasında (önde ve sonda) `text` içinde korunur.",
    "no-space": "Boşluksuz yazım: `100TL`, `5€`, `$7`, `USD8`, `9GBP`.",
    "non-ascii-digit": "U+0663 ASCII rakam değildir, sayı adayına girmez; tam genişlik rakam aday değildir.",
    "prefix-fallback": "Ardında birim olmayan sayıda öndeki birim alınır (`TL 50 adet`, `$5 kg`).",
    "repeated-separator": "Tek tür ayırıcı iki ya da daha çok kez: binlik (`1.250.000`, `1,250,000`, "
                          "`1.000.000.000`).",
    "repeats": "Aynı tutar üç kez: her biri ayrı satır, metin sırasıyla.",
    "suffix-before-prefix": "Hem önde hem sonda birim varsa sondaki alınır (`$5 TL` → TRY).",
    "word-boundary-codes": "Harfli kod büyük harf ve tam sözcük: `TLX`, `XUSD`, `tl`, `usd`, `Eur`, `EURo`, `GBPs` "
                           "tanınmaz; `TL'ye`, rakam bitişiği ve ASCII olmayan harf (`USDç`) engel değildir.",
    "zeros-preserved": "Baştaki ve sondaki sıfırlar korunur: `0,50` → 0.50, `10,00` → 10.00, `007`, `0`; `0,500` "
                       "tek ayırıcı kuralıyla binlik → 0500.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "text-number"
OGRETI = ("Önce bütün sayı dizisi alınır, sonra ayırıcıları sabit kurallarla okunur: iki tür varsa en sağdaki "
          "ondalık; tek tür birden çok kez geçiyorsa binlik; bir kez geçiyorsa yalnız 1–3 rakamdan sonra tam 3 rakam "
          "geliyorsa binlik. Binlik gruplar uymazsa sayı atlanır. Birim önce sayının ardında, sonra önünde, en çok "
          "bir boşlukla aranır; harfli kod büyük harfli tam sözcüktür. Tutar rakamlar değiştirilmeden yazılır.")
KAYNAK = ("Para birimi kodları ISO 4217 (TRY, USD, EUR, GBP); okunuş kuralları sözleşmeden. Beklenen tablolar beceri "
          "koşusundan önce elle yazıldı: her sayı dizisi, ayırıcı sayısı ve grup uzunlukları, birimle arasındaki "
          "karakterler ve konumlar karakter karakter sayıldı. Karalamada sözleşme metninden yazılmış ayrı, küçük "
          "bir karşı okuyucuyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Satır gösterimi (text, amount, currency, start); start 0'dan sayılan Unicode kod noktası konumu.
Konumlar karakter karakter sayıldı: ₺ $ € £ U+00A0 birer kod noktası, U+1F600 bir, bayrak 🇹🇷 iki, U+0301 bir.
Okunuş adımları: (1) aday = en uzun `[0-9]+(?:[.,][0-9]+)*`; (2) ayırıcı türü ve sayısı; (3) binlik gruplar;
(4) önce ardında, yoksa önünde, araya en çok bir U+0020/U+00A0 alarak birim.

Notlar (sözleşmeden çıkan sonuçlar):
- `0,500`: tek ayırıcı bir kez, öncesi 1 rakam, sonrası tam 3 rakam → binlik; tutar rakamlar olduğu gibi `0500`.
- Harfli kod sınırı yalnız ASCII harfe bakar: `USDç` içindeki `USD` tam sözcüktür.
- Bir birimin iki sayıya birden değdiği yazımlar (`5 TL 10`) vektörlerde kullanılmadı.

## mixed
Sözleşme örneği: `Fiyat 1.250,75 TL, kargo $12.50; 3 adet ve 2,5€.` → `1.250,75`: iki tür, en sağdaki `,` bir kez:
ondalık, `.` binlik, gruplar 1, 250 → 1250.75; ardında ` TL` → 6'da; `12.50` tek `.`, sonrası 2 rakam: ondalık;
ardında `;`, önünde `$` → 25'te; `3` birimsiz; `2,5` sonrası 1 rakam: ondalık, ardında `€` → 43'te →
(1.250,75 TL, 1250.75, TRY, 6), ($12.50, 12.50, USD, 25), (2,5€, 2.5, EUR, 43).

## symbols
`₺5 ve 7₺, $8 ve 9$, €10 ve 11€, £12 ve 13£` → her öndeki sembolün sayısının ardında ` v` var (birim yok), önündeki
alınır; her sondaki sembol sayıya bitişik. Konumlar: ₺5 0, 7₺ 6, $8 10, 9$ 16, €10 20, 11€ 27, £12 32, 13£ 39 →
(₺5, 5, TRY, 0), (7₺, 7, TRY, 6), ($8, 8, USD, 10), (9$, 9, USD, 16), (€10, 10, EUR, 20), (11€, 11, EUR, 27),
(£12, 12, GBP, 32), (13£, 13, GBP, 39).

## letter-codes
`5 TL, 6 TRY, 7 USD, 8 EUR, 9 GBP` → öğeler 4, 5, 5, 5, 5 karakter, `, ` ile: başlangıçlar 0, 6, 13, 20, 27 →
(5 TL, 5, TRY, 0), (6 TRY, 6, TRY, 6), (7 USD, 7, USD, 13), (8 EUR, 8, EUR, 20), (9 GBP, 9, GBP, 27).

## suffix-unit
`Toplam 100 TL ve 250,50 €` → `Toplam ` 0–6; `100 TL` 7–12; ` ve ` 13–16; `250,50`: tek `,`, sonrası 2 rakam →
ondalık 250.50 → (100 TL, 100, TRY, 7), (250,50 €, 250.50, EUR, 17).

## prefix-unit
`Bedel $1,234.56, ücret TL 50, ek USD 7,5 ve £3` → `Bedel ` 0–5; `$1,234.56` 6–14 (ardında `,`; iki tür, en sağdaki
`.`: 1234.56); `, ücret ` 15–22; `TL 50` 23–27 (50'nin ardında `,`); `, ek ` 28–32; `USD 7,5` 33–39 (ardında ` v`;
7.5); ` ve ` 40–43; `£3` 44'te → ($1,234.56, 1234.56, USD, 6), (TL 50, 50, TRY, 23), (USD 7,5, 7.5, USD, 33),
(£3, 3, GBP, 44).

## no-amount
`3 adet, 12,5 kg ve 2026 yılı; 1.500 kişi` → hiçbir sayının yanında birim yok → satırsız.

## empty-text
`` → satırsız.

## unit-gap
`5 TL, 6` U+00A0 `TL, 7TL, 8  TL, 9` U+0009 `TL, 10` U+202F `TL` → başlangıçlar 0, 6, 12, 17, 24, 30. İki boşluk,
sekme ve U+202F birim ayırıcı değil; bu sayıların önünde de birim yok → (5 TL, 5, TRY, 0), (6 U+00A0 TL, 6, TRY, 6),
(7TL, 7, TRY, 12).
`$ 5, €` U+00A0 `6, £  7, ₺` U+0009 `8` → `$ 5` 0–2; `, ` 3–4; `€` U+00A0 `6` 5–7; `£  7` 10'da iki boşluk; `₺` sekme
`8` 16'da → ($ 5, 5, USD, 0), (€ U+00A0 6, 6, EUR, 5).

## thousands-once-width
`1.500 TL, 1,500 $, 999.999 €, 12.50 TL, 2,5 €, 1234,567 £, 1,5000 $, 1.50 TL, 123.456 TL` → öğe uzunlukları 8, 7,
9, 8, 5, 10, 8, 7, 10; başlangıçlar 0, 10, 19, 30, 40, 47, 59, 69, 78. Okunuş: 1|500 binlik 1500; 1|500 1500;
999|999 999999; 12|50 sonrası 2: 12.50; 2|5: 2.5; 1234|567 öncesi 4: 1234.567; 1|5000 sonrası 4: 1.5000;
1|50: 1.50; 123|456 binlik 123456.

## group-width
`1.234.567 TL; 123,456,789 $; 1234.567.890 TL; 1.2345.678 $; 1.23.456 €` → `1.234.567` gruplar 1, 234, 567 →
1234567, 0'da; `123,456,789` 14'te → 123456789; ilk grup 1234, ikinci grup 2345 ve 23 kurala uymaz →
(1.234.567 TL, 1234567, TRY, 0), (123,456,789 $, 123456789, USD, 14).

## both-separators
`1.250,75 TL; 1,250.75 $; 1.234.567,89 €; 1,250.000 £; 1.000,5 TL` → başlangıçlar 0, 13, 25, 41, 54.
1250.75; 1250.75; en sağdaki `,` bir kez, `.` binlik 1, 234, 567 → 1234567.89; en sağdaki `.` bir kez (sonrası 3
rakam olsa da ondalık), `,` binlik → 1250.000; 1000.5.

## mixed-invalid
`1.250,75,00 TL; 1,250.75.3 $; 12.34,5 €; 1,2.5 £; 1234.567,8 TL` → en sağdaki tür iki kez (ilk iki); binlik
gruplar 12|34, 1|2, 1234|567 uymaz → satırsız.

## repeated-separator
`1.250.000 TL, 1,250,000 $, 1.000.000.000 €` → başlangıçlar 0, 14, 27 → (1.250.000 TL, 1250000, TRY, 0),
(1,250,000 $, 1250000, USD, 14), (1.000.000.000 €, 1000000000, EUR, 27).

## invalid-grouping
`12.50.00 TL, 1.2.3 $, 19.12.2026 €, 1,23,456 £` → tek tür çok kez: gruplar 12|50|00, 1|2|3, 19|12|2026, 1|23|456
kurala uymaz → satırsız.

## suffix-before-prefix
`$5 TL ve €7 £` → 5'in ardında ` TL` var, önce o alınır: `5 TL` 1'de; 7'nin ardında ` £`: `7 £` 10'da →
(5 TL, 5, TRY, 1), (7 £, 7, GBP, 10).

## prefix-fallback
`TL 50 adet ve $5 kg` → 50'nin ardında ` a`: birim yok, önünde `TL ` → `TL 50` 0'da; 5'in ardında ` k`, önünde `$`
→ `$5` 14'te → (TL 50, 50, TRY, 0), ($5, 5, USD, 14).

## nbsp
`1.250,75` U+00A0 `TL ve €` U+00A0 `12,5` → 0–10 ilk bulgu (11 kod noktası); ` ve ` 11–14; 15'te € U+00A0 12,5 →
(1.250,75 U+00A0 TL, 1250.75, TRY, 0), (€ U+00A0 12,5, 12.5, EUR, 15).

## no-space
`100TL, 5€, $7, USD8, 9GBP` → `100TL` 0 (`TL` önünde rakam: harf değil); `5€` 7; `$7` 11; `USD8` 15; `9GBP` 21 →
(100TL, 100, TRY, 0), (5€, 5, EUR, 7), ($7, 7, USD, 11), (USD8, 8, USD, 15), (9GBP, 9, GBP, 21).

## minus-sign
`-5 TL, -$7, $-8, −9 €` (son eksi U+2212) → `5 TL` 1'de; `$7` 8'de; `$-8`: 8'in ardında `,`, önünde `-` (birim değil)
→ yazılmaz; `9 €` 18'de → (5 TL, 5, TRY, 1), ($7, 7, USD, 8), (9 €, 9, EUR, 18).

## zeros-preserved
`0,50 TL, 10,00 $, 007 €, 1.000,00 £, 0 TL` → başlangıçlar 0, 9, 18, 25, 37 → (0,50 TL, 0.50, TRY, 0),
(10,00 $, 10.00, USD, 9), (007 €, 007, EUR, 18), (1.000,00 £, 1000.00, GBP, 25), (0 TL, 0, TRY, 37).
`0,500 TL` → tek `,`, öncesi 1, sonrası 3 rakam: binlik → (0,500 TL, 0500, TRY, 0).

## non-ascii-digit
`٣5 TL ve ５ TL` (U+0663, U+FF15) → aday yalnız `5` (1'de); `５` aday değil → (5 TL, 5, TRY, 1).

## word-boundary-codes
`5 TLX, XUSD 6, 7 tl, 8 usd, 9 Eur, 10 TL'ye, 11TL, USD12, 13 EURo, 14 GBPs, 15 USDç` → öğe başlangıçları 0, 7, 15,
21, 28, 35, 45, 51, 58, 67, 76. `TLX`, `XUSD`, `EURo`, `GBPs` ASCII harf bitişiği; `tl`, `usd`, `Eur` büyük harf
değil; `TL'ye` ardında `'`; `11TL` önünde rakam; `USD12` ardında rakam; `USDç` ardında ASCII olmayan harf →
(10 TL, 10, TRY, 35), (11TL, 11, TRY, 45), (USD12, 12, USD, 51), (15 USD, 15, USD, 76).

## code-point-positions
`😀🇹🇷 e` U+0301 ` ₺5 ve 6 €` → 😀 0, 🇹 1, 🇷 2, boşluk 3, e 4, U+0301 5, boşluk 6, ₺ 7, 5 8, ` ve ` 9–12, 6 13 →
(₺5, 5, TRY, 7), (6 €, 6, EUR, 13).

## repeats
`5 TL ve 5 TL; 5 TL` → 0, 8, 14 → üç ayrı satır (5 TL, 5, TRY, 0), (5 TL, 5, TRY, 8), (5 TL, 5, TRY, 14).
'''

KOLON = ["text", "amount", "currency", "start"]
T = lambda *satirlar: {"table": {"columns": KOLON, "rows": [list(s) for s in satirlar]}}  # noqa: E731
BOS = T()


def basari(kimlik, case, covers, oracle, metin, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": {"text": metin},
            "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    basari("ornek", "typical", ["both-separators", "mixed", "no-space", "prefix-unit", "suffix-unit"], "mixed",
           "Fiyat 1.250,75 TL, kargo $12.50; 3 adet ve 2,5€.",
           T(("1.250,75 TL", "1250.75", "TRY", "6"), ("$12.50", "12.50", "USD", "25"), ("2,5€", "2.5", "EUR", "43"))),
    basari("symbols", "typical", ["no-space", "symbols"], "symbols", "₺5 ve 7₺, $8 ve 9$, €10 ve 11€, £12 ve 13£",
           T(("₺5", "5", "TRY", "0"), ("7₺", "7", "TRY", "6"), ("$8", "8", "USD", "10"), ("9$", "9", "USD", "16"),
             ("€10", "10", "EUR", "20"), ("11€", "11", "EUR", "27"), ("£12", "12", "GBP", "32"),
             ("13£", "13", "GBP", "39"))),
    basari("letter-codes", "typical", ["letter-codes", "suffix-unit"], "letter-codes", "5 TL, 6 TRY, 7 USD, 8 EUR, 9 GBP",
           T(("5 TL", "5", "TRY", "0"), ("6 TRY", "6", "TRY", "6"), ("7 USD", "7", "USD", "13"),
             ("8 EUR", "8", "EUR", "20"), ("9 GBP", "9", "GBP", "27"))),
    basari("suffix-unit", "typical", ["suffix-unit"], "suffix-unit", "Toplam 100 TL ve 250,50 €",
           T(("100 TL", "100", "TRY", "7"), ("250,50 €", "250.50", "EUR", "17"))),
    basari("prefix-unit", "typical", ["both-separators", "letter-codes", "prefix-unit"], "prefix-unit",
           "Bedel $1,234.56, ücret TL 50, ek USD 7,5 ve £3",
           T(("$1,234.56", "1234.56", "USD", "6"), ("TL 50", "50", "TRY", "23"), ("USD 7,5", "7.5", "USD", "33"),
             ("£3", "3", "GBP", "44"))),
    basari("no-amount", "typical", ["no-amount"], "no-amount", "3 adet, 12,5 kg ve 2026 yılı; 1.500 kişi", BOS),
    # sınırlar
    basari("empty-text", "boundary", ["empty-text"], "empty-text", "", BOS),
    basari("unit-gap-suffix", "boundary", ["nbsp", "unit-gap"], "unit-gap",
           "5 TL, 6\u00a0TL, 7TL, 8  TL, 9\tTL, 10\u202fTL",
           T(("5 TL", "5", "TRY", "0"), ("6\u00a0TL", "6", "TRY", "6"), ("7TL", "7", "TRY", "12"))),
    basari("unit-gap-prefix", "boundary", ["nbsp", "unit-gap"], "unit-gap", "$ 5, €\u00a06, £  7, ₺\t8",
           T(("$ 5", "5", "USD", "0"), ("€\u00a06", "6", "EUR", "5"))),
    basari("thousands-once-width", "boundary", ["thousands-once-width"], "thousands-once-width",
           "1.500 TL, 1,500 $, 999.999 €, 12.50 TL, 2,5 €, 1234,567 £, 1,5000 $, 1.50 TL, 123.456 TL",
           T(("1.500 TL", "1500", "TRY", "0"), ("1,500 $", "1500", "USD", "10"), ("999.999 €", "999999", "EUR", "19"),
             ("12.50 TL", "12.50", "TRY", "30"), ("2,5 €", "2.5", "EUR", "40"),
             ("1234,567 £", "1234.567", "GBP", "47"), ("1,5000 $", "1.5000", "USD", "59"),
             ("1.50 TL", "1.50", "TRY", "69"), ("123.456 TL", "123456", "TRY", "78"))),
    basari("group-width", "boundary", ["group-width", "repeated-separator"], "group-width",
           "1.234.567 TL; 123,456,789 $; 1234.567.890 TL; 1.2345.678 $; 1.23.456 €",
           T(("1.234.567 TL", "1234567", "TRY", "0"), ("123,456,789 $", "123456789", "USD", "14"))),
    # uçlar
    basari("both-separators", "edge", ["both-separators"], "both-separators",
           "1.250,75 TL; 1,250.75 $; 1.234.567,89 €; 1,250.000 £; 1.000,5 TL",
           T(("1.250,75 TL", "1250.75", "TRY", "0"), ("1,250.75 $", "1250.75", "USD", "13"),
             ("1.234.567,89 €", "1234567.89", "EUR", "25"), ("1,250.000 £", "1250.000", "GBP", "41"),
             ("1.000,5 TL", "1000.5", "TRY", "54"))),
    basari("mixed-invalid", "edge", ["mixed-invalid"], "mixed-invalid",
           "1.250,75,00 TL; 1,250.75.3 $; 12.34,5 €; 1,2.5 £; 1234.567,8 TL", BOS),
    basari("repeated-separator", "edge", ["repeated-separator"], "repeated-separator",
           "1.250.000 TL, 1,250,000 $, 1.000.000.000 €",
           T(("1.250.000 TL", "1250000", "TRY", "0"), ("1,250,000 $", "1250000", "USD", "14"),
             ("1.000.000.000 €", "1000000000", "EUR", "27"))),
    basari("invalid-grouping", "edge", ["group-width", "invalid-grouping"], "invalid-grouping",
           "12.50.00 TL, 1.2.3 $, 19.12.2026 €, 1,23,456 £", BOS),
    basari("suffix-before-prefix", "edge", ["suffix-before-prefix"], "suffix-before-prefix", "$5 TL ve €7 £",
           T(("5 TL", "5", "TRY", "1"), ("7 £", "7", "GBP", "10"))),
    basari("prefix-fallback", "edge", ["prefix-fallback"], "prefix-fallback", "TL 50 adet ve $5 kg",
           T(("TL 50", "50", "TRY", "0"), ("$5", "5", "USD", "14"))),
    basari("nbsp", "edge", ["nbsp"], "nbsp", "1.250,75\u00a0TL ve €\u00a012,5",
           T(("1.250,75\u00a0TL", "1250.75", "TRY", "0"), ("€\u00a012,5", "12.5", "EUR", "15"))),
    basari("no-space", "edge", ["no-space"], "no-space", "100TL, 5€, $7, USD8, 9GBP",
           T(("100TL", "100", "TRY", "0"), ("5€", "5", "EUR", "7"), ("$7", "7", "USD", "11"),
             ("USD8", "8", "USD", "15"), ("9GBP", "9", "GBP", "21"))),
    basari("minus-sign", "edge", ["minus-sign"], "minus-sign", "-5 TL, -$7, $-8, \u22129 €",
           T(("5 TL", "5", "TRY", "1"), ("$7", "7", "USD", "8"), ("9 €", "9", "EUR", "18"))),
    basari("zeros-preserved", "edge", ["zeros-preserved"], "zeros-preserved", "0,50 TL, 10,00 $, 007 €, 1.000,00 £, 0 TL",
           T(("0,50 TL", "0.50", "TRY", "0"), ("10,00 $", "10.00", "USD", "9"), ("007 €", "007", "EUR", "18"),
             ("1.000,00 £", "1000.00", "GBP", "25"), ("0 TL", "0", "TRY", "37"))),
    basari("zero-thousands", "edge", ["thousands-once-width", "zeros-preserved"], "zeros-preserved", "0,500 TL",
           T(("0,500 TL", "0500", "TRY", "0"))),
    basari("non-ascii-digit", "edge", ["non-ascii-digit"], "non-ascii-digit", "\u06635 TL ve \uff15 TL",
           T(("5 TL", "5", "TRY", "1"))),
    basari("word-boundary-codes", "edge", ["word-boundary-codes"], "word-boundary-codes",
           "5 TLX, XUSD 6, 7 tl, 8 usd, 9 Eur, 10 TL'ye, 11TL, USD12, 13 EURo, 14 GBPs, 15 USDç",
           T(("10 TL", "10", "TRY", "35"), ("11TL", "11", "TRY", "45"), ("USD12", "12", "USD", "51"),
             ("15 USD", "15", "USD", "76"))),
    basari("code-point-positions", "edge", ["code-point-positions"], "code-point-positions",
           "\U0001F600\U0001F1F9\U0001F1F7 e\u0301 ₺5 ve 6 €",
           T(("₺5", "5", "TRY", "7"), ("6 €", "6", "EUR", "13"))),
    basari("repeats", "edge", ["repeats"], "repeats", "5 TL ve 5 TL; 5 TL",
           T(("5 TL", "5", "TRY", "0"), ("5 TL", "5", "TRY", "8"), ("5 TL", "5", "TRY", "14"))),
    # sözleşmedeki geçersizler ve şema
    gecersiz("text-number", {"text": 5}),
    gecersiz("text-missing", {}),
    gecersiz("text-null", {"text": None}),
    gecersiz("text-bool", {"text": True}),
    gecersiz("text-array", {"text": ["5 TL"]}),
    gecersiz("text-object", {"text": {"a": "5 TL"}}),
    gecersiz("extra-field", {"text": "5 TL", "currency": "TRY"}),
]
