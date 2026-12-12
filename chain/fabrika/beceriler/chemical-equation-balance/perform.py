from fractions import Fraction as _CEB_Kesir
from math import gcd as _ceb_obeb
from math import lcm as _ceb_okek

# IUPAC adlandırmasıyla 118 element sembolü (sözleşme §Tür formül dili).
_CEB_SEMBOLLER = frozenset((
    "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr "
    "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb "
    "Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf "
    "Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og"
).split())
_CEB_AYRACLAR = ("·", ".", "*")
_CEB_KAPANIS = {")": "(", "]": "["}
_CEB_OKLAR = ("->", "=", "→")
_CEB_OK_KARAKTERLERI = ("-", ">", "=", "→")


def _ceb_istek_denetle(request, alanlar):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(alanlar):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ceb_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ceb_ekle(hedef, kaynak, carpan=1):
    for sembol, sayi in kaynak.items():
        hedef[sembol] = hedef.get(sembol, 0) + sayi * carpan


def _ceb_formul_coz(metin):
    """Tür formül dilbilgisi → {sembol: toplam atom sayısı}; kurala aykırı her durumda ValueError (yığınla, özyinelemesiz)."""
    toplam = {}
    katlar = [[{}, None, False]]  # [sayımlar, açılış karakteri, öğe var mı]; katlar[0] en üst düzey kısım
    bekleyen, sayili = None, False  # son öğe (henüz kata eklenmedi) ve ona sayı yazıldı mı
    katsayi, ayractan_sonra = 1, False
    i, n = 0, len(metin)

    def bosalt():
        if bekleyen is not None:
            _ceb_ekle(katlar[-1][0], bekleyen)

    while i < n:
        c = metin[i]
        if "A" <= c <= "Z":
            bosalt()
            j = i + 1
            if j < n and "a" <= metin[j] <= "z":
                j += 1
            sembol = metin[i:j]
            if sembol not in _CEB_SEMBOLLER:
                raise ValueError("bilinmeyen sembol")
            bekleyen, sayili = {sembol: 1}, False
            katlar[-1][2] = True
            ayractan_sonra = False
            i = j
        elif c in "([":
            bosalt()
            bekleyen = None
            katlar.append([{}, c, False])
            ayractan_sonra = False
            i += 1
        elif c in ")]":
            if len(katlar) == 1:
                raise ValueError("fazla kapanis")
            bosalt()
            sayimlar, acilis, dolu = katlar.pop()
            if acilis != _CEB_KAPANIS[c] or not dolu:
                raise ValueError("grup kapanisi")
            bekleyen, sayili = sayimlar, False
            katlar[-1][2] = True
            ayractan_sonra = False
            i += 1
        elif "0" <= c <= "9":
            j = i
            while j < n and "0" <= metin[j] <= "9":
                j += 1
            rakamlar = metin[i:j]
            if rakamlar[0] == "0" or len(rakamlar) > 6:
                raise ValueError("sayi deseni")
            deger = int(rakamlar)
            if bekleyen is not None and not sayili:
                bekleyen = {s: a * deger for s, a in bekleyen.items()}
                sayili = True
            elif ayractan_sonra:
                katsayi = deger
                ayractan_sonra = False
            else:
                raise ValueError("yersiz rakam")
            i = j
        elif c in _CEB_AYRACLAR:
            if len(katlar) != 1:
                raise ValueError("grup icinde ayrac")
            bosalt()
            bekleyen = None
            if not katlar[0][2]:
                raise ValueError("bos kisim")
            _ceb_ekle(toplam, katlar[0][0], katsayi)
            katlar[0] = [{}, None, False]
            katsayi, ayractan_sonra = 1, True
            i += 1
        else:
            raise ValueError("desteklenmeyen isaret")
    if len(katlar) != 1:
        raise ValueError("kapanmamis grup")
    bosalt()
    if not katlar[0][2]:
        raise ValueError("bos kisim")
    _ceb_ekle(toplam, katlar[0][0], katsayi)
    return toplam


