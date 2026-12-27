"""Zincir: söz -> kök ve ek ayrı -> parça dizisi; kalıbın söze bağlanması; kökün kararlı kökü.

Becerileri sırayla çağırır, karar vermez. Bir sözün parçaları: kökün kendisi ("kok:ev"), kökün türü ("<N>") ve
sırasıyla her ek ("<pl>", "<loc>"). Bağlanma RAR ilkesiyledir (rar/RAR.md): her parça 1, tek bağ yan yana gelme;
kalıp, parçaları sözün parçaları içinde aynı sırayla geçiyorsa bağlanır.
Leibniz sayısı (asal çarpımı) ve bölünme sınaması 23 Aralık 2026'da ustanın kararıyla kaldırıldı: bölünme hiçbir
kararı değiştirmiyordu (LEIBNIZ.md).
"""
import importlib.util
import json
import re
from pathlib import Path

BURASI = Path(__file__).resolve().parent
_YUKLU, _TABLO = {}, set()


def beceri(ad):
    if ad not in _YUKLU:
        spec = importlib.util.spec_from_file_location(ad.replace("-", "_"), BURASI / "beceriler" / ad / "perform.py")
        modul = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modul)
        _YUKLU[ad] = modul
    return _YUKLU[ad]


def etiketler():
    """Verideki bütün ek ve tür etiketleri (ör. "<N>", "<pl>"): kalıpta bilinmeyen etiketi ayırt etmek için."""
    if not _TABLO:
        ayir = beceri("leibniz-ayir")
        ek = json.loads((BURASI / "veri" / "ekler.json").read_text(encoding="utf-8"))
        for kayitlar in ek["sozlukler"].values():
            for ust, _, _ in kayitlar:
                for eski, yeni in ayir._DARALT:
                    ust = ust.replace(eski, yeni)
                _TABLO.update(re.findall(r"<[^<>]+>", ust))
    return _TABLO


def soz_ogeleri(soz):
    """Söz -> {"durum": "tamam", "ogeler": [{"kok", "tur", "ekler", "parcalar", "sira"}]} ya da bilmiyorum.
    sira: öğenin parçaları, sırasıyla: "kok:ev", "<N>", "<pl>", "<loc>". Her ayrışım ayrı öğedir; biri seçilmez."""
    a = beceri("leibniz-ayir").perform({"soz": soz})
    if a["durum"] != "tamam":
        return a
    return {"durum": "tamam", "ogeler": [
        dict(y, sira=["kok:" + y["kok"]] + ["<" + e + ">" for e in [y["tur"]] + y["ekler"] if e])
        for y in a["ayrisimlar"]]}


def baglanan(kalip, soz):
    """Kalıbın (parça listesi, ör. ["<N>", "<pl>"] ya da ["kok:ben", "<dat>"]) bağlandığı ayrışımlar. Bağlanma
    RAR iledir (rar-baglanir): parçalar aynı sırayla geçiyor mu. Söz ayrılamıyorsa ya da kalıpta veride olmayan bir
    etiket varsa bilmiyorum sonucu döner."""
    bilinmeyen = [p for p in kalip if p.startswith("<") and p not in etiketler()]
    if bilinmeyen:
        return {"durum": "bilmiyorum", "neden": "bilinmeyen-etiket", "etiketler": bilinmeyen}
    ogeler = soz_ogeleri(soz)
    if ogeler["durum"] != "tamam":
        return ogeler
    yol = BURASI.parent / "rar" / "beceriler" / "rar-baglanir" / "perform.py"
    if "rar-baglanir" not in _YUKLU:
        spec = importlib.util.spec_from_file_location("rar_baglanir", yol)
        _YUKLU["rar-baglanir"] = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_YUKLU["rar-baglanir"])
    baglanir = _YUKLU["rar-baglanir"].perform
    return [o for o in ogeler["ogeler"] if baglanir({"istenen": kalip, "saglanan": o["sira"]})["baglanir"]]


def kararli(kok):
    """Kök -> kararlı kök ve kitaptaki okuması: {"durum", "deginge", "kokses", "kararli_kok", "kalan", "okuma"} ya da
    bilmiyorum. okuma: kokses-okuma'nın sonucu (kitabın sözleri; yazarın yorumu, doğrulanmış kural değil)."""
    a = beceri("kokses-ayir").perform({"kok": kok})
    if a["durum"] != "tamam":
        return a
    return dict(a, okuma=beceri("kokses-okuma").perform({"deginge": a["deginge"], "kokses": a["kokses"]}))
