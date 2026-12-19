_DMFT_ALANLAR = ("table", "patient_column", "tooth_column", "status_column", "decayed_label", "missing_label",
                 "filled_label", "d_column", "m_column", "f_column", "dmft_column")


def _dmft_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_DMFT_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _dmft_metin(deger):
    """Boş olmayan metin (ad ya da etiket); yalnız boşluk geçerlidir, kırpma yok."""
    if not isinstance(deger, str) or not deger:
        raise ValueError("bos ya da metin degil")
    return deger


def _dmft_farkli(degerler):
    if len(set(degerler)) != len(degerler):
        raise ValueError("ayni ad ya da etiket")


def perform(request):
    _dmft_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    hasta_adi = _dmft_metin(request["patient_column"])
    dis_adi = _dmft_metin(request["tooth_column"])
    durum_adi = _dmft_metin(request["status_column"])
    _dmft_farkli((hasta_adi, dis_adi, durum_adi))
    h_yer = sutun_yeri(sutunlar, hasta_adi)
    t_yer = sutun_yeri(sutunlar, dis_adi)
    s_yer = sutun_yeri(sutunlar, durum_adi)
    etiketler = tuple(_dmft_metin(request[a]) for a in ("decayed_label", "missing_label", "filled_label"))
    _dmft_farkli(etiketler)
    cikis = [hasta_adi] + [_dmft_metin(request[a]) for a in ("d_column", "m_column", "f_column", "dmft_column")]
    _dmft_farkli(cikis)  # çıkış yeni tablodur: girdi sütun adlarıyla çakışması serbest

    sayac = {}  # hasta → [D, M, F]; dict ekleme sırası = ilk görülme sırası
    disler = set()  # (hasta, diş) çiftleri; yalnız üyelik için, yineleme sırası kullanılmaz
    for satir in satirlar:
        hasta, dis, durum = satir[h_yer], satir[t_yer], satir[s_yer]
        if hasta == "" or dis == "" or durum == "":
            raise ValueError("bos hucre")
        if (hasta, dis) in disler:
            raise ValueError("dis iki kez")
        disler.add((hasta, dis))
        sayi = sayac.setdefault(hasta, [0, 0, 0])
        for i, etiket in enumerate(etiketler):
            if durum == etiket:
                sayi[i] += 1
    yeni = [[hasta, str(d), str(m), str(f), str(d + m + f)] for hasta, (d, m, f) in sayac.items()]
    return {"table": {"columns": cikis, "rows": yeni}}
