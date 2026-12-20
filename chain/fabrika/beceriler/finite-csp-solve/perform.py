import re as _csp_re

_CSP_AD = _csp_re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
_CSP_EN_COK_DEGISKEN = 30
_CSP_EN_COK_DEGER = 100
_CSP_DEGER_SINIRI = 1000000
_CSP_EN_COK_KISIT = 200
_CSP_TOPLAM_SINIRI = 1000000000
_CSP_IKILI = ("eq", "neq", "lt", "le")


def _csp_tam_sayi(deger):
    return isinstance(deger, int) and not isinstance(deger, bool)


def _csp_ad_listesi(adlar, en_az, tanimli):
    if not isinstance(adlar, list) or len(adlar) < en_az:
        raise ValueError("vars")
    for ad in adlar:
        if not isinstance(ad, str) or ad not in tanimli:
            raise ValueError("bilinmeyen ad")
    if len(set(adlar)) != len(adlar):
        raise ValueError("yinelenen ad")
    return adlar


def _csp_istek_denetle(request):
    """Şemanın da denetlediği biçim ve alanlar arası koşullar; ihlalde ValueError."""
    if not isinstance(request, dict) or set(request) != {"variables", "constraints"}:
        raise ValueError("istek alanlari")
    degiskenler = request["variables"]
    if not isinstance(degiskenler, dict) or not 1 <= len(degiskenler) <= _CSP_EN_COK_DEGISKEN:
        raise ValueError("variables")
    for ad, kume in degiskenler.items():
        if not isinstance(ad, str) or not _CSP_AD.fullmatch(ad):
            raise ValueError("degisken adi")
        if not isinstance(kume, list) or not 1 <= len(kume) <= _CSP_EN_COK_DEGER:
            raise ValueError("tanim kumesi")
        for deger in kume:
            if not _csp_tam_sayi(deger) or not -_CSP_DEGER_SINIRI <= deger <= _CSP_DEGER_SINIRI:
                raise ValueError("tanim degeri")
        if len(set(kume)) != len(kume):
            raise ValueError("yinelenen deger")
    kisitlar = request["constraints"]
    if not isinstance(kisitlar, list) or len(kisitlar) > _CSP_EN_COK_KISIT:
        raise ValueError("constraints")
    for kisit in kisitlar:
        if not isinstance(kisit, dict) or "type" not in kisit:
            raise ValueError("kisit")
        tur = kisit["type"]
        if not isinstance(tur, str):
            raise ValueError("kisit turu")
        if tur in _CSP_IKILI:
            if set(kisit) != {"type", "a", "b"}:
                raise ValueError("kisit alanlari")
            a, b = kisit["a"], kisit["b"]
            if not isinstance(a, str) or a not in degiskenler:
                raise ValueError("bilinmeyen ad")
            if isinstance(b, str):
                if b not in degiskenler:
                    raise ValueError("bilinmeyen ad")
            elif not _csp_tam_sayi(b):
                raise ValueError("b turu")
        elif tur == "all_different":
            if set(kisit) != {"type", "vars"}:
                raise ValueError("kisit alanlari")
            _csp_ad_listesi(kisit["vars"], 2, degiskenler)
        elif tur == "sum_eq":
            if set(kisit) != {"type", "vars", "value"}:
                raise ValueError("kisit alanlari")
            _csp_ad_listesi(kisit["vars"], 1, degiskenler)
            deger = kisit["value"]
            if not _csp_tam_sayi(deger) or not -_CSP_TOPLAM_SINIRI <= deger <= _CSP_TOPLAM_SINIRI:
                raise ValueError("value")
        else:
            raise ValueError("kisit turu")
    return degiskenler, kisitlar


def _csp_birli(tur, deger, b):
    if tur == "eq":
        return deger == b
    if tur == "neq":
        return deger != b
    if tur == "lt":
        return deger < b
    return deger <= b


def _csp_derle(degiskenler, kisitlar):
    """(adlar, tanım kümeleri, kısıtlar). Sabitli ve aynı değişkenli ikili kısıtlar kümeye işlenir."""
    adlar = sorted(degiskenler)  # Unicode kod noktası sırası
    yer = {ad: i for i, ad in enumerate(adlar)}
    kumeler = [sorted(degiskenler[ad]) for ad in adlar]
    derli = []
    for kisit in kisitlar:
        tur = kisit["type"]
        if tur in _CSP_IKILI:
            i, b = yer[kisit["a"]], kisit["b"]
            if isinstance(b, str):
                j = yer[b]
                if i == j:
                    if tur == "neq" or tur == "lt":
                        kumeler[i] = []
                    continue
                derli.append((tur, (i, j)))
            else:
                kumeler[i] = [d for d in kumeler[i] if _csp_birli(tur, d, b)]
        elif tur == "all_different":
            derli.append((tur, tuple(yer[ad] for ad in kisit["vars"])))
        else:
            derli.append((tur, tuple(yer[ad] for ad in kisit["vars"]), kisit["value"]))
    farkli_kumeler = [set(k[1]) for k in derli if k[0] == "all_different"]
    for sira, k in enumerate(derli):
        if k[0] == "sum_eq":
            derli[sira] = k + (any(set(k[1]) <= f for f in farkli_kumeler),)
    return adlar, kumeler, derli


