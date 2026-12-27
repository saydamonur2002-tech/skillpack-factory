"""Eğitim adımı 4: tümceyi RAR ilkesiyle bütüne eşitleme.

Kullanım (chain/ içinden): python3 egitim/adim4.py   (adım 3'ün çıktısını okur; saniyeler sürer)
Dayanak: RAR ilkesi (rar/RAR.md). Adım 3'te kararlı kök dizisi tam çıkan her tümce bir bütündür: her parça 1,
bağ artı, bütün 1. Ölçülen: kaç tümce bütünlendi; kaç farklı bütün çıktı; hangi farklı tümceler aynı bütüne
eşitlendi (kararlı kökün kabalığı tümce düzeyinde ne kadar birleştiriyor); kaç bütünde "değil" var.
Bu adım yalnız sayar; arşive bir şey yazmaz.
"""
import importlib.util
import json
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent))
from egitim import adim  # noqa: E402


def butunle_becerisi():
    yol = BURASI.parent / "rar" / "beceriler" / "rar-butunle" / "perform.py"
    spec = importlib.util.spec_from_file_location("rar_butunle", yol)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul.perform


def kos():
    butunle = butunle_becerisi()
    satirlar = [json.loads(s) for s in (BURASI / "sonuc" / "kararli-kok-dizileri.jsonl").read_text(encoding="utf-8").splitlines()]
    ozet, gruplar = {}, {}
    for s in satirlar:
        k = ozet.setdefault(s["kademe"], {"kademe": s["kademe"], "tumce": 0, "butun": 0, "bilmiyorum": 0, "degil": 0,
                                          "parca": 0})
        k["tumce"] += 1
        if s["durum"] != "tam":
            k["bilmiyorum"] += 1
            continue
        sozler = adim.sozler(s["tumce"])
        b = butunle({"parcalar": s["dizi"]})
        olumsuz = butunle({"parcalar": sozler})["degil"]
        k["butun"] += b["deger"]
        k["parca"] += b["parca_sayisi"]
        k["degil"] += olumsuz
        gruplar.setdefault(tuple(s["dizi"]), []).append({"kod": s["kod"], "tumce": s["tumce"]})
    liste = [ozet[k] for k in sorted(ozet)]
    ayni = [{"dizi": list(d), "tumceler": t} for d, t in gruplar.items() if len({x["tumce"] for x in t}) > 1]
    toplam = {"tumce": sum(k["tumce"] for k in liste), "butun": sum(k["butun"] for k in liste),
              "farkli_butun": len(gruplar), "farkli_tumce": len({x["tumce"] for t in gruplar.values() for x in t}),
              "ayni_butune_esitlenen_farkli_tumce_kumesi": len(ayni), "degil": sum(k["degil"] for k in liste)}
    (BURASI / "sonuc" / "butun-ozet.json").write_text(
        json.dumps({"kademeler": liste, "toplam": toplam, "ayni_butun": ayni}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    for k in liste:
        print(k)
    print(toplam)
    for a in ayni[:6]:
        print(a["dizi"], sorted({x["tumce"] for x in a["tumceler"]}))
    return toplam


if __name__ == "__main__":
    kos()
