_MTT_AY = _re.compile(r"[0-9]{4}-(?:0[1-9]|1[0-2])")
_MTT_PARA = _re.compile(r"[A-Z]{3}")
_MTT_OGE_ALANLARI = ("month", "total", "currency")
_MTT_BASLIKLAR = (("month_header", "month"), ("total_header", "total"), ("currency_header", "currency"))


def _mtt_istek_denetle(request):
    """Kök: monthly_totals zorunlu, üç başlık isteğe bağlı, başka alan yok."""
    if not isinstance(request, dict) or "monthly_totals" not in request:
        raise ValueError("istek alanlari")
    izinli = {"monthly_totals"} | {alan for alan, _ in _MTT_BASLIKLAR}
    if any(alan not in izinli for alan in request):
        raise ValueError("bilinmeyen alan")
    if not isinstance(request["monthly_totals"], list):
        raise ValueError("monthly_totals dizi degil")


def _mtt_basliklar(request):
    """Varsayılanlar uygulanmış üç başlık; kırpma ve normalleştirme yok, birebir eşitlikle benzersiz."""
    basliklar = []
    for alan, varsayilan in _MTT_BASLIKLAR:
        if alan in request:
            deger = request[alan]
            if not isinstance(deger, str) or not deger:
                raise ValueError("gecersiz baslik")
            basliklar.append(deger)
        else:
            basliklar.append(varsayilan)
    if len(set(basliklar)) != len(basliklar):
        raise ValueError("yinelenen baslik")
    return basliklar


def _mtt_satir(oge):
    """Öğeyi değiştirmeden [month, total, currency] satırına çevirir; desenler tam eşleşme."""
    if not isinstance(oge, dict) or set(oge) != set(_MTT_OGE_ALANLARI):
        raise ValueError("oge alanlari")
    ay, toplam, para = oge["month"], oge["total"], oge["currency"]
    if not isinstance(ay, str) or not _MTT_AY.fullmatch(ay):
        raise ValueError("gecersiz ay")
    if not isinstance(toplam, str) or not ONDALIK_DESENI.fullmatch(toplam):
        raise ValueError("gecersiz toplam")
    if not isinstance(para, str) or not _MTT_PARA.fullmatch(para):
        raise ValueError("gecersiz para birimi")
    return [ay, toplam, para]


def perform(request):
    _mtt_istek_denetle(request)
    sutunlar = _mtt_basliklar(request)
    satirlar = [_mtt_satir(oge) for oge in request["monthly_totals"]]
    return {"table": {"columns": sutunlar, "rows": satirlar}}
