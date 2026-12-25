"""Kanıt döngüsü: her vektörü Runner'ın kendi komut satırıyla çağırır (chain/ içinden):
    SKILLCHAIN_WORKER_PYTHON=<işçi> <işçi> -m skillchain.runner run <ad> <sürüm> <arşiv sha256>  < girdi
ve yanıt baytlarını vektördeki beklenen zarfla, çıkış kodunu expected_exit ile, ayrıca arşivden açılan paketin
doğrudan `python -B tool/main.py` çağrısıyla karşılaştırır. Runner içe aktarılmaz, değiştirilmez."""
import hashlib, json, os, subprocess, sys, tempfile, zipfile
from pathlib import Path
chain, py, surum = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
sys.path.insert(0, str(chain))
from skillchain.sozlesme import jcs
env = {"PATH": "/usr/bin:/bin", "SKILLCHAIN_WORKER_PYTHON": py}
toplam = hata = 0
for arsiv in sorted((chain / "catalog").glob(f"khal-*-{surum}.zip")):
    ad = arsiv.name[: -len(f"-{surum}.zip")]
    sha = hashlib.sha256(arsiv.read_bytes()).hexdigest()
    print(f"paket={ad} surum={surum} sha256={sha}")
    with zipfile.ZipFile(arsiv) as z, tempfile.TemporaryDirectory() as acik:
        z.extractall(acik)
        kok = Path(acik) / ad
        vekt = json.loads((kok / "tests/vectors.json").read_bytes())
        girdiler = [(v["id"], jcs(v["input"]), v["expected_exit"], jcs(v["expected"]) + b"\n") for v in vekt]
        girdiler.append(("bozuk-json", b"{", 2, None))
        for kimlik, ham, bek_cikis, bek_govde in girdiler:
            r = subprocess.run([py, "-m", "skillchain.runner", "run", ad, surum, sha], input=ham, cwd=chain,
                               capture_output=True, env=env)
            d = subprocess.run([py, "-B", "tool/main.py"], input=ham, cwd=kok, capture_output=True, env={"PATH": "/usr/bin:/bin"})
            tamam = (r.returncode == bek_cikis and (bek_govde is None or r.stdout == bek_govde)
                     and (d.returncode, d.stdout) == (r.returncode, r.stdout))
            toplam += 1; hata += not tamam
            print(f"{kimlik}: {'TAMAM' if tamam else 'HATA'} cikis={r.returncode} beklenen_cikis={bek_cikis} "
                  f"beklenenle_ayni={bek_govde is None or r.stdout == bek_govde} "
                  f"dogrudan_ayni={(d.returncode, d.stdout) == (r.returncode, r.stdout)} stdout={r.stdout.decode('utf-8').rstrip()}")
print(f"toplam={toplam} hata={hata}")
sys.exit(1 if hata else 0)
