import re as _tt_re

_TT_EN_UZUN = 1000
_TT_EN_COK_DEGISKEN = 12
_TT_AD = _tt_re.compile(r"[a-z][a-z0-9_]*")
# İkili işleçler: (öncelik, sağdan birleşir mi); yüksek sayı daha sıkı bağlar. `!` önektir ve hepsinden sıkıdır.
_TT_IKILI = {"&": (5, False), "^": (4, False), "|": (3, False), "->": (2, True), "<->": (1, False)}


def _tt_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"expression"}:
        raise ValueError("istek alanlari")
    ifade = request["expression"]
    if not isinstance(ifade, str):
        raise ValueError("expression metin degil")
    if len(ifade) < 1 or len(ifade) > _TT_EN_UZUN:
        raise ValueError("expression uzunlugu")
    return ifade


def _tt_belirtecler(metin):
    """Belirteç listesi: ("d", ad) değişken, ("s", 0|1) sabit, ("o", işleç), ("(",) ya da (")",).

    Belirteçler arasında yalnız U+0020 boşluk; başka her karakter geçersiz.
    """
    belirtecler = []
    i, n = 0, len(metin)
    while i < n:
        c = metin[i]
        if c == " ":
            i += 1
        elif "a" <= c <= "z":
            e = _TT_AD.match(metin, i)
            belirtecler.append(("d", e.group(0)))
            i = e.end()
        elif c == "0" or c == "1":
            belirtecler.append(("s", int(c)))
            i += 1
        elif c in "!&^|":
            belirtecler.append(("o", c))
            i += 1
        elif c == "(" or c == ")":
            belirtecler.append((c,))
            i += 1
        elif metin.startswith("->", i):
            belirtecler.append(("o", "->"))
            i += 2
        elif metin.startswith("<->", i):
            belirtecler.append(("o", "<->"))
            i += 3
        else:
            raise ValueError("gecersiz karakter")
    return belirtecler


def _tt_sonek(belirtecler):
    """Özyinelemesiz ayrıştırma (işleç yığını): sonek dizisi; sözdizimi hatasında ValueError."""
    cikis, yigin = [], []
    islenen_bekleniyor = True
    for b in belirtecler:
        tur = b[0]
        if islenen_bekleniyor:
            if tur == "d" or tur == "s":
                cikis.append(b)
                islenen_bekleniyor = False
            elif tur == "o" and b[1] == "!":
                yigin.append(b)
            elif tur == "(":
                yigin.append(b)
            else:
                raise ValueError("islenen bekleniyor")
        else:
            if tur == "o" and b[1] in _TT_IKILI:
                oncelik, sagdan = _TT_IKILI[b[1]]
                while yigin and yigin[-1][0] == "o":
                    ust = yigin[-1][1]
                    if ust == "!":
                        cikis.append(yigin.pop())
                        continue
                    ust_oncelik = _TT_IKILI[ust][0]
                    if ust_oncelik > oncelik or (ust_oncelik == oncelik and not sagdan):
                        cikis.append(yigin.pop())
                    else:
                        break
                yigin.append(b)
                islenen_bekleniyor = True
            elif tur == ")":
                while yigin and yigin[-1][0] != "(":
                    cikis.append(yigin.pop())
                if not yigin:
                    raise ValueError("dengesiz parantez")
                yigin.pop()
            else:
                raise ValueError("isleç bekleniyor")
    if islenen_bekleniyor:
        raise ValueError("eksik islenen")
    while yigin:
        ust = yigin.pop()
        if ust[0] == "(":
            raise ValueError("dengesiz parantez")
        cikis.append(ust)
    return cikis


def _tt_hesapla(sonek, degiskenler):
    """Bütün satırlar bir arada: her değer, satır numarası bitinde o satırdaki sonucu tutan tam sayı."""
    k = len(degiskenler)
    satir_sayisi = 1 << k
    dolu = (1 << satir_sayisi) - 1
    maskeler = {}
    for sira, ad in enumerate(degiskenler):
        kayma = k - 1 - sira  # ilk sütun en anlamlı bit
        maske = 0
        for r in range(satir_sayisi):
            if (r >> kayma) & 1:
                maske |= 1 << r
        maskeler[ad] = maske
    yigin = []
    for b in sonek:
        tur = b[0]
        if tur == "d":
            yigin.append(maskeler[b[1]])
        elif tur == "s":
            yigin.append(dolu if b[1] == 1 else 0)
        else:
            isl = b[1]
            if isl == "!":
                yigin.append(dolu ^ yigin.pop())
                continue
            sag = yigin.pop()
            sol = yigin.pop()
            if isl == "&":
                yigin.append(sol & sag)
            elif isl == "^":
                yigin.append(sol ^ sag)
            elif isl == "|":
                yigin.append(sol | sag)
            elif isl == "->":
                yigin.append((dolu ^ sol) | sag)
            else:  # <->
                yigin.append(dolu ^ (sol ^ sag))
    if len(yigin) != 1:
        raise ValueError("ifade yapisi")
    return yigin[0], satir_sayisi


def perform(request):
    ifade = _tt_istek_denetle(request)
    belirtecler = _tt_belirtecler(ifade)
    sonek = _tt_sonek(belirtecler)
    degiskenler = sorted({b[1] for b in belirtecler if b[0] == "d"})
    if len(degiskenler) > _TT_EN_COK_DEGISKEN:
        raise ValueError("en cok 12 degisken")
    sonuc, satir_sayisi = _tt_hesapla(sonek, degiskenler)
    k = len(degiskenler)
    satirlar = []
    for r in range(satir_sayisi):
        satir = [str((r >> (k - 1 - sira)) & 1) for sira in range(k)]
        satir.append(str((sonuc >> r) & 1))
        satirlar.append(satir)
    return {"table": {"columns": degiskenler + ["result"], "rows": satirlar},
            "true_count": bin(sonuc).count("1")}
