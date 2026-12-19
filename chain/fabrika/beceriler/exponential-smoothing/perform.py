# Kesin hesap ölçekli tam sayıyla: S = pay / 10^olcek (pay tam sayı); ara değer hiç yuvarlanmaz.


def _es_istek_denetle(request, zorunlu, secimli=()):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(zorunlu) <= set(request) <= set(zorunlu) | set(secimli):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _es_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _es_sekiz(metin):
    """Ondalık metin → 10^8 ölçekli tam sayı (kesin; desen en çok 8 kesir basamağına izin verir)."""
    deger = ondalik(metin)
    return int(deger.scaleb(8, BAGLAM))


class _EsDurum:
    """Bir serinin son düzeltilmiş değeri: pay / kuvvet, kuvvet = 10^olcek; son yuvarlanmış metin."""
    __slots__ = ("pay", "olcek", "kuvvet", "metin")


def _es_yaz(pay, kuvvet, basamak):
    """pay / kuvvet (kuvvet = 10^k, k ≥ basamak varsayılmaz) → `basamak` kesir basamağı, half_up (sıfırdan uzağa)."""
    mutlak = -pay if pay < 0 else pay
    bolum, kalan = divmod(mutlak * 10 ** basamak, kuvvet)
    if 2 * kalan >= kuvvet:
        bolum += 1
    if bolum and pay < 0:
        isaret = "-"
    else:
        isaret = ""
    olcek = 10 ** basamak
    if basamak == 0:
        metin = f"{isaret}{bolum}"
    else:
        metin = f"{isaret}{bolum // olcek}.{bolum % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _es_istek_denetle(request, ("table", "value_column", "alpha", "output_column", "decimals"),
                      ("forecast_column", "group_column", "initial"))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    alfa = _es_sekiz(request["alpha"])  # α·10^8
    if not 0 < alfa <= 10 ** 8:
        raise ValueError("alpha aralik disi")
    alfa_basamak = 8
    while alfa_basamak > 0 and alfa % 10 == 0:
        alfa //= 10
        alfa_basamak -= 1
    alfa_kuvvet = 10 ** alfa_basamak
    tumleyen = alfa_kuvvet - alfa  # (1 − α)·10^alfa_basamak
    baslangic = _es_sekiz(request["initial"]) if "initial" in request else None

    sutunlar, satirlar = tablo_ac(request["table"])
    deger_adi = _es_ad(request["value_column"])
    d_yer = sutun_yeri(sutunlar, deger_adi)
    g_yer = None
    if "group_column" in request:
        grup_adi = _es_ad(request["group_column"])
        g_yer = sutun_yeri(sutunlar, grup_adi)
        if grup_adi == deger_adi:
            raise ValueError("grup ve deger sutunu ayni")
    cikti_adi = _es_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    ekler = [cikti_adi]
    if "forecast_column" in request:
        tahmin_adi = _es_ad(request["forecast_column"])
        yeni_sutun(sutunlar, tahmin_adi)
        if tahmin_adi == cikti_adi:
            raise ValueError("cikti adlari ayni")
        ekler.append(tahmin_adi)
    tahminli = len(ekler) == 2

    seriler = {}  # grup anahtarı → _EsDurum (dict ekleme sırası; yalnız anahtarla erişilir)
    sekiz_kuvvet = 10 ** 8
    yeni = []
    for satir in satirlar:
        x = _es_sekiz(satir[d_yer])
        anahtar = satir[g_yer] if g_yer is not None else None
        durum = seriler.get(anahtar)
        if durum is None:
            durum = _EsDurum()
            durum.pay = baslangic if baslangic is not None else x
            durum.olcek, durum.kuvvet = 8, sekiz_kuvvet
            onceki_metin = ""
            seriler[anahtar] = durum
        else:
            onceki_metin = durum.metin
            # S_t = α·x_t + (1 − α)·S_{t−1}; x ve S ortak ölçeğe (en az 8) getirilir.
            if durum.olcek >= 8:
                x_pay = x * (durum.kuvvet // sekiz_kuvvet)
                s_pay, olcek, kuvvet = durum.pay, durum.olcek, durum.kuvvet
            else:
                x_pay = x
                s_pay = durum.pay * (sekiz_kuvvet // durum.kuvvet)
                olcek, kuvvet = 8, sekiz_kuvvet
            durum.pay = alfa * x_pay + tumleyen * s_pay
            durum.olcek, durum.kuvvet = olcek + alfa_basamak, kuvvet * alfa_kuvvet
        durum.metin = _es_yaz(durum.pay, durum.kuvvet, basamak)
        yeni.append(satir + ([durum.metin, onceki_metin] if tahminli else [durum.metin]))
    return {"table": {"columns": sutunlar + ekler, "rows": yeni}}
