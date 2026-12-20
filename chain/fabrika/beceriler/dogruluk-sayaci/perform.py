import json as _json

GUVENILIR, ZANNI, GUNDELIK = (1, 2, 3), (4, 5), (6,)


def _coz(metin, ad):
    try:
        deger = _json.loads(metin)
    except ValueError:
        raise ValueError(ad + " JSON degil")
    return deger


def _veri(kosu, veri_adimi):
    """(veri_geldi, kanit). Kanit: blob-ozeti (veri alma adimi paketin sha denetimiyle gecti) ya da servis-http-200."""
    if veri_adimi:
        for adim in kosu.get("steps") or []:
            if isinstance(adim, dict) and adim.get("id") == veri_adimi:
                denemeler = adim.get("attempts") or []
                if denemeler and isinstance(denemeler[-1], dict) and denemeler[-1].get("exit_code") == 0:
                    return True, "blob-ozeti"
        return False, None
    servis = kosu.get("service")
    if isinstance(servis, dict):
        for c in servis.get("cagrilar") or []:
            if isinstance(c, dict) and c.get("kod") == "TAMAM" and c.get("http") == 200:
                return True, "servis-http-200"
    return False, None


def perform(request):
    kosu = _coz(request["kosu_kaydi"], "kosu_kaydi")
    if not isinstance(kosu, dict) or kosu.get("log_format") != "skillchain-run/0.2":
        raise ValueError("kosu kaydi bicimi")
    durum = kosu.get("status")
    if durum not in ("completed", "stopped", "failed", "cancelled", "rejected", "service_failed"):
        raise ValueError("kosu durumu")
    beklenen = _coz(request["beklenen_metni"], "beklenen_metni")
    if not isinstance(beklenen, dict):
        raise ValueError("beklenen")
    if "monthly_totals" in beklenen:
        sorular = []
        for m in beklenen["monthly_totals"]:
            if not (isinstance(m, dict) and isinstance(m.get("month"), str) and isinstance(m.get("total"), str)):
                raise ValueError("beklenen satiri")
            sorular.append((m["month"], m["total"]))
        if not sorular or len({s for s, _ in sorular}) != len(sorular):
            raise ValueError("beklenen sorulari")
        durmali = False
    elif "columns" in beklenen and "rows" in beklenen:
        if not set(beklenen) <= {"columns", "rows", "aciklama", "sayfa", "ek_kitaplar"}:
            raise ValueError("beklenen tablo alanlari")
        if not (isinstance(beklenen["columns"], list) and isinstance(beklenen["rows"], list) and beklenen["rows"]):
            raise ValueError("beklenen tablo")
        sorular = [("satir-%d" % (i + 1), _json.dumps(r, ensure_ascii=False)) for i, r in enumerate(beklenen["rows"])]
        durmali = "tablo"
    elif beklenen.get("durum") == "stopped" and isinstance(beklenen.get("durdugu_adim"), str) and len(beklenen) == 2:
        sorular, durmali = [("durma", None)], True
    else:
        raise ValueError("beklenen bicimi")
    cevaplar = {}
    tablo = durmali == "tablo"
    if tablo:
        durmali = False
    if request["cevap_metni"] != "" and tablo:
        t = _coz(request["cevap_metni"], "cevap_metni")
        if not (isinstance(t, dict) and isinstance(t.get("columns"), list) and isinstance(t.get("rows"), list)):
            raise ValueError("cevap tablosu")
        ayni_sutun = t["columns"] == beklenen["columns"]
        for i, r in enumerate(t["rows"]):
            cevaplar["satir-%d" % (i + 1)] = _json.dumps(r, ensure_ascii=False) if ayni_sutun else "sutunlar-farkli"
        fazla = max(0, len(t["rows"]) - len(sorular))
    elif request["cevap_metni"] != "":
        liste = _coz(request["cevap_metni"], "cevap_metni")
        if not isinstance(liste, list):
            raise ValueError("cevap")
        for m in liste:
            if not (isinstance(m, dict) and isinstance(m.get("month"), str) and isinstance(m.get("total"), str)):
                raise ValueError("cevap satiri")
            if m["month"] in cevaplar:
                raise ValueError("cevap tekrar")
            cevaplar[m["month"]] = m["total"]
    seviye = request["kaynak_seviyesi"]
    geldi, kanit = _veri(kosu, request["veri_adimi"])
    satirlar = []
    toplam = {"soru": 0, "dogru": 0, "K": 0, "Z": 0, "B": 0, "YANLIS": 0, "sayilmaz": 0}
    for soru, bek in sorular:
        if not geldi:
            cevap, sinif, neden = None, "B", "veri-yok"
        elif durum != "completed":
            cevap, sinif = None, "B"
            neden = "zincir-durdu:" + str(kosu.get("stopped_at"))
            if durmali and kosu.get("stopped_at") == beklenen["durdugu_adim"]:
                neden += ":beklenen"
        elif durmali:
            cevap, sinif, neden = None, "YANLIS", "durmaliydi"
        elif soru not in cevaplar:
            cevap, sinif, neden = None, "B", "cevapta-yok"
        else:
            cevap = cevaplar[soru]
            sinif, neden = ("dogru", "beklenenle-ayni") if cevap == bek else ("YANLIS", "beklenenden-farkli")
        guven = None
        if sinif == "dogru":
            if seviye in GUNDELIK:
                guven = "sayilmaz"
            elif seviye in GUVENILIR:
                guven = "K"
            else:
                guven = "Z"
        toplam["soru"] += 1
        toplam[sinif] += 1
        if guven:
            toplam[guven] += 1
        satirlar.append({"soru": soru, "beklenen": bek, "cevap": cevap, "sinif": sinif, "guven": guven,
                         "neden": neden, "veri_kaniti": kanit})
    if tablo and geldi and durum == "completed" and request["cevap_metni"] != "":
        for j in range(fazla):
            soru = "satir-%d" % (len(sorular) + j + 1)
            toplam["soru"] += 1
            toplam["YANLIS"] += 1
            satirlar.append({"soru": soru, "beklenen": None, "cevap": cevaplar[soru], "sinif": "YANLIS", "guven": None,
                             "neden": "fazla-satir", "veri_kaniti": kanit})
    return {"kaynak_seviyesi": seviye, "kosu_durumu": durum, "satirlar": satirlar, "toplam": toplam}