def _ceb_denklem_coz(metin):
    """Hücre → (girenler, ürünler) tür yazımı listeleri; ok, `+` ve U+0020 kırpma kuralları (sözleşme §Denklem metni)."""
    if not 1 <= len(metin) <= 1000:
        raise ValueError("denklem uzunlugu")
    oklar = [ok for ok in _CEB_OKLAR for _ in range(metin.count(ok))]
    if len(oklar) != 1:
        raise ValueError("tam bir ok olmali")
    sol, sag = metin.split(oklar[0])
    taraflar = []
    for taraf in (sol, sag):
        if any(k in taraf for k in _CEB_OK_KARAKTERLERI):
            raise ValueError("ok disinda ok karakteri")
        turler = []
        for parca in taraf.split("+"):
            tur = parca.strip(" ")
            if not tur or " " in tur:
                raise ValueError("bos ya da bosluklu tur")
            turler.append(tur)
        taraflar.append(turler)
    hepsi = taraflar[0] + taraflar[1]
    if len(set(hepsi)) != len(hepsi):
        raise ValueError("yinelenen tur")
    return taraflar[0], taraflar[1]


def _ceb_katsayilar(sutun_sayimlari, giren_sayisi):
    """A x = 0 (a_E,j = ±atom sayısı) sisteminin tek boyutlu rasyonel sıfır uzayından en küçük pozitif tam sayılar."""
    m = len(sutun_sayimlari)
    elementler = sorted({s for sayim in sutun_sayimlari for s in sayim})
    satirlar = [[_CEB_Kesir((1 if j < giren_sayisi else -1) * sutun_sayimlari[j].get(e, 0)) for j in range(m)]
                for e in elementler]
    # Gauss–Jordan: indirgenmiş basamak biçimi, kesin kesirle.
    pivotlar = []
    r = 0
    for sutun in range(m):
        secilen = next((k for k in range(r, len(satirlar)) if satirlar[k][sutun] != 0), None)
        if secilen is None:
            continue
        satirlar[r], satirlar[secilen] = satirlar[secilen], satirlar[r]
        pivot = satirlar[r][sutun]
        satirlar[r] = [x / pivot for x in satirlar[r]]
        for k in range(len(satirlar)):
            if k != r and satirlar[k][sutun] != 0:
                carpan = satirlar[k][sutun]
                satirlar[k] = [x - carpan * y for x, y in zip(satirlar[k], satirlar[r])]
        pivotlar.append(sutun)
        r += 1
        if r == len(satirlar):
            break
    serbest = [j for j in range(m) if j not in pivotlar]
    if len(serbest) != 1:
        raise ValueError("cozum uzayi boyutu 1 degil")
    f = serbest[0]
    v = [_CEB_Kesir(0)] * m
    v[f] = _CEB_Kesir(1)
    for satir_no, sutun in enumerate(pivotlar):
        v[sutun] = -satirlar[satir_no][f]
    if any(x == 0 for x in v) or not (all(x > 0 for x in v) or all(x < 0 for x in v)):
        raise ValueError("pozitif cozum yok")
    payda = 1
    for x in v:
        payda = _ceb_okek(payda, x.denominator)
    tamlar = [abs(int(x * payda)) for x in v]
    bolen = 0
    for x in tamlar:
        bolen = _ceb_obeb(bolen, x)
    tamlar = [x // bolen for x in tamlar]
    if any(x >= 10 ** 32 for x in tamlar):
        raise ValueError("katsayi 32 basamagi asiyor")
    return tamlar


def _ceb_yaz(turler, katsayilar):
    return " + ".join(t if k == 1 else f"{k}{t}" for t, k in zip(turler, katsayilar))


def perform(request):
    _ceb_istek_denetle(request, ("table", "equation_column", "output_column"))
    sutunlar, satirlar = tablo_ac(request["table"])
    d_yer = sutun_yeri(sutunlar, _ceb_ad(request["equation_column"]))
    cikti_adi = _ceb_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    yeni = []
    for satir in satirlar:
        girenler, urunler = _ceb_denklem_coz(satir[d_yer])
        turler = girenler + urunler
        katsayilar = _ceb_katsayilar([_ceb_formul_coz(t) for t in turler], len(girenler))
        g = len(girenler)
        metin = _ceb_yaz(girenler, katsayilar[:g]) + " -> " + _ceb_yaz(urunler, katsayilar[g:])
        yeni.append(satir + [metin])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
