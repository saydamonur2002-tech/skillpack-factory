_SCC_ALANLAR = ("table", "power_column", "voltage_column", "uk_column", "decimals")
_SCC_CIKTI = ("in_a", "ik_a", "ik_ka")
_SCC_B = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                 traps=[InvalidOperation, DivisionByZero, Overflow])
_SCC_YUZ = Decimal(100)
_SCC_BIN = Decimal(1000)


def _scc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_SCC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _scc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _scc_pozitif(metin):
    deger = ondalik(metin)
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _scc_yaz(deger, basamak):
    """50 basamaklı ara değer → `basamak` kesir basamağına half_up, bir kez; 32 tam basamak aşılırsa ValueError."""
    return ondalik_yaz(yuvarla(deger, basamak, "half_up"))


def perform(request):
    _scc_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_scc_ad(request[alan]) for alan in ("power_column", "voltage_column", "uk_column")]
    if len(set(adlar)) != 3:
        raise ValueError("ayni sutun")
    s_yer, u_yer, uk_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    for sabit in _SCC_CIKTI:
        yeni_sutun(sutunlar, sabit)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    b_ = _SCC_B
    kok3 = b_.sqrt(Decimal(3))
    yeni = []
    for satir in satirlar:
        s, u, uk = _scc_pozitif(satir[s_yer]), _scc_pozitif(satir[u_yer]), _scc_pozitif(satir[uk_yer])
        if uk > _SCC_YUZ:
            raise ValueError("uk 100'den buyuk")
        a = b_.multiply(kok3, u)
        p = b_.multiply(s, _SCC_BIN)
        in50 = b_.divide(p, a)
        b = b_.divide(b_.multiply(a, uk), _SCC_YUZ)
        ik50 = b_.divide(p, b)
        ikka50 = b_.divide(ik50, _SCC_BIN)
        yeni.append(satir + [_scc_yaz(in50, basamak), _scc_yaz(ik50, basamak), _scc_yaz(ikka50, basamak)])
    return {"table": {"columns": sutunlar + list(_SCC_CIKTI), "rows": yeni}}
