"""RAR zinciri: parçalardan bütün. Kelime işlemci (tr-soz-kur paketi) sözleri kurar, RAR onları tümceye bütünler.

Usta (23 Aralık 2026): "kelime işlemci bul => paketle => sonra RAR MİMARİSİNİ bagla"; "parcalardan-bütün
olusturması … çıktı anlam … kurallar o 9 sayfalaık mantıksal lm".

    tumce_kur(parcalar, bitis=".") -> {"durum": "tamam", "anlam": tümce, "butun": RAR bütünü, "sozler": [...]}
                                      {"durum": "bilmiyorum", "neden": ..., "sira": kaçıncı söz, "bicimler": [...]}

Zincir karar vermez; iki beceriyi sırayla çağırır:
  1. tr-soz-kur (catalog/, Evrensel Beceri Çalıştırıcısı ile): her parça -> söz. Bir söz kurulamazsa zincir durur.
  2. rar-butunle: sözler -> bütün (her söz 1, bağ artı, bütün 1; sıra girdideki sıradır).
Çıktı anlamdır: bütünün yazılışı. Sözler girdideki sırayla yan yana gelir (işleyiş: "Sembol1 + Sembol2 = Anlam1 /
Sembol2 + Sembol1 = Anlam2"; "Ana işlemde (toparlama) ⇒ Birleştirilir"; "Girdi ⇒ Komuttur. → Anlam ⇒ Çıktıdır").
Zincir sözlerin sırasını değiştirmez, söz eklemez; öge sırası için bir dilbilgisi kuralı uygulamaz.
Yazım: tümcenin ilk harfi büyür (usta: "başlangıc büyük harf gerisi küçük"), sonuna bitiş imi gelir.
"""
import importlib.util
import json
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent))
from egitim import araclar   # noqa: E402

_BUYUK = dict(zip("abcçdefgğhıijklmnoöprsştuüvyzîûâ", "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZÎÛÂ"))
_BELLEK = {}
_SOZ_BELLEK = {}


def beceri(ad):
    """RAR becerisinin perform işlevi ("rar-butunle", "rar-baglanir")."""
    if ad not in _BELLEK:
        spec = importlib.util.spec_from_file_location(ad.replace("-", "_"), BURASI / "beceriler" / ad / "perform.py")
        modul = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modul)
        _BELLEK[ad] = modul.perform
    return _BELLEK[ad]


def _butunle():
    if "butunle" not in _BELLEK:
        spec = importlib.util.spec_from_file_location("rar_butunle", BURASI / "beceriler" / "rar-butunle" / "perform.py")
        modul = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modul)
        _BELLEK["butunle"] = modul.perform
    return _BELLEK["butunle"]


def _soz_kur():
    """tr-soz-kur paketini çalıştırıcıyla çağıran işlev; işçi ortamı ya da paket yoksa None."""
    if "soz" not in _BELLEK:
        python, p = araclar.isci_python(), araclar.paket("tr-soz-kur")
        _BELLEK["soz"] = araclar.cagirici(dict(p, metin_alanlar=["deginge", "kokses", "kalan", "tur"]), python) \
            if python and p else None
    return _BELLEK["soz"]


def soz_kur(parca):
    """Bir parça kaydı -> tr-soz-kur sonucu; araç yoksa None. Biçim hatası ValueError."""
    kur = _soz_kur()
    if kur is None:
        return None
    girdi = {a: (json.dumps(parca[a], ensure_ascii=False) if a == "ekler" else parca[a]) for a in
             ("deginge", "kokses", "kalan", "tur", "ekler")}
    anahtar = json.dumps(girdi, ensure_ascii=False, sort_keys=True)
    if anahtar not in _SOZ_BELLEK:      # aynı parçalar aynı sözü verir; çalıştırıcı bir kez çağrılır
        _SOZ_BELLEK[anahtar] = json.loads(kur(girdi))
    return _SOZ_BELLEK[anahtar]


def butunle(sozler, bitis="."):
    """Kurulmuş sözler (tr-soz-kur sonuçları) -> {"durum": "tamam", "anlam", "butun", "sozler"}."""
    butun = _butunle()({"parcalar": [s["soz"] for s in sozler]})
    yazi = " ".join(p["parca"] for p in butun["parcalar"])
    return {"durum": "tamam", "anlam": _BUYUK.get(yazi[0], yazi[0]) + yazi[1:] + bitis, "butun": butun, "sozler": sozler}


def tumce_kur(parcalar, bitis="."):
    if bitis not in ("", ".", "?", "!") or not isinstance(parcalar, list) or not parcalar:
        raise ValueError("istek")
    sozler = []
    for sira, p in enumerate(parcalar, 1):
        try:
            s = soz_kur(p)
        except ValueError:
            raise ValueError("parca %d" % sira)
        if s is None:
            return {"durum": "bilmiyorum", "neden": "arac-yok", "sira": 0, "bicimler": []}
        if s["durum"] != "tamam":
            return {"durum": "bilmiyorum", "neden": s["neden"], "sira": sira, "bicimler": s["bicimler"]}
        sozler.append(s)
    return butunle(sozler, bitis)
