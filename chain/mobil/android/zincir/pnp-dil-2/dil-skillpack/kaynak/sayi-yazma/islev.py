# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 29): "Sayı yazma: rakamı yazıya çevirir."
# KURAL: sayı üçerli gruplara ayrılır (milyar, milyon, bin, birler); sıfır olan grup yazılmaz.
#   Grup = [yüzler] [onlar] [birler].
#   tr: "yüz" önüne "bir" konmaz (100 = "yüz", 200 = "iki yüz"); "bin" önüne "bir" konmaz
#       (1000 = "bin", 1200 = "bin iki yüz"); milyon ve milyar önüne "bir" konur ("bir milyon").
#       Sözcükler boşlukla ayrılır. 0 = "sıfır".
#   en: "one hundred twenty-three" biçimi; "and" yok; 21-99 arası onlar ve birler tireyle
#       ("twenty-three"). 0 = "zero".
# SEÇİM (benim): aralık 0 .. 999.999.999.999. Daha büyük tamsayı (trilyon ve üstü) kuralın
#   kapsamı dışında: bilmiyorum. Eksi sayı şema dışı (INVALID_INPUT).

TR_BIRLER = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
TR_ONLAR = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]
EN_BIRLER = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
             "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
             "seventeen", "eighteen", "nineteen"]
EN_ONLAR = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
EN_OLCEK = {10 ** 9: "billion", 10 ** 6: "million", 10 ** 3: "thousand"}
TR_OLCEK = {10 ** 9: "milyar", 10 ** 6: "milyon", 10 ** 3: "bin"}
EN_UST = 999999999999


def tr_grup(n):
    s = []
    y, k = divmod(n, 100)
    if y == 1:
        s.append("yüz")
    elif y > 1:
        s += [TR_BIRLER[y], "yüz"]
    o, b = divmod(k, 10)
    if o:
        s.append(TR_ONLAR[o])
    if b:
        s.append(TR_BIRLER[b])
    return s


def en_grup(n):
    s = []
    y, k = divmod(n, 100)
    if y:
        s += [EN_BIRLER[y], "hundred"]
    if 0 < k < 20:
        s.append(EN_BIRLER[k])
    elif k >= 20:
        o, b = divmod(k, 10)
        s.append(EN_ONLAR[o] + ("-" + EN_BIRLER[b] if b else ""))
    return s


def yaz(n, dil):
    if n == 0:
        return "sıfır" if dil == "tr" else "zero"
    sozler = []
    for olcek in (10 ** 9, 10 ** 6, 10 ** 3):
        g, n = divmod(n, olcek)
        if not g:
            continue
        if dil == "tr":
            if olcek == 10 ** 3 and g == 1:
                sozler.append("bin")
            else:
                sozler += tr_grup(g) + [TR_OLCEK[olcek]]
        else:
            sozler += en_grup(g) + [EN_OLCEK[olcek]]
    if n:
        sozler += tr_grup(n) if dil == "tr" else en_grup(n)
    return " ".join(sozler)


def islev_cagri(girdi):
    n = girdi["sayi"]
    if n > EN_UST:
        return {"durum": "bilmiyorum", "neden": "aralik-disi"}
    return {"durum": "kesin", "metin": yaz(n, girdi["dil"])}
