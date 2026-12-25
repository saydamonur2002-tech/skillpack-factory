"""Denetçi yardımcısı: Runner'ın kendi kafesinde (skillchain.kafes) komut koşturur ve Runner API'sini çağırır.

Runner'ın python'u ile, Runner'ın chain/ dizininden çalıştırılır. stdin: JSON iş listesi; stdout: JSON sonuç listesi.
İş türleri:
  {"tur":"kafes","root":..,"python":..,"args":[..],"env":{..},"stdin_b64":..,"limits":{..},"ic_kok":opsiyonel}
  {"tur":"runner","catalog":..,"python":..,"calls":[{"name","version","sha","stdin_b64"}]}
  {"tur":"yalitim","python":..}
Paket kodu bu süreçte içe aktarılmaz; yalnız kafesin içindeki ayrı süreçte çalışır.
"""
import base64, json, os, subprocess, sys
from pathlib import Path
sys.path.insert(0, os.getcwd())
from skillchain import kafes, runner as R  # noqa: E402


def kafes_kos(j):
    limits = j["limits"]
    eski = kafes.ICERDEKI_KOK
    if j.get("ic_kok"):
        kafes.ICERDEKI_KOK = j["ic_kok"]
    try:
        cage = kafes.yeni(limits, python_yolu=j["python"], paket_koku=Path(j["root"]), usr=True)
        env = dict(R._clean_env(kafes.EV), **j.get("env", {}))
        command = cage.hazirla([j["python"], *j["args"]], env)
    finally:
        kafes.ICERDEKI_KOK = eski
    try:
        proc = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                env=R._clean_env("/nonexistent"), pass_fds=(cage.durum_w,),
                                preexec_fn=R._limits(limits))
        cage.baslatildi(proc)
        try:
            out, err = proc.communicate(base64.b64decode(j.get("stdin_b64", "")), timeout=j.get("timeout", 60))
            zaman = False
        except subprocess.TimeoutExpired:
            R._kill_group(proc); cage.oldur(); out, err = proc.communicate(); zaman = True
        durum, ihlal = cage.durum(), cage.ihlaller()
    finally:
        cage.oldur(); cage.temizle()
    kod = None
    if durum and durum.get("tur") == "cikis":
        kod = durum["kod"]
    elif durum and durum.get("tur") == "sinyal":
        kod = -int(durum["sinyal"])
    return {"exit": kod, "durum": durum, "ihlaller": ihlal, "zaman_asimi": zaman,
            "stdout_b64": base64.b64encode(out).decode(), "stderr_b64": base64.b64encode(err[-4000:]).decode()}


def runner_kos(j):
    out = []
    with R.Runner(R.Catalog(Path(j["catalog"])), R.Environment(j["python"])) as rn:
        for c in j["calls"]:
            once = rn.workers_started
            code, body = rn.call(c["name"], c["version"], c["sha"], base64.b64decode(c["stdin_b64"]))
            out.append({"exit": code, "stdout_b64": base64.b64encode(body).decode(),
                        "isci_baslatma": rn.workers_started - once, "last_call": rn.last_call})
    return out


def yalitim(j):
    env = R.Environment(j["python"])
    try:
        bilgi = env.check_isolation()
        return {"gecti": True, "olcumler": env.last_isolation, "python": bilgi.get("python"),
                "uid": bilgi.get("uid"), "net": bilgi.get("net")}
    except R.RunnerError as e:
        return {"gecti": False, "olcumler": env.last_isolation, "hata": e.code}


if __name__ == "__main__":
    sonuc = []
    for j in json.load(sys.stdin):
        try:
            sonuc.append({"kafes": kafes_kos, "runner": runner_kos, "yalitim": yalitim}[j["tur"]](j))
        except Exception as e:  # noqa: BLE001
            sonuc.append({"hata": f"{type(e).__name__}: {e}"[:400]})
    json.dump(sonuc, sys.stdout)
