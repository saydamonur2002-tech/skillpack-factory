_CNF_EN_COK_DEGISKEN = 64
_CNF_EN_COK_CUMLE = 2000
_CNF_EN_COK_SABIT = 64


def _cnf_tam_sayi(deger):
    return isinstance(deger, int) and not isinstance(deger, bool)


def _cnf_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"variables", "clauses"}:
        raise ValueError("istek alanlari")
    n = request["variables"]
    if not _cnf_tam_sayi(n) or not 1 <= n <= _CNF_EN_COK_DEGISKEN:
        raise ValueError("variables")
    cumleler = request["clauses"]
    if not isinstance(cumleler, list) or len(cumleler) > _CNF_EN_COK_CUMLE:
        raise ValueError("clauses")
    for cumle in cumleler:
        if not isinstance(cumle, list) or len(cumle) > _CNF_EN_COK_SABIT:
            raise ValueError("cumle")
        for sabit in cumle:
            if not _cnf_tam_sayi(sabit) or sabit == 0 or abs(sabit) > n:
                raise ValueError("sabit")
    return n, cumleler


def _cnf_kod(sabit):
    """Sabit → dizin: xv doğru 2v, xv yanlış 2v+1; olumsuzu kod ^ 1."""
    return 2 * sabit if sabit > 0 else 2 * (-sabit) + 1


def _cnf_coz(n, cumleler):
    """Birim yayılımlı DPLL (iki gözcü sabit). Dallanma: atanmamış en küçük değişken, önce yanlış.

    Yayılımın zorladığı değer, o kısmi atamayı genişleten her modelde aynıdır; bu yüzden arama sırası
    (x1, ..., xn) dizilerinin yanlış < doğru sözlük sırasıdır ve bulunan ilk model en küçüğüdür.
    Saf sabit eleme kullanılmaz (en küçük modeli atlayabilir).
    """
    deger = [None] * (2 * n + 2)  # sabit kodu başına: True / False / None
    gozcu = [[] for _ in range(2 * n + 2)]
    uzun = []
    birimler = []
    for cumle in cumleler:
        kodlar = []
        gorulen = set()
        totoloji = False
        for sabit in cumle:
            kod = _cnf_kod(sabit)
            if (kod ^ 1) in gorulen:
                totoloji = True
            if kod not in gorulen:
                gorulen.add(kod)
                kodlar.append(kod)
        if totoloji:
            continue
        if not kodlar:
            return None
        if len(kodlar) == 1:
            birimler.append(kodlar[0])
        else:
            uzun.append(kodlar)
    for sira, kodlar in enumerate(uzun):
        gozcu[kodlar[0]].append(sira)
        gozcu[kodlar[1]].append(sira)

    iz = []          # atanan doğru sabit kodları, atanma sırasıyla
    duzey_basi = []  # her karar düzeyinin iz içindeki başlangıcı
    kararlar = []    # (değişken, doğru denendi mi)

    def ata(kod):
        if deger[kod] is not None:
            return deger[kod]
        deger[kod] = True
        deger[kod ^ 1] = False
        iz.append(kod)
        return True

    def yay(bas):
        """iz[bas:] üzerinden birim yayılımı; çelişkide False."""
        i = bas
        while i < len(iz):
            yanlis = iz[i] ^ 1
            i += 1
            liste = gozcu[yanlis]
            yeni = []
            j = 0
            while j < len(liste):
                sira = liste[j]
                j += 1
                kodlar = uzun[sira]
                if kodlar[0] == yanlis:
                    kodlar[0], kodlar[1] = kodlar[1], kodlar[0]
                if deger[kodlar[0]] is True:
                    yeni.append(sira)
                    continue
                tasindi = False
                for k in range(2, len(kodlar)):
                    if deger[kodlar[k]] is not False:
                        kodlar[1], kodlar[k] = kodlar[k], kodlar[1]
                        gozcu[kodlar[1]].append(sira)
                        tasindi = True
                        break
                if tasindi:
                    continue
                yeni.append(sira)
                if deger[kodlar[0]] is False:
                    yeni.extend(liste[j:])
                    gozcu[yanlis] = yeni
                    return False
                ata(kodlar[0])
            gozcu[yanlis] = yeni
        return True

    def geri_al(duzey):
        bas = duzey_basi[duzey]
        while len(iz) > bas:
            kod = iz.pop()
            deger[kod] = None
            deger[kod ^ 1] = None
        del duzey_basi[duzey:]

    for kod in birimler:
        if ata(kod) is False:
            return None
    bas = 0
    while True:
        if not yay(bas):
            while kararlar:
                v, dogru_denendi = kararlar.pop()
                geri_al(len(kararlar))
                if not dogru_denendi:
                    duzey_basi.append(len(iz))
                    kararlar.append((v, True))
                    bas = len(iz)
                    ata(2 * v)
                    break
            else:
                return None
            continue
        secilen = 0
        for v in range(1, n + 1):
            if deger[2 * v] is None:
                secilen = v
                break
        if secilen == 0:
            return [v if deger[2 * v] else -v for v in range(1, n + 1)]
        duzey_basi.append(len(iz))
        kararlar.append((secilen, False))
        bas = len(iz)
        ata(2 * secilen + 1)


def perform(request):
    n, cumleler = _cnf_istek_denetle(request)
    model = _cnf_coz(n, cumleler)
    return {"satisfiable": model is not None, "model": model}
