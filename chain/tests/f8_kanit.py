"""F8 kanıt koşuları: runs/f8-* altına yalıtım ölçümü (önce/sonra), kaçış denemeleri ve sunucu demosu yazar.

    SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/f8_kanit.py runs
"""

import base64
import hashlib
import http.client
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import kacispack  # noqa: E402
from skillchain import sunucu  # noqa: E402
from skillchain.runner import Catalog, Environment, Runner  # noqa: E402

PY = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)
ESKI_ONEK = ["unshare", "--net", "--", "setpriv", "--reuid=65534", "--regid=65534", "--clear-groups", "--"]
ESKI_OLCUM = r"""
import json, os, sys
hedef = sys.argv[1]
def oldu(f):
    try:
        f(); return True
    except OSError:
        return False
def yaz(y):
    def f():
        open(y, "w").write("x"); os.unlink(y)
    return f
def catal():
    pid = os.fork()
    if pid == 0:
        os._exit(0)
    os.waitpid(pid, 0)
print(json.dumps({
    "ana_makine_dosyasi_okunur": oldu(lambda: open(hedef).read()),
    "etc_passwd_okunur": oldu(lambda: open("/etc/passwd").read()),
    "ana_makine_tmp_yazilir": oldu(yaz("/tmp/f8-olcum")),
    "dev_shm_yazilir": oldu(yaz("/dev/shm/f8-olcum")),
    "ana_makine_surecleri_gorunur": len([p for p in os.listdir("/proc") if p.isdigit()]) > 1,
    "catallanabilir_processes_1_iken": oldu(catal),
    "no_new_privs_kapali": "NoNewPrivs:\t0" in open("/proc/self/status").read(),
}, sort_keys=True))
"""


