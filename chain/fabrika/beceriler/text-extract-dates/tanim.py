from fabrika.sema import TABLO_SONUC

AD = "text-extract-dates"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Find dates written as YYYY-MM-DD, D.M.YYYY, D/M/YYYY or D Month YYYY with Turkish month names in a "
            "text, keep the valid Gregorian ones and return them as ISO 8601 dates in the shared table with their "
            "code point positions.")
GOVDE = (
    "Metindeki tarihleri dört yazımda bulur, geçerli Gregoryen tarihleri ISO 8601 biçimine (YYYY-MM-DD) çevirip "
    "ortak tablo olarak verir.\n\n"
    "Girdi: `text` (metin, boş olabilir); zorunlu, başka alan yok.\n\n"
    "Yazımlar (yıl her zaman 4 ASCII rakam, 1000–9999): 1. ISO `YYYY-MM-DD` (ay ve gün tam 2 rakam); 2. noktalı "
    "`G.A.YYYY` (gün ve ay 1 ya da 2 rakam); 3. eğik çizgili `G/A/YYYY` (gün önce; ABD sırası tanınmaz); 4. adlı "
    "`G Ay YYYY` (gün 1 ya da 2 rakam, araya tam bir U+0020; ay adları `Ocak Şubat Mart Nisan Mayıs Haziran Temmuz "
    "Ağustos Eylül Ekim Kasım Aralık` ya da tamamen küçük harfli biçimleri).\n\n"
    "Sınır: eşleşmenin hemen öncesi ve hemen sonrası ASCII rakam olamaz; adlı yazımda yılın ardı için de geçer.\n\n"
    "Tarama soldan sağadır: her konumda yazımlar 1, 2, 3, 4 sırasıyla denenir; biçime uyan ve takvimde geçerli olan "
    "(ay 1–12, gün o ayın gün sayısını aşmaz, 29 Şubat yalnız artık yılda: 4'e bölünen, 100'e bölünüyorsa 400'e de "
    "bölünen yıl) ilk eşleşme alınır ve tarama ondan sonra sürer. Takvimde geçersiz eşleşme yazılmaz ve tarama bir "
    "sonraki karakterden sürer.\n\n"
    "Çıktı tablosu `text`, `date`, `start` sütunlarıdır: bulunan metin, YYYY-MM-DD tarih ve bulgunun ilk "
    "karakterinin 0'dan sayılan Unicode kod noktası konumu (ondalık metin). Satırlar metindeki sıradadır; aynı değer "
    "birden çok kez geçerse her biri ayrı satırdır. Bulgu yoksa tablo satırsızdır. Kurala uymayan tek bir alan "
    "bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text"],
    "description": "Taranacak metin; boş olabilir.",
    "properties": {"text": {"type": "string"}},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["dotted", "iso", "mixed-formats", "named", "no-date", "slashed"]
SINIRLAR = ["day-month-width", "empty-text", "leap-year", "month-last-day", "month-range", "year-range"]
UCLAR = ["code-point-positions", "digit-adjacency", "mixed-separators", "month-name-case", "month-name-forms",
         "named-spacing", "no-overlap", "non-ascii-digit", "scan-after-invalid", "text-order-repeats", "us-order"]
