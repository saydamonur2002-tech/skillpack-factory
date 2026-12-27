"""Eğitim adımlarını MLM arşivine aktarır ve arşivi yeniden sınar.

Kullanım (chain/ içinden): python3 egitim/arsivle.py     (adım 3'ün çıktısını okur; ~10 saniye)
Usta (23 Aralık 2026): "eğitim adımlarını arşive aktar. gerekirse tekrar ögret."

Arşive ne yazılır (hepsi adım 3'ün kararlı kök dizilerinden, mekanik):
  dil       tümcelerde geçen ve tek kararlı köke inen her söz -> o kararlı kök (yapıya uymayan kökte kökün kendisi)
  bağıntı   kararlı kök dizisi tam çıkan her tümcenin dizisi -> anlam; anlam dizinin kendisidir ("kon+sın+yap")
  yöntem    her anlam için bir yöntem: dizideki her kararlı kök sırasıyla bir araç adımıdır (kök = adım; Eratalay
            s. 37 okuması). İlk adım girdisizdir; sonraki her adım bir öncekinin yerini alır (neden -> sonuç).
            Kalıp son adımın yeridir.
Yeniden öğretilen: MLM'in örnek gün sorusu aynı kuralla (söz -> kararlı kök) yeniden yazılır; yöntemi eskisi gibi
datayı yere aktarır.

Arşiv yöntemleri *tanır* ama *uygulayamaz*: adımların araçları (kon, sın, yap ...) henüz yoktur. Model böyle bir
komutta yöntemi bulur ve "bilmiyorum (gereklilik-karsilanmadi)" der; eksik araçlar yöntemin adımlarıdır.
Komut modele eğitimdeki söz sınırıyla verilir (boşluk ve "/" ile bölünür, baştaki ve sondaki noktalama atılır).
Arşiv usta onaylı kayıt değildir.
"""
import json
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent))
from egitim import adim, adim3   # noqa: E402
from leibniz import zincir as kok_zinciri   # noqa: E402
from mlm import zincir   # noqa: E402

ARSIV = BURASI / "arsiv" / "arsiv.json"
GUN = {"komut": "Bugün günlerden ne?", "ad": "gun-cevabi", "kalip": "Bugün {X} günüdür",
       "adimlar": [{"is": "aktar", "data": "gun", "yer": "X"}]}


def komut_yaz(metin):
    """Komutun modele verilen biçimi: eğitimdeki söz sınırıyla ayrılmış sözler, tek boşlukla."""
    return " ".join(adim.sozler(metin))


