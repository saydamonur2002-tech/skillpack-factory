"""Öneri listesindeki becerileri modele araç olarak ekler ve çalıştırır.

Kullanım (chain/ içinden): python3 egitim/araclar.py      (arşive ekler, kaydı yazar, her beceriyi bir kez dener)
Usta (23 Aralık 2026): "önce o becerilerin hepsini ekle."

Ne eklenir: egitim/arsiv/oneri.json içindeki her "aday" eylem kökü ve o kökün bütün becerileri (katalogdaki
Skillpack'ler). Her (eylem, beceri) çifti arşive bir yöntem olarak yazılır:
  dil       eylem kökü (yalın söz, ör. "say") -> sembol
  bağıntı   [o sembol] -> anlam "eylem:<kök>"
  yöntem    tek adım: araç = beceri; girdisi becerinin girdi şemasındaki zorunlu alanlardır, her alan aynı adlı
            datadan gelir; kalıp becerinin sonucudur
Seçim ustanın ölçüsüyledir ve MLM'de zaten vardır: bir eylemin birden çok becerisi varsa gerekliliği (zorunlu
alanların hepsi datada) tam karşılanan seçilir; birden çoğu karşılanıyorsa adım sayıları eşit olduğu için seçim
yapılmaz ("bilmiyorum").

Çalıştırma: araç, Evrensel Beceri Çalıştırıcısı ile çağrılır (skillchain.runner; ad + sürüm + arşiv özeti, girdi
ve çıktı şema denetimi, yalıtılmış işçi). Data metindir; becerinin şeması o alan için metin istiyorsa olduğu gibi,
istemiyorsa (tablo, sayı, liste) JSON olarak çözülüp verilir; çözülemezse metnin kendisi verilir. Sonuç becerinin "result" alanının JSON yazımıdır. Beceri hata verirse araç hata verir;
sonuç uydurulmaz. İşçi Python'u SKILLCHAIN_WORKER_PYTHON ile ya da /home/py312/bin/python yolunda aranır; yoksa
hiçbir araç verilmez ve model "araç yok" der.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

BURASI = Path(__file__).resolve().parent
CHAIN = BURASI.parent
sys.path.insert(0, str(CHAIN))
from egitim import arsivle   # noqa: E402

KATALOG = CHAIN / "catalog"
KAYIT = BURASI / "arsiv" / "araclar.json"


def isci_python():
    yol = os.environ.get("SKILLCHAIN_WORKER_PYTHON") or "/home/py312/bin/python"
    return yol if Path(yol).is_file() else None


def paket(ad):
    """Katalogdaki en yüksek sürümlü arşiv: {"ad", "surum", "sha256", "zorunlu", "alanlar"}; yoksa None."""
    surumler = []
    for dosya in KATALOG.glob(ad + "-*.zip"):
        m = re.fullmatch(re.escape(ad) + r"-(\d+)\.(\d+)\.(\d+)\.zip", dosya.name)
        if m:
            surumler.append((tuple(int(x) for x in m.groups()), dosya))
    if not surumler:
        return None
    surum, dosya = max(surumler)
    with zipfile.ZipFile(dosya) as z:
        sema = json.loads(z.read(ad + "/schema/input.schema.json"))
    return {"ad": ad, "surum": ".".join(map(str, surum)), "sha256": hashlib.sha256(dosya.read_bytes()).hexdigest(),
            "zorunlu": sema.get("required", []), "alanlar": sorted(sema.get("properties", {})),
            "metin_alanlar": sorted(a for a, t in sema.get("properties", {}).items() if t.get("type") == "string")}


def kayit_kur():
    """oneri.json -> {"eylemler": {kök: [beceri adı]}, "beceriler": {ad: paket kaydı}}; dosyaya da yazar."""
    oneri = json.loads((BURASI / "arsiv" / "oneri.json").read_text(encoding="utf-8"))
    eylemler, beceriler = {}, {}
    for o in oneri["oneriler"]:
        if o["durum"] != "aday":
            continue
        for ad in o["beceriler"]:
            p = beceriler.get(ad) or paket(ad)
            if p is None:
                raise SystemExit("katalogda yok: " + ad)
            beceriler[ad] = p
            eylemler.setdefault(o["kok"], []).append(ad)
    kayit = {"aciklama": "Modele araç olarak eklenen beceriler (egitim/araclar.py). Usta onaylı kayıt değildir.",
             "eylemler": eylemler, "beceriler": dict(sorted(beceriler.items()))}
    KAYIT.write_text(json.dumps(kayit, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return kayit


def arsive_ekle(arsiv, kayit):
    """Arşive eylem yöntemlerini ekler (yerinde). Aynı adlı yöntem varsa önce çıkarır (yeniden öğretme)."""
    arsiv["yontemler"] = [y for y in arsiv["yontemler"] if not y["ad"].startswith("eylem:")]
    arsiv["bagintilar"] = [b for b in arsiv["bagintilar"] if not b["anlam"].startswith("eylem:")]
    diziler = {tuple(b["semboller"]) for b in arsiv["bagintilar"]}
    for kok, adlar in kayit["eylemler"].items():
        sembol = arsiv["dil"].get(kok)
        if sembol is None or (sembol,) in diziler:   # söz yoksa ya da simgesi başka bir eylemce alınmışsa kendi simgesi
            sembol = arsiv["dil"][kok] = "eylem:" + kok
        diziler.add((sembol,))
        arsiv["bagintilar"].append({"semboller": [sembol], "anlam": "eylem:" + kok})
        for ad in adlar:
            arsiv["yontemler"].append({
                "ad": "eylem:" + kok + ":" + ad, "anlam": "eylem:" + kok, "kalip": "{sonuc}",
                "adimlar": [{"is": "arac", "arac": ad, "yer": "sonuc",
                             "girdi": {alan: {"data": alan} for alan in kayit["beceriler"][ad]["zorunlu"]}}]})
    for kok, yontemler in YEREL_EYLEMLER.items():      # depodaki becerilerle kurulan işler (işlem dönüşümü)
        arsiv["dil"][kok] = "eylem:" + kok
        arsiv["bagintilar"].append({"semboller": ["eylem:" + kok], "anlam": "eylem:" + kok})
        for y in yontemler:
            arsiv["yontemler"].append(dict(y, anlam="eylem:" + kok))
    return arsiv


# ANTİ-JEPA s.1: "İşlem dönüşümü → Yapılan işin nasıl yapılacağı basit parçalar ile ayrıştırılıp ADIMA dönüştürülür.
# Bu sayede model o işi yaptığında benzer durumlarda aynı işi yapar. Girdi farklı olsa bile çıktı o adımla işler."
# "anlat" işi iki adımdır (işleyiş S8): K = RAR + Q (hafiza-bagla: konu hafızadaki tümcelere bağlanır, bağlananlar
# parçalarından kurulur), V = Q + K = çıktı (tumce-butunle: kurulan tümceler RAR ile bütünlenir).
# Araçların kendisi arayuz/kopru.py içindedir (yerel_araclar); katalog paketi değildir.
YEREL_EYLEMLER = {"anlat": [{
    "ad": "eylem:anlat:hafiza", "kalip": "{cikti}",
    "adimlar": [{"is": "arac", "arac": "hafiza-bagla", "yer": "baglanan",
                 "girdi": {"konu": {"data": "konu"}, "kaynak": {"data": "kaynak"}}},
                {"is": "arac", "arac": "tumce-butunle", "yer": "cikti", "girdi": {"tumceler": {"yer": "baglanan"}}}]}]}


def cagirici(p, python):
    """Bir beceriyi Beceri Çalıştırıcısı ile çağıran işlev: girdi {alan: metin} -> sonuç metni; hata ValueError."""
    def cagir(girdi):
        istek = {}
        for alan, metin in girdi.items():
            if alan in p["metin_alanlar"]:      # şema metin istiyor: olduğu gibi
                istek[alan] = metin
                continue
            try:
                istek[alan] = json.loads(metin)
            except ValueError:
                istek[alan] = metin
        r = subprocess.run([python, "-m", "skillchain.runner", "run", p["ad"], p["surum"], p["sha256"]],
                           input=json.dumps(istek, ensure_ascii=False).encode("utf-8"), capture_output=True,
                           cwd=str(CHAIN), env=dict(os.environ, SKILLCHAIN_WORKER_PYTHON=python), timeout=60)
        try:
            yanit = json.loads(r.stdout.decode("utf-8"))
        except ValueError:
            raise ValueError("yanit okunamadi")
        if r.returncode != 0 or yanit.get("ok") is not True:
            raise ValueError((yanit.get("error") or {}).get("code") or "hata")
        return json.dumps(yanit["result"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return cagir


def araclar(kayit=None):
    """MLM zincirine verilecek araçlar: {beceri adı: işlev}. İşçi Python'u yoksa boş (model "araç yok" der)."""
    python = isci_python()
    if not python:
        return {}
    kayit = kayit or json.loads(KAYIT.read_text(encoding="utf-8"))
    return {ad: cagirici(p, python) for ad, p in kayit["beceriler"].items()}


