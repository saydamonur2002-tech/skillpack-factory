"""Ajanlı üretim hattının belirlenimli adımları (bkz. ROLLER.md).

    python fabrika/hat.py kilitle <ad> <tanim.py yolu>   # KUDÜS çıktısını özetiyle kilitler, depoya alır
    python fabrika/hat.py hakem <ad> [wheel dizini] [aday dizini]  # YAHVE: kilit + vektör kıyası

Hakem kilitten sonra değişmiş tanim.py'yi kabul etmez (INVALID_TEST). Kıyas iş kuralını (perform) doğrudan
çağırır; şema düzeyindeki geçersiz vektörler ortam kurulmadan UNDETERMINED kalır. Ortam varsa (jsonschema,
rfc8785 kurulu) arşiv kurulur ve gerçek CLI ile her vektör koşar.
"""
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CHAIN = HERE.parent
sys.path.insert(0, str(CHAIN))
from skillchain import kafes, vendor
from skillchain.runner import Catalog, Environment, Runner, RunnerError, _clean_env, _kill_group, _make_readonly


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
    kod = (HERE / "tablo.py").read_text(encoding="utf-8") + "\n" + \
        (HERE / "beceriler" / ad / "perform.py").read_text(encoding="utf-8")
    alan = {}
    exec(compile(kod, f"{ad}/perform.py", "exec"), alan)
    return alan["perform"]


def _ortam_var():
    return importlib.util.find_spec("jsonschema") and importlib.util.find_spec("rfc8785")


def _ac(ad, t, hedef, catalog_dir):
    import zipfile
    hedef = Path(hedef)
    with zipfile.ZipFile(catalog_dir / f"{t.AD}-{t.SURUM}.zip") as z:
        z.extractall(hedef)
    return hedef / t.AD


def _cli_hukmu(kok, env):
    """Gerçek CLI: arşivden açılan tool/main.py, stdin JCS, stdout bayt ve çıkış kodu kıyası."""
    from skillchain.sozlesme import jcs
    vektorler = json.loads((kok / "tests" / "vectors.json").read_text(encoding="utf-8"))
    sonuc = []
    for v in vektorler:
        r = subprocess.run([sys.executable, "-B", "tool/main.py"], cwd=kok, input=jcs(v["input"]),
                           capture_output=True, timeout=10, env=env)
        tamam = r.returncode == v["expected_exit"] and r.stdout == jcs(v["expected"]) + b"\n"
        sonuc.append({"id": v["id"], "karar": "PASS" if tamam else "FAIL", "cikis": r.returncode,
                      **({} if tamam else {"gozlenen": r.stdout.decode("utf-8", "replace")[:500]})})
    return sonuc


def _pytest(kok, env):
    r = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"], cwd=kok,
                       capture_output=True, text=True, env=env)
    return {"cikis": r.returncode, "ozet": r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-300:]}


