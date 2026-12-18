from fractions import Fraction as _IL_Kesir

_IL_ALANLAR = ("table", "sheet_width_column", "sheet_height_column", "job_width_column", "job_height_column",
               "bleed", "gutter", "gripper", "margin", "labels", "output_columns", "decimals")
_IL_ETIKETLER = ("straight", "rotated")
_IL_CIKTILAR = ("columns", "rows", "count", "orientation", "utilization")
_IL_TAM_DESENI = _re.compile(r"(?:0|[1-9][0-9]{0,31})")


def _il_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_IL_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    for ad, alanlar in (("labels", _IL_ETIKETLER), ("output_columns", _IL_CIKTILAR)):
        if not isinstance(request[ad], dict) or set(request[ad]) != set(alanlar):
            raise ValueError(ad + " alanlari")


def _il_metin(deger):
    """Boş olmayan, yalnız boşluk karakterlerinden oluşmayan dizgi."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("bos ya da bosluk metin")
    return deger


def _il_pay(metin):
    deger = _IL_Kesir(ondalik(metin))
    if deger < 0:
        raise ValueError("negatif pay")
    return deger


def _il_olcu(metin):
    deger = _IL_Kesir(ondalik(metin))
    if deger <= 0:
        raise ValueError("olcu sifirdan buyuk degil")
    return deger


def _il_adet(kullanilabilir, parca, bosluk):
    """Bir eksende sığan adet: U < P ise 0, değilse ⌊(U + G) / (P + G)⌋ (kesin kesir)."""
    if kullanilabilir < parca:
        return 0
    return (kullanilabilir + bosluk) // (parca + bosluk)


def _il_tam_yaz(sayi):
    metin = str(sayi)
    if not _IL_TAM_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _il_oran_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _IL_Kesir(1, 2)) // 1
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _il_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_il_metin(request[a]) for a in ("sheet_width_column", "sheet_height_column",
                                                    "job_width_column", "job_height_column")]
    if len(set(girdi_adlari)) != 4:
        raise ValueError("girdi sutun adlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in girdi_adlari]

    kesim, bosluk, tutucu, kenar = (_il_pay(request[a]) for a in ("bleed", "gutter", "gripper", "margin"))

    etiketler = request["labels"]
    duz, donuk = _il_metin(etiketler["straight"]), _il_metin(etiketler["rotated"])
    if duz == donuk:
        raise ValueError("etiketler ayni")

    cikti = request["output_columns"]
    cikti_adlari = [_il_metin(cikti[a]) for a in _IL_CIKTILAR]
    if len(set(cikti_adlari)) != len(cikti_adlari):
        raise ValueError("cikti adlari ayni")
    for ad in cikti_adlari:
        yeni_sutun(sutunlar, ad)

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")

    yeni = []
    for satir in satirlar:
        W, H, w, h = (_il_olcu(satir[yer]) for yer in yerler)
        ux, uy = W - 2 * kenar, H - tutucu - kenar
        duz_x = _il_adet(ux, w + 2 * kesim, bosluk)
        duz_y = _il_adet(uy, h + 2 * kesim, bosluk)
        donuk_x = _il_adet(ux, h + 2 * kesim, bosluk)
        donuk_y = _il_adet(uy, w + 2 * kesim, bosluk)
        if donuk_x * donuk_y > duz_x * duz_y:
            nx, ny, yon = donuk_x, donuk_y, donuk
        elif duz_x * duz_y > 0:
            nx, ny, yon = duz_x, duz_y, duz
        else:  # iki yönde de sığmaz: düz etiket, sütun ve satır 0
            nx, ny, yon = 0, 0, duz
        adet = nx * ny
        oran = w * h * adet / (W * H)
        yeni.append(satir + [_il_tam_yaz(nx), _il_tam_yaz(ny), _il_tam_yaz(adet), yon,
                             _il_oran_yaz(oran, basamak)])
    return {"table": {"columns": sutunlar + cikti_adlari, "rows": yeni}}
