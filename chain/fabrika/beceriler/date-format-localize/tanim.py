AD = "date-format-localize"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Write an ISO date (YYYY-MM-DD, proleptic Gregorian, years 0001-9999) in Turkish, US English, German or "
            "French in a long, medium or short style, using fixed patterns and month and weekday names taken from "
            "Unicode CLDR.")
GOVDE = (
    "ISO tarihini seçilen dilde ve uzunlukta yazar. Kaynak: Unicode CLDR'nin tr, en (ABD), de, fr tarih "
    "biçimlerinden alınıp burada sabitlenen kalıplar; özgün uygulama (CLDR sürümüne bağlı değildir).\n\n"
    "Girdi: `date` (`YYYY-MM-DD`), `language` (`tr`, `en`, `de`, `fr`), `style` (`long`, `medium`, `short`); "
    "üçü zorunlu, başka alan yok. Tarih proleptik Gregoryen, yıl 0001–9999, geçerli gün (artık yıl: 4'e bölünen, "
    "100'e bölünüp 400'e bölünmeyen hariç).\n\n"
    "Kalıplar (G gün dolgusuz, GG iki basamak, A ay sayısı dolgusuz, AA iki basamak, YYYY dört basamak, YY son iki "
    "basamak, `Ay` ay adı, `Ky` kısa ay adı, `Hg` haftanın günü):\n"
    "- tr: long `G Ay YYYY Hg`; medium `G Ky YYYY`; short `GG.AA.YYYY`. Aylar Ocak Şubat Mart Nisan Mayıs Haziran "
    "Temmuz Ağustos Eylül Ekim Kasım Aralık; kısa Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara; günler "
    "(pazartesiden) Pazartesi Salı Çarşamba Perşembe Cuma Cumartesi Pazar.\n"
    "- en: long `Hg, Ay G, YYYY`; medium `Ky G, YYYY`; short `A/G/YYYY`. Aylar January … December; kısa Jan Feb "
    "Mar Apr May Jun Jul Aug Sep Oct Nov Dec; günler Monday … Sunday.\n"
    "- de: long `Hg, G. Ay YYYY`; medium `GG.AA.YYYY`; short `GG.AA.YY`. Aylar Januar Februar März April Mai Juni "
    "Juli August September Oktober November Dezember; günler Montag Dienstag Mittwoch Donnerstag Freitag Samstag "
    "Sonntag.\n"
    "- fr: long `Hg G Ay YYYY`; medium `G Ky YYYY`; short `GG/AA/YYYY`. Aylar janvier février mars avril mai juin "
    "juillet août septembre octobre novembre décembre; kısa janv. févr. mars avr. mai juin juil. août sept. oct. "
    "nov. déc.; günler lundi mardi mercredi jeudi vendredi samedi dimanche.\n"
    "- Çıktı: `{\"text\": metin}`.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Aynı girdi her işletim "
    "sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["date", "language", "style"],
    "description": "ISO tarih (YYYY-MM-DD; yıl 0001–9999 ve gün geçerliliği paket katmanında denetlenir), dil ve "
                   "uzunluk.",
    "properties": {
        "date": {"type": "string", "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"},
        "language": {"enum": ["tr", "en", "de", "fr"]},
        "style": {"enum": ["long", "medium", "short"]},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text"],
    "description": "Biçimlenmiş tarih metni.",
    "properties": {"text": {"type": "string", "minLength": 1}},
}
BOLUMLER = ["lang-de", "lang-en", "lang-fr", "lang-tr", "style-long", "style-medium", "style-short"]
SINIRLAR = ["day-range", "padding", "year-range"]
UCLAR = ["fr-short-month-dots", "leap-day", "month-names", "short-year", "strict-format", "weekday-names"]
KAPSAM = {
    "lang-tr": "Türkçe üç uzunluk (sözleşme örneği 19 Aralık 2026 Cumartesi dahil).",
    "lang-en": "ABD İngilizcesi üç uzunluk: ay/gün/yıl sırası, virgüller.",
    "lang-de": "Almanca üç uzunluk: `G.` noktalı gün, sayısal medium ve iki basamaklı yıllı short.",
    "lang-fr": "Fransızca üç uzunluk: küçük harf ay ve gün adları, `/` ayraçlı short.",
    "style-long": "Long: tam ay adı ve haftanın günü, dört dilde.",
    "style-medium": "Medium: tr/en/fr kısa ay adı, de sayısal `GG.AA.YYYY`.",
    "style-short": "Short: sayısal; tr `GG.AA.YYYY`, en `A/G/YYYY`, de `GG.AA.YY`, fr `GG/AA/YYYY`.",
    "padding": "Tek basamaklı gün ve ay: G/A dolgusuz, GG/AA sıfır dolgulu (2024-03-05, 2024-11-05, 2024-03-25).",
    "year-range": "0001-01-01 ve 9999-12-31 geçerli, YYYY dört basamak (`0001`); 0000 INVALID_INPUT, 10000 "
                  "biçim dışı.",
    "day-range": "Ay sonu: 31, 30 ve şubat 28/29 geçerli; 2026-02-30, 2026-04-31, 2026-13-01, 2026-00-10, "
                 "2026-01-00 INVALID_INPUT.",
    "leap-day": "29 Şubat: 2000 ve 2024 geçerli; 2023 ve 1900 INVALID_INPUT.",
    "short-year": "YY son iki basamak: 0001 → 01, 2000 → 00, 9999 → 99, 2026 → 26.",
    "weekday-names": "Haftanın yedi günü her dilin long biçiminde (proleptik Gregoryen hafta günü, 0001-01-01 "
                     "pazartesi).",
    "month-names": "On iki ayın tam adı dört dilde, kısa adı tr/en/fr'de.",
    "fr-short-month-dots": "Fransızca kısa ay adları noktalı (`janv.`, `févr.`, `juil.`, `sept.`, `déc.`) ya da "
                           "noktasız (`mars`, `mai`, `juin`, `août`) olduğu gibi yazılır.",
    "strict-format": "`YYYY-MM-DD` dışı biçim (`2026-1-05`, eğik çizgi, saat eki, boşluk, tam genişlik rakam), "
                     "büyük harf ya da bilinmeyen dil/uzunluk, eksik ve fazla alan INVALID_INPUT.",
}
ORNEK_GECERLI = "ornek-tr-long"
ORNEK_GECERSIZ = "feb-30"
OGRETI = ("Tarih önce geçerlilik için denetlenir (yıl 0001–9999, ay 01–12, gün ayın uzunluğu içinde, Gregoryen "
          "artık yıl). Haftanın günü proleptik Gregoryen takvimle bulunur. Sonra seçilen dilin ve uzunluğun sabit "
          "kalıbı doldurulur: dolgusuz gün ve ay için baştaki sıfır atılır, dolgulu için iki basamak yazılır, yıl "
          "her zaman dört basamak (short de'de son iki basamak).")
KAYNAK = ("Kalıp ve adlar sözleşmede sabitlenmiş CLDR (tr, en-US, de, fr) biçimleri. Hafta günleri elle, bilinen "
          "çapalardan sayılarak bulundu: 2024-01-01 pazartesi, 2025-01-01 çarşamba, 2000-01-01 cumartesi, "
          "2026-12-19 cumartesi (sözleşme), 0001-01-01 pazartesi, 9999-12-31 cuma; ay başları ay uzunlukları "
          "eklenerek. Beklenen metinler beceri koşusundan önce kalıplara elle yerleştirildi; yalnız denetim için "
          "ayrı, küçük bir karşı betikle karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı. Hafta günü: 2024-01-01 pazartesi → 2024-02-01 perşembe (+31) → 2024-03-01 cuma (+29) → 2024-03-05
salı, 2024-03-25 pazartesi; 2024-11-05: yılın 310. günü, 309 = 44·7 + 1 → salı; 2024-02-29 perşembe.
2025-01-01 çarşamba; ay başları (ay uzunlukları eklenerek) şubat cumartesi, mart cumartesi, nisan salı, mayıs
perşembe, haziran pazar, temmuz salı, ağustos cuma, eylül pazartesi, ekim çarşamba, kasım cumartesi; her ayın 15'i
1'iyle aynı gündür (14 = 2·7). 2000-01-01 cumartesi → 2000-02-01 salı → 2000-02-29 salı. 0001-01-01 pazartesi,
9999-12-31 cuma, 2026-12-19 cumartesi (sözleşme).

Varsayımlar ve notlar (sözleşmeden doğrudan okunan):
- `Hg` ve ay adları listede yazıldığı harfle yazılır (tr ve en büyük, fr küçük harf); sözleşme örneği
  `19 Aralık 2026 Cumartesi`.
- fr long günü dolgusuz sayıyla yazar (`1 janvier`, `1er` değil): sözleşme `G` der.
- YYYY yıl 0001'de de dört basamaktır (`0001`), YY son iki basamaktır (`01`).

## grid-2026-12-19
Sözleşme örnekleri: tr long `19 Aralık 2026 Cumartesi`, en long `Saturday, December 19, 2026`, de long
`Samstag, 19. Dezember 2026`, fr medium `19 déc. 2026`, en short `12/19/2026`, de short `19.12.26`.
Kalan altısı: tr medium `19 Ara 2026`, tr short `19.12.2026`, en medium `Dec 19, 2026`, de medium `19.12.2026`,
fr long `samedi 19 décembre 2026`, fr short `19/12/2026`.

## padding
2024-03-05 salı: tr `5 Mart 2024 Salı`, `5 Mar 2024`, `05.03.2024`; en `Tuesday, March 5, 2024`, `Mar 5, 2024`,
`3/5/2024`; de `Dienstag, 5. März 2024`, `05.03.2024`, `05.03.24`; fr `mardi 5 mars 2024`, `5 mars 2024`,
`05/03/2024`.
2024-11-05 (yalnız gün dolgulu): tr short `05.11.2024`, en short `11/5/2024`, de medium `05.11.2024`, de short
`05.11.24`, fr short `05/11/2024`.
2024-03-25 (yalnız ay dolgulu): tr short `25.03.2024`, en short `3/25/2024`, de short `25.03.24`, fr short
`25/03/2024`.

## year-range
0001-01-01 pazartesi: tr `1 Ocak 0001 Pazartesi`, `1 Oca 0001`, `01.01.0001`; en `Monday, January 1, 0001`,
`Jan 1, 0001`, `1/1/0001`; de `Montag, 1. Januar 0001`, `01.01.0001`, `01.01.01`; fr `lundi 1 janvier 0001`,
`1 janv. 0001`, `01/01/0001`.
9999-12-31 cuma: tr long `31 Aralık 9999 Cuma`, en short `12/31/9999`, de short `31.12.99`.
0000-01-01 → INVALID_INPUT (yıl aralığı); 10000-01-01 → biçim dışı.

## day-range
Ay sonları 2025: 2025-04-30 çarşamba (nisan 1 salı + 29) → en long `Wednesday, April 30, 2025`; 2025-01-31 cuma
(1 çarşamba + 30) → tr short `31.01.2025`; 2025-02-28 cuma (1 cumartesi + 27) → de long `Freitag, 28. Februar
2025`. 2026-02-30, 2026-04-31, 2026-13-01, 2026-00-10, 2026-01-00 → INVALID_INPUT.

## leap-day
2000-02-29 salı: tr long `29 Şubat 2000 Salı`, de short `29.02.00`. 2024-02-29 perşembe: en long
`Thursday, February 29, 2024`. 2023-02-29 ve 1900-02-29 → INVALID_INPUT (1900 400'e bölünmez).

## month-names
Her ayın 15'i, 2025 (hafta günleri yukarıda). Dört dilde long, tr/en/fr'de medium:
- 02-15 cumartesi: `15 Şubat 2025 Cumartesi`, `15 Şub 2025`; `Saturday, February 15, 2025`, `Feb 15, 2025`;
  `Samstag, 15. Februar 2025`; `samedi 15 février 2025`, `15 févr. 2025`.
- 04-15 salı: `15 Nisan 2025 Salı`, `15 Nis 2025`; `Tuesday, April 15, 2025`, `Apr 15, 2025`;
  `Dienstag, 15. April 2025`; `mardi 15 avril 2025`, `15 avr. 2025`.
- 05-15 perşembe: `15 Mayıs 2025 Perşembe`, `15 May 2025`; `Thursday, May 15, 2025`, `May 15, 2025`;
  `Donnerstag, 15. Mai 2025`; `jeudi 15 mai 2025`, `15 mai 2025`.
- 06-15 pazar: `15 Haziran 2025 Pazar`, `15 Haz 2025`; `Sunday, June 15, 2025`, `Jun 15, 2025`;
  `Sonntag, 15. Juni 2025`; `dimanche 15 juin 2025`, `15 juin 2025`.
- 07-15 salı: `15 Temmuz 2025 Salı`, `15 Tem 2025`; `Tuesday, July 15, 2025`, `Jul 15, 2025`;
  `Dienstag, 15. Juli 2025`; `mardi 15 juillet 2025`, `15 juil. 2025`.
- 08-15 cuma: `15 Ağustos 2025 Cuma`, `15 Ağu 2025`; `Friday, August 15, 2025`, `Aug 15, 2025`;
  `Freitag, 15. August 2025`; `vendredi 15 août 2025`, `15 août 2025`.
- 09-15 pazartesi: `15 Eylül 2025 Pazartesi`, `15 Eyl 2025`; `Monday, September 15, 2025`, `Sep 15, 2025`;
  `Montag, 15. September 2025`; `lundi 15 septembre 2025`, `15 sept. 2025`.
- 10-15 çarşamba: `15 Ekim 2025 Çarşamba`, `15 Eki 2025`; `Wednesday, October 15, 2025`, `Oct 15, 2025`;
  `Mittwoch, 15. Oktober 2025`; `mercredi 15 octobre 2025`, `15 oct. 2025`.
- 11-15 cumartesi: `15 Kasım 2025 Cumartesi`, `15 Kas 2025`; `Saturday, November 15, 2025`, `Nov 15, 2025`;
  `Samstag, 15. November 2025`; `samedi 15 novembre 2025`, `15 nov. 2025`.
Ocak, mart ve aralık adları year-range, padding ve grid-2026-12-19 bölümlerinde.
"""


def basari(kimlik, case, covers, oracle, tarih, dil, uzunluk, metin):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle,
            "input": {"date": tarih, "language": dil, "style": uzunluk}, "expected": {"text": metin}}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


def D(tarih, dil="tr", uzunluk="long"):
    return {"date": tarih, "language": dil, "style": uzunluk}


DIL = {"tr": "lang-tr", "en": "lang-en", "de": "lang-de", "fr": "lang-fr"}
UZ = {"long": "style-long", "medium": "style-medium", "short": "style-short"}


def izgara(onek, case, ek, oracle, tarih, satirlar):
    """Bir tarihin (dil, uzunluk) → elle yazılmış metin listesi; covers dil + uzunluk + ek kimlikler (de short
    iki basamaklı yılı, long haftanın gününü de kapsar)."""
    return [basari(f"{onek}-{dil}-{uzunluk}", case,
                   sorted({DIL[dil], UZ[uzunluk], *ek} | ({"short-year"} if (dil, uzunluk) == ("de", "short") else set())
                          | ({"weekday-names"} if uzunluk == "long" else set())),
                   oracle, tarih, dil, uzunluk, metin) for dil, uzunluk, metin in satirlar]


GRID_2026 = [
    ("tr", "long", "19 Aralık 2026 Cumartesi"),
    ("tr", "medium", "19 Ara 2026"),
    ("tr", "short", "19.12.2026"),
    ("en", "long", "Saturday, December 19, 2026"),
    ("en", "medium", "Dec 19, 2026"),
    ("en", "short", "12/19/2026"),
    ("de", "long", "Samstag, 19. Dezember 2026"),
    ("de", "medium", "19.12.2026"),
    ("de", "short", "19.12.26"),
    ("fr", "long", "samedi 19 décembre 2026"),
    ("fr", "medium", "19 déc. 2026"),
    ("fr", "short", "19/12/2026"),
]
GRID_PAD = [
    ("tr", "long", "5 Mart 2024 Salı"),
    ("tr", "medium", "5 Mar 2024"),
    ("tr", "short", "05.03.2024"),
    ("en", "long", "Tuesday, March 5, 2024"),
    ("en", "medium", "Mar 5, 2024"),
    ("en", "short", "3/5/2024"),
    ("de", "long", "Dienstag, 5. März 2024"),
    ("de", "medium", "05.03.2024"),
    ("de", "short", "05.03.24"),
    ("fr", "long", "mardi 5 mars 2024"),
    ("fr", "medium", "5 mars 2024"),
    ("fr", "short", "05/03/2024"),
]
GRID_0001 = [
    ("tr", "long", "1 Ocak 0001 Pazartesi"),
    ("tr", "medium", "1 Oca 0001"),
    ("tr", "short", "01.01.0001"),
    ("en", "long", "Monday, January 1, 0001"),
    ("en", "medium", "Jan 1, 0001"),
    ("en", "short", "1/1/0001"),
    ("de", "long", "Montag, 1. Januar 0001"),
    ("de", "medium", "01.01.0001"),
    ("de", "short", "01.01.01"),
    ("fr", "long", "lundi 1 janvier 0001"),
    ("fr", "medium", "1 janv. 0001"),
    ("fr", "short", "01/01/0001"),
]
AYLAR_2025 = {
    "02": [("tr", "long", "15 Şubat 2025 Cumartesi"), ("tr", "medium", "15 Şub 2025"),
           ("en", "long", "Saturday, February 15, 2025"), ("en", "medium", "Feb 15, 2025"),
           ("de", "long", "Samstag, 15. Februar 2025"),
           ("fr", "long", "samedi 15 février 2025"), ("fr", "medium", "15 févr. 2025")],
    "04": [("tr", "long", "15 Nisan 2025 Salı"), ("tr", "medium", "15 Nis 2025"),
           ("en", "long", "Tuesday, April 15, 2025"), ("en", "medium", "Apr 15, 2025"),
           ("de", "long", "Dienstag, 15. April 2025"),
           ("fr", "long", "mardi 15 avril 2025"), ("fr", "medium", "15 avr. 2025")],
    "05": [("tr", "long", "15 Mayıs 2025 Perşembe"), ("tr", "medium", "15 May 2025"),
           ("en", "long", "Thursday, May 15, 2025"), ("en", "medium", "May 15, 2025"),
           ("de", "long", "Donnerstag, 15. Mai 2025"),
           ("fr", "long", "jeudi 15 mai 2025"), ("fr", "medium", "15 mai 2025")],
    "06": [("tr", "long", "15 Haziran 2025 Pazar"), ("tr", "medium", "15 Haz 2025"),
           ("en", "long", "Sunday, June 15, 2025"), ("en", "medium", "Jun 15, 2025"),
           ("de", "long", "Sonntag, 15. Juni 2025"),
           ("fr", "long", "dimanche 15 juin 2025"), ("fr", "medium", "15 juin 2025")],
    "07": [("tr", "long", "15 Temmuz 2025 Salı"), ("tr", "medium", "15 Tem 2025"),
           ("en", "long", "Tuesday, July 15, 2025"), ("en", "medium", "Jul 15, 2025"),
           ("de", "long", "Dienstag, 15. Juli 2025"),
           ("fr", "long", "mardi 15 juillet 2025"), ("fr", "medium", "15 juil. 2025")],
    "08": [("tr", "long", "15 Ağustos 2025 Cuma"), ("tr", "medium", "15 Ağu 2025"),
           ("en", "long", "Friday, August 15, 2025"), ("en", "medium", "Aug 15, 2025"),
           ("de", "long", "Freitag, 15. August 2025"),
           ("fr", "long", "vendredi 15 août 2025"), ("fr", "medium", "15 août 2025")],
    "09": [("tr", "long", "15 Eylül 2025 Pazartesi"), ("tr", "medium", "15 Eyl 2025"),
           ("en", "long", "Monday, September 15, 2025"), ("en", "medium", "Sep 15, 2025"),
           ("de", "long", "Montag, 15. September 2025"),
           ("fr", "long", "lundi 15 septembre 2025"), ("fr", "medium", "15 sept. 2025")],
    "10": [("tr", "long", "15 Ekim 2025 Çarşamba"), ("tr", "medium", "15 Eki 2025"),
           ("en", "long", "Wednesday, October 15, 2025"), ("en", "medium", "Oct 15, 2025"),
           ("de", "long", "Mittwoch, 15. Oktober 2025"),
           ("fr", "long", "mercredi 15 octobre 2025"), ("fr", "medium", "15 oct. 2025")],
    "11": [("tr", "long", "15 Kasım 2025 Cumartesi"), ("tr", "medium", "15 Kas 2025"),
           ("en", "long", "Saturday, November 15, 2025"), ("en", "medium", "Nov 15, 2025"),
           ("de", "long", "Samstag, 15. November 2025"),
           ("fr", "long", "samedi 15 novembre 2025"), ("fr", "medium", "15 nov. 2025")],
}
def ay_vektorleri():
    sonuc = []
    for ay, satirlar in AYLAR_2025.items():
        for dil, uzunluk, metin in satirlar:
            ek = {"month-names"}
            if uzunluk == "long":
                ek.add("weekday-names")
            if dil == "fr" and uzunluk == "medium":
                ek.add("fr-short-month-dots")
            sonuc.append(basari(f"m{ay}-{dil}-{uzunluk}", "edge", sorted({DIL[dil], UZ[uzunluk], *ek}),
                                "month-names", f"2025-{ay}-15", dil, uzunluk, metin))
    return sonuc


VEKTORLER = (
    izgara("ornek", "typical", ["strict-format"], "grid-2026-12-19", "2026-12-19", GRID_2026[:1])
    + izgara("g2026", "typical", [], "grid-2026-12-19", "2026-12-19", GRID_2026[1:])
    + izgara("pad", "boundary", ["padding"], "padding", "2024-03-05", GRID_PAD)
    + izgara("y0001", "boundary", ["year-range"], "year-range", "0001-01-01", GRID_0001)
    + [
        basari("nov05-tr-short", "boundary", ["lang-tr", "padding", "style-short"], "padding", "2024-11-05", "tr",
               "short", "05.11.2024"),
        basari("nov05-en-short", "boundary", ["lang-en", "padding", "style-short"], "padding", "2024-11-05", "en",
               "short", "11/5/2024"),
        basari("nov05-de-medium", "boundary", ["lang-de", "padding", "style-medium"], "padding", "2024-11-05", "de",
               "medium", "05.11.2024"),
        basari("nov05-de-short", "boundary", ["lang-de", "padding", "short-year", "style-short"], "padding",
               "2024-11-05", "de", "short", "05.11.24"),
        basari("nov05-fr-short", "boundary", ["lang-fr", "padding", "style-short"], "padding", "2024-11-05", "fr",
               "short", "05/11/2024"),
        basari("mar25-tr-short", "boundary", ["lang-tr", "padding", "style-short"], "padding", "2024-03-25", "tr",
               "short", "25.03.2024"),
        basari("mar25-en-short", "boundary", ["lang-en", "padding", "style-short"], "padding", "2024-03-25", "en",
               "short", "3/25/2024"),
        basari("mar25-de-short", "boundary", ["lang-de", "padding", "style-short"], "padding", "2024-03-25", "de",
               "short", "25.03.24"),
        basari("mar25-fr-short", "boundary", ["lang-fr", "padding", "style-short"], "padding", "2024-03-25", "fr",
               "short", "25/03/2024"),
        basari("y9999-tr-long", "boundary", ["lang-tr", "style-long", "weekday-names", "year-range"], "year-range",
               "9999-12-31", "tr", "long", "31 Aralık 9999 Cuma"),
        basari("y9999-en-short", "boundary", ["lang-en", "style-short", "year-range"], "year-range", "9999-12-31",
               "en", "short", "12/31/9999"),
        basari("y9999-de-short", "boundary", ["lang-de", "short-year", "style-short", "year-range"], "year-range",
               "9999-12-31", "de", "short", "31.12.99"),
        basari("apr30-en-long", "boundary", ["day-range", "lang-en", "style-long", "weekday-names"], "day-range",
               "2025-04-30", "en", "long", "Wednesday, April 30, 2025"),
        basari("jan31-tr-short", "boundary", ["day-range", "lang-tr", "style-short"], "day-range", "2025-01-31",
               "tr", "short", "31.01.2025"),
        basari("feb28-de-long", "boundary", ["day-range", "lang-de", "style-long", "weekday-names"], "day-range",
               "2025-02-28", "de", "long", "Freitag, 28. Februar 2025"),
        basari("leap2000-tr-long", "edge", ["lang-tr", "leap-day", "style-long", "weekday-names"], "leap-day",
               "2000-02-29", "tr", "long", "29 Şubat 2000 Salı"),
        basari("leap2000-de-short", "edge", ["lang-de", "leap-day", "short-year", "style-short"], "leap-day",
               "2000-02-29", "de", "short", "29.02.00"),
        basari("leap2024-en-long", "edge", ["lang-en", "leap-day", "style-long", "weekday-names"], "leap-day",
               "2024-02-29", "en", "long", "Thursday, February 29, 2024"),
    ]
    + ay_vektorleri()
    + [
        # sözleşmedeki geçersizler
        gecersiz("feb-30", D("2026-02-30"), ["day-range"]),
        gecersiz("unpadded-month", D("2026-1-05"), ["strict-format"]),
        gecersiz("language-es", D("2026-12-19", "es"), ["strict-format"]),
        gecersiz("style-full", D("2026-12-19", "tr", "full"), ["strict-format"]),
        # gün, ay, yıl aralığı
        gecersiz("apr-31", D("2026-04-31"), ["day-range"]),
        gecersiz("month-13", D("2026-13-01"), ["day-range"]),
        gecersiz("month-00", D("2026-00-10"), ["day-range"]),
        gecersiz("day-00", D("2026-01-00"), ["day-range"]),
        gecersiz("feb-29-2023", D("2023-02-29", "en"), ["leap-day"]),
        gecersiz("feb-29-1900", D("1900-02-29", "de"), ["leap-day"]),
        gecersiz("year-0000", D("0000-01-01", "fr"), ["year-range"]),
        gecersiz("year-10000", D("10000-01-01"), ["year-range"]),
        # biçim ve şema
        gecersiz("slash-separators", D("2026/12/19"), ["strict-format"]),
        gecersiz("with-time", D("2026-12-19T00:00"), ["strict-format"]),
        gecersiz("leading-space", D(" 2026-12-19"), ["strict-format"]),
        gecersiz("trailing-newline", D("2026-12-19\n"), ["strict-format"]),
        gecersiz("fullwidth-digits", D("\uff12\uff10\uff12\uff16-12-19"), ["strict-format"]),
        gecersiz("date-number", {"date": 20261219, "language": "tr", "style": "long"}, ["strict-format"]),
        gecersiz("language-upper", D("2026-12-19", "TR"), ["strict-format"]),
        gecersiz("style-upper", D("2026-12-19", "tr", "LONG"), ["strict-format"]),
        gecersiz("date-missing", {"language": "tr", "style": "long"}),
        gecersiz("language-missing", {"date": "2026-12-19", "style": "long"}),
        gecersiz("style-missing", {"date": "2026-12-19", "language": "tr"}),
        gecersiz("extra-field", {"date": "2026-12-19", "language": "tr", "style": "long", "tz": "UTC"}),
    ]
)