KAPSAM = {
    "dotted": "Noktalı `G.A.YYYY`: tek ve iki rakamlı gün ve ay.",
    "iso": "ISO `YYYY-MM-DD` yazımı metin içinde.",
    "mixed-formats": "Dört yazım bir arada, takvimde geçersiz ISO tarihi atlanır (sözleşme örneği).",
    "named": "Adlı `G Ay YYYY`: on iki ay adı büyük baş harfli ve tamamen küçük harfli; yıldan sonra `'da` gelebilir.",
    "no-date": "Tarih içermeyen metin ve eksik yazımlar (`2026`, `12.2026`, `3/4`): satırsız tablo.",
    "slashed": "Eğik çizgili `G/A/YYYY`, gün önce.",
    "day-month-width": "Gün ve ay 1–2 rakam (noktalı, eğik, adlı), 3 rakam tanınmaz; ISO'da ay ve gün tam 2 rakam.",
    "empty-text": "Boş metin satırsız tablo verir.",
    "leap-year": "29 Şubat: 1900 ve 2100 geçersiz, 2000 ve 2024 geçerli, 2023 geçersiz; 28 Şubat 2023 geçerli.",
    "month-last-day": "Her ayın son günü geçerli; 31 Nisan, 31 Haziran, 31 Eylül, 31 Kasım, 29 Şubat 2026, 32 Ocak "
                      "geçersiz.",
    "month-range": "Ay 0 ve 13, gün 0 geçersiz; ay 1 ve 12 geçerli.",
    "year-range": "Yıl 1000 ve 9999 geçerli; 0999 yazılmaz; 5 rakamlı yıl rakam bitişikliği sayılır.",
    "code-point-positions": "`start` kod noktasıyla sayılır: emoji, bayrak (iki kod noktası) ve birleşen işaret önce.",
    "digit-adjacency": "Eşleşmenin hemen önünde ya da ardında ASCII rakam varsa yazılmaz (adlı yazımda yıldan sonra "
                       "da); harf bitişikliği engel değildir.",
    "mixed-separators": "Ayraçlar karışık (`19.12/2026`, `19-12-2026`, `2026.12.19`, `2026-12.19`) tanınmaz.",
    "month-name-case": "Yalnız büyük baş harfli ve tamamen küçük harfli ay adı: `ŞUBAT`, `OCAK`, `ocAk`, `şUBAT` "
                       "tanınmaz.",
    "month-name-forms": "Ekli ve ASCII'leştirilmiş ya da kısaltılmış adlar (`Ocak'ta`, `Ocakta`, `Subat`, `mayis`, "
                        "`Agustos`, `Oca`, `Eylul`, `Ock.`) tanınmaz.",
    "named-spacing": "Gün ile ay arasında iki boşluk, sekme, U+00A0 ya da boşluksuz yazım tanınmaz.",
    "no-overlap": "Geçerli eşleşmeden sonra tarama eşleşmenin sonundan sürer; içindeki ikinci tarih yazılmaz.",
    "non-ascii-digit": "ASCII olmayan rakam (U+0663) bitişikliği engel değildir; tam genişlik rakamlı yıl tanınmaz.",
    "scan-after-invalid": "Takvimde geçersiz ISO eşleşmesinden sonra tarama bir sonraki karakterden sürer ve "
                          "eşleşmenin içinde başlayan geçerli noktalı tarih bulunur.",
    "text-order-repeats": "Satırlar metin sırasıyla (yazım sırasıyla değil); aynı tarih ve aynı metin ayrı satırlar.",
    "us-order": "ABD sırası (`12/31/2026`, `02/13/2026`) geçersiz ay olur; `13/02/2026` gün önce okunur.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "text-array"
OGRETI = ("Tarih dört yazımdan biriyle ve sınırında ASCII rakam olmadan bulunur, sonra takvimle denetlenir: ay 1–12, "
          "gün ayın gün sayısına kadar, 29 Şubat yalnız artık yılda. Geçerli tarih ISO 8601 biçimine çevrilir ve "
          "tarama onun ardından sürer; geçersiz tarih atlanır ve tarama bir sonraki karakterden sürer. Gün her zaman "
          "önce okunur; ay adı ya büyük baş harfli ya tamamen küçük harflidir.")
KAYNAK = ("Takvim kuralı: ISO 8601-1:2019 takvim tarihi (YYYY-MM-DD) ve Gregoryen artık yıl kuralı; Türkçe gün.ay.yıl "
          "yazımı ve ay adları sözleşmeden. Beklenen tablolar beceri koşusundan önce elle yazıldı: her konum "
          "karakter karakter sayıldı, her aday için biçim, rakam sınırı ve ayın gün sayısı ayrı ayrı denetlendi. "
          "Karalamada sözleşme metninden yazılmış ayrı, küçük bir karşı okuyucuyla karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Satır gösterimi (text, date, start); start 0'dan sayılan Unicode kod noktası konumu. Konumlar
karakter karakter sayıldı: Türkçe harfler (ç ğ ı ö ş ü İ) birer kod noktası, U+1F600 bir, bayrak 🇹🇷 iki
(U+1F1F9 U+1F1F7), birleşen U+0301 bir kod noktasıdır. Ayın gün sayısı: Ocak, Mart, Mayıs, Temmuz, Ağustos,
Ekim, Aralık 31; Nisan, Haziran, Eylül, Kasım 30; Şubat 28, artık yılda 29.

Notlar (sözleşmeden çıkan sonuçlar):
- Dört yazım bir konumda birbirini dışlar (ISO dört rakam ve `-` ile başlar; ötekiler 1–2 rakamdan sonra `.`, `/`
  ya da boşluk ister), bu yüzden 1–4 deneme sırası çıktıda gözlenemez; sınanan, satırların metin sırasıdır.
- Rakam sınırı yalnız ASCII rakama bakar (sözleşme: "ASCII rakam olamaz").
- Adlı yazımda ay ile yıl arasındaki ayraç vektörlerde yalnız tek U+0020 olarak kullanıldı.

## mixed-formats
Sözleşme örneği: `Teslim 19.12.2026, fatura 2026-02-30, ödeme 5 Ocak 2027 ve 29/02/2024.` → `19.12.2026` 7'de
(`Teslim ` 7 karakter); `2026-02-30` 26'da ama Şubat 30 gün yok, yazılmaz; `5 Ocak 2027` 44'te; `29/02/2024` 59'da
(2024 4'e bölünür, 100'e bölünmez: artık) → (19.12.2026, 2026-12-19, 7), (5 Ocak 2027, 2027-01-05, 44),
(29/02/2024, 2024-02-29, 59).

## iso
`Rapor 2026-12-19 tarihli, 2027-01-01 yürürlük.` → `Rapor ` 0–5, tarih 6–15, ` tarihli, ` 16–25, tarih 26'da →
(2026-12-19, 2026-12-19, 6), (2027-01-01, 2027-01-01, 26).

## dotted
`Son gün 5.1.2027, ilk gün 01.02.2026 ve 7.12.2026.` → `Son gün ` 0–7; `5.1.2027` 8–15; `, ilk gün ` 16–25;
`01.02.2026` 26–35; ` ve ` 36–39; `7.12.2026` 40'ta; ardındaki `.` rakam değil →
(5.1.2027, 2027-01-05, 8), (01.02.2026, 2026-02-01, 26), (7.12.2026, 2026-12-07, 40).

## slashed
`Fatura 3/4/2026 ve 30/11/2025.` → `Fatura ` 0–6; `3/4/2026` 7–14 (gün 3, ay 4); ` ve ` 15–18; `30/11/2025` 19'da
(Kasım 30 gün) → (3/4/2026, 2026-04-03, 7), (30/11/2025, 2025-11-30, 19).

## named
`Toplantı 1 Mart 2026, son 31 Aralık 2026'da; 5 şubat 2024 ve 15 ağustos 2025.` → `Toplantı ` 0–8; `1 Mart 2026`
9–19; `, son ` 20–25; `31 Aralık 2026` 26–39, ardındaki `'` rakam değil; `'da; ` 40–44; `5 şubat 2024` 45–56;
` ve ` 57–60; `15 ağustos 2025` 61'de → (1 Mart 2026, 2026-03-01, 9), (31 Aralık 2026, 2026-12-31, 26),
(5 şubat 2024, 2024-02-05, 45), (15 ağustos 2025, 2025-08-15, 61).

On iki ad, `, ` ile ayrılmış: `1 Ocak 2026, 2 Şubat 2026, …, 12 Aralık 2026` (gün n, ay n). Öğe uzunluğu gün + 1 +
ad + 1 + 4; başlangıçlar 0 (Ocak, 11), 13 (Şubat, 12), 27 (Mart, 11), 40 (Nisan, 12), 54 (Mayıs, 12), 68 (Haziran,
14), 84 (Temmuz, 13), 99 (Ağustos, 14), 115 (Eylül, 12), 129 (10 Ekim, 12), 143 (11 Kasım, 13), 158 (12 Aralık).
Tarihler 2026-01-01 … 2026-12-12. Küçük harfli biçimler (`ocak`, `şubat`, `mart`, `nisan`, `mayıs`, `haziran`,
`temmuz`, `ağustos`, `eylül`, `ekim`, `kasım`, `aralık`) aynı uzunlukta: aynı konumlar ve tarihler.

## no-date
`Bugün hava güzel; 2026 yılı, 12.2026 ve 3/4 oranı.` → `2026` tek başına yazım değil; `12.2026` üçüncü parça yok;
`3/4` yıl yok → satırsız.

## empty-text
`` → satırsız.

## year-range
`1.1.1000 ve 31.12.9999; 1.1.0999, 0999-01-01 ve 1.1.10000.` → `1.1.1000` 0–7 (1000 alt sınır); ` ve ` 8–11;
`31.12.9999` 12'de (üst sınır); `1.1.0999` ve `0999-01-01` yıl 1000'den küçük; `1.1.10000` dört rakamlı yıldan
sonra `0` geliyor → (1.1.1000, 1000-01-01, 0), (31.12.9999, 9999-12-31, 12).

## leap-year
`29.02.1900, 29.02.2000, 29.02.2024, 29.02.2023, 28.02.2023, 2100-02-29.` öğeler 10 karakter, `, ` ile: başlangıçlar
0, 12, 24, 36, 48, 60. 1900 ve 2100 100'e bölünür, 400'e bölünmez: artık değil; 2000 400'e bölünür: artık; 2024
artık; 2023 artık değil → (29.02.2000, 2000-02-29, 12), (29.02.2024, 2024-02-29, 24), (28.02.2023, 2023-02-28, 48).

## month-last-day
`31.01.2026, 28.02.2026, 31.03.2026, 30.04.2026, 31.05.2026, 30.06.2026, 31.07.2026, 31.08.2026, 30.09.2026,
31.10.2026, 30.11.2026, 31.12.2026` (tek satır) → on iki geçerli tarih, başlangıçlar 0, 12, 24, …, 132.
`31.04.2026, 31.06.2026, 31.09.2026, 31.11.2026, 29.02.2026, 32.01.2026, 2026-04-31` → hepsi ayın gün sayısını
aşar; geçersiz eşleşmeden sonraki konumlar (`1.04.2026` gibi) önlerindeki rakam yüzünden eşleşmez → satırsız.

## month-range
`1.0.2026, 1.13.2026, 0.1.2026, 2026-00-10, 2026-13-01, 2026-01-00, 00.01.2026, 1.1.2026, 1.12.2026` → başlangıçlar
0, 10, 21, 31, 43, 55, 67, 79, 89; ay 0, ay 13, gün 0 olanlar yazılmaz → (1.1.2026, 2026-01-01, 79),
(1.12.2026, 2026-12-01, 89).

## day-month-width
`2026-1-05, 2026-01-5, 5.1.2026, 05.01.2026, 5/1/2026, 005.01.2026, 5.001.2026, 1 Ocak 2026, 01 Ocak 2026` →
başlangıçlar 0, 11, 22, 32, 44, 54, 67, 79, 92. ISO'da tek rakamlı ay ya da gün yazım değil; `005.01.2026` 3 rakamlı
gün (iç konumların önünde `0` var); `5.001.2026` 3 rakamlı ay → (5.1.2026, 2026-01-05, 22),
(05.01.2026, 2026-01-05, 32), (5/1/2026, 2026-01-05, 44), (1 Ocak 2026, 2026-01-01, 79),
(01 Ocak 2026, 2026-01-01, 92).

## digit-adjacency
`019.12.2026 19.12.20261 12026-12-19 2026-12-195 1.1.20262.2.2026 123 Ocak 2026 5 Ocak 20271 a19.12.2026b
x2026-12-19y` (tek satır, tek boşluklarla) → öğe başlangıçları 0, 12, 24, 36, 48, 65, 79, 92, 105. `019…` iç
konumda önünde rakam; `…20261`, `…-195`, `1.1.2026` + `2`, `5 Ocak 2027` + `1` ardında rakam; `12026-…` iç konumda
önünde `1`; `2.2.2026` önünde `6`; `123 Ocak` 3 rakamlı gün. Harf bitişiği engel değil: `19.12.2026` 93'te,
`2026-12-19` 106'da → (19.12.2026, 2026-12-19, 93), (2026-12-19, 2026-12-19, 106).

## non-ascii-digit
`٣19.12.2026 ve 2026-12-19٣ ve 19.12.２０２６` (U+0663; tam genişlik U+FF10–U+FF19) → U+0663 0'da, ASCII rakam değil:
`19.12.2026` 1'de; ` ve ` 11–14; `2026-12-19` 15–24, ardında U+0663; U+0663 25; ` ve ` 26–29; 30'daki yılın
rakamları ASCII değil → (19.12.2026, 2026-12-19, 1), (2026-12-19, 2026-12-19, 15).

## scan-after-invalid
`2026-02-30.04.2026 ve 2026-13-01.12.2026` → 0'da ISO `2026-02-30` (Şubat 30 yok) geçersiz; tarama 1'den sürer;
8'de `30.04.2026` (önünde `-`, ardında boşluk): Nisan 30 gün, geçerli. ` ve ` 18–21; 22'de `2026-13-01`
ay 13 geçersiz; 30'da `01.12.2026` geçerli → (30.04.2026, 2026-04-30, 8), (01.12.2026, 2026-12-01, 30).

## no-overlap
`2026-02-28.04.2026 ve 2026-12-01.12.2026` → 0'da `2026-02-28` geçerli (ardında `.`); tarama 10'dan sürer, `.04.2026`
içinde yazım yok; 22'de `2026-12-01` geçerli; `.12.2026` yazım değil → (2026-02-28, 2026-02-28, 0),
(2026-12-01, 2026-12-01, 22).

## text-order-repeats
`5 Ocak 2027, 05/01/2027, 5.1.2027, 2027-01-05, 5 Ocak 2027` → yazımlar 4, 3, 2, 1, 4 sırasıyla; başlangıçlar 0
(11 karakter), 13 (10), 25 (8), 35 (10), 47. Hepsi 2027-01-05; ilk ve son öğe aynı metin, ayrı satır.

## us-order
`12/31/2026 ve 02/13/2026; 13/02/2026` → gün önce: ay 31 ve ay 13 geçersiz; iç konumlarda önce rakam ya da yıl
eksik; `13/02/2026` 26'da (`12/31/2026` 0–9, ` ve ` 10–13, `02/13/2026` 14–23, `; ` 24–25) →
(13/02/2026, 2026-02-13, 26).

## month-name-case
`5 ŞUBAT 2024, 5 OCAK 2024, 5 ocAk 2024, 5 şUBAT 2024, 5 Şubat 2024, 5 şubat 2024` → öğe uzunlukları 12, 11, 11, 12,
12, 12; başlangıçlar 0, 14, 27, 40, 54, 68. Yalnız son ikisi tanınan biçim → (5 Şubat 2024, 2024-02-05, 54),
(5 şubat 2024, 2024-02-05, 68).

## month-name-forms
`5 Ocak'ta 2027, 5 Ocakta 2027, 5 Subat 2024, 5 mayis 2026, 5 Agustos 2026, 5 Oca 2027, 5 Eylul 2026, 5 Ock. 2027`
→ ay adından sonra boşluk gelmiyor ya da ad listede yok → satırsız.

## named-spacing
`5  Ocak 2027, 5` U+0009 `Ocak 2027, 5` U+00A0 `Ocak 2027, 5Ocak 2027` → gün ile ay arasında tam bir U+0020 yok →
satırsız.

## mixed-separators
`19.12/2026, 19/12.2026, 19-12-2026, 2026.12.19, 2026/12/19, 2026-12.19, 2026-12/19` → hiçbiri dört yazımdan birine
uymuyor (iç konumlar da) → satırsız.

## code-point-positions
`😀🇹🇷 e` U+0301 ` 1.1.2026 ve 2026-01-02` → 😀 0, 🇹 1, 🇷 2, boşluk 3, `e` 4, U+0301 5, boşluk 6, `1.1.2026` 7–14,
` ve ` 15–18, `2026-01-02` 19'da → (1.1.2026, 2026-01-01, 7), (2026-01-02, 2026-01-02, 19).
(UTF-16 birimiyle sayılsaydı 10 ve 22 olurdu.)
'''

KOLON = ["text", "date", "start"]
T = lambda *satirlar: {"table": {"columns": KOLON, "rows": [list(s) for s in satirlar]}}  # noqa: E731
BOS = T()

BASLIK = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım",
          "Aralık"]
KUCUK = ["ocak", "şubat", "mart", "nisan", "mayıs", "haziran", "temmuz", "ağustos", "eylül", "ekim", "kasım",
         "aralık"]
AD_BASLANGIC = ["0", "13", "27", "40", "54", "68", "84", "99", "115", "129", "143", "158"]


def on_iki_ay(adlar):
    ogeler = [f"{n} {ad} 2026" for n, ad in enumerate(adlar, 1)]
    satirlar = [(o, f"2026-{n:02d}-{n:02d}", b) for n, (o, b) in enumerate(zip(ogeler, AD_BASLANGIC), 1)]
    return ", ".join(ogeler), T(*satirlar)


AY_SONU = ["31.01.2026", "28.02.2026", "31.03.2026", "30.04.2026", "31.05.2026", "30.06.2026", "31.07.2026",
           "31.08.2026", "30.09.2026", "31.10.2026", "30.11.2026", "31.12.2026"]
AY_SONU_SATIR = [(o, f"2026-{o[3:5]}-{o[0:2]}", str(12 * k)) for k, o in enumerate(AY_SONU)]


def basari(kimlik, case, covers, oracle, metin, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": {"text": metin},
            "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


BASLIK_METIN, BASLIK_SONUC = on_iki_ay(BASLIK)
KUCUK_METIN, KUCUK_SONUC = on_iki_ay(KUCUK)

VEKTORLER = [
    basari("ornek", "typical", ["dotted", "iso", "leap-year", "mixed-formats", "named", "slashed"], "mixed-formats",
           "Teslim 19.12.2026, fatura 2026-02-30, ödeme 5 Ocak 2027 ve 29/02/2024.",
           T(("19.12.2026", "2026-12-19", "7"), ("5 Ocak 2027", "2027-01-05", "44"),
             ("29/02/2024", "2024-02-29", "59"))),
    basari("iso", "typical", ["iso"], "iso", "Rapor 2026-12-19 tarihli, 2027-01-01 yürürlük.",
           T(("2026-12-19", "2026-12-19", "6"), ("2027-01-01", "2027-01-01", "26"))),
    basari("dotted", "typical", ["dotted"], "dotted", "Son gün 5.1.2027, ilk gün 01.02.2026 ve 7.12.2026.",
           T(("5.1.2027", "2027-01-05", "8"), ("01.02.2026", "2026-02-01", "26"), ("7.12.2026", "2026-12-07", "40"))),
    basari("slashed", "typical", ["slashed"], "slashed", "Fatura 3/4/2026 ve 30/11/2025.",
           T(("3/4/2026", "2026-04-03", "7"), ("30/11/2025", "2025-11-30", "19"))),
    basari("named", "typical", ["named"], "named",
           "Toplantı 1 Mart 2026, son 31 Aralık 2026'da; 5 şubat 2024 ve 15 ağustos 2025.",
           T(("1 Mart 2026", "2026-03-01", "9"), ("31 Aralık 2026", "2026-12-31", "26"),
             ("5 şubat 2024", "2024-02-05", "45"), ("15 ağustos 2025", "2025-08-15", "61"))),
    basari("named-title-case", "typical", ["named"], "named", BASLIK_METIN, BASLIK_SONUC),
    basari("named-lower-case", "typical", ["month-name-case", "named"], "named", KUCUK_METIN, KUCUK_SONUC),
    basari("no-date", "typical", ["no-date"], "no-date", "Bugün hava güzel; 2026 yılı, 12.2026 ve 3/4 oranı.", BOS),
    # sınırlar
    basari("empty-text", "boundary", ["empty-text"], "empty-text", "", BOS),
    basari("year-range", "boundary", ["digit-adjacency", "year-range"], "year-range",
           "1.1.1000 ve 31.12.9999; 1.1.0999, 0999-01-01 ve 1.1.10000.",
           T(("1.1.1000", "1000-01-01", "0"), ("31.12.9999", "9999-12-31", "12"))),
    basari("leap-year", "boundary", ["leap-year"], "leap-year",
           "29.02.1900, 29.02.2000, 29.02.2024, 29.02.2023, 28.02.2023, 2100-02-29.",
           T(("29.02.2000", "2000-02-29", "12"), ("29.02.2024", "2024-02-29", "24"),
             ("28.02.2023", "2023-02-28", "48"))),
    basari("month-last-day", "boundary", ["month-last-day"], "month-last-day", ", ".join(AY_SONU), T(*AY_SONU_SATIR)),
    basari("month-day-overflow", "boundary", ["month-last-day"], "month-last-day",
           "31.04.2026, 31.06.2026, 31.09.2026, 31.11.2026, 29.02.2026, 32.01.2026, 2026-04-31", BOS),
    basari("month-range", "boundary", ["month-range"], "month-range",
           "1.0.2026, 1.13.2026, 0.1.2026, 2026-00-10, 2026-13-01, 2026-01-00, 00.01.2026, 1.1.2026, 1.12.2026",
           T(("1.1.2026", "2026-01-01", "79"), ("1.12.2026", "2026-12-01", "89"))),
    basari("day-month-width", "boundary", ["day-month-width"], "day-month-width",
           "2026-1-05, 2026-01-5, 5.1.2026, 05.01.2026, 5/1/2026, 005.01.2026, 5.001.2026, 1 Ocak 2026, 01 Ocak 2026",
           T(("5.1.2026", "2026-01-05", "22"), ("05.01.2026", "2026-01-05", "32"), ("5/1/2026", "2026-01-05", "44"),
             ("1 Ocak 2026", "2026-01-01", "79"), ("01 Ocak 2026", "2026-01-01", "92"))),
    # uçlar
    basari("digit-adjacency", "edge", ["digit-adjacency"], "digit-adjacency",
           "019.12.2026 19.12.20261 12026-12-19 2026-12-195 1.1.20262.2.2026 123 Ocak 2026 5 Ocak 20271 "
           "a19.12.2026b x2026-12-19y",
           T(("19.12.2026", "2026-12-19", "93"), ("2026-12-19", "2026-12-19", "106"))),
    basari("non-ascii-digit", "edge", ["non-ascii-digit"], "non-ascii-digit",
           "\u066319.12.2026 ve 2026-12-19\u0663 ve 19.12.\uff12\uff10\uff12\uff16",
           T(("19.12.2026", "2026-12-19", "1"), ("2026-12-19", "2026-12-19", "15"))),
    basari("scan-after-invalid", "edge", ["scan-after-invalid"], "scan-after-invalid",
           "2026-02-30.04.2026 ve 2026-13-01.12.2026",
           T(("30.04.2026", "2026-04-30", "8"), ("01.12.2026", "2026-12-01", "30"))),
    basari("no-overlap", "edge", ["no-overlap"], "no-overlap", "2026-02-28.04.2026 ve 2026-12-01.12.2026",
           T(("2026-02-28", "2026-02-28", "0"), ("2026-12-01", "2026-12-01", "22"))),
    basari("text-order-repeats", "edge", ["text-order-repeats"], "text-order-repeats",
           "5 Ocak 2027, 05/01/2027, 5.1.2027, 2027-01-05, 5 Ocak 2027",
           T(("5 Ocak 2027", "2027-01-05", "0"), ("05/01/2027", "2027-01-05", "13"), ("5.1.2027", "2027-01-05", "25"),
             ("2027-01-05", "2027-01-05", "35"), ("5 Ocak 2027", "2027-01-05", "47"))),
    basari("us-order", "edge", ["us-order"], "us-order", "12/31/2026 ve 02/13/2026; 13/02/2026",
           T(("13/02/2026", "2026-02-13", "26"))),
    basari("month-name-case", "edge", ["month-name-case"], "month-name-case",
           "5 ŞUBAT 2024, 5 OCAK 2024, 5 ocAk 2024, 5 şUBAT 2024, 5 Şubat 2024, 5 şubat 2024",
           T(("5 Şubat 2024", "2024-02-05", "54"), ("5 şubat 2024", "2024-02-05", "68"))),
    basari("month-name-forms", "edge", ["month-name-forms"], "month-name-forms",
           "5 Ocak'ta 2027, 5 Ocakta 2027, 5 Subat 2024, 5 mayis 2026, 5 Agustos 2026, 5 Oca 2027, 5 Eylul 2026, "
           "5 Ock. 2027", BOS),
    basari("named-spacing", "edge", ["named-spacing"], "named-spacing",
           "5  Ocak 2027, 5\tOcak 2027, 5\u00a0Ocak 2027, 5Ocak 2027", BOS),
    basari("mixed-separators", "edge", ["mixed-separators"], "mixed-separators",
           "19.12/2026, 19/12.2026, 19-12-2026, 2026.12.19, 2026/12/19, 2026-12.19, 2026-12/19", BOS),
    basari("code-point-positions", "edge", ["code-point-positions"], "code-point-positions",
           "\U0001F600\U0001F1F9\U0001F1F7 e\u0301 1.1.2026 ve 2026-01-02",
           T(("1.1.2026", "2026-01-01", "7"), ("2026-01-02", "2026-01-02", "19"))),
    # sözleşmedeki geçersizler ve şema
    gecersiz("text-array", {"text": []}),
    gecersiz("text-missing", {}),
    gecersiz("text-number", {"text": 5}),
    gecersiz("text-null", {"text": None}),
    gecersiz("text-bool", {"text": False}),
    gecersiz("text-object", {"text": {"a": "1.1.2026"}}),
    gecersiz("extra-field", {"text": "1.1.2026", "locale": "tr"}),
]