def kur():
    satirlar = [json.loads(s) for s in (BURASI / "sonuc" / "kararli-kok-dizileri.jsonl").read_text(encoding="utf-8").splitlines()]
    dil, diziler = {}, {}
    for s in satirlar:
        for a in s["adimlar"]:
            if a["durum"] == "tek":
                if dil.setdefault(a["soz"], a["kararli_kok"]) != a["kararli_kok"]:
                    raise SystemExit("celisen soz: " + a["soz"])
        if s["durum"] == "tam":
            diziler.setdefault(tuple(s["dizi"]), []).append(s["kod"])
    # gün sorusu aynı kuralla yeniden öğretilir
    ayir, kokses = kok_zinciri.beceri("leibniz-ayir").perform, kok_zinciri.beceri("kokses-ayir").perform
    gun_dizi = []
    for n, soz in enumerate(adim.sozler(GUN["komut"])):
        a = adim3.soz_adimi(soz, adim.ayristir(ayir, soz, n == 0), kokses)
        if a["durum"] != "tek" or dil.setdefault(soz, a["kararli_kok"]) != a["kararli_kok"]:
            raise SystemExit("gun sorusu ogretilemedi: " + soz)
        gun_dizi.append(a["kararli_kok"])
    if tuple(gun_dizi) in diziler:
        raise SystemExit("gun sorusunun dizisi bir ogrenme ciktisiyla ayni")
    bagintilar, yontemler, kodlar = [], [], {}
    for i, (dizi, kod) in enumerate(sorted(diziler.items()), 1):
        anlam, ad = "+".join(dizi), f"y{i:04d}"
        bagintilar.append({"semboller": list(dizi), "anlam": anlam})
        adimlar = [{"is": "arac", "arac": k, "girdi": {} if n == 1 else {"onceki": {"yer": f"a{n - 1}"}}, "yer": f"a{n}"}
                   for n, k in enumerate(dizi, 1)]
        yontemler.append({"ad": ad, "anlam": anlam, "kalip": "{a%d}" % len(dizi), "adimlar": adimlar})
        kodlar[ad] = sorted(set(kod))
    anlam = "+".join(gun_dizi)
    bagintilar.append({"semboller": gun_dizi, "anlam": anlam})
    yontemler.append({"ad": GUN["ad"], "anlam": anlam, "kalip": GUN["kalip"], "adimlar": GUN["adimlar"]})
    arsiv = {"aciklama": "Eğitim adımlarından mekanik kurulan arşiv (egitim/arsivle.py). Usta onaylı kayıt değildir.",
             "dil": dict(sorted(dil.items())), "bagintilar": bagintilar, "yontemler": yontemler}
    ARSIV.parent.mkdir(exist_ok=True)
    ARSIV.write_text(json.dumps(arsiv, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    (ARSIV.parent / "kodlar.json").write_text(json.dumps(kodlar, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    return arsiv, satirlar


def web_ekle(arsiv):
    """Web tümcelerinden türetilen kaydı (arsiv/web-ek.json; egitim/adimweb.py) arşive ekler: söz -> kararlı kök ve
    kararlı kök dizisi -> anlam. Bu tümceler bilgi tümcesidir (ders notu), görev değil: yöntem YAZILMAZ. Model böyle
    bir tümceyi tanır (anlama bağlar) ve "yontem-yok" der. Öğrenme çıktılarıyla çelişen söz eklenmez."""
    yol = ARSIV.parent / "web-ek.json"
    if not yol.is_file():
        return {"soz": 0, "dizi": 0, "celisen": 0}
    ek = json.loads(yol.read_text(encoding="utf-8"))
    sayim = {"soz": 0, "dizi": 0, "celisen": 0}
    for soz, kok in ek["dil"].items():
        if arsiv["dil"].setdefault(soz, kok) != kok:
            sayim["celisen"] += 1
        else:
            sayim["soz"] += 1
    var = {tuple(b["semboller"]) for b in arsiv["bagintilar"]}
    for dizi in ek["diziler"]:
        if tuple(dizi) not in var:
            arsiv["bagintilar"].append({"semboller": dizi, "anlam": "+".join(dizi)})
            var.add(tuple(dizi))
            sayim["dizi"] += 1
    return sayim


def sina(arsiv, satirlar):
    """Her öğrenme çıktısı tümcesini komut olarak modele verir; modelin durduğu yeri sayar."""
    sayim, uyusmayan = {}, []
    for s in satirlar:
        t = zincir.tur(komut_yaz(s["tumce"]), {}, arsiv)
        sonuc = t["neden"] or t["durum"]
        sayim[sonuc] = sayim.get(sonuc, 0) + 1
        beklenen = "gereklilik-karsilanmadi" if s["durum"] == "tam" else None
        if beklenen and sonuc != beklenen:
            uyusmayan.append({"kod": s["kod"], "sonuc": sonuc})
        if beklenen:   # tanınan yöntemin eksik araçları tümcenin kararlı kök dizisiyle aynı olmalı
            z = next(i["sonuc"] for i in t["iz"] if i["beceri"] == "mlm-gereklilik")
            c = next(i["sonuc"] for i in t["iz"] if i["beceri"] == "mlm-esle")
            eksik = next(y["eksik_arac"] for y in z["yontemler"] if y["ad"] == c["yontemler"][0])
            if eksik != list(dict.fromkeys(s["dizi"])):
                uyusmayan.append({"kod": s["kod"], "sonuc": "arac-dizisi-farkli"})
    gun = zincir.tur(komut_yaz(GUN["komut"]), {"gun": "Çarşamba"}, arsiv)
    rapor = {"tumce": len(satirlar), "sayim": dict(sorted(sayim.items())), "uyusmayan": uyusmayan,
             "gun_sorusu": {"durum": gun["durum"], "metin": gun["metin"]},
             "arsiv": {"dil": len(arsiv["dil"]), "baginti": len(arsiv["bagintilar"]), "yontem": len(arsiv["yontemler"])}}
    (ARSIV.parent / "sinama.json").write_text(json.dumps(rapor, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return rapor


if __name__ == "__main__":
    arsiv, satirlar = kur()
    web_ekle(arsiv)
    ARSIV.write_text(json.dumps(arsiv, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    from egitim import araclar   # eklenmiş beceriler varsa yeniden kurulan arşive geri eklenir
    if araclar.KAYIT.is_file():
        araclar.arsive_ekle(arsiv, json.loads(araclar.KAYIT.read_text(encoding="utf-8")))
        ARSIV.write_text(json.dumps(arsiv, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    rapor = sina(arsiv, satirlar)
    print(json.dumps({k: v for k, v in rapor.items() if k != "uyusmayan"}, ensure_ascii=False), "| uyuşmayan:", len(rapor["uyusmayan"]))
    sys.exit(1 if rapor["uyusmayan"] else 0)
