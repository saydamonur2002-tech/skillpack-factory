from fractions import Fraction as _TbFraction

_TB_ALANLAR = ("table", "account_column", "debit_column", "credit_column", "tolerance", "balance_column",
               "side_column", "total_label", "decimals")


def _tb_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_TB_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _tb_dolu_metin(deger):
    """JSON dizgisi, boş değil, yalnız boşluktan (str.isspace) oluşmuyor."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("bos ya da yalniz bosluk")
    return deger


def _tb_negatif_degil(metin):
    """Ondalık metin → kesin Fraction, ≥ 0 (-0 sıfırdır)."""
    deger = _TbFraction(ondalik(metin))
    if deger < 0:
        raise ValueError("negatif tutar")
    return deger


def _tb_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz; desen dışı ValueError."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _TbFraction(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    metin = f"{isaret}{birim // olcek}" + (f".{birim % olcek:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _tb_yon(bakiye):
    return "borc" if bakiye > 0 else "alacak" if bakiye < 0 else "sifir"


def perform(request):
    _tb_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    hesap_adi, borc_adi, alacak_adi = request["account_column"], request["debit_column"], request["credit_column"]
    for ad in (hesap_adi, borc_adi, alacak_adi):
        if not isinstance(ad, str):
            raise ValueError("sutun adi")
    h_yer = sutun_yeri(sutunlar, hesap_adi)
    b_yer = sutun_yeri(sutunlar, borc_adi)
    a_yer = sutun_yeri(sutunlar, alacak_adi)
    if len({h_yer, b_yer, a_yer}) != 3:
        raise ValueError("girdi sutunlari ayni")
    bakiye_adi = _tb_dolu_metin(request["balance_column"])
    yon_adi = _tb_dolu_metin(request["side_column"])
    yeni_sutun(sutunlar, bakiye_adi)
    yeni_sutun(sutunlar, yon_adi)
    if bakiye_adi == yon_adi:
        raise ValueError("cikti adlari ayni")
    tolerans_metni = request["tolerance"]
    if not isinstance(tolerans_metni, str):
        raise ValueError("tolerans metin degil")
    tolerans = _tb_negatif_degil(tolerans_metni)
    etiket = _tb_dolu_metin(request["total_label"])
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    toplam_borc, toplam_alacak = _TbFraction(0), _TbFraction(0)
    yeni = []
    for satir in satirlar:
        hesap = satir[h_yer]
        if not hesap or hesap.isspace():
            raise ValueError("hesap bos")
        if hesap == etiket:
            raise ValueError("toplam etiketi hesap sutununda var")
        borc = _tb_negatif_degil(satir[b_yer])
        alacak = _tb_negatif_degil(satir[a_yer])
        toplam_borc += borc
        toplam_alacak += alacak
        bakiye = borc - alacak
        yeni.append(satir + [_tb_yaz(bakiye, basamak), _tb_yon(bakiye)])

    fark = toplam_borc - toplam_alacak
    ozet = [""] * len(sutunlar)
    ozet[h_yer] = etiket
    ozet[b_yer] = _tb_yaz(toplam_borc, basamak)
    ozet[a_yer] = _tb_yaz(toplam_alacak, basamak)
    yeni.append(ozet + [_tb_yaz(fark, basamak), "denge" if abs(fark) <= tolerans else "dengesiz"])
    return {"table": {"columns": sutunlar + [bakiye_adi, yon_adi], "rows": yeni}}
