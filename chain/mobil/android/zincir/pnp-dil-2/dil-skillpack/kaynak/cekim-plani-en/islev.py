# ---------------------------------------------------------------- işlev
# 0.2.0 (21 Ara): nesne null olabilir; kip olumsuz taşıyabilir.
# Usta (21 Ara 2026): "50 dil de aynı şeyi yapamaz mıyız? mekanizma bu çünkü." "Her dilin kendine özgü gramer ve
#   anlam ilişkileri korunacak."
# KOD (Claude'un yazdığı, ustanın kuralı değil; onay bekliyor): dilden bağımsız cevap ağacını İngilizceye çevirir
#   (Türkçe arka ucun eşi). Kavramın İngilizce sözcüğü İngilizce kümeden (assets/diller/en.json) alınır; bir
#   kavramın birden çok sözcüğü varsa kümede ilk yazılan. Eylem: fiil-cekimi (en, kip kişisi ve zamanı; çekim
#   özneyi de taşır: "I am deleting"). Nesne: ad-cekimi (en) ve önüne belirli tanımlık "the" (Türkçedeki
#   belirtme ekinin karşılığı). İlgi (Türkçe tamlayan) İngilizcede "of" yapısı ister; bu paket onu kurmaz,
#   ilgi varsa bilmiyorum. Kavramın İngilizce sözcüğü yoksa bilmiyorum.


def _kume_oku(dil):
    return json.loads((KOK / "assets" / "diller" / (dil + ".json")).read_text("utf-8"))


def islev_cagri(girdi):
    a = girdi["agac"]
    if a["ilgi"]:
        return {"durum": "bilmiyorum", "neden": "ilgi-yapisi-yok"}
    s = _kume_oku("en")["sozcukler"]
    s = s.get("en", s)
    soz = {}
    for w, k in s.items():
        soz.setdefault(k, w)
    eksik = [k for k in ([a["nesne"]["kavram"]] if a["nesne"] else []) + [e["kavram"] for e in a["eylemler"]] if k not in soz]
    if eksik:
        return {"durum": "bilmiyorum", "neden": "sozcuk-yok", "kavramlar": eksik}
    cagrilar = [{"rol": "yuklem", "paket": "skillpack-dil-fiil-cekimi",
                 "girdi": {"dil": "en", "fiil": soz[e["kavram"]], "kisi": a["kip"]["kisi"],
                           "zaman": a["kip"]["zaman"], "olumsuz": a["kip"].get("olumsuz", False)}, "alan": "cekim", "on": ""}
                for e in a["eylemler"]]
    if a["nesne"]:
      cagrilar.append({"rol": "nesne", "paket": "skillpack-dil-ad-cekimi",
                     "girdi": {"dil": "en", "kok": soz[a["nesne"]["kavram"]], "ekler": []}, "alan": "sozcuk",
                     "on": "the "})
    return {"durum": "kesin", "dil": "en", "cagrilar": cagrilar, "dizme": "skillpack-dil-tumce-dizme"}
