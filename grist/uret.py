"""grist paketlerinin üreticisi (sürüm 1.0.0): paketler/<ad>/ ve kaynak/ girdilerinden deterministik ZIP yazar.

Kullanım: python uret.py <paket> [--cikti <dizin>]     (varsayılan çıktı: catalog/)
Paket kodunu çalıştırmaz. Kaynak baytlarını kaynak.json özetleriyle, bağlamayı ast ile statik olarak denetler.
"""
import argparse
import ast
import hashlib
import json
import sys
import zipfile
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path[:0] = [str(BURASI / "kaynak/pypi/rfc8785-0.1.4-py3-none-any.whl")]
import rfc8785  # noqa: E402

URETICI = "1.0.0"
DISARIDA = {"manifest.json", "paket.json", "ornekler.json"}


def ozet(veri):
    return hashlib.sha256(veri).hexdigest()


def jcs(veri):
    return rfc8785.dumps(json.loads(veri)) + b"\n"


def tanim_adlari(veri):
    return {d.name for d in ast.parse(veri).body if isinstance(d, ast.FunctionDef)}


def uret(ad, cikti):
    dizin = BURASI / "paketler" / ad
    sabit = json.loads((BURASI / "kaynak.json").read_text())
    kunye = json.loads((dizin / "manifest.json").read_text())
    tanim = json.loads((dizin / "paket.json").read_text())
    assert kunye["name"] == ad and kunye["denetim"]["producer_version"] == URETICI

    dosyalar = {}
    for yol in sorted(dizin.rglob("*")):
        goreli = yol.relative_to(dizin).as_posix()
        if yol.is_file() and goreli not in DISARIDA and "__pycache__" not in goreli and ".pytest_cache" not in goreli:
            dosyalar[goreli] = jcs(yol.read_bytes()) if goreli.endswith(".json") else yol.read_bytes()

    kaynak = kunye["source"]
    assert (kaynak["repository"], kaynak["commit"]) == (sabit["grist-core"]["repository"], sabit["grist-core"]["commit"])
    for d in kaynak["files"]:  # kaynak kanıtı: commit'teki baytlar, değiştirilmeden
        veri = (BURASI / "kaynak/grist-core" / d["upstream_path"]).read_bytes()
        assert ozet(veri) == d["sha256"] == sabit["grist-core"]["files"][d["upstream_path"]], d["upstream_path"]
        dosyalar[d["package_path"]] = veri
    for b in kunye["runtime"]["dependencies"]:  # paketten yüklenen bağımlılık arşivleri
        if b["path"]:
            veri = (BURASI / "kaynak/pypi" / b["distribution"]).read_bytes()
            assert ozet(veri) == b["sha256"] == sabit["pypi"][b["distribution"]], b["name"]
            dosyalar[b["path"]] = veri
    for hedef, (arsiv, uye) in tanim["wheel_texts"].items():  # lisans metinleri arşivin kendi içinden, ham
        dosyalar[hedef] = zipfile.ZipFile(BURASI / "kaynak/pypi" / arsiv).read(uye)

    # Statik bağlama denetimi: kaynak sembolü giriş dosyasında tanımlı; main.py'nin adını verdiği her tanım kaynakta var.
    onek = "references/upstream/"
    assert kaynak["symbol"] in tanim_adlari(dosyalar[onek + kaynak["entry_path"]])
    ana = ast.parse(dosyalar[kunye["implementation"]["path"]])
    assert kunye["implementation"]["symbol"] in tanim_adlari(dosyalar[kunye["implementation"]["path"]])
    baglanan = []
    for dugum in ast.walk(ana):
        if isinstance(dugum, ast.Call) and getattr(dugum.func, "id", "") == "_tanimla":
            dosya, adlar = ast.literal_eval(dugum.args[0]), set(ast.literal_eval(dugum.args[1]))
            yol = onek + str(Path(kaynak["entry_path"]).parent / dosya)
            assert adlar <= tanim_adlari(dosyalar[yol]), (dosya, adlar)
            baglanan += [f"{dosya}:{a}" for a in sorted(adlar)]
    assert f"{Path(kaynak['entry_path']).name}:{kaynak['symbol']}" in baglanan

    # Sıra kuralları (§3) ve yol başvuruları
    for alan in ("input_partitions", "boundaries", "known_edge_cases"):
        assert kunye[alan] == sorted(kunye[alan]), alan
    assert [b["name"] for b in kunye["runtime"]["dependencies"]] == sorted(b["name"] for b in kunye["runtime"]["dependencies"])
    assert [c["id"] for c in kunye["license"]["components"]] == sorted(c["id"] for c in kunye["license"]["components"])
    assert [d["package_path"] for d in kaynak["files"]] == sorted(d["package_path"] for d in kaynak["files"])
    for c in kunye["license"]["components"]:
        assert all(y in dosyalar for y in c["paths"] + c["texts"]), c["id"]

    kunye["files_sha256"] = {yol: ozet(veri) for yol, veri in sorted(dosyalar.items())}
    dosyalar["manifest.json"] = rfc8785.dumps(kunye) + b"\n"

    cikti.mkdir(parents=True, exist_ok=True)
    hedef = cikti / f"{ad}-{kunye['version']}.zip"
    with zipfile.ZipFile(hedef, "w", zipfile.ZIP_STORED, allowZip64=False) as z:  # §9.1
        for yol in sorted(dosyalar, key=lambda y: f"{ad}/{y}".encode("ascii")):
            bilgi = zipfile.ZipInfo(f"{ad}/{yol}", date_time=(1980, 1, 1, 0, 0, 0))
            bilgi.compress_type = zipfile.ZIP_STORED
            bilgi.create_system, bilgi.create_version, bilgi.extract_version = 3, 20, 20
            bilgi.external_attr = 0o100644 << 16
            z.writestr(bilgi, dosyalar[yol])
    veri = hedef.read_bytes()
    print(json.dumps({"zip": hedef.name, "sha256": ozet(veri), "bytes": len(veri), "files": len(dosyalar),
                      "bound": baglanan}))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("paket")
    p.add_argument("--cikti", type=Path, default=BURASI / "catalog")
    a = p.parse_args()
    uret(a.paket, a.cikti)
