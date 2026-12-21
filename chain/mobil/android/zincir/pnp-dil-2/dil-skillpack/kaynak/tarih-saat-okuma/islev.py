# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 30): "Tarih ve saat okuma: metindeki tarihi ve saati tek bir biçimde verir."
# KURAL: tanınan tarih kalıpları
#   tr: "19 Aralık 2026", "19.12.2026", "19/12/2026" (gün.ay.yıl), "2026-12-19";
#   en: "December 19, 2026", "19 December 2026", "12/19/2026" (ay/gün/yıl), "2026-12-19".
#   Saat: "14:30" (iki dil), "2:30 pm" / "2:30 PM" (en), "14.30" (yalnız tr, saat bağlamında).
#   Çıktı tarih "YYYY-MM-DD", saat "HH:MM". Takvim: Gregoryen (artık yıl: 4'e bölünür, 100'e
#   bölünmez ya da 400'e bölünür).
# SEÇİM (benim):
#   - Metin o dilin küçük harf kuralıyla küçültülür (ay adları büyük-küçük harf duyarsız).
#   - Sayılar rakam dizisinin parçası olmamalı: kalıbın önünde ve ardında rakam (ya da kalıbın
#     kendi ayracı + rakam) varsa kalıp sayılmaz.
#   - "14.30" yalnız şu iki durumda saattir: hemen önünde (boşlukla) "saat" sözcüğü varsa, ya da
#     tanınan bir tarihin hemen ardından (arada yalnız boşluk ya da tek virgül) geliyorsa.
#     Başka yerde "14.30" ondalık sayı olabilir: saat sayılmaz.
#   - Önce tarihler bulunur, sonra tarihlerin dışında kalan metinde saatler; en'de önce am/pm'li
#     saatler. 12 saatli biçimde saat 1-12 olmalı (12 am = 00, 12 pm = 12).
#   - Bulunan tarihlerden biri geçersizse (31 Şubat, 13. ay) bilmiyorum (gecersiz-tarih); saat
#     kalıplarından biri geçersizse (25:00, 13:30 pm) bilmiyorum (gecersiz-saat).
#   - Birden çok tarih ya da saat varsa metindeki ilki verilir, sayıları bildirilir.
#   - Ne tarih ne saat bulunursa bilmiyorum (kalip-yok).

TR_AYLAR = ["ocak", "şubat", "mart", "nisan", "mayıs", "haziran", "temmuz", "ağustos",
            "eylül", "ekim", "kasım", "aralık"]
EN_AYLAR = ["january", "february", "march", "april", "may", "june", "july", "august",
            "september", "october", "november", "december"]

ISO = re.compile(r"(?<![\d-])(\d{4})-(\d{2})-(\d{2})(?!\d|-\d)")
TR_AD = re.compile(r"(?<!\d)(\d{1,2})\s+(" + "|".join(TR_AYLAR) + r")\s+(\d{4})(?!\d)")
TR_NOKTA = re.compile(r"(?<![\d.])(\d{1,2})\.(\d{1,2})\.(\d{4})(?!\d|\.\d)")
EGIK = re.compile(r"(?<![\d/])(\d{1,2})/(\d{1,2})/(\d{4})(?!\d|/\d)")
EN_AY_GUN = re.compile(r"(?<![a-z])(" + "|".join(EN_AYLAR) + r")\s+(\d{1,2})(?:,\s*|\s+)(\d{4})(?!\d)")
EN_GUN_AY = re.compile(r"(?<!\d)(\d{1,2})\s+(" + "|".join(EN_AYLAR) + r")\s+(\d{4})(?!\d)")
SAAT_IKI = re.compile(r"(?<![\d:.,/])(\d{1,2}):(\d{2})(?!\d|[:.,/]\d)")
SAAT_AMPM = re.compile(r"(?<![\d:.,/])(\d{1,2}):(\d{2})\s?(am|pm)(?![a-z])")
SAAT_NOKTA = re.compile(r"(?<![\d:.,/])(\d{1,2})\.(\d{2})(?!\d|[:.,/]\d)")


def kucult(s, dil):
    if dil == "tr":
        s = s.replace("I", "ı").replace("İ", "i")
    return s.lower()


