from fractions import Fraction as _MM_Kesir

# IUPAC/CIAAW 2021 kısaltılmış standart atom ağırlıkları; sözleşmedeki bağlayıcı tablo (84 element), kesin metin.
_MM_AGIRLIK_METNI = (
    "H 1.0080 He 4.0026 Li 6.94 Be 9.0122 B 10.81 C 12.011 N 14.007 O 15.999 F 18.998 Ne 20.180 "
    "Na 22.990 Mg 24.305 Al 26.982 Si 28.085 P 30.974 S 32.06 Cl 35.45 Ar 39.95 K 39.098 Ca 40.078 "
    "Sc 44.956 Ti 47.867 V 50.942 Cr 51.996 Mn 54.938 Fe 55.845 Co 58.933 Ni 58.693 Cu 63.546 Zn 65.38 "
    "Ga 69.723 Ge 72.630 As 74.922 Se 78.971 Br 79.904 Kr 83.798 Rb 85.468 Sr 87.62 Y 88.906 Zr 91.224 "
    "Nb 92.906 Mo 95.95 Ru 101.07 Rh 102.91 Pd 106.42 Ag 107.87 Cd 112.41 In 114.82 Sn 118.71 Sb 121.76 "
    "Te 127.60 I 126.90 Xe 131.29 Cs 132.91 Ba 137.33 La 138.91 Ce 140.12 Pr 140.91 Nd 144.24 Sm 150.36 "
    "Eu 151.96 Gd 157.25 Tb 158.93 Dy 162.50 Ho 164.93 Er 167.26 Tm 168.93 Yb 173.05 Lu 174.97 Hf 178.49 "
    "Ta 180.95 W 183.84 Re 186.21 Os 190.23 Ir 192.22 Pt 195.08 Au 196.97 Hg 200.59 Tl 204.38 Pb 207.2 "
    "Bi 208.98 Th 232.04 Pa 231.04 U 238.03"
).split()
_MM_AGIRLIK = {_MM_AGIRLIK_METNI[i]: _MM_Kesir(_MM_AGIRLIK_METNI[i + 1])
               for i in range(0, len(_MM_AGIRLIK_METNI), 2)}
_MM_AYRACLAR = ("·", ".", "*")
_MM_KAPANIS = {")": "(", "]": "["}


def _mm_istek_denetle(request, alanlar):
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


def _mm_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _mm_ekle(hedef, kaynak, carpan=1):
    for sembol, sayi in kaynak.items():
        hedef[sembol] = hedef.get(sembol, 0) + sayi * carpan


def _mm_formul_coz(metin, semboller):
    """Formül dilbilgisi (sözleşme §Formül dili) → {sembol: toplam atom sayısı}; kurala aykırı her durumda ValueError.

    Yığınla çözülür (özyineleme yok). Bekleyen öğe, ardından gelebilecek sayıyla çarpılmak üzere ayrı tutulur.
    """
    toplam = {}
    katlar = [[{}, None, False]]  # [sayımlar, açılış karakteri, öğe var mı]; katlar[0] en üst düzey kısım
    bekleyen, sayili = None, False  # son öğe (henüz kata eklenmedi) ve ona sayı yazıldı mı
    katsayi, ayractan_sonra = 1, False
    i, n = 0, len(metin)

    def bosalt():
        if bekleyen is not None:
            _mm_ekle(katlar[-1][0], bekleyen)

    while i < n:
        c = metin[i]
        if "A" <= c <= "Z":
            bosalt()
            j = i + 1
            if j < n and "a" <= metin[j] <= "z":
                j += 1
            sembol = metin[i:j]
            if sembol not in semboller:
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
            if acilis != _MM_KAPANIS[c] or not dolu:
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
        elif c in _MM_AYRACLAR:
            if len(katlar) != 1:
                raise ValueError("grup icinde ayrac")
            bosalt()
            bekleyen = None
            if not katlar[0][2]:
                raise ValueError("bos kisim")
            _mm_ekle(toplam, katlar[0][0], katsayi)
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
    _mm_ekle(toplam, katlar[0][0], katsayi)
    return toplam


def _mm_yaz(deger, basamak):
    """Kesin değer (> 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _MM_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("aralik disi")
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _mm_istek_denetle(request, ("table", "formula_column", "output_column", "decimals"))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    f_yer = sutun_yeri(sutunlar, _mm_ad(request["formula_column"]))
    cikti_adi = _mm_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    yeni = []
    for satir in satirlar:
        formul = satir[f_yer]
        if not 1 <= len(formul) <= 200:
            raise ValueError("formul uzunlugu")
        sayimlar = _mm_formul_coz(formul, _MM_AGIRLIK)
        kutle = sum((_MM_AGIRLIK[s] * a for s, a in sorted(sayimlar.items())), _MM_Kesir(0))
        if kutle <= 0:
            raise ValueError("kutle pozitif degil")
        yeni.append(satir + [_mm_yaz(kutle, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