def yalitim(out):
    hedef_dizin = tempfile.mkdtemp()
    os.chmod(hedef_dizin, 0o755)
    hedef = Path(hedef_dizin) / "isaret"
    hedef.write_text("x")
    hedef.chmod(0o644)
    try:
        eski = json.loads(subprocess.run([*ESKI_ONEK, PY, "-I", "-c", ESKI_OLCUM, str(hedef)], capture_output=True,
                                         text=True, timeout=30, cwd="/").stdout)
    finally:
        shutil.rmtree(hedef_dizin, ignore_errors=True)
    ortam = Environment(PY)
    yeni = ortam.check_isolation()["yalitim"]
    (out / "olcum.json").write_text(json.dumps({
        "aciklama": "Önce: F5-F7 işçi öneki (ağ ad alanı + nobody). Değer true ise açık var. "
                    "Sonra: F8 kafesi; 19 denetimin her biri true olmalı, yoksa paket kodu çalıştırılmaz.",
        "once_aciklar": eski, "sonra_denetimler": yeni,
        "sonra_hepsi_gecti": all(yeni.values())}, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


def kacis(out):
    d = tempfile.mkdtemp()
    try:
        _, sha1 = kacispack.build(d)
        _, sha4 = kacispack.build(d, processes=4, version="0.1.4")
        sir = Path(d) / "ana-makine-sirri.txt"
        sir.write_text("ANA-MAKINE-SIRRI")
        sir.chmod(0o666)
        os.chmod(d, 0o755)
        satirlar = []
        with Runner(Catalog(d), Environment(PY)) as r:
            for mode, sha, surum in [("kacis", sha1, "0.1.0"), ("catal", sha1, "0.1.0"), ("bellek", sha1, "0.1.0"),
                                     ("tasma", sha1, "0.1.0"), ("gecici_doldur", sha1, "0.1.0"),
                                     ("kacak", sha4, "0.1.4"), ("kacak_uyu", sha4, "0.1.4")]:
                t0 = time.monotonic()
                code, body = r.call(kacispack.NAME, surum, sha, json.dumps({"mode": mode, "hedef": str(sir)}).encode())
                yanit = json.loads(body)
                if yanit.get("ok") and mode in ("kacis", "gecici_doldur"):
                    yanit = json.loads(yanit["result"]["value"])
                satirlar.append({"mod": mode, "processes": 4 if sha == sha4 else 1, "cikis": code,
                                 "sure_ms": round((time.monotonic() - t0) * 1000), "neden": r.last_call.get("cause"),
                                 "yanit": yanit})
        (out / "kacis.json").write_text(json.dumps({"sir_dosyasi_degismedi": sir.read_text() == "ANA-MAKINE-SIRRI",
                                                    "denemeler": satirlar}, ensure_ascii=False, indent=2) + "\n")
    finally:
        shutil.rmtree(d, ignore_errors=True)


def sunucu_demo(out):
    d = Path(tempfile.mkdtemp())
    kayit = []
    try:
        kimlikler = d / "kimlikler.json"
        anahtar = sunucu.anahtar_ekle(kimlikler, "demo", ["kosu:baslat", "kosu:oku"])
        katalog = Catalog()
        uyg = sunucu.Sunucu(sunucu.Kimlikler(kimlikler), sunucu.yapilandirma_yukle(CHAIN / "sunucu/isler.json", katalog),
                            d / "veri", PY, katalog=katalog)
        httpd = sunucu.HttpSunucu(("127.0.0.1", 0), uyg)
        threading.Thread(target=httpd.serve_forever, daemon=True).start()

        def iste(yontem, yol, govde=None, yetki=True):
            c = http.client.HTTPConnection("127.0.0.1", httpd.server_address[1], timeout=30)
            b = {"Authorization": f"Bearer {anahtar}"} if yetki else {}
            veri = json.dumps(govde).encode() if govde is not None else None
            if veri:
                b["Content-Type"] = "application/json"
            c.request(yontem, yol, body=veri, headers=b)
            y = c.getresponse()
            g = json.loads(y.read())
            c.close()
            gosterim = json.loads(json.dumps(g))
            if "ciktilar" in gosterim:
                for cikti in gosterim["ciktilar"].values():
                    cikti["icerik_base64"] = f"<{len(cikti['icerik_base64'])} karakter>"
            kayit.append({"istek": f"{yontem} {yol}", "yetki": "Bearer <anahtar>" if yetki else None,
                          "durum": y.status, "yanit": gosterim})
            return y.status, g

        iste("GET", "/v1/saglik", yetki=False)
        iste("POST", "/v1/kosular", {"is": "satis-aylik-xlsx", "girdiler": {"csv_text": "x"}}, yetki=False)
        iste("GET", "/v1/kimlik")
        csv = (CHAIN / "fixture/sales.csv").read_text(encoding="utf-8")
        _, g = iste("POST", "/v1/kosular", {"is": "satis-aylik-xlsx", "girdiler": {"csv_text": csv}})
        uyg.bekle()
        iste("GET", f"/v1/kosular/{g['kosu_id']}")
        _, s = iste("GET", f"/v1/kosular/{g['kosu_id']}/sonuc")
        xlsx = base64.b64decode(s["ciktilar"]["calisma_kitabi"]["icerik_base64"])
        (out / "aylik-satis.xlsx").write_bytes(xlsx)
        httpd.shutdown()
        httpd.server_close()
        (out / "demo.json").write_text(json.dumps({"adimlar": kayit, "erisim_kaydi": httpd.erisim_kaydi,
                                                   "xlsx_sha256": hashlib.sha256(xlsx).hexdigest()},
                                                  ensure_ascii=False, indent=2) + "\n")
    finally:
        shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    kok = Path(sys.argv[1] if len(sys.argv) > 1 else CHAIN / "runs")
    for ad, f in (("f8-yalitim", yalitim), ("f8-kacis", kacis), ("f8-sunucu-demo", sunucu_demo)):
        hedef = kok / ad
        hedef.mkdir(parents=True, exist_ok=True)
        f(hedef)
        print(ad, "yazıldı")
