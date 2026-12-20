"""github-blob-read paketini ağ kapalıyken doğrular; gerçek GitHub koşusunu ayrı kanıt olarak kaydeder.

Kullanım (chain/ dizininden):
    SKILLCHAIN_WORKER_PYTHON=<python> python ekosistem/api/dogrula.py [--canli]

Ağsız kısım (runs/deney-api/dogrulama.json):
  - arşiv temiz bir yola çıkarılır, dosya özetleri künyeyle karşılaştırılır;
  - her vektör doğrudan CLI ile `unshare -rn` altında (ağ ad alanı boş) ve Runner ile F8 işçi kafesinde koşar;
    beklenen yanıt, çıkış kodu ve doğrudan/Runner bayt eşitliği denetlenir;
  - başarı ve bir geçersiz vektör iki temiz süreçte; bir başarı girdisi ters anahtar sırası, başka geçici yol,
    saat dilimi, yerel ayar ve hash tohumuyla yeniden koşar;
  - şema dışı istekte Runner INVALID_INPUT/2 döner ve işçi açmaz;
  - kayıtlı yanıtsız (canlı) istek kafeste ağ bulamaz: INTERNAL_ERROR/3.
Canlı kısım (--canli, runs/deney-api/canli.json): kayıtlı yanıtsız istekler kafessiz ve ağ vekiliyle koşar.
Kayıtlı yanıtla alınan sonuç canlı koşunun yerine geçmez (Standart §6 son madde); iki kanıt ayrı tutulur.
"""

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

CHAIN = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(CHAIN))
from skillchain.runner import Catalog, Environment, Runner  # noqa: E402
from skillchain.sozlesme import jcs  # noqa: E402

NAME, VERSION = "github-blob-read", "0.2.0"
ARCHIVE = CHAIN / "catalog-deney-ag" / f"{NAME}-{VERSION}.zip"
OUT = CHAIN / "runs" / "deney-api"
PY = os.environ["SKILLCHAIN_WORKER_PYTHON"]
BASE_ENV = {"PATH": "/usr/bin:/bin", "LANG": "C.UTF-8", "PYTHONHASHSEED": "0"}


