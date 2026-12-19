from bisect import bisect_right as _ob_bisect_right
from fractions import Fraction as _ObKesir

_OB_GELMEYEN_DESENI = _re.compile(r"[0-9]{1,32}")
_OB_ALANLAR = ("table", "no_show_column", "empty_room_cost", "denied_guest_cost", "max_overbook", "decimals",
               "output_columns", "flag_labels")
_OB_CIKTI_ANAHTARLARI = ("overbook", "expected_empty_rooms", "expected_denied_guests", "expected_cost", "best")
_OB_ETIKET_ANAHTARLARI = ("best", "other")
_OB_BOSLUKLAR = frozenset(" \t\n\r")
_OB_TAM_SINIRI = 10 ** 32


def _ob_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_OB_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ob_tam(deger, alt, ust):
    """JSON tam sayısı (bool ve kayan nokta değil), alt ≤ değer ≤ ust."""
    if type(deger) is not int or not alt <= deger <= ust:
        raise ValueError("tam sayi degil ya da aralik disi")
    return deger


def _ob_maliyet(metin):
    deger = _ObKesir(ondalik(metin))
    if deger <= 0:
        raise ValueError("maliyet pozitif degil")
    return deger


def _ob_metin(deger):
    """Boş olmayan, yalnız U+0020/U+0009/U+000A/U+000D'den oluşmayan dizgi."""
    if not isinstance(deger, str) or not deger or all(c in _OB_BOSLUKLAR for c in deger):
        raise ValueError("bos ya da yalniz bosluk")
    return deger


def _ob_sozluk(deger, anahtarlar):
    if not isinstance(deger, dict) or set(deger) != set(anahtarlar):
        raise ValueError("anahtar kumesi")
    sonuc = [_ob_metin(deger[a]) for a in anahtarlar]
    if len(set(sonuc)) != len(sonuc):
        raise ValueError("ayni ad")
    return sonuc


def _ob_yaz(deger, basamak):
    """Kesin değer (≥ 0) → half_up ile `basamak` kesir basamağı; tam kısım ≥ 10^32 ise ValueError."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _ObKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= _OB_TAM_SINIRI:
        raise ValueError("tam kisim 32 basamagi asiyor")
    return f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)


def perform(request):
    _ob_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    if not satirlar:
        raise ValueError("satirsiz tablo")
    ad = request["no_show_column"]
    if not isinstance(ad, str):
        raise ValueError("sutun adi")
    yer = sutun_yeri(sutunlar, ad)
    gelmeyenler = []
    for satir in satirlar:
        hucre = satir[yer]
        if not _OB_GELMEYEN_DESENI.fullmatch(hucre):
            raise ValueError("gelmeyen hucresi")
        gelmeyenler.append(int(hucre, 10))
    bos_maliyet = _ob_maliyet(request["empty_room_cost"])
    geri_maliyet = _ob_maliyet(request["denied_guest_cost"])
    ust = _ob_tam(request["max_overbook"], 0, 1000)
    basamak = _ob_tam(request["decimals"], 0, 8)
    cikti_adlari = _ob_sozluk(request["output_columns"], _OB_CIKTI_ANAHTARLARI)
    en_iyi_etiket, diger_etiket = _ob_sozluk(request["flag_labels"], _OB_ETIKET_ANAHTARLARI)

    m = len(gelmeyenler)
    sirali = sorted(gelmeyenler)
    onek = [0]  # onek[i] = sirali[:i] toplamı
    for n in sirali:
        onek.append(onek[-1] + n)
    toplam = onek[-1]

    adaylar = []  # (b, E_bos, E_geri, C) kesin
    for b in range(ust + 1):
        k = _ob_bisect_right(sirali, b)  # N ≤ b olan gün sayısı
        bos_pay = (toplam - onek[k]) - b * (m - k)  # Σ max(N − b, 0)
        geri_pay = b * k - onek[k]  # Σ max(b − N, 0)
        e_bos = _ObKesir(bos_pay, m)
        e_geri = _ObKesir(geri_pay, m)
        adaylar.append((b, e_bos, e_geri, bos_maliyet * e_bos + geri_maliyet * e_geri))

    en_iyi = adaylar[0]
    for aday in adaylar[1:]:
        if aday[3] < en_iyi[3]:  # eşitlikte önceki (küçük b) kalır
            en_iyi = aday

    yeni = []
    for b, e_bos, e_geri, maliyet in adaylar:
        yeni.append([str(b), _ob_yaz(e_bos, basamak), _ob_yaz(e_geri, basamak), _ob_yaz(maliyet, basamak),
                     en_iyi_etiket if b == en_iyi[0] else diger_etiket])
    return {"table": {"columns": cikti_adlari, "rows": yeni}}
