"""github-blob-read paketini F8 işçi kafesi içinden Runner ile çağırır; sonucu runs/deney-api/kafes.json'a yazar.

Beklenen: kafeste ağ yok, paket INTERNAL_ERROR döner (Standart §6 işçi kafesinde uygulanıyor).
Kullanım (chain/ dizininden): SKILLCHAIN_WORKER_PYTHON=<python> python ekosistem/api/kafes_dene.py
"""
import hashlib
import json
import os
import sys
from pathlib import Path

CHAIN = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(CHAIN))
from skillchain.runner import Catalog, Environment, Runner  # noqa: E402
from skillchain.sozlesme import jcs  # noqa: E402

ARCHIVE = CHAIN / "catalog-deney-ag" / "github-blob-read-0.1.0.zip"
REQ = {"owner": "saydamonur2002-tech", "repo": "skillpack-factory",
       "blob_sha": "27dc998f6cc3278cc7951fd07ed5ae7b6b440204"}

digest = hashlib.sha256(ARCHIVE.read_bytes()).hexdigest()
with Runner(Catalog(ARCHIVE.parent), Environment(os.environ["SKILLCHAIN_WORKER_PYTHON"])) as r:
    try:
        out = r.call("github-blob-read", "0.1.0", digest, jcs(REQ))
        code, body = out
        sonuc = {"cagri": "tamam", "cikis_kodu": code, "cikti": json.loads(body)}
    except Exception as exc:  # noqa: BLE001
        sonuc = {"cagri": "hata", "tur": type(exc).__name__, "kod": str(exc)[:200]}
kayit = {"paket": "github-blob-read@0.1.0", "arsiv_sha256": digest, "girdi": REQ, "sonuc": sonuc}
(CHAIN / "runs" / "deney-api" / "kafes.json").write_bytes(jcs(kayit) + b"\n")
print(json.dumps(kayit, ensure_ascii=False)[:600])
