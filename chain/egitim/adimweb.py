"""Eğitim adımları 1-4, toplanan web tümceleri üzerinde (lise 9-12, TYT, AYT, …).

Kullanım (chain/ içinden): python3 egitim/adimweb.py <çalışma klasörü>
Girdi: <klasör>/tumceler.jsonl (egitim/web.py). Çıktı (depoya): sonuc/web-ozet.json (kademe ve ders başına sayılar),
sonuc/web-bilmiyorum.json (ayrılamayan sözler), arsiv/web-ek.json (arşive eklenecek türetilmiş kayıt: söz ->
kararlı kök ve kararlı kök dizileri). Tümcelerin metni depoya yazılmaz.
Adımlar 5-7. sınıftakiyle aynıdır ve aynı kuralları kullanır (adim.ayristir, adim2.sec, adim3.soz_adimi,
rar-butunle). Kademeler sırayla işlenir: 9, 10, 11, 12, tyt, ayt, uni1-uni4, yl, dr; "yeni söz" önceki kademelerde (5-7 dahil)
görülmemiş sözdür. Sözler dört işlemde ayrılır; sonuç sıradan bağımsızdır.
"""
import json
import multiprocessing
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent))
from egitim import adim, adim2, adim3, adim4   # noqa: E402

SIRA = ["9", "10", "11", "12", "tyt", "ayt", "uni1", "uni2", "uni3", "uni4", "yl", "dr"]
_IS = {}


def _coz(is_):
    soz, ilk = is_
    if not _IS:
        from leibniz import zincir
        _IS["ayir"] = zincir.beceri("leibniz-ayir").perform
        _IS["kokses"] = zincir.beceri("kokses-ayir").perform
    a = adim.ayristir(_IS["ayir"], soz, ilk)
    return soz, ilk, adim2.sec(a), adim3.soz_adimi(soz, a, _IS["kokses"])


def kos(klasor):
    klasor = Path(klasor)
    satirlar = [json.loads(s) for s in (klasor / "tumceler.jsonl").read_text(encoding="utf-8").splitlines()]
    satirlar = [s for s in satirlar if s["kademe"] in SIRA]
    for s in satirlar:
        s["sozler"] = adim.sozler(s["tumce"])
    isler = sorted({(soz, n == 0) for s in satirlar for n, soz in enumerate(s["sozler"])})
    onbellek = klasor / "sozler.json"
    bilinen = {tuple(k): v for k, v in json.loads(onbellek.read_text(encoding="utf-8"))} if onbellek.is_file() else {}
    kalan = [i for i in isler if i not in bilinen]
    print(len(satirlar), "tümce;", len(isler), "farklı (söz, tümce başı);", len(kalan), "ayrılacak", flush=True)
    with multiprocessing.Pool(4) as havuz:
        for n, (soz, ilk, iki, uc) in enumerate(havuz.imap_unordered(_coz, kalan, chunksize=50), 1):
            bilinen[(soz, ilk)] = [iki, uc]
            if n % 5000 == 0:
                print(" ", n, flush=True)
                onbellek.write_text(json.dumps([[list(k), v] for k, v in bilinen.items()], ensure_ascii=False), encoding="utf-8")
    onbellek.write_text(json.dumps([[list(k), v] for k, v in bilinen.items()], ensure_ascii=False), encoding="utf-8")

    butunle = adim4.butunle_becerisi()
    gorulen = {soz for t in adim.tumceler() for soz in adim.sozler(t["tumce"])}     # 5-7. sınıfın sözleri
    ozet, dersler, bilinmeyen, dil, celisen, diziler = [], {}, {}, {}, set(), {}
    for kademe in SIRA:
        secili = [s for s in satirlar if s["kademe"] == kademe]
        if not secili:
            continue
        k = {"kademe": kademe, "tumce": len(secili), "soz": 0, "yeni_soz": 0, "ayrilan": 0, "soz_bilmiyorum": 0,
             "adim2": {"tam": 0, "kok-dizisi": 0, "bilmiyorum": 0}, "adim3_tam": 0, "butun": 0}
        farkli, yeni = set(), set()
        for s in secili:
            adimlar2 = [bilinen[(soz, n == 0)][0] for n, soz in enumerate(s["sozler"])]
            adimlar3 = [bilinen[(soz, n == 0)][1] for n, soz in enumerate(s["sozler"])]
            k["adim2"][adim2.tumce_durumu(adimlar2)] += 1
            tam = bool(adimlar3) and all(a["durum"] == "tek" for a in adimlar3)
            d = dersler.setdefault((kademe, s["ders"]), {"kademe": kademe, "ders": s["ders"], "tumce": 0, "adim3_tam": 0})
            d["tumce"] += 1
            d["adim3_tam"] += tam
            if tam:
                k["adim3_tam"] += 1
                dizi = tuple(a["kararli_kok"] for a in adimlar3)
                k["butun"] += butunle({"parcalar": list(dizi)})["deger"]
                diziler[dizi] = None
            for soz, a in zip(s["sozler"], adimlar3):
                farkli.add(soz)
                if soz not in gorulen:
                    yeni.add(soz)
                if a["durum"] == "tek":
                    if dil.setdefault(soz, a["kararli_kok"]) != a["kararli_kok"]:
                        celisen.add(soz)
                elif a["durum"] == "bilmiyorum" and soz not in gorulen:
                    bilinmeyen.setdefault(soz, kademe)
        k["soz"], k["yeni_soz"] = len(farkli), len(yeni)
        k["soz_bilmiyorum"] = sum(1 for soz in yeni if bilinmeyen.get(soz) == kademe)
        k["ayrilan"] = k["yeni_soz"] - k["soz_bilmiyorum"]
        gorulen |= farkli
        ozet.append(k)
        print(k, flush=True)
    for soz in celisen:
        dil.pop(soz, None)
    sonuc = BURASI / "sonuc"
    (sonuc / "web-ozet.json").write_text(json.dumps(
        {"kademeler": ozet, "dersler": sorted(dersler.values(), key=lambda d: (SIRA.index(d["kademe"]), d["ders"])),
         "farkli_butun": len(diziler), "celisen_soz": len(celisen)}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (sonuc / "web-bilmiyorum.json").write_text(json.dumps(
        {kademe: sorted(s for s, kd in bilinmeyen.items() if kd == kademe) for kademe in SIRA}, ensure_ascii=False, indent=0) + "\n",
        encoding="utf-8")
    (BURASI / "arsiv" / "web-ek.json").write_text(json.dumps(
        {"aciklama": "Web tümcelerinden türetilmiş kayıt (egitim/adimweb.py): söz -> kararlı kök ve kararlı kök dizileri. Tümce metni yoktur.",
         "dil": dict(sorted(dil.items())), "diziler": sorted(list(d) for d in diziler)}, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8")
    return ozet


if __name__ == "__main__":
    kos(sys.argv[1])
