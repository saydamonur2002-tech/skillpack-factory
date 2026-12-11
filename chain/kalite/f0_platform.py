"""Üç işletim sistemini karşılaştırma (F0, platform-macos-windows): aynı girdi, bayt bayt aynı çıktı.

Her sistemde DEMO.md senaryoları (`demo.py calistir --hepsi`, iki kez) ve 20'lik zincir koşar. `topla`
bu kosuların zamana bağlı olmayan sonuçlarını ve ölçülen kaynak kullanımını tek dosyaya yazar:

- ciktilar: her senaryonun XLSX ve aylık toplam dosyasının SHA-256'sı
- sonuclar: karar, durum, durduğu adım, işçi sayısı, XLSX özeti
- adimlar: her adımın becerisi, sürümü, durumu, hata kodu ve yanıt özeti (yanıt baytlarının SHA-256'sı)
- zincir: 20 koşuda görülen XLSX özetleri ve eşleşen sayısı
- kaynak: her adımın ölçülen işlemci süresi ve en yüksek belleği (sınır yok, yalnız ölçüm)

`karsilastir` iki ya da daha çok sistemin dosyasını karşılaştırır. Geçmesi için: her sistemde senaryolar
eşleşmiş, iki koşu kendi içinde aynı, karşılaştırılan bütün alanlar sistemler arasında aynı ve her
başarılı adımın işlemci ve bellek ölçümü kayıtlı olmalı.

    $PY kalite/f0_platform.py topla --demo ../demo-cikti --demo ../demo-cikti-2 --zincir ../f0-zincir/zincir.json --cikti ../platform.json
    $PY kalite/f0_platform.py karsilastir linux.json macos.json windows.json --cikti karsilastirma.json
"""
import argparse
import hashlib
import json
import platform
import sys
from pathlib import Path

KARSILASTIRILAN = ("ciktilar", "sonuclar", "adimlar", "zincir")
CIKTI_DOSYALARI = ("aylik-satis.xlsx", "aylik_toplamlar.json")
SONUC_ALANLARI = ("karar", "durum", "durdugu_adim", "isci", "xlsx_sha256")


def sha(yol):
    return hashlib.sha256(Path(yol).read_bytes()).hexdigest()


def demo_oku(dizin):
    """Bir `calistir --hepsi` çıktısından zamana bağlı olmayan sonuçlar ve ölçülen kaynaklar."""
    dizin = Path(dizin)
    ciktilar, sonuclar, adimlar, kaynak = {}, {}, {}, {}
    for senaryo in sorted(p for p in dizin.iterdir() if p.is_dir()):
        ad = senaryo.name
        for dosya in CIKTI_DOSYALARI:
            if (senaryo / dosya).is_file():
                ciktilar[f"{ad}/{dosya}"] = sha(senaryo / dosya)
        if (senaryo / "sonuc.json").is_file():
            s = json.loads((senaryo / "sonuc.json").read_text(encoding="utf-8"))
            sonuclar[ad] = {k: s.get(k) for k in SONUC_ALANLARI}
        if (senaryo / "run-log.json").is_file():
            log = json.loads((senaryo / "run-log.json").read_text(encoding="utf-8"))
            adimlar[ad], kaynak[ad] = [], {"adimlar": [], "toplam": log.get("resources")}
            for adim in log.get("steps", []):
                adimlar[ad].append({"id": adim.get("id"), "beceri": (adim.get("skill") or {}).get("name"),
                                    "surum": (adim.get("skill") or {}).get("version"),
                                    "durum": adim.get("status"), "hata": adim.get("error_code"),
                                    "cikis": adim.get("exit_code"), "istek_sha256": adim.get("request_sha256"),
                                    "yanit_sha256": adim.get("response_sha256")})
                kaynak[ad]["adimlar"].append({"id": adim.get("id"), "durum": adim.get("status"),
                                              "cpu_ms": adim.get("cpu_ms"), "max_rss_kb": adim.get("max_rss_kb")})
    return {"ciktilar": ciktilar, "sonuclar": sonuclar, "adimlar": adimlar}, kaynak