def _vendor_hukmu(t, kok, manifest, catalog_dir):
    """Gömülü bağımlılıkların testleri ve işçi çağrıları gerçek kafeste çalışır."""
    from skillchain.sozlesme import jcs

    environment = Environment(sys.executable)
    archive = catalog_dir / f"{t.AD}-{t.SURUM}.zip"
    digest = sha(archive)
    vektorler = json.loads((kok / "tests" / "vectors.json").read_text(encoding="utf-8"))
    sonuc = []
    with Runner(Catalog(archive.parent), environment) as runner:
        for v in vektorler:
            code, output = runner.call(t.AD, t.SURUM, digest, jcs(v["input"]))
            body = json.loads(output)
            blocked = code == 4 and body.get("error", {}).get("code") == "RUNNER_UNAVAILABLE"
            ok = code == v["expected_exit"] and output == jcs(v["expected"]) + b"\n"
            sonuc.append({"id": v["id"], "karar": "UNDETERMINED" if blocked else ("PASS" if ok else "FAIL"),
                          "cikis": code})
            if blocked:
                return sonuc, {"durum": "BLOCKED", "neden": "Runner kafesi veya ortamı hazır değil"}

    # pytest'in kendi işçi süreçlerini başlatabilmesi için test kafesinin süreç
    # sınırı ayrıdır; gerçek Runner çağrıları yukarıda becerinin kendi sınırındadır.
    try:
        external = {d["name"]: d["version"] for d in manifest["runtime"]["dependencies"] if d.get("path") is None}
        info = environment._probe(external)
        if any(info["deps"].get(k) != v for k, v in external.items()):
            raise RunnerError("RUNNER_UNAVAILABLE")
        site = vendor.install(kok, manifest, include_tests=True)
        _make_readonly(kok)
        kafes.paket_hazirla(kok)
        limits = {"processes": 4, "memory_bytes": 512 * 1024 * 1024, "cpu_ms": 180000}
        cage = kafes.yeni(limits, python_yolu=sys.executable, paket_koku=kok)
        try:
            env = dict(_clean_env(kafes.EV), PYTEST_DISABLE_PLUGIN_AUTOLOAD="1")
            if site is not None:
                env["PYTHONPATH"] = vendor.SITE
            command = cage.hazirla([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"], env)
            proc = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT, pass_fds=(cage.durum_w,), start_new_session=True)
            cage.baslatildi(proc)
            try:
                out, _ = proc.communicate(timeout=180)
            except subprocess.TimeoutExpired:
                _kill_group(proc)
                proc.communicate()
                return sonuc, {"cikis": 1, "ozet": "pytest zaman aşımı"}
            status = cage.durum()
            if not status or status.get("tur") != "cikis":
                return sonuc, {"durum": "BLOCKED", "neden": "pytest kafesi çalışmadı"}
            code = status["kod"]
            return sonuc, {"cikis": code, "ozet": out.decode("utf-8", "replace")[-1000:]}
        finally:
            cage.oldur()
            cage.temizle()
    except (RunnerError, kafes.KafesHatasi, OSError):
        return sonuc, {"durum": "BLOCKED", "neden": "test ortamı veya kafesi hazır değil"}


def hakem(ad, vendor_dir=None, catalog_dir=None):
    catalog_dir = Path(catalog_dir) if catalog_dir is not None else CHAIN / "catalog"
    kayit = HERE / "kayit" / ad
    kilit = json.loads((kayit / "kilit.json").read_text(encoding="utf-8"))
    tanim_yolu = HERE / "beceriler" / ad / "tanim.py"
    if sha(tanim_yolu) != kilit["tanim_sha256"]:
        hukum = {"beceri": ad, "karar": "INVALID_TEST", "neden": "tanim.py kilitten sonra değişmiş"}
    else:
        spec = importlib.util.spec_from_file_location("tanim", tanim_yolu)
        t = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(t)
        perform = _perform(ad) if not getattr(t, "EK_BAGIMLILIK", []) else None
        sonuc = []
        for v in t.VEKTORLER if perform is not None else []:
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
            komut = [sys.executable, str(HERE / "uret.py"), "--cikti", str(catalog_dir), ad]
            if vendor_dir is not None:
                komut += ["--vendor-dir", str(vendor_dir)]
            uretim = subprocess.run(komut, capture_output=True, text=True)
            cli = {"uret": uretim.returncode, "cikti": (uretim.stdout + uretim.stderr).strip()[-2000:]}
            if uretim.returncode == 0:
                with TemporaryDirectory(prefix="hakem-") as tmp:
                    kok = _ac(ad, t, tmp, catalog_dir)
                    manifest = json.loads((kok / "manifest.json").read_text(encoding="utf-8"))
                    if vendor.dependencies(manifest, manifest["files_sha256"]):
                        sonuc, cli["pytest"] = _vendor_hukmu(t, kok, manifest, catalog_dir)
                    else:
                        env = dict(os.environ)
                        sonuc, cli["pytest"] = _cli_hukmu(kok, env), _pytest(kok, env)
        kararlar = {s["karar"] for s in sonuc}
        pytest_sonuc = cli.get("pytest", {}) if cli else {}
        if "FAIL" in kararlar or (cli and cli["uret"]) or pytest_sonuc.get("cikis", 0):
            karar = "FAIL"
        elif kararlar == {"PASS"} and pytest_sonuc.get("durum") != "BLOCKED":
            karar = "PASS"
        else:
            karar = "UNDETERMINED"
        hukum = {"beceri": ad, "kilit": kilit["tanim_sha256"], "perform_sha256": sha(HERE / "beceriler" / ad / "perform.py"),
                 "karar": karar,
                 "sayim": {k: sum(s["karar"] == k for s in sonuc) for k in sorted(kararlar)},
                 "vektorler": sonuc, "cli": cli}
    (kayit / "hukum.json").write_text(json.dumps(hukum, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: hukum[k] for k in ("beceri", "karar") if k in hukum} | {"sayim": hukum.get("sayim")},
                     ensure_ascii=False))
    return 0 if hukum["karar"] == "PASS" else 1


if __name__ == "__main__":
    komut, ad, *rest = sys.argv[1:]
    raise SystemExit(kilitle(ad, rest[0]) if komut == "kilitle" else hakem(ad, rest[0] if rest else None, rest[1] if len(rest) > 1 else None))
