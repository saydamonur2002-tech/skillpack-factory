"""Leibniz zinciri: söz -> kök ve ek ayrı -> özellikler -> sayı; iki söz ya da bir kalıp ile söz arasında eşleşme.

Üç beceriyi sırayla çağırır, karar vermez. Özellikler: kökün kendisi ("kok:ev"), kökün türü ("<N>") ve her ek
etiketi ("<pl>", "<loc>"). Asal tablosu veriden mekanik kurulur: önce etiketler (ASCII sırası), sonra kökler
(veri/kokler.tsv'deki ilk geçiş sırası); i'inci özellik i'inci asalı alır. Bu atama düzeni Claude'un seçimidir,
ustanın ya da kaynağın değil (LEIBNIZ.md).
"""
import importlib.util
import json
import re
from pathlib import Path

BURASI = Path(__file__).resolve().parent
_YUKLU, _TABLO = {}, {}


def beceri(ad):
    if ad not in _YUKLU:
        spec = importlib.util.spec_from_file_location(ad.replace("-", "_"), BURASI / "beceriler" / ad / "perform.py")
        modul = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modul)
        _YUKLU[ad] = modul
    return _YUKLU[ad]


def asallar():
    """özellik -> asal. Etiketler ekler.json üst dizgilerinden, kökler kokler.tsv'den."""
    if not _TABLO:
        ayir = beceri("leibniz-ayir")
        ek = json.loads((BURASI / "veri" / "ekler.json").read_text(encoding="utf-8"))
        etiketler, kokler = set(), {}
        for kayitlar in ek["sozlukler"].values():
            for ust, _, _ in kayitlar:
                for eski, yeni in ayir._DARALT:
                    ust = ust.replace(eski, yeni)
                etiketler.update(re.findall(r"<[^<>]+>", ust))
        v = ayir._yukle()
        for satir in (BURASI / "veri" / "kokler.tsv").read_text(encoding="utf-8").splitlines():
            ust = satir.split("\t")[0]
            if "<" in ust or ">" in ust:
                etiketler.update(re.findall(r"<[^<>]+>", ust))
                ust = ust[:ust.find("<")] if "<" in ust else ust
            kokler.setdefault("kok:" + ayir._kok_yaz(v["simgele"](ust)), None)
            kokler.setdefault("kok:" + ayir._kok_yaz(v["simgele"](ust + "@NCOMP")), None)
        ozellikler = sorted(etiketler) + list(kokler)
        elek = bytearray([1]) * 3000000
        asal, i = [], 2
        while len(asal) < len(ozellikler):
            if elek[i]:
                asal.append(i)
                elek[i * i::i] = bytes(len(elek[i * i::i]))
            i += 1
        _TABLO.update(zip(ozellikler, asal))
    return _TABLO


def soz_sayilari(soz):
    """Söz -> {"durum": "tamam", "ogeler": [{"kok", "tur", "ekler", "parcalar", "sira", "sayi"}]} ya da bilmiyorum.
    Sözün birden çok ayrışımı varsa her biri ayrı öğedir; biri seçilmez."""
    a = beceri("leibniz-ayir").perform({"soz": soz})
    if a["durum"] != "tamam":
        return a
    tablo, ogeler = asallar(), []
    for y in a["ayrisimlar"]:
        ozellikler = ["kok:" + y["kok"]] + ["<" + e + ">" for e in [y["tur"]] + y["ekler"] if e]
        s = beceri("leibniz-sayi").perform({"ozellikler": ozellikler, "asallar": {o: tablo[o] for o in ozellikler if o in tablo}})
        if s["durum"] != "tamam":
            return s
        ogeler.append(dict(y, sira=s["sira"], sayi=s["sayi"]))
    return {"durum": "tamam", "ogeler": ogeler}


def kalip_sayisi(ozellikler):
    """İstenen kalıp (özellik listesi, ör. ["<N>", "<pl>"]) -> {"sira", "sayi"} ya da bilmiyorum."""
    tablo = asallar()
    s = beceri("leibniz-sayi").perform({"ozellikler": ozellikler, "asallar": {o: tablo[o] for o in ozellikler if o in tablo}})
    return {"sira": s["sira"], "sayi": s["sayi"]} if s["durum"] == "tamam" else s


def baglanan(kalip, soz):
    """Kalıbın bağlandığı ayrışımlar: [{"kok", "tur", "ekler", "parcalar", "sira", "sayi"}]; söz ya da kalıp
    bilinmiyorsa bilmiyorum sonucu."""
    istenen, ogeler = kalip_sayisi(kalip), soz_sayilari(soz)
    if "durum" in istenen:
        return istenen
    if ogeler["durum"] != "tamam":
        return ogeler
    k = beceri("leibniz-karsilar").perform
    return [o for o in ogeler["ogeler"]
            if k({"istenen": istenen, "saglanan": {"sira": o["sira"], "sayi": o["sayi"]}})["karsilar"]]


def kararli(kok):
    """Kök -> kararlı kök ve kitaptaki okuması: {"durum", "deginge", "kokses", "kararli_kok", "kalan", "okuma"} ya da
    bilmiyorum. okuma: kokses-okuma'nın sonucu (kitabın sözleri; yazarın yorumu, doğrulanmış kural değil)."""
    a = beceri("kokses-ayir").perform({"kok": kok})
    if a["durum"] != "tamam":
        return a
    return dict(a, okuma=beceri("kokses-okuma").perform({"deginge": a["deginge"], "kokses": a["kokses"]}))