def _csp_farkli_gac(dizinler, kumeler, koy):
    """all_different için Régin süzmesi: en büyük eşleşmede yer alamayan değerler silinir. Eşleşme yoksa False."""
    var_degeri, deger_vari = {}, {}

    def artir(x, gorulen):
        for v in kumeler[x]:
            if v in gorulen:
                continue
            gorulen.add(v)
            y = deger_vari.get(v)
            if y is None or artir(y, gorulen):
                deger_vari[v], var_degeri[x] = x, v
                return True
        return False

    for x in dizinler:
        if not artir(x, set()):
            return False
    # Düğümler: değişkenler 0..k-1 (dizinler sırası), değerler k.. ; eşleşen kenar değişken→değer,
    # eşleşmeyen kenar değer→değişken.
    k = len(dizinler)
    degerler = sorted({v for x in dizinler for v in kumeler[x]})
    dno = {v: k + s for s, v in enumerate(degerler)}
    komsu = [[] for _ in range(k + len(degerler))]
    for s, x in enumerate(dizinler):
        for v in kumeler[x]:
            if var_degeri[x] == v:
                komsu[s].append(dno[v])
            else:
                komsu[dno[v]].append(s)
    # Boş değerlerden ulaşılan düğümler (çift uzunluklu almaşık yollar).
    ulasilan = [False] * len(komsu)
    yigin = [dno[v] for v in degerler if v not in deger_vari]
    for d in yigin:
        ulasilan[d] = True
    while yigin:
        d = yigin.pop()
        for e in komsu[d]:
            if not ulasilan[e]:
                ulasilan[e] = True
                yigin.append(e)
    # Güçlü bağlı bileşenler (özyinelemesiz Tarjan).
    sira_no, alcak, bilesen = [-1] * len(komsu), [0] * len(komsu), [-1] * len(komsu)
    yiginda = [False] * len(komsu)
    tyigin, sayac, bno = [], 0, 0
    for kok in range(len(komsu)):
        if sira_no[kok] >= 0:
            continue
        cagri = [(kok, 0)]
        sira_no[kok] = alcak[kok] = sayac
        sayac += 1
        tyigin.append(kok)
        yiginda[kok] = True
        while cagri:
            d, j = cagri[-1]
            if j < len(komsu[d]):
                cagri[-1] = (d, j + 1)
                e = komsu[d][j]
                if sira_no[e] < 0:
                    sira_no[e] = alcak[e] = sayac
                    sayac += 1
                    tyigin.append(e)
                    yiginda[e] = True
                    cagri.append((e, 0))
                elif yiginda[e] and sira_no[e] < alcak[d]:
                    alcak[d] = sira_no[e]
                continue
            cagri.pop()
            if cagri and alcak[d] < alcak[cagri[-1][0]]:
                alcak[cagri[-1][0]] = alcak[d]
            if alcak[d] == sira_no[d]:
                while True:
                    e = tyigin.pop()
                    yiginda[e] = False
                    bilesen[e] = bno
                    if e == d:
                        break
                bno += 1
    for s, x in enumerate(dizinler):
        kalan = [v for v in kumeler[x]
                 if var_degeri[x] == v or ulasilan[dno[v]] or bilesen[dno[v]] == bilesen[s]]
        if not koy(x, kalan):
            return False
    return True


