import re as _re_ipc

_IPC_SEKIZLI = r"(0|[1-9][0-9]{0,2})"
_IPC_ADRES_DESENI = _re_ipc.compile(r"\.".join([_IPC_SEKIZLI] * 4))
_IPC_CIDR_DESENI = _re_ipc.compile(r"\.".join([_IPC_SEKIZLI] * 4) + r"/(0|[1-9][0-9]?)")
_IPC_ALANLAR = ("table", "address_column", "blocks", "no_match_label", "label_column", "match_column")


def _ipc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_IPC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ipc_metin(deger):
    """Boş olmayan, en az bir boşluk dışı karakter içeren dizgi; kırpılmaz."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("bos ya da bosluk metin")
    return deger


def _ipc_sayi(gruplar):
    sekizliler = [int(g) for g in gruplar]
    if any(s > 255 for s in sekizliler):
        raise ValueError("sekizli araligi disi")
    deger = 0
    for s in sekizliler:
        deger = deger * 256 + s
    return deger


def _ipc_adres(metin):
    eslesme = _IPC_ADRES_DESENI.fullmatch(metin) if isinstance(metin, str) else None
    if eslesme is None:
        raise ValueError("adres degil")
    return _ipc_sayi(eslesme.groups())


def _ipc_maske(onek):
    return 2 ** 32 - 2 ** (32 - onek)


def _ipc_blok(metin):
    """a.b.c.d/n → (ağ adresi N, önek n); konak bitleri maskelenir."""
    eslesme = _IPC_CIDR_DESENI.fullmatch(metin) if isinstance(metin, str) else None
    if eslesme is None:
        raise ValueError("cidr degil")
    adres = _ipc_sayi(eslesme.groups()[:4])
    onek = int(eslesme.group(5))
    if onek > 32:
        raise ValueError("onek araligi disi")
    return adres & _ipc_maske(onek), onek


def _ipc_yaz(ag, onek):
    return ".".join(str((ag >> kayma) % 256) for kayma in (24, 16, 8, 0)) + "/" + str(onek)


def perform(request):
    _ipc_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adres_adi = _ipc_metin(request["address_column"])
    etiket_adi = _ipc_metin(request["label_column"])
    blok_adi = _ipc_metin(request["match_column"])
    yok_etiketi = _ipc_metin(request["no_match_label"])
    a_yer = sutun_yeri(sutunlar, adres_adi)
    yeni_sutun(sutunlar, etiket_adi)
    yeni_sutun(sutunlar, blok_adi)
    if etiket_adi == blok_adi:
        raise ValueError("ayni yeni sutun")

    bloklar = request["blocks"]
    if not isinstance(bloklar, list) or not bloklar:
        raise ValueError("blok listesi")
    onekler = {}  # önek → {ağ adresi: etiket}
    for oge in bloklar:
        if not isinstance(oge, dict) or set(oge) != {"cidr", "label"}:
            raise ValueError("blok alanlari")
        ag, onek = _ipc_blok(oge["cidr"])
        etiket = _ipc_metin(oge["label"])
        if etiket == yok_etiketi:
            raise ValueError("eslesme yok etiketi blok etiketiyle ayni")
        kume = onekler.setdefault(onek, {})
        if ag in kume:
            raise ValueError("yinelenen blok")
        kume[ag] = etiket
    sira = sorted(onekler, reverse=True)  # en uzun önek önce

    yeni = []
    for satir in satirlar:
        adres = _ipc_adres(satir[a_yer])
        sonuc = [yok_etiketi, ""]
        for onek in sira:
            ag = adres & _ipc_maske(onek)
            etiket = onekler[onek].get(ag)
            if etiket is not None:
                sonuc = [etiket, _ipc_yaz(ag, onek)]
                break
        yeni.append(satir + sonuc)
    return {"table": {"columns": sutunlar + [etiket_adi, blok_adi], "rows": yeni}}
