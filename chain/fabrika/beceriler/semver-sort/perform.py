import re as _re_semver
from functools import cmp_to_key as _sv_cmp_to_key

_SV_ZORUNLU = ("table", "column", "direction")
_SV_YENI_ALANLAR = ("major_column", "minor_column", "patch_column", "prerelease_column", "build_column",
                    "rank_column")
_SV_BOSLUKLAR = frozenset(" \t\n\r")
_SV_TANIMLAYICI = r"[0-9A-Za-z-]+"
_SV_DESEN = _re_semver.compile(
    r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
    r"(?:-(" + _SV_TANIMLAYICI + r"(?:\." + _SV_TANIMLAYICI + r")*))?"
    r"(?:\+(" + _SV_TANIMLAYICI + r"(?:\." + _SV_TANIMLAYICI + r")*))?")
_SV_SAYISAL = _re_semver.compile(r"[0-9]+")
_SV_EN_COK_BASAMAK = 32


def _sv_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_SV_ZORUNLU) <= set(request) <= set(_SV_ZORUNLU) | set(
            _SV_YENI_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _sv_ad(deger):
    """Boş olmayan ve boşluk/sekme/LF/CR dışında en az bir karakter içeren metin; kırpma yok."""
    if not isinstance(deger, str) or not deger or all(c in _SV_BOSLUKLAR for c in deger):
        raise ValueError("sutun adi")
    return deger


def _sv_ayristir(metin):
    """Sürüm metni → (çekirdek tamsayıları, çekirdek yazımları, ön sürüm listesi ya da None, ön sürüm, derleme)."""
    if not isinstance(metin, str):
        raise ValueError("surum metin degil")
    eslesme = _SV_DESEN.fullmatch(metin)
    if eslesme is None:
        raise ValueError("surum sozdizimi")
    ana, alt, yama, on, derleme = eslesme.groups()
    for parca in (ana, alt, yama):
        if len(parca) > _SV_EN_COK_BASAMAK:
            raise ValueError("cekirdek basamak siniri")
    tanimlayicilar = None
    if on is not None:
        tanimlayicilar = []
        for tanim in on.split("."):
            if _SV_SAYISAL.fullmatch(tanim):
                if (len(tanim) > 1 and tanim[0] == "0") or len(tanim) > _SV_EN_COK_BASAMAK:
                    raise ValueError("sayisal on surum tanimlayicisi")
                tanimlayicilar.append((0, int(tanim), ""))
            else:
                tanimlayicilar.append((1, 0, tanim))
    return ((int(ana), int(alt), int(yama)), (ana, alt, yama), tanimlayicilar,
            "" if on is None else on, "" if derleme is None else derleme)


def _sv_karsilastir(a, b):
    """SemVer 2.0.0 önceliği: -1, 0, 1. Derleme üst verisi katılmaz."""
    if a[0] != b[0]:
        return -1 if a[0] < b[0] else 1
    on_a, on_b = a[2], b[2]
    if on_a is None or on_b is None:
        if on_a is None and on_b is None:
            return 0
        return 1 if on_a is None else -1
    for x, y in zip(on_a, on_b):
        if x != y:  # (tür, sayı, metin): sayısal (0) < harf-sayılı (1); metin ASCII, str sırası = bayt sırası
            return -1 if x < y else 1
    if len(on_a) != len(on_b):
        return -1 if len(on_a) < len(on_b) else 1
    return 0


def perform(request):
    _sv_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    s_yer = sutun_yeri(sutunlar, _sv_ad(request["column"]))
    yon = request["direction"]
    if yon not in ("asc", "desc") or not isinstance(yon, str):
        raise ValueError("bilinmeyen yon")
    yeni_adlar = []
    for alan in _SV_YENI_ALANLAR:
        if alan in request:
            ad = _sv_ad(request[alan])
            yeni_sutun(sutunlar, ad)
            if ad in yeni_adlar:
                raise ValueError("yeni sutun adlari ayni")
            yeni_adlar.append(ad)

    kayitlar = [(_sv_ayristir(satir[s_yer]), satir) for satir in satirlar]
    isaret = 1 if yon == "asc" else -1
    sirali = sorted(kayitlar, key=_sv_cmp_to_key(lambda a, b: isaret * _sv_karsilastir(a[0], b[0])))  # kararlı

    yeni = []
    for sira, (surum, satir) in enumerate(sirali, 1):
        ekler = {"major_column": surum[1][0], "minor_column": surum[1][1], "patch_column": surum[1][2],
                 "prerelease_column": surum[3], "build_column": surum[4], "rank_column": str(sira)}
        yeni.append(satir + [ekler[alan] for alan in _SV_YENI_ALANLAR if alan in request])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
