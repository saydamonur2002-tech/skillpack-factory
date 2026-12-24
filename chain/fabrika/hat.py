"""Ajanlı üretim hattının belirlenimli adımları (bkz. ROLLER.md).

    python fabrika/hat.py kilitle <ad> <tanim.py yolu>   # KUDÜS çıktısını özetiyle kilitler, depoya alır
    python fabrika/hat.py hakem <ad>                      # YAHVE: kilit + vektör kıyası → kayit/<ad>/hukum.json

Hakem kilitten sonra değişmiş tanim.py'yi kabul etmez (INVALID_TEST). Kıyas iş kuralını (perform) doğrudan
çağırır; şema düzeyindeki geçersiz vektörler ortam kurulmadan UNDETERMINED kalır. Ortam varsa (jsonschema,
rfc8785 kurulu) arşiv kurulur ve gerçek CLI ile her vektör koşar.
"""
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHAIN = HERE.parent
sys.path.insert(0, str(CHAIN))


def sha(yol):
    return hashlib.sha256(Path(yol).read_bytes()).hexdigest()


def kilitle(ad, kaynak):
    hedef = HERE / "beceriler" / ad / "tanim.py"
    shutil.copyfile(kaynak, hedef)
    kayit = HERE / "kayit" / ad
    kayit.mkdir(parents=True, exist_ok=True)
    kilit = {"beceri": ad, "tanim_sha256": sha(hedef), "sozlesme_sha256": sha(HERE / "beceriler" / ad / "sozlesme.md"),
             "perform_vardi": (HERE / "beceriler" / ad / "perform.py").exists()}
    (kayit / "kilit.json").write_text(json.dumps(kilit, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(kilit, ensure_ascii=False))


def _perform(ad):
    kod = (HERE / "tablo.py").read_text(encoding="utf-8") + "\n"
    # Tanımın gömdüğü öteki ortak dosyalar (ör. xlsx_ortak.py) ve paketin içinde taşınan kitaplık (TASINAN) da yüklenir.
    spec = importlib.util.spec_from_file_location("tanim_g", HERE / "beceriler" / ad / "tanim.py")
    tg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tg)
    for g in getattr(tg, "GOMULU", []):
        if g != "tablo.py":
            kod += (HERE / g).read_text(encoding="utf-8") + "\n"
    for b in getattr(tg, "TASINAN", []):
        if str(HERE / b["kok"]) not in sys.path:
            sys.path.insert(0, str(HERE / b["kok"]))
    kod += (HERE / "beceriler" / ad / "perform.py").read_text(encoding="utf-8")
    alan = {}
    exec(compile(kod, f"{ad}/perform.py", "exec"), alan)
    return alan["perform"]


def _ortam_var():
    return importlib.util.find_spec("jsonschema") and importlib.util.find_spec("rfc8785")


def _ac(ad, t):
    import tempfile
    import zipfile
    hedef = Path(tempfile.mkdtemp(prefix="hakem-"))
    with zipfile.ZipFile(CHAIN / "catalog" / f"{t.AD}-{t.SURUM}.zip") as z:
        z.extractall(hedef)
    return hedef / t.AD


def _cli_hukmu(ad, t):
    """Gerçek CLI: arşivden açılan tool/main.py, stdin JCS, stdout bayt ve çıkış kodu kıyası."""
    from skillchain.sozlesme import jcs
    kok = _ac(ad, t)
    vektorler = json.loads((kok / "tests" / "vectors.json").read_text(encoding="utf-8"))
    sonuc = []
    for v in vektorler:
        r = subprocess.run([sys.executable, "-B", "tool/main.py"], cwd=kok, input=jcs(v["input"]),
                           capture_output=True, timeout=10)
        tamam = r.returncode == v["expected_exit"] and r.stdout == jcs(v["expected"]) + b"\n"
        sonuc.append({"id": v["id"], "karar": "PASS" if tamam else "FAIL", "cikis": r.returncode,
                      **({} if tamam else {"gozlenen": r.stdout.decode("utf-8", "replace")[:500]})})
    return sonuc


def _pytest(ad, t):
    kok = _ac(ad, t)
    r = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"], cwd=kok,
                       capture_output=True, text=True)
    return {"cikis": r.returncode, "ozet": r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-300:]}


def hakem(ad):
    kayit = HERE / "kayit" / ad
    kilit = json.loads((kayit / "kilit.json").read_text(encoding="utf-8"))
    tanim_yolu = HERE / "beceriler" / ad / "tanim.py"
    if sha(tanim_yolu) != kilit["tanim_sha256"]:
        hukum = {"beceri": ad, "karar": "INVALID_TEST", "neden": "tanim.py kilitten sonra değişmiş"}
    else:
        spec = importlib.util.spec_from_file_location("tanim", tanim_yolu)
        t = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(t)
        perform = _perform(ad)
        sonuc = []
        for v in t.VEKTORLER:
            try:
                cikti, hata = perform(v["input"]), None
            except ValueError:
                cikti, hata = None, "ValueError"
            except Exception as e:  # noqa: BLE001
                cikti, hata = None, type(e).__name__
            if v["case"] == "invalid":
                karar = "PASS" if hata == "ValueError" else "UNDETERMINED"
            else:
                karar = "PASS" if hata is None and cikti == v["expected"] else "FAIL"
            sonuc.append({"id": v["id"], "karar": karar, **({"gozlenen": cikti if hata is None else hata}
                                                              if karar == "FAIL" else {})})
        cli = None
        if _ortam_var():
            uretim = subprocess.run([sys.executable, str(HERE / "uret.py"), ad], capture_output=True, text=True)
            cli = {"uret": uretim.returncode, "cikti": (uretim.stdout + uretim.stderr).strip()[-2000:]}
            if uretim.returncode == 0:
                sonuc, cli["pytest"] = _cli_hukmu(ad, t), _pytest(ad, t)
        kararlar = {s["karar"] for s in sonuc}
        hukum = {"beceri": ad, "kilit": kilit["tanim_sha256"], "perform_sha256": sha(HERE / "beceriler" / ad / "perform.py"),
                 "karar": "FAIL" if "FAIL" in kararlar else ("PASS" if kararlar == {"PASS"} else "UNDETERMINED"),
                 "sayim": {k: sum(s["karar"] == k for s in sonuc) for k in sorted(kararlar)},
                 "vektorler": sonuc, "cli": cli}
    (kayit / "hukum.json").write_text(json.dumps(hukum, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: hukum[k] for k in ("beceri", "karar") if k in hukum} | {"sayim": hukum.get("sayim")},
                     ensure_ascii=False))
    return 0 if hukum["karar"] != "FAIL" else 1


if __name__ == "__main__":
    komut, ad, *rest = sys.argv[1:]
    raise SystemExit(kilitle(ad, rest[0]) if komut == "kilitle" else hakem(ad))
