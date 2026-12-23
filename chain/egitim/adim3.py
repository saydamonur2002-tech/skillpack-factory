"""Eğitim adımı 3: tümceden kararlı kök dizisi.

Kullanım (chain/ içinden): python3 egitim/adim3.py        (~5 dakika)
Dayanak: Göktaş, Kökses Teorisi (leibniz/kaynak/kokses.md): kararlı kök = değinge + kökses, tek hece; "isimlere,
fiillere, kavramlara, bağlaçlara ne varsa hepsine kararlı kökler üzerinden geçilir" (s. 31).
Yaptığı: adım 2'deki gibi her sözün en az ekli ayrışımlarını alır (ustanın ölçüsü), her aday kökü kokses-ayir ile
kararlı köküne indirir. Adayların kararlı kökü aynıysa söz "tek"tir; adım 2'de kök belirsiz kalan söz (açıklar:
açık / açıkla; Bir / bir) burada tek kararlı köke iner (aç; bir). Yapıya uymayan kök (ve, su, o) olduğu gibi,
küçük harfle tutulur ve "yapısız" diye işaretlenir. Seçim, tahmin ya da düzeltme yok.

Söz durumu  : tek | belirsiz (adayların kararlı kökleri farklı) | bilmiyorum (söz ayrılamadı)
Tümce durumu: tam (bütün sözler tek) | bilmiyorum
"""
import json
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent))
from egitim import adim  # noqa: E402
from leibniz import zincir  # noqa: E402


def kimlikler(ayrisimlar, kokses):
    """En az ekli ayrışımların kararlı kökleri: sıralı liste [(kimlik, yapılı mı)]."""
    if not ayrisimlar:
        return []
    en_az = min(len(a["ekler"]) for a in ayrisimlar)
    cikan = set()
    for a in ayrisimlar:
        if len(a["ekler"]) == en_az:
            r = kokses({"kok": a["kok"]})
            cikan.add((r["kararli_kok"], True) if r["durum"] == "tamam"
                      else (a["kok"].replace("I", "ı").replace("İ", "i").lower(), False))
    return sorted(cikan)


def soz_adimi(soz, ayrisimlar, kokses):
    k = kimlikler(ayrisimlar, kokses)
    if not k:
        return {"soz": soz, "durum": "bilmiyorum", "kararli_kok": None, "yapili": None}
    if len(k) > 1:
        return {"soz": soz, "durum": "belirsiz", "kararli_kok": None, "yapili": None, "adaylar": [x[0] for x in k]}
    return {"soz": soz, "durum": "tek", "kararli_kok": k[0][0], "yapili": k[0][1]}


def kos():
    ayir, kokses, bellek = zincir.beceri("leibniz-ayir").perform, zincir.beceri("kokses-ayir").perform, {}

    def adim_cikar(soz):
        if soz not in bellek:
            try:
                r = ayir({"soz": soz})
            except (ValueError, OverflowError):
                r = {}
            bellek[soz] = soz_adimi(soz, r.get("ayrisimlar", []), kokses)
        return bellek[soz]

    satirlar, ozet = [], {}
    for t in adim.tumceler():
        adimlar = [adim_cikar(s) for s in adim.sozler(t["tumce"])]
        durum = "tam" if adimlar and all(a["durum"] == "tek" for a in adimlar) else "bilmiyorum"
        satirlar.append({"kademe": t["kademe"], "ders": t["ders"], "kod": t["kod"], "tumce": t["tumce"], "durum": durum,
                         "dizi": [a["kararli_kok"] for a in adimlar] if durum == "tam" else None, "adimlar": adimlar})
        k = ozet.setdefault(t["kademe"], {"kademe": t["kademe"], "tumce": 0, "tam": 0, "bilmiyorum": 0, "soz": 0, "tek": 0,
                                          "tek-yapisiz": 0, "belirsiz": 0, "soz-bilmiyorum": 0})
        k["tumce"] += 1
        k[durum] += 1
        for a in adimlar:
            k["soz"] += 1
            k["soz-bilmiyorum" if a["durum"] == "bilmiyorum" else a["durum"]] += 1
            k["tek-yapisiz"] += a["durum"] == "tek" and not a["yapili"]
    sonuc = BURASI / "sonuc"
    (sonuc / "kararli-kok-dizileri.jsonl").write_text(
        "".join(json.dumps(s, ensure_ascii=False, separators=(",", ":")) + "\n" for s in satirlar), encoding="utf-8")
    liste = [ozet[k] for k in sorted(ozet)]
    (sonuc / "kararli-kok-ozet.json").write_text(json.dumps(liste, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for k in liste:
        print(k, flush=True)
    return liste


if __name__ == "__main__":
    kos()
