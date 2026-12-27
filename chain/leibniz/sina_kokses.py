"""Kökses Teorisi'nin sınanabilir iddialarını kaynak sözlükteki bütün kökler üzerinde ölçer.

Kullanım (chain/ içinden): python3 leibniz/sina_kokses.py
Veri: veri/kokler.tsv (TRmorph). Kökler sözlük sınıfına göre dört kümeye ayrılır: eylem (V…), ad (N…), sıfat
(Adj…), özel ad (NP…). Kümeyi sözlüğün kendi sınıf adı belirler; hiçbir köke elle köken ya da küme atanmaz.
Yalnız harften oluşan kökler sayılır; her kök bir kez (küçük harfle).
Ölçülen iddialar (kitabın sözleri leibniz/kaynak/kokses-sinama.md içinde):
  yapi    kök (ünsüz +) ünlü + ünsüz ile başlar            -> kararlı kök çıkarılabilir
  tek     kökün tamamı kararlı köktür (tek hece)
  uyum    çok ünlülü kökte bütün ünlüler köksesin ünlüsüyle aynı sıradandır (kalın / ince)
  akis    ikinci ünlü darsa köksesin ünlüsünden akar: a,ı -> ı; e,i -> i; o,u -> u; ö,ü -> ü
  r, n    r ya da n ile başlayan kök sayısı
"""
import collections
import json
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent))
from leibniz import zincir  # noqa: E402

KALIN, INCE, DAR = "aıouâû", "eiöüî", "ıiuü"
AKIS = {"a": "ı", "ı": "ı", "e": "i", "i": "i", "o": "u", "u": "u", "ö": "ü", "ü": "ü"}
KUMELER = (("eylem", ("V",)), ("ad", ("N", "Ntime", "Nfamily", "N_unit", "Ncomp")), ("sıfat", ("Adj",)),
           ("özel ad", ("NP", "NPperson", "NPcomp")))


def kume(sinif):
    for ad, basi in KUMELER:
        if sinif in basi or (ad == "eylem" and sinif.startswith("V_")) or (ad == "sıfat" and sinif.startswith("Adj")):
            return ad
    return None


def olc():
    ayir, kokses = zincir.beceri("leibniz-ayir"), zincir.beceri("kokses-ayir")
    simgele = ayir._yukle()["simgele"]
    kokler = collections.defaultdict(set)
    for satir in (BURASI / "veri" / "kokler.tsv").read_text(encoding="utf-8").splitlines():
        ust, _, sinif = satir.split("\t")
        k = kume(sinif)
        if k and "<" not in ust:
            kok = kokses.kucuk(ayir._kok_yaz(simgele(ust)))
            if kok and all(c in kokses.UNLU or c in kokses.UNSUZ for c in kok):
                kokler[k].add(kok)
    sonuc, gruplar = [], {}
    for ad, _ in KUMELER:
        s = collections.Counter()
        grup = collections.defaultdict(list)
        for kok in sorted(kokler[ad]):
            s["kok"] += 1
            s["r"] += kok[0] == "r"
            s["n"] += kok[0] == "n"
            r = kokses.perform({"kok": kok})
            if r["durum"] == "tamam":
                s["yapi"] += 1
                s["tek"] += r["kalan"] == ""
                grup[r["kararli_kok"]].append(kok)
            unluler = [c for c in kok if c in kokses.UNLU]
            if len(unluler) >= 2:
                s["cok_unlu"] += 1
                s["uyum"] += all((u in KALIN) == (unluler[0] in KALIN) for u in unluler)
                if unluler[1] in DAR and unluler[0] in AKIS:
                    s["dar_ikinci"] += 1
                    s["akis"] += unluler[1] == AKIS[unluler[0]]
        s["kararli_kok"] = len(grup)
        sonuc.append(dict(kume=ad, **s))
        gruplar[ad] = grup
    return sonuc, gruplar


if __name__ == "__main__":
    sonuc, gruplar = olc()
    yuzde = lambda a, b: f"{a}/{b} (%{100 * a // b})" if b else "-"
    for s in sonuc:
        print(f"{s['kume']:8} kök {s['kok']:6} | yapı {yuzde(s['yapi'], s['kok'])} | tek hece {yuzde(s['tek'], s['kok'])} | "
              f"uyum {yuzde(s['uyum'], s['cok_unlu'])} | akış {yuzde(s['akis'], s['dar_ikinci'])} | r- {s['r']} n- {s['n']} | "
              f"kararlı kök {s['kararli_kok']}")
    (BURASI / "kaynak" / "kokses-sinama.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for k in ("kap", "yan", "bil", "kar", "gel", "yap"):
        print(k, "eylem:", gruplar["eylem"].get(k, []), "| ad:", gruplar["ad"].get(k, [])[:18])
    print("r- eylem:", [k for g in gruplar["eylem"].values() for k in g if k[0] == "r"])
    print("n- eylem:", [k for g in gruplar["eylem"].values() for k in g if k[0] == "n"])