def ay_gunu(yil, ay):
    if ay == 2:
        artik = yil % 4 == 0 and (yil % 100 != 0 or yil % 400 == 0)
        return 29 if artik else 28
    return 30 if ay in (4, 6, 9, 11) else 31


def tarihler(m, dil):
    """(başlangıç, bitiş, yıl, ay, gün) listesi."""
    bulunan = []
    for r in ISO.finditer(m):
        bulunan.append((r.start(), r.end(), int(r[1]), int(r[2]), int(r[3])))
    if dil == "tr":
        for r in TR_AD.finditer(m):
            bulunan.append((r.start(), r.end(), int(r[3]), TR_AYLAR.index(r[2]) + 1, int(r[1])))
        for r in TR_NOKTA.finditer(m):
            bulunan.append((r.start(), r.end(), int(r[3]), int(r[2]), int(r[1])))
        for r in EGIK.finditer(m):
            bulunan.append((r.start(), r.end(), int(r[3]), int(r[2]), int(r[1])))
    else:
        for r in EN_AY_GUN.finditer(m):
            bulunan.append((r.start(), r.end(), int(r[3]), EN_AYLAR.index(r[1]) + 1, int(r[2])))
        for r in EN_GUN_AY.finditer(m):
            bulunan.append((r.start(), r.end(), int(r[3]), EN_AYLAR.index(r[2]) + 1, int(r[1])))
        for r in EGIK.finditer(m):
            bulunan.append((r.start(), r.end(), int(r[3]), int(r[1]), int(r[2])))
    bulunan.sort()
    secilen, son = [], -1
    for t in bulunan:                       # örtüşenlerden önce başlayan kalır
        if t[0] >= son:
            secilen.append(t)
            son = t[1]
    return secilen


def ort(m, bas, bit):
    return m[:bas] + " " * (bit - bas) + m[bit:]


def islev_cagri(girdi):
    dil = girdi["dil"]
    m = kucult(girdi["metin"], dil)
    tlist = tarihler(m, dil)
    for _, _, y, a, g in tlist:
        if not (1 <= y and 1 <= a <= 12 and 1 <= g <= ay_gunu(y, a)):
            return {"durum": "bilmiyorum", "neden": "gecersiz-tarih"}
    tarih_bitisleri = {t[1] for t in tlist}
    ortulu = m
    for bas, bit, *_ in tlist:
        ortulu = ort(ortulu, bas, bit)
    saatler = []                            # (başlangıç, saat, dakika) ya da None (geçersiz)
    if dil == "en":
        for r in SAAT_AMPM.finditer(ortulu):
            s, d = int(r[1]), int(r[2])
            if not (1 <= s <= 12 and d <= 59):
                return {"durum": "bilmiyorum", "neden": "gecersiz-saat"}
            s = s % 12 + (12 if r[3] == "pm" else 0)
            saatler.append((r.start(), s, d))
            ortulu = ort(ortulu, r.start(), r.end())
    for r in SAAT_IKI.finditer(ortulu):
        saatler.append((r.start(), int(r[1]), int(r[2])))
    if dil == "tr":
        for r in SAAT_NOKTA.finditer(ortulu):
            once = m[:r.start()]
            yalin = once.rstrip()
            sozcuk_saat = (yalin.endswith("saat") and len(yalin) < len(once)
                           and (len(yalin) == 4 or not yalin[-5].isalpha()))
            arada = once.rstrip()
            if arada.endswith(","):
                arada = arada[:-1].rstrip()
            tarih_ardi = len(arada) in tarih_bitisleri
            if sozcuk_saat or tarih_ardi:
                saatler.append((r.start(), int(r[1]), int(r[2])))
    for _, s, d in saatler:
        if not (s <= 23 and d <= 59):
            return {"durum": "bilmiyorum", "neden": "gecersiz-saat"}
    saatler.sort()
    if not tlist and not saatler:
        return {"durum": "bilmiyorum", "neden": "kalip-yok"}
    sonuc = {"durum": "kesin", "tarih_sayisi": len(tlist), "saat_sayisi": len(saatler)}
    if tlist:
        _, _, y, a, g = tlist[0]
        sonuc["tarih"] = "%04d-%02d-%02d" % (y, a, g)
    if saatler:
        sonuc["saat"] = "%02d:%02d" % (saatler[0][1], saatler[0][2])
    return sonuc
