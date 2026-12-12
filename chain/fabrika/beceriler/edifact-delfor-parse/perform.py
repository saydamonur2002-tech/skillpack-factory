import re as _re_ed
from datetime import date as _ed_gun

_ED_ETIKET_DESENI = _re_ed.compile(r"[A-Z]{3}")
_ED_TARIH_DESENI = _re_ed.compile(r"[0-9]{8}")
_ED_SUTUNLAR = ["ship_to", "part", "delivery_date", "quantity"]


def _ed_ayraclar(metin):
    """(bileşen, öğe, ondalık, serbest bırakma, sonlandırıcı, okumanın başlayacağı yer)."""
    if not metin.startswith("UNA"):
        return ":", "+", ".", "?", "'", 0
    if len(metin) < 9:
        raise ValueError("eksik UNA")
    bilesen, oge, ondalik_isareti, serbest, _, son = metin[3:9]
    if len({bilesen, oge, serbest, son}) != 4:
        raise ValueError("UNA ayraclari ayni")
    if ondalik_isareti not in ".," or ondalik_isareti in (bilesen, oge, serbest, son):
        raise ValueError("UNA ondalik isareti")
    return bilesen, oge, ondalik_isareti, serbest, son, 9


def _ed_satir_atla(metin, i):
    while i < len(metin) and metin[i] in "\r\n":
        i += 1
    return i


def _ed_segmentler(metin):
    """Ham metin → [(etiket, öğeler)], öğeler[k-1] = k. öğenin bileşen listesi; ondalık işareti de döner."""
    bilesen, oge, ondalik_isareti, serbest, son, i = _ed_ayraclar(metin)
    i = _ed_satir_atla(metin, i) if i else 0
    ozel = (bilesen, oge, serbest, son)
    segmentler = []
    ogeler, parca, ham_bos = [[]], [], True
    while i < len(metin):
        k = metin[i]
        if k == serbest:
            if i + 1 >= len(metin) or metin[i + 1] not in ozel:
                raise ValueError("gecersiz serbest birakma")
            parca.append(metin[i + 1])
            i += 2
            ham_bos = False
            continue
        if k == son:
            if ham_bos:
                raise ValueError("bos segment")
            ogeler[-1].append("".join(parca))
            etiket = ogeler[0]
            if len(etiket) != 1 or not _ED_ETIKET_DESENI.fullmatch(etiket[0]):
                raise ValueError("gecersiz etiket")
            if etiket[0] == "UNA":
                raise ValueError("UNA yerinde degil")
            segmentler.append((etiket[0], ogeler[1:]))
            ogeler, parca, ham_bos = [[]], [], True
            i = _ed_satir_atla(metin, i + 1)
            continue
        ham_bos = False
        if k == oge:
            ogeler[-1].append("".join(parca))
            ogeler.append([])
            parca = []
        elif k == bilesen:
            ogeler[-1].append("".join(parca))
            parca = []
        else:
            parca.append(k)
        i += 1
    if not ham_bos or not segmentler:
        raise ValueError("sonlandirici ile bitmiyor")
    return segmentler, ondalik_isareti


def _ed_al(ogeler, oge_no, bilesen_no):
    """Öğe/bileşen (1'den numaralı); yoksa None."""
    if oge_no > len(ogeler) or bilesen_no > len(ogeler[oge_no - 1]):
        return None
    return ogeler[oge_no - 1][bilesen_no - 1]


def _ed_tarih(ogeler):
    tarih, bicim = _ed_al(ogeler, 1, 2), _ed_al(ogeler, 1, 3)
    if bicim != "102" or tarih is None or not _ED_TARIH_DESENI.fullmatch(tarih):
        raise ValueError("gecersiz tarih")
    gun = _ed_gun(int(tarih[0:4]), int(tarih[4:6]), int(tarih[6:8]))  # yıl 0 ya da olmayan gün → ValueError
    return gun.isoformat()


def perform(request):
    if not isinstance(request, dict) or set(request) != {"message"} or not isinstance(request["message"], str):
        raise ValueError("istek alanlari")
    segmentler, ondalik_isareti = _ed_segmentler(request["message"])
    miktar_deseni = _re_ed.compile(r"[0-9]{1,32}(?:" + _re_ed.escape(ondalik_isareti) + r"[0-9]{1,8})?")

    unh = [j for j, (etiket, _) in enumerate(segmentler) if etiket == "UNH"]
    if len(unh) != 1 or _ed_al(segmentler[unh[0]][1], 2, 1) != "DELFOR":
        raise ValueError("UNH")
    okunan = []
    for etiket, ogeler in segmentler[unh[0] + 1:]:
        if etiket == "UNT":
            break
        okunan.append((etiket, ogeler))

    yeni = []
    sevk_yeri, parca_no = "", None
    acik = None  # açık QTY+113: [miktar, görülen DTM+2 sayısı]

    def kapat():
        if acik is not None and acik[1] != 1:
            raise ValueError("QTY+113 tam olarak bir DTM+2 ile izlenmeli")

    for etiket, ogeler in okunan:
        if etiket in ("NAD", "LIN", "QTY"):
            kapat()
            acik = None
        if etiket == "NAD":
            if _ed_al(ogeler, 1, 1) == "ST":
                sevk_yeri = _ed_al(ogeler, 2, 1) or ""
        elif etiket == "LIN":
            parca_no = _ed_al(ogeler, 3, 1)
            if not parca_no:
                raise ValueError("LIN parca numarasi yok")
        elif etiket == "QTY":
            if _ed_al(ogeler, 1, 1) == "113":
                miktar = _ed_al(ogeler, 1, 2)
                if miktar is None or not miktar_deseni.fullmatch(miktar):
                    raise ValueError("gecersiz miktar")
                if parca_no is None:
                    raise ValueError("LIN'siz QTY+113")
                acik = [miktar.replace(ondalik_isareti, "."), 0]
        elif etiket == "DTM":
            if _ed_al(ogeler, 1, 1) == "2":
                tarih = _ed_tarih(ogeler)
                if acik is not None:
                    acik[1] += 1
                    if acik[1] > 1:
                        raise ValueError("birden cok DTM+2")
                    yeni.append([sevk_yeri, parca_no, tarih, acik[0]])
    kapat()
    return {"table": {"columns": list(_ED_SUTUNLAR), "rows": yeni}}