def direct(root, raw, env=None, offline=True):
    cmd = ([ "unshare", "-rn"] if offline else []) + [PY, "-B", "tool/main.py"]
    e = dict(BASE_ENV, **(env or {}))
    if not offline:
        for k in ("HTTPS_PROXY", "https_proxy", "SSL_CERT_FILE", "REQUESTS_CA_BUNDLE"):
            if k in os.environ:
                e[k] = os.environ[k]
    p = subprocess.run(cmd, cwd=root, input=raw, capture_output=True, timeout=30, env=e)
    return p.returncode, p.stdout


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main(argv):
    canli = "--canli" in argv
    digest = sha(ARCHIVE.read_bytes())
    rows, fails = [], 0
    with tempfile.TemporaryDirectory(prefix="gbr-") as tmp:
        with zipfile.ZipFile(ARCHIVE) as z:
            z.extractall(tmp)
        root = Path(tmp) / NAME
        manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        bad_files = [k for k, v in manifest["files_sha256"].items() if sha((root / k).read_bytes()) != v]
        vectors = json.loads((root / "tests" / "vectors.json").read_text(encoding="utf-8"))
        with Runner(Catalog(ARCHIVE.parent), Environment(PY)) as runner:
            for v in vectors:
                raw = jcs(v["input"])
                want = jcs(v["expected"]) + b"\n"
                d_code, d_out = direct(root, raw)
                before = runner.workers_started
                r_code, r_out = runner.call(NAME, VERSION, digest, raw)
                ok = (d_code == r_code == v["expected_exit"] and d_out == r_out == want)
                fails += not ok
                rows.append({"id": v["id"], "case": v["case"], "dogrudan_cikis": d_code, "runner_cikis": r_code,
                             "isci_acildi": runner.workers_started > before, "sonuc": "PASS" if ok else "FAIL"})
            # Şema dışı istek: işçi açılmamalı.
            before = runner.workers_started
            s_code, s_out = runner.call(NAME, VERSION, digest, jcs({"owner": "a"}))
            schema_ok = (s_code == 2 and json.loads(s_out)["error"]["code"] == "INVALID_INPUT"
                         and runner.workers_started == before)
            # Canlı istek kafeste: ağ yok.
            live_req = {k: vectors[0]["input"][k] for k in ("owner", "repo", "blob_sha")}
            c_code, c_out = runner.call(NAME, VERSION, digest, jcs(live_req))
            cage_net_ok = c_code == 3 and json.loads(c_out)["error"]["code"] == "INTERNAL_ERROR"
        # Tekrarlanabilirlik.
        rep = []
        picks = [v for v in vectors if v["case"] in ("typical", "boundary", "edge")] + \
                [next(v for v in vectors if v["case"] == "invalid")]
        for v in picks:
            raw = jcs(v["input"])
            a, b = direct(root, raw), direct(root, raw)
            rep.append({"id": v["id"], "iki_temiz_surec_ayni": a == b})
        v0 = vectors[0]
        reordered = json.dumps(dict(reversed(list(v0["input"].items()))), ensure_ascii=False).encode("utf-8")
        with tempfile.TemporaryDirectory(prefix="gbr-yol2-") as tmp2:
            with zipfile.ZipFile(ARCHIVE) as z:
                z.extractall(tmp2)
            var = direct(Path(tmp2) / NAME, reordered,
                         env={"TZ": "Pacific/Kiritimati", "LANG": "tr_TR.UTF-8", "LC_ALL": "tr_TR.UTF-8",
                              "PYTHONHASHSEED": "12345"})
        variation_ok = var == direct(root, jcs(v0["input"]))
        report = {
            "paket": f"{NAME}@{VERSION}", "arsiv_sha256": digest, "ag": "kapali (unshare -rn ve F8 kafesi)",
            "dosya_ozetleri": "PASS" if not bad_files else {"FAIL": bad_files},
            "vektorler": rows, "vektor_sonucu": f"{len(rows) - fails}/{len(rows)}",
            "tekrarlanabilirlik": rep, "varyasyon_ayni": variation_ok,
            "runner_sema_disi_istek": "PASS" if schema_ok else "FAIL",
            "kafeste_canli_istek": {"cikis": c_code, "kod": json.loads(c_out)["error"]["code"] if c_code else None,
                                    "beklenen": "INTERNAL_ERROR/3, ag yok", "sonuc": "PASS" if cage_net_ok else "FAIL"},
            "pytest": "kosulmadi: pytest bu ortamda kurulu degil (test bagimliligi); vektorler ayni karsilastirmayla elle kosuldu",
        }
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "dogrulama.json").write_bytes(jcs(report) + b"\n")
        print(json.dumps(report, ensure_ascii=False, indent=1))
        if canli:
            live = []
            for v in vectors:
                if v["case"] not in ("typical", "boundary"):
                    continue
                req = {k: v["input"][k] for k in ("owner", "repo", "blob_sha")}
                code, out = direct(root, jcs(req), offline=False)
                live.append({"id": v["id"], "girdi": req, "cikis": code,
                             "vektor_beklentisiyle_ayni": code == v["expected_exit"]
                             and out == jcs(v["expected"]) + b"\n"})
            (OUT / "canli.json").write_bytes(jcs({"paket": f"{NAME}@{VERSION}", "arsiv_sha256": digest,
                                                  "ortam": "kafessiz, ag vekil uzerinden, anahtar pakette yok",
                                                  "kosular": live}) + b"\n")
            print(json.dumps(live, ensure_ascii=False))
        if "--kafesli-canli" in argv:
            # kafes-ag-paket dalı: aynı canlı istekler üç yoldan; çıktılar olduğu gibi kaydedilir.
            ag = {(NAME, VERSION, digest): {"vekil": os.environ["HTTPS_PROXY"],
                                            "ca": os.environ["SSL_CERT_FILE"]}}
            yan = []
            with Runner(Catalog(ARCHIVE.parent), Environment(PY)) as kapali, \
                    Runner(Catalog(ARCHIVE.parent), Environment(PY), ag_izinli=ag) as acik:
                for v in vectors:
                    if v["case"] not in ("typical", "boundary"):
                        continue
                    req = jcs({k: v["input"][k] for k in ("owner", "repo", "blob_sha")})
                    d = direct(root, req, offline=False)
                    k = kapali.call(NAME, VERSION, digest, req)
                    a = acik.call(NAME, VERSION, digest, req)
                    yan.append({"id": v["id"],
                                "kafessiz": {"cikis": d[0], "stdout": d[1].decode("utf-8", "replace")},
                                "kafes_agsiz": {"cikis": k[0], "stdout": k[1].decode("utf-8", "replace")},
                                "kafes_agli": {"cikis": a[0], "stdout": a[1].decode("utf-8", "replace"),
                                               "teshis": acik.last_call},
                                "kafessiz_ile_agli_bayt_ayni": d == a})
            (OUT / "kafesli-canli.json").write_bytes(jcs({"paket": f"{NAME}@{VERSION}", "arsiv_sha256": digest,
                                                          "kosular": yan}) + b"\n")
            print(json.dumps(yan, ensure_ascii=False, indent=1))
    return 0 if fails == 0 and schema_ok and cage_net_ok and variation_ok and not bad_files else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