def _csp_daralt(kisit, kumeler):
    """Kısıtı tanım kümelerine uygular (çözüm kümesini değiştirmeyen budama). Değişen dizinler; boşalan
    küme varsa None."""
    tur, dizinler = kisit[0], kisit[1]
    degisen = []

    def koy(i, yeni):
        if len(yeni) != len(kumeler[i]):
            kumeler[i] = yeni
            degisen.append(i)
        return bool(yeni)

    if tur == "lt" or tur == "le":
        i, j = dizinler
        if tur == "lt":
            if not koy(i, [d for d in kumeler[i] if d < kumeler[j][-1]]):
                return None
            if not koy(j, [d for d in kumeler[j] if d > kumeler[i][0]]):
                return None
        else:
            if not koy(i, [d for d in kumeler[i] if d <= kumeler[j][-1]]):
                return None
            if not koy(j, [d for d in kumeler[j] if d >= kumeler[i][0]]):
                return None
    elif tur == "eq":
        i, j = dizinler
        ortak = set(kumeler[i]) & set(kumeler[j])
        if not koy(i, [d for d in kumeler[i] if d in ortak]):
            return None
        if not koy(j, [d for d in kumeler[j] if d in ortak]):
            return None
    elif tur == "neq":
        i, j = dizinler
        if len(kumeler[i]) == 1 and not koy(j, [d for d in kumeler[j] if d != kumeler[i][0]]):
            return None
        if len(kumeler[j]) == 1 and not koy(i, [d for d in kumeler[i] if d != kumeler[j][0]]):
            return None
    elif tur == "all_different":
        degisti = True
        while degisti:
            degisti = False
            for i in dizinler:
                if len(kumeler[i]) != 1:
                    continue
                v = kumeler[i][0]
                for j in dizinler:
                    if j != i and v in kumeler[j]:
                        if not koy(j, [d for d in kumeler[j] if d != v]):
                            return None
                        degisti = True
        if not _csp_farkli_gac(dizinler, kumeler, koy):
            return None
    else:  # sum_eq: sınır tutarlılığı; değişkenleri bir all_different içindeyse ayrık değer sınırı da
        hedef, farkli = kisit[2], kisit[3]
        degisti = True
        while degisti:
            degisti = False
            alt = sum(kumeler[i][0] for i in dizinler)
            ust = sum(kumeler[i][-1] for i in dizinler)
            if hedef < alt or hedef > ust:
                return None
            for i in dizinler:
                en_kucuk, en_buyuk = kumeler[i][0], kumeler[i][-1]
                taban = hedef - (ust - en_buyuk)
                tavan = hedef - (alt - en_kucuk)
                if taban > en_kucuk or tavan < en_buyuk:
                    if not koy(i, [d for d in kumeler[i] if taban <= d <= tavan]):
                        return None
                    degisti = True
                    break
            if degisti or not farkli:
                continue
            serbest = [i for i in dizinler if len(kumeler[i]) > 1]
            m = len(serbest)
            if m == 0:
                continue
            kalan_hedef = hedef - sum(kumeler[i][0] for i in dizinler if len(kumeler[i]) == 1)
            birlesim = sorted({d for i in serbest for d in kumeler[i]})
            if len(birlesim) < m or not sum(birlesim[:m]) <= kalan_hedef <= sum(birlesim[len(birlesim) - m:]):
                return None
            # Öbür m-1 serbest değişken birbirinden farklı ve birleşimden değer alır.
            diger_alt = sum(birlesim[:m - 1])
            diger_ust = sum(birlesim[len(birlesim) - (m - 1):]) if m > 1 else 0
            taban, tavan = kalan_hedef - diger_ust, kalan_hedef - diger_alt
            for i in serbest:
                if taban > kumeler[i][0] or tavan < kumeler[i][-1]:
                    if not koy(i, [d for d in kumeler[i] if taban <= d <= tavan]):
                        return None
                    degisti = True
    return degisen


def _csp_yay(kumeler, derli, ilgili, kuyruk):
    """Sabit noktaya kadar budama; çelişkide False."""
    sirada = set(kuyruk)
    bas = 0
    while bas < len(kuyruk):
        k = kuyruk[bas]
        bas += 1
        sirada.discard(k)
        degisen = _csp_daralt(derli[k], kumeler)
        if degisen is None:
            return False
        for i in degisen:
            for k2 in ilgili[i]:
                if k2 not in sirada:
                    sirada.add(k2)
                    kuyruk.append(k2)
    return True


def _csp_ara(kumeler, derli, ilgili):
    """Sabit değişken sırası, küçükten büyüğe değer: sözlük sırasında ilk çözüm ya da None."""
    secilen = -1
    for i, kume in enumerate(kumeler):
        if len(kume) > 1:
            secilen = i
            break
    if secilen < 0:
        return [kume[0] for kume in kumeler]
    for v in kumeler[secilen]:
        yeni = list(kumeler)
        yeni[secilen] = [v]
        if _csp_yay(yeni, derli, ilgili, list(ilgili[secilen])):
            cozum = _csp_ara(yeni, derli, ilgili)
            if cozum is not None:
                return cozum
    return None


def perform(request):
    degiskenler, kisitlar = _csp_istek_denetle(request)
    adlar, kumeler, derli = _csp_derle(degiskenler, kisitlar)
    if any(not kume for kume in kumeler):
        return {"solution": None}
    ilgili = [[] for _ in adlar]
    for k, kisit in enumerate(derli):
        for i in kisit[1]:
            ilgili[i].append(k)
    if not _csp_yay(kumeler, derli, ilgili, list(range(len(derli)))):
        return {"solution": None}
    cozum = _csp_ara(kumeler, derli, ilgili)
    if cozum is None:
        return {"solution": None}
    return {"solution": {ad: cozum[i] for i, ad in enumerate(adlar)}}
