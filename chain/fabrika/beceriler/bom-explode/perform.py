from fractions import Fraction as _BomKesir

_BOM_SUTUNLAR = ["component", "level", "total_quantity"]


def _bom_istek_denetle(request, alanlar):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(alanlar):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _bom_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _bom_yaz(deger):
    """Kesin pozitif kesir → gerekirse 8 basamağa half_up, en kısa biçim; 32 tam basamağı aşarsa ValueError."""
    olcek = 10 ** 8
    birim = deger * olcek
    if birim.denominator != 1:
        birim = (birim + _BomKesir(1, 2)).__floor__()  # pozitif: tam yarıda sıfırdan uzağa
    else:
        birim = birim.numerator
    tam, kesir = divmod(birim, olcek)
    metin = str(tam)
    if kesir:
        metin += "." + f"{kesir:08d}".rstrip("0")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _bom_istek_denetle(request, ("table", "parent_column", "child_column", "quantity_column", "item", "quantity"))
    ust_adi = _bom_ad(request["parent_column"])
    alt_adi = _bom_ad(request["child_column"])
    miktar_adi = _bom_ad(request["quantity_column"])
    if len({ust_adi, alt_adi, miktar_adi}) != 3:
        raise ValueError("sutun adlari ayni")
    urun, istenen = request["item"], ondalik(request["quantity"])
    if not isinstance(urun, str):
        raise ValueError("item metin degil")
    if istenen <= 0:
        raise ValueError("quantity pozitif degil")
    sutunlar, satirlar = tablo_ac(request["table"])
    p_yer = sutun_yeri(sutunlar, ust_adi)
    c_yer = sutun_yeri(sutunlar, alt_adi)
    q_yer = sutun_yeri(sutunlar, miktar_adi)

    baglar = {}  # parent → {child: toplam bağ miktarı} (ekleme sırası korunur)
    dugumler = {}
    for satir in satirlar:
        ust, alt = satir[p_yer], satir[c_yer]
        if ust == "" or alt == "":
            raise ValueError("bos urun")
        miktar = ondalik(satir[q_yer])
        if miktar <= 0:
            raise ValueError("bag miktari pozitif degil")
        cocuklar = baglar.setdefault(ust, {})
        cocuklar[alt] = cocuklar.get(alt, 0) + _BomKesir(miktar)
        dugumler.setdefault(ust, None)
        dugumler.setdefault(alt, None)
    if urun not in baglar:
        raise ValueError("item parent olarak yok")

    # Bütün grafta döngü denetimi ve topolojik sıra (Kahn; özyinelemesiz; kendine bağ da yakalanır)
    giris = dict.fromkeys(dugumler, 0)
    for cocuklar in baglar.values():
        for alt in cocuklar:
            giris[alt] += 1
    sira = [d for d in dugumler if giris[d] == 0]
    k = 0
    while k < len(sira):
        for alt in baglar.get(sira[k], {}):
            giris[alt] -= 1
            if giris[alt] == 0:
                sira.append(alt)
        k += 1
    if len(sira) != len(dugumler):
        raise ValueError("dongu")

    toplam = {urun: _BomKesir(istenen)}
    seviye = {urun: 0}
    for dugum in sira:
        if dugum not in toplam:
            continue  # item'dan ulaşılmıyor (henüz ulaşılmadıysa topolojik sırada artık ulaşılamaz)
        for alt, miktar in baglar.get(dugum, {}).items():
            toplam[alt] = toplam.get(alt, 0) + toplam[dugum] * miktar
            seviye[alt] = max(seviye.get(alt, 0), seviye[dugum] + 1)

    bilesenler = sorted((seviye[d], d) for d in toplam if d != urun)
    yeni = [[d, str(s), _bom_yaz(toplam[d])] for s, d in bilesenler]
    return {"table": {"columns": list(_BOM_SUTUNLAR), "rows": yeni}}