def topla(a):
    kosular = [demo_oku(d) for d in a.demo]
    sonuc = {"olcum": "f0-platform/0.1", "platform": platform.system(), "makine": platform.machine(),
             "python": platform.python_version(), "demo_kosu": len(kosular), "sorunlar": []}
    ilk, kaynak = kosular[0]
    for i, (diger, _) in enumerate(kosular[1:], 2):
        if diger != ilk:
            sonuc["sorunlar"].append(f"{i}. demo koşusu ilkinden farklı")
    sonuc.update(ilk)
    sonuc["kaynak"] = kaynak
    for ad, s in ilk["sonuclar"].items():
        if s["karar"] != "ESLESTI":
            sonuc["sorunlar"].append(f"{ad}: karar {s['karar']}")
    if a.zincir:
        z = json.loads(Path(a.zincir).read_text(encoding="utf-8"))
        sonuc["zincir"] = {"kez": z.get("kez"), "eslesen": z.get("eslesen"), "xlsx": sorted(z.get("farkli_xlsx") or [])}
        if z.get("eslesen") != z.get("kez"):
            sonuc["sorunlar"].append(f"zincir {z.get('eslesen')}/{z.get('kez')}")
    else:
        sonuc["zincir"] = None
    Path(a.cikti).parent.mkdir(parents=True, exist_ok=True)
    Path(a.cikti).write_text(json.dumps(sonuc, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{sonuc['platform']} {sonuc['python']}: {len(ilk['ciktilar'])} çıktı, {len(ilk['sonuclar'])} senaryo, "
          f"sorun {len(sonuc['sorunlar'])}")
    for s in sonuc["sorunlar"]:
        print("  SORUN", s)
    return 0 if not sonuc["sorunlar"] else 1


def olcum_eksikleri(veri):
    """Başarılı adımlardan işlemci ya da bellek ölçümü olmayanlar."""
    eksik = []
    for ad, k in sorted((veri.get("kaynak") or {}).items()):
        for adim in k["adimlar"]:
            if adim["durum"] == "basarili" and not (isinstance(adim["cpu_ms"], int) and adim["cpu_ms"] >= 0
                                                    and isinstance(adim["max_rss_kb"], int) and adim["max_rss_kb"] > 0):
                eksik.append(f"{ad}/{adim['id']}")
    return eksik


def karsilastir_veri(veriler):
    """veriler: {sistem_adı: topla çıktısı}. (geçti, rapor)"""
    adlar = sorted(veriler)
    rapor = {"sistemler": {ad: {"platform": v.get("platform"), "python": v.get("python"),
                                "sorunlar": v.get("sorunlar", []), "olcum_eksik": olcum_eksikleri(v)}
                           for ad, v in veriler.items()},
             "farklar": {}}
    taban = veriler[adlar[0]]
    for alan in KARSILASTIRILAN:
        farkli = [ad for ad in adlar[1:] if veriler[ad].get(alan) != taban.get(alan)]
        if farkli:
            rapor["farklar"][alan] = {ad: _alan_farki(taban.get(alan), veriler[ad].get(alan)) for ad in farkli}
    bos = not taban.get("ciktilar") or not taban.get("sonuclar")
    gecti = (len(adlar) >= 2 and not bos and not rapor["farklar"]
             and all(not s["sorunlar"] and not s["olcum_eksik"] for s in rapor["sistemler"].values()))
    rapor["karar"] = "AYNI" if gecti else "FARKLI"
    rapor["taban"] = adlar[0]
    return gecti, rapor


def _alan_farki(a, b):
    if isinstance(a, dict) and isinstance(b, dict):
        return sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    return "farklı"


def karsilastir(a):
    veriler = {Path(y).stem: json.loads(Path(y).read_text(encoding="utf-8")) for y in a.dosyalar}
    gecti, rapor = karsilastir_veri(veriler)
    for ad, s in sorted(rapor["sistemler"].items()):
        print(f"{ad}: {s['platform']} python {s['python']}, sorun {len(s['sorunlar'])}, ölçümü eksik adım {len(s['olcum_eksik'])}")
    for alan, f in rapor["farklar"].items():
        print(f"FARK {alan}: {json.dumps(f, ensure_ascii=False)}")
    print(f"{rapor['karar']}: {len(veriler)} sistem, karşılaştırılan {', '.join(KARSILASTIRILAN)}")
    if a.cikti:
        Path(a.cikti).write_text(json.dumps(rapor, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return 0 if gecti else 1


def main(argv=None):
    for akis in (sys.stdout, sys.stderr):  # Windows'ta borulu çıktı cp1252 olabiliyor
        try:
            akis.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    p = argparse.ArgumentParser()
    alt = p.add_subparsers(dest="komut", required=True)
    t = alt.add_parser("topla")
    t.add_argument("--demo", action="append", required=True)
    t.add_argument("--zincir")
    t.add_argument("--cikti", required=True)
    k = alt.add_parser("karsilastir")
    k.add_argument("dosyalar", nargs="+")
    k.add_argument("--cikti")
    a = p.parse_args(argv)
    return topla(a) if a.komut == "topla" else karsilastir(a)


if __name__ == "__main__":
    raise SystemExit(main())
