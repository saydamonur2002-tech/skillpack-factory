"""Eğitim adımı 2: öğrenme çıktısı tümcesinden yöntem (kök dizisi + ek ilişkileri).

Kullanım (chain/ içinden): python3 egitim/adim2.py        (~5 dakika)
Dayanak: Eratalay 2019, s. 37: "Sözcükler, değişmeyen sözcük kökleri ile sınırları belirli eklerin birleşiminden
oluşmaktadır." Ustanın onayladığı okuma (23 Aralık 2026): kök = adım (ne), ek = ilişki, köklerin sırası = adımların
sırası. Seçim ölçüsü ustanın ölçüsüdür, ayrışımlara uygulanır: birden çok ayrışım varsa en az eklisi; en az eklide
eşitlik varsa seçim yapılmaz.

Her söz için dört durum:
  tek            en az ekli tek ayrışım var: kök, tür ve ekler bellidir
  kok-belli      en az ekli birden çok ayrışım var, hepsinin kökü aynı: adım belli, ilişki belirsiz
  kok-belirsiz   en az ekli ayrışımların kökleri farklı: adım belirsiz
  bilmiyorum     söz ayrılamadı
Her tümce için üç durum:
  tam            bütün sözler "tek": yöntem bütünüyle çıktı
  kok-dizisi     bütün sözler "tek" ya da "kok-belli": adımların sırası çıktı, ilişkilerin bir bölümü belirsiz
  bilmiyorum     en az bir söz "kok-belirsiz" ya da "bilmiyorum": yöntem çıkmadı
Bu adım yalnız çıkarır ve sayar; MLM arşivine ya da veriye bir şey yazmaz.
"""
import json
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent))
from egitim import adim  # noqa: E402
from leibniz import zincir  # noqa: E402


def sec(ayrisimlar):
    """Bir sözün ayrışımlarından adım: {"durum", "kok", "tur", "ekler", "aday"}. Ölçü: en az ekli; eşitlikte seçim yok."""
    if not ayrisimlar:
        return {"durum": "bilmiyorum", "kok": None, "tur": None, "ekler": None, "aday": 0}
    en_az = min(len(a["ekler"]) for a in ayrisimlar)
    adaylar = [a for a in ayrisimlar if len(a["ekler"]) == en_az]
    if len(adaylar) == 1:
        a = adaylar[0]
        return {"durum": "tek", "kok": a["kok"], "tur": a["tur"], "ekler": a["ekler"], "aday": 1}
    kokler = sorted({a["kok"] for a in adaylar})
    if len(kokler) == 1:
        return {"durum": "kok-belli", "kok": kokler[0], "tur": None, "ekler": None, "aday": len(adaylar)}
    return {"durum": "kok-belirsiz", "kok": None, "tur": None, "ekler": None, "aday": len(adaylar)}


def tumce_durumu(adimlar):
    durumlar = {a["durum"] for a in adimlar}
    if not adimlar or durumlar & {"kok-belirsiz", "bilmiyorum"}:
        return "bilmiyorum"
    return "tam" if durumlar == {"tek"} else "kok-dizisi"


def kos():
    ayir, bellek = zincir.beceri("leibniz-ayir").perform, {}

    def adim_cikar(soz):
        if soz not in bellek:
            try:
                r = ayir({"soz": soz})
            except (ValueError, OverflowError):
                r = {}
            bellek[soz] = sec(r.get("ayrisimlar", []))
        return dict(bellek[soz], soz=soz)

    satirlar, ozet = [], {}
    for t in adim.tumceler():
        adimlar = [adim_cikar(s) for s in adim.sozler(t["tumce"])]
        durum = tumce_durumu(adimlar)
        satirlar.append({"kademe": t["kademe"], "ders": t["ders"], "kod": t["kod"], "tumce": t["tumce"],
                         "durum": durum, "adimlar": adimlar})
        k = ozet.setdefault(t["kademe"], {"kademe": t["kademe"], "tumce": 0, "tam": 0, "kok-dizisi": 0, "bilmiyorum": 0,
                                          "soz": 0, "tek": 0, "kok-belli": 0, "kok-belirsiz": 0, "soz-bilmiyorum": 0})
        k["tumce"] += 1
        k[durum] += 1
        for a in adimlar:
            k["soz"] += 1
            k["soz-bilmiyorum" if a["durum"] == "bilmiyorum" else a["durum"]] += 1
    sonuc = BURASI / "sonuc"
    sonuc.mkdir(exist_ok=True)
    (sonuc / "yontemler.jsonl").write_text(
        "".join(json.dumps(s, ensure_ascii=False, separators=(",", ":")) + "\n" for s in satirlar), encoding="utf-8")
    liste = [ozet[k] for k in sorted(ozet)]
    (sonuc / "yontem-ozet.json").write_text(json.dumps(liste, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for k in liste:
        print(k, flush=True)
    return liste


if __name__ == "__main__":
    kos()