def sina(arsiv, kayit):
    """Her (eylem, beceri) çiftini becerinin kendi ilk başarı vektörüyle modelden geçirir (gerçek çalıştırıcı).
    Sonuç: gecti (çıktı vektörün beklenen sonucuna eşit) | gecti-farkli | secim-yok (birden çok beceri karşılandı)
    | diğer model sonucu. Beklenen, paketin tests/vectors.json dosyasındandır (paket yazarının)."""
    from mlm import zincir
    arac, rapor = araclar(kayit), []
    for kok, adlar in kayit["eylemler"].items():
        for ad in adlar:
            p = kayit["beceriler"][ad]
            with zipfile.ZipFile(KATALOG / (ad + "-" + p["surum"] + ".zip")) as z:
                vektorler = json.loads(z.read(ad + "/tests/vectors.json"))
            v = next(v for v in vektorler if v["expected_exit"] == 0 and set(v["input"]) == set(p["zorunlu"]))
            data = {a: d if isinstance(d, str) else json.dumps(d, ensure_ascii=False) for a, d in v["input"].items()}
            t = zincir.tur(kok, data, arsiv, arac)
            if t["durum"] == "gecti":
                sonuc = "gecti" if json.loads(t["metin"]) == v["expected"]["result"] else "gecti-farkli"
            else:
                sonuc = "secim-yok" if t["neden"] == "esit-adimli-yontemler" else t["neden"] or t["durum"]
            rapor.append({"eylem": kok, "beceri": ad, "vektor": v["id"], "sonuc": sonuc})
    (BURASI / "arsiv" / "sinama-araclar.json").write_text(json.dumps(rapor, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return rapor


if __name__ == "__main__":
    kayit = kayit_kur()
    arsiv = json.loads(arsivle.ARSIV.read_text(encoding="utf-8"))
    arsive_ekle(arsiv, kayit)
    arsivle.ARSIV.write_text(json.dumps(arsiv, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(len(kayit["eylemler"]), "eylem;", len(kayit["beceriler"]), "beceri;",
          sum(len(v) for v in kayit["eylemler"].values()), "yöntem eklendi; işçi Python:", isci_python())
    rapor = sina(arsiv, kayit)
    import collections
    print(dict(collections.Counter(r["sonuc"] for r in rapor)))
    for r in rapor:
        if r["sonuc"] != "gecti":
            print("  ", r)
