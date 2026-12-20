_PF_ALANLAR = ("table", "number_column", "result_column")
_PF_DESEN = _re.compile(r"[0-9]{1,10}")
_PF_UST = 1000000000
_PF_KOK = 31623  # 31623² > 10^9


def _pf_asallar(sinir):
    """Eratosthenes eleği: sinir dahil asallar, küçükten büyüğe; bir kez üretilir."""
    elek = bytearray([1]) * (sinir + 1)
    elek[0] = elek[1] = 0
    i = 2
    while i * i <= sinir:
        if elek[i]:
            elek[i * i::i] = bytearray(len(range(i * i, sinir + 1, i)))
        i += 1
    return [i for i in range(sinir + 1) if elek[i]]


_PF_ASALLAR = _pf_asallar(_PF_KOK)


def _pf_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PF_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _pf_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _pf_sayi(metin):
    if not _PF_DESEN.fullmatch(metin):
        raise ValueError("tam sayi degil")
    n = int(metin)
    if not 2 <= n <= _PF_UST:
        raise ValueError("aralik disi")
    return n


def _pf_carpanla(n):
    """Deneme bölmesi (31623'e kadar asallar); kalan 1'den büyükse asaldır."""
    parcalar = []
    for p in _PF_ASALLAR:
        if p * p > n:
            break
        if n % p == 0:
            us = 0
            while n % p == 0:
                n //= p
                us += 1
            parcalar.append(f"{p}^{us}" if us > 1 else str(p))
    if n > 1:
        parcalar.append(str(n))
    return "*".join(parcalar)


def perform(request):
    _pf_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    yer = sutun_yeri(sutunlar, _pf_ad(request["number_column"]))
    sonuc_adi = _pf_ad(request["result_column"])
    yeni_sutun(sutunlar, sonuc_adi)
    onbellek = {}
    yeni = []
    for satir in satirlar:
        n = _pf_sayi(satir[yer])
        if n not in onbellek:
            onbellek[n] = _pf_carpanla(n)
        yeni.append(satir + [onbellek[n]])
    return {"table": {"columns": sutunlar + [sonuc_adi], "rows": yeni}}
