"""Bir paketi depodaki Skill Runner üzerinden (chain/skillchain/runner.py, değiştirilmeden) çağırır ve ham sonucu yazar.

Kullanım: python kosu.py <ad> <sürüm> --isci <işçi python'u>      (Runner'ın kendi bağımlılıkları kurulu python ile, root olarak)
Katalog varsayılanı bu klasördeki chain/catalog dizinidir; ana daldaki chain/catalog.a dokunulmaz. Her vektör ayrı işçide çalışır; ayrıca doğrudan
`python -B tool/main.py` çağrısıyla bayt bayt karşılaştırılır.
"""
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent / "chain"))
from skillchain.runner import Catalog, Environment, Runner  # noqa: E402

p = argparse.ArgumentParser()
p.add_argument("ad")
p.add_argument("surum")
p.add_argument("--isci", required=True)
p.add_argument("--katalog", type=Path, default=BURASI / "chain" / "catalog")
a = p.parse_args()

arsiv = a.katalog / f"{a.ad}-{a.surum}.zip"
sha = hashlib.sha256(arsiv.read_bytes()).hexdigest()
print(f"paket={a.ad} surum={a.surum} sha256={sha} isci={a.isci}")
with zipfile.ZipFile(arsiv) as z, tempfile.TemporaryDirectory() as acik:
    z.extractall(acik)
    kok = Path(acik) / a.ad
    vektorler = json.loads((kok / "tests/vectors.json").read_bytes())
    girdiler = [(v["id"], json.dumps(v["input"], separators=(",", ":")).encode(), v["expected_exit"]) for v in vektorler]
    girdiler.append(("bozuk-json", b"{", 2))
    with Runner(Catalog(a.katalog), Environment(a.isci)) as runner:
        for kimlik, ham, beklenen_cikis in girdiler:
            once = runner.workers_started
            cikis, govde = runner.call(a.ad, a.surum, sha, ham)
            d = subprocess.run([a.isci, "-B", "tool/main.py"], input=ham, cwd=kok, capture_output=True,
                               env={"PATH": "/usr/bin:/bin"})
            print(f"{kimlik}: cikis={cikis} isci={runner.workers_started - once} neden={runner.last_call.get('cause')} "
                  f"dogrudan_ayni={(d.returncode, d.stdout) == (cikis, govde)} beklenen_cikis={beklenen_cikis} "
                  f"stdout={govde.decode('utf-8').rstrip()}")
        print("yalitim=" + json.dumps(runner.environment.last_isolation, sort_keys=True))
