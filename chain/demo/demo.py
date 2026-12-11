"""F11 (PAT-15): Beceri Fabrikası uçtan uca demo komutu.

Yönerge: depo kökündeki DEMO.md. Komutlar chain/ dizininden, kök kullanıcıyla çalışır:

    PY=/home/py312/bin/python
    $PY demo/demo.py doktor                 # ortamı denetler, her sorunda ne yapılacağını yazar
    $PY demo/demo.py liste                  # senaryoları ve desteklenen sınırları gösterir
    $PY demo/demo.py calistir aylik-satis   # bir senaryo
    $PY demo/demo.py calistir --hepsi       # ağ ve anahtar istemeyen bütün senaryolar
    $PY demo/demo.py surum                  # sürüm ve bağımlılık listesi (JSON)

Her senaryo `skillchain.execute` ile, kullanıcının elle yazacağı komutun aynısıyla çalışır. Sonuç
senaryonun kesin kabul ölçütüyle karşılaştırılır (durum, aylık toplamlar, XLSX içeriği ve özeti,
işçi sayısı; beklenen durmada durduğu adım, hata kodu ve çalışmayan adımlar). Her koşu dizinine
`run-log.json`, `rapor.txt`, `rapor.html` ve `sonuc.json` yazılır.

Çıkış kodu: bütün koşan senaryolar beklenenle eşleştiyse 0, eşleşmeyen varsa 1, kullanım veya ortam
hatasında 2. Ağ ya da anahtar isteyen senaryo koşulları yoksa ATLANDI sayılır, başarısızlık sayılmaz.
"""

import argparse
import hashlib
import html
import json
import os
import platform
import shutil
import subprocess
import sys
import time
from pathlib import Path

CHAIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CHAIN))

from skillchain import report, xlsx_check  # noqa: E402

SENARYOLAR = CHAIN / "demo" / "senaryolar.json"
GEREKLI_DAGITIMLAR = {}  # requirements-runtime.txt'ten okunur
for _satir in (CHAIN / "requirements-runtime.txt").read_text(encoding="utf-8").splitlines():
    if "==" in _satir:
        _ad, _, _kalan = _satir.partition("==")
        GEREKLI_DAGITIMLAR[_ad.strip()] = _kalan.split()[0]


def yukle():
    return json.loads(SENARYOLAR.read_text(encoding="utf-8"))


def sha(yol):
    return hashlib.sha256(Path(yol).read_bytes()).hexdigest()


def varsayilan_python():
    return os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)


# --------------------------------------------------------------------------- doktor

def _herkes_okuyabilir_mi(yol):
    """İşçi `nobody` olarak çalışır: yolun her dizini başkalarınca geçilebilir olmalı."""
    p = Path(yol).resolve()
    for d in [*reversed(p.parents), p]:
        try:
            kip = d.stat().st_mode
        except OSError:
            return False, str(d)
        if d.is_dir() and not kip & 0o001:
            return False, str(d)
    return True, None


def _yonetici():
    if os.name == "nt":
        import ctypes
        try:
            return bool(ctypes.windll.shell32.IsUserAnAdmin())
        except OSError:
            return False
    return os.geteuid() == 0


def doktor(python):
    sonuclar = []

    def kayit(ad, tamam, ayrinti, cozum=None):
        sonuclar.append({"denetim": ad, "durum": "TAMAM" if tamam else "SORUN", "ayrinti": ayrinti,
                         **({"cozum": cozum} if not tamam and cozum else {})})
        return tamam

    from skillchain import kafes
    sistem, makine = platform.system(), platform.machine()
    desteklenen = {("Linux", "x86_64"), ("Darwin", "arm64"), ("Darwin", "x86_64"), ("Windows", "AMD64")}
    kayit("isletim_sistemi", (sistem, makine) in desteklenen, f"{sistem} {makine}",
          "Demo Linux x86_64, macOS (arm64/x86_64) ve Windows x64'te çalışır.")
    kayit("kok_kullanici", _yonetici(), f"{'yönetici' if os.name == 'nt' else 'uid ' + str(os.geteuid())}",
          "Yönetici olarak çalıştırın: Windows'ta yönetici PowerShell, macOS/Linux'ta sudo. "
          "Kafes işçiyi yetkisiz kullanıcıya düşürür ve sınırları kurar.")
    if kafes.PLATFORM == "linux":
        kayit("unshare", shutil.which("unshare") is not None, shutil.which("unshare") or "bulunamadı",
              "util-linux paketini kurun (unshare komutu).")
        surum = kafes.cgroup_surumu()
        kayit("cgroup", surum is not None,
              f"v{surum}, pids ve memory var" if surum else "pids ve memory denetleyicileri bulunamadı",
              "cgroup v1 (/sys/fs/cgroup/pids ve /memory) ya da v2 (/sys/fs/cgroup/cgroup.controllers içinde pids ve "
              "memory) gerekir. Rootless konteynerde ve WSL1'de bulunmaz.")
    else:
        modul = kafes.platform_modulu()
        if modul is not None:
            for ad, tamam, ayrinti, cozum in modul.on_kosullar():
                kayit(ad, tamam, ayrinti, cozum)
    if not Path(python).is_file():
        kayit("isci_python", False, f"{python} yok",
              "DEMO.md adım 3'teki gibi /home/py312 ortamını kurun ya da --python ile doğru yolu verin.")
        return sonuclar
    p = subprocess.run([python, "-c", "import re,sys,json,importlib.metadata as m\n"
                        "print(json.dumps({'surum':sys.version.split()[0],'onek':sys.prefix,'taban':sys.base_prefix,"
                        "'dag':{re.sub(r'[-_.]+','-',d.metadata['Name']).lower():d.version for d in m.distributions()}}))"],
                       capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        kayit("isci_python", False, "çalışmadı", "Python ortamını yeniden kurun (DEMO.md adım 3).")
        return sonuclar
    bilgi = json.loads(p.stdout)
    kayit("isci_python", bilgi["surum"].startswith("3.12."), f"Python {bilgi['surum']} ({python})",
          "İşçi ortamı Python 3.12 olmalı: uv venv --python python3.12 /home/py312")
    yanlis = {ad: bilgi["dag"].get(ad) for ad, s in GEREKLI_DAGITIMLAR.items() if bilgi["dag"].get(ad) != s}
    kayit("bagimliliklar", not yanlis,
          "requirements-runtime.txt ile aynı" if not yanlis else f"eksik/farklı: {yanlis}",
          "uv pip install --python <PY> --require-hashes --no-deps -r requirements-runtime.txt")
    if kafes.PLATFORM == "linux":
        yer_sorunu = [d for d in (bilgi["onek"], bilgi["taban"]) if d.startswith(("/tmp/", "/opt/"))]
        kayit("ortam_yeri", not yer_sorunu, f"önek {bilgi['onek']}, taban {bilgi['taban']}",
              "Ortamı /home altına kurun (ör. /home/py312). /tmp'yi kafes örter, /opt'ta bir test düşer.")
    elif kafes.PLATFORM == "macos":
        yer_sorunu = [d for d in (bilgi["onek"], bilgi["taban"]) if d.startswith(("/tmp/", "/private/", "/Users/"))]
        kayit("ortam_yeri", not yer_sorunu, f"önek {bilgi['onek']}, taban {bilgi['taban']}",
              "Ortamı kök kullanıcının dizinine kurun (ör. /opt/py312, DEMO.md). Ev dizinine nobody erişemez.")
    else:
        kayit("ortam_yeri", True, f"önek {bilgi['onek']}, taban {bilgi['taban']}")
    if os.name != "nt":
        okunur, engel = _herkes_okuyabilir_mi(Path(bilgi["taban"]) / "bin")
        kayit("ortam_izinleri", okunur, "herkes geçebilir" if okunur else f"geçilemeyen dizin: {engel}",
              "İşçi 'nobody' olarak çalışır; dizine chmod o+rx verin ya da ortamı /home altına kurun.")
    if all(s["durum"] == "TAMAM" for s in sonuclar):
        sonuclar.append(_kafesli_deneme(python))
    return sonuclar


def _kafesli_deneme(python):
    """Gerçek bir beceri çağrısı: kafes ölçümü, paket bütünlüğü ve işçinin hepsi birden sınanır."""
    from skillchain.runner import Catalog, Environment, Runner, RunnerError
    arsiv = CHAIN / "catalog" / "sales-monthly-total-0.1.1.zip"
    istek = b'{"currency":"TRY","sales_rows":[{"amount":"1.50","date":"2026-01-02"}]}'
    ortam = Environment(python)
    try:
        runner = Runner(Catalog(), ortam)
        try:
            kod, govde = runner.call("sales-monthly-total", "0.1.1", sha(arsiv), istek)
        finally:
            runner.close()
    except RunnerError as e:
        kod, govde = None, str(getattr(e, "code", e)).encode()
    beklenen = b'{"ok":true,"result":{"monthly_totals":[{"currency":"TRY","month":"2026-01","total":"1.50"}]}}'
    tamam = kod == 0 and govde.strip() == beklenen
    ayrinti = "kafeste bir beceri çağrısı beklenen yanıtı verdi" if tamam else \
        f"çıkış {kod}, yanıt {govde[:200].decode('utf-8', 'replace')}"
    if not tamam:  # hangi ölçümün tutmadığını söyle (yalnız ölçüm adları ve kafesin durum bildirimi)
        tutmayan = sorted(k for k, v in (getattr(ortam, "last_isolation", None) or {}).items() if not v)
        if tutmayan:
            ayrinti += f"; tutmayan ölçümler: {', '.join(tutmayan)}"
        son = getattr(ortam, "son_olcum", None) or {}
        if son.get("durum") or son.get("hata"):
            ayrinti += f"; kafes: {son.get('durum') or son.get('hata')}"
    kayit = {"denetim": "kafesli_cagri", "durum": "TAMAM" if tamam else "SORUN", "ayrinti": ayrinti}
    if not tamam:
        kayit["cozum"] = ("RUNNER_UNAVAILABLE ise kafes ölçümü geçmedi: chain/sunucu/README.md ve TEHDIT_MODELI.md'deki "
                          "gereksinimlere bakın; konteynerde --privileged ya da eşdeğer yetki gerekir.")
    return kayit


# --------------------------------------------------------------------------- senaryo koşusu

def _kosul(s, ag_izni):
    if s.get("ag") and not ag_izni:
        return "ağ gerektirir; --ag ile çalıştırın"
    if s.get("anahtar") and not os.environ.get(s["anahtar"]):
        return f"{s['anahtar']} ortam değişkeni tanımlı değil"
    return None


def komut(s, python, cikti):
    k = [python, "-m", "skillchain.execute", s["plan"], "--out", str(cikti), "--worker-python", python]
    for ad, deger in s.get("girdiler", {}).items():
        k += ["--input", f"{ad}={deger}"]
    if s.get("servis"):
        k += ["--servisler", s["servis"]["yapilandirma"], "--servis-girdisi", s["servis"]["girdi"]]
    return k


def karsilastir(s, log, cikti, isci):
    """Kesin kabul ölçütü. Sorun listesi döner; boşsa senaryo beklenenle eşleşiyor."""
    b = s["beklenen"]
    sorun = []
    if log.get("status") != b["durum"]:
        sorun.append(f"durum {log.get('status')}, beklenen {b['durum']}")
    if isci != b["isci"]:
        sorun.append(f"işçi sayısı {isci}, beklenen {b['isci']}")
    xlsx = Path(cikti) / "aylik-satis.xlsx"
    if b["durum"] == "completed":
        beklenen = json.loads((CHAIN / b["toplamlar"]).read_text(encoding="utf-8"))
        toplam_dosyasi = Path(cikti) / "aylik_toplamlar.json"
        gercek = json.loads(toplam_dosyasi.read_text(encoding="utf-8")) if toplam_dosyasi.is_file() else None
        istenen = [{"currency": beklenen["currency"], **r} for r in beklenen["monthly_totals"]]
        if gercek != istenen:
            sorun.append("aylık toplamlar beklenenden farklı")
        if not xlsx.is_file():
            sorun.append("XLSX yazılmadı")
        else:
            sorun += [f"XLSX: {p}" for p in xlsx_check.check(xlsx, CHAIN / b["toplamlar"])]
            if b.get("xlsx_sha256") and sha(xlsx) != b["xlsx_sha256"]:
                sorun.append(f"XLSX özeti {sha(xlsx)[:16]}…, beklenen {b['xlsx_sha256'][:16]}…")
    else:
        if log.get("stopped_at") != b.get("durdugu_adim"):
            sorun.append(f"durduğu adım {log.get('stopped_at')}, beklenen {b.get('durdugu_adim')}")
        kod = (log.get("failure") or {}).get("error_code")
        if kod != b.get("hata_kodu"):
            sorun.append(f"hata kodu {kod}, beklenen {b.get('hata_kodu')}")
        if (log.get("not_run") or []) != b.get("calismayan", []):
            sorun.append(f"çalışmayan adımlar {log.get('not_run')}, beklenen {b.get('calismayan')}")
        if xlsx.exists():
            sorun.append("durması gereken koşu XLSX yazdı")
    return sorun


def kos(s, python, kok):
    cikti = Path(kok) / s["ad"]
    cikti.parent.mkdir(parents=True, exist_ok=True)
    if cikti.exists():
        raise SystemExit(f"{cikti} zaten var; başka bir --cikti verin.")
    t0 = time.monotonic()
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    p = subprocess.run(komut(s, python, cikti), cwd=CHAIN, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=env, timeout=900)
    sure_ms = round((time.monotonic() - t0) * 1000)
    ozet = {}
    for satir in reversed(p.stdout.strip().splitlines()):
        try:
            ozet = json.loads(satir)
            break
        except ValueError:
            continue
    log_yolu = cikti / "run-log.json"
    if not log_yolu.is_file():
        sonuc = {"senaryo": s["ad"], "karar": "ESLESMEDI", "sorunlar": [f"koşu kaydı yazılmadı: {ozet or p.stdout[-300:]} {p.stderr[-1500:]}".rstrip()],
                 "yurutucu_cikis": p.returncode, "sure_ms": sure_ms}
        cikti.mkdir(parents=True, exist_ok=True)
        (cikti / "sonuc.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        return sonuc
    log = json.loads(log_yolu.read_text(encoding="utf-8"))
    isci = ozet.get("workers", log.get("worker_starts"))
    sorunlar = karsilastir(s, log, cikti, isci)
    metin = report.render(log)
    (cikti / "rapor.txt").write_text(metin + "\n", encoding="utf-8", newline="\n")
    xlsx = cikti / "aylik-satis.xlsx"
    sonuc = {"senaryo": s["ad"], "karar": "ESLESTI" if not sorunlar else "ESLESMEDI", "sorunlar": sorunlar,
             "run_id": log.get("run_id"), "durum": log.get("status"), "durdugu_adim": log.get("stopped_at"),
             "isci": isci, "yurutucu_cikis": p.returncode, "sure_ms": sure_ms,
             "xlsx_sha256": sha(xlsx) if xlsx.is_file() else None,
             "komut": " ".join(komut(s, "$PY", s["ad"]))}
    (cikti / "sonuc.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    (cikti / "rapor.html").write_text(html_rapor(s, log, sonuc, cikti), encoding="utf-8", newline="\n")
    return sonuc


# --------------------------------------------------------------------------- rapor ekranı

CSS = ("body{font-family:system-ui,sans-serif;max-width:860px;margin:2rem auto;padding:0 1rem;color:#1d1d1b}"
       "table{border-collapse:collapse;margin:.5rem 0 1.2rem}td,th{border:1px solid #ccc;padding:.3rem .6rem;"
       "text-align:left}th{background:#f2f2f0}.ok{color:#17663a}.no{color:#a12a2a}code{background:#f2f2f0;"
       "padding:0 .2rem}.not{color:#555}")


def html_rapor(s, log, sonuc, cikti):
    e = html.escape
    rep = log.get("report", {})
    durum_sinifi = "ok" if sonuc["karar"] == "ESLESTI" else "no"
    satirlar = "".join(
        f"<tr><td>{e(str(r.get('step')))}</td><td>{e(str(r.get('skill', '-')))}</td><td>{e(r['status'])}</td>"
        f"<td>{r.get('attempts', 0)}</td><td>{e(str(r.get('wall_ms', '-')))}</td>"
        f"<td>{e(r.get('error_code', '-'))}</td></tr>" for r in rep.get("steps", []))
    toplam_html = ""
    tdosya = Path(cikti) / "aylik_toplamlar.json"
    if tdosya.is_file():
        rows = json.loads(tdosya.read_text(encoding="utf-8"))
        toplam_html = ("<h2>Aylık toplamlar</h2><table><tr><th>Ay</th><th>Toplam</th><th>Para birimi</th></tr>"
                       + "".join(f"<tr><td>{e(r['month'])}</td><td>{e(r['total'])}</td><td>{e(r['currency'])}</td></tr>"
                                 for r in rows) + "</table>")
    hata_html = ""
    if log.get("failure"):
        f = log["failure"]
        hata_html = (f"<h2>Neden durdu</h2><p>Adım <code>{e(str(f.get('step') or f.get('where')))}</code>, "
                     f"kod <code>{e(str(f.get('error_code')))}</code>.</p><p>{e(str(f.get('guidance', '')))}</p>"
                     f"<p>Çalışmayan adımlar: {e(', '.join(log.get('not_run') or []) or '-')}</p>")
    sorun_html = "".join(f"<li>{e(x)}</li>" for x in sonuc["sorunlar"]) or "<li>yok</li>"
    sinir_html = "".join(f"<li>{e(x)}</li>" for x in yukle()["sinirlar"])
    return (f"<!DOCTYPE html><html lang=\"tr\"><head><meta charset=\"utf-8\"><title>{e(s['baslik'])}</title>"
            f"<style>{CSS}</style></head><body><h1>{e(s['baslik'])}</h1><p>{e(s['is'])}</p>"
            f"<p class=\"{durum_sinifi}\"><b>Kabul: {e(sonuc['karar'])}</b> · koşu durumu {e(str(log.get('status')))}"
            f" · {sonuc['isci']} işçi · {e(str(rep.get('total_wall_ms')))} ms</p>"
            f"<h2>Adımlar</h2><table><tr><th>Adım</th><th>Beceri</th><th>Durum</th><th>Deneme</th><th>ms</th>"
            f"<th>Hata</th></tr>{satirlar}</table>{toplam_html}{hata_html}"
            f"<h2>Beklenenden sapma</h2><ul>{sorun_html}</ul>"
            f"<p class=\"not\">Koşu {e(str(log.get('run_id')))} · plan {e(s['plan'])} · komut <code>{e(sonuc['komut'])}</code></p>"
            f"<h2>Desteklenen sınırlar</h2><ul>{sinir_html}</ul></body></html>\n")


# --------------------------------------------------------------------------- sürüm

def surum(python):
    def git(*a):
        p = subprocess.run(["git", "-C", str(CHAIN.parent), *a], capture_output=True, text=True)
        return p.stdout.strip() if p.returncode == 0 else None
    paketler = []
    for klasor in ("catalog", "catalog-deney-ag", "catalog-deneysel"):
        for arsiv in sorted((CHAIN / klasor).glob("*.zip")):
            paketler.append({"katalog": klasor, "arsiv": arsiv.name, "sha256": sha(arsiv)})
    planlar = {s["plan"] for s in yukle()["senaryolar"]}
    py = subprocess.run([python, "-c", "import sys;print(sys.version.split()[0])"], capture_output=True, text=True)
    return {"format": "skillchain-demo-surum/0.1", "demo": "F11 ilk uçtan uca prototip",
            "commit": git("rev-parse", "HEAD"), "standart": "SKILLPACK_STANDARDI-v3.0.0.md",
            "isci_python": py.stdout.strip() or None, "bagimliliklar": GEREKLI_DAGITIMLAR,
            "paketler": paketler, "planlar": {p: sha(CHAIN / p) for p in sorted(planlar)},
            "senaryolar": sha(SENARYOLAR)}


# --------------------------------------------------------------------------- CLI

def _utf8_cikis():
    """Windows'ta borulu çıktı cp1252 olabiliyor; Türkçe metin için UTF-8'e geç."""
    for akis in (sys.stdout, sys.stderr):
        if (getattr(akis, "encoding", "") or "").lower().replace("-", "") != "utf8":
            try:
                akis.reconfigure(encoding="utf-8")
            except (AttributeError, ValueError):
                pass


def main(argv=None):
    _utf8_cikis()
    ap = argparse.ArgumentParser(prog="demo", description="Beceri Fabrikası F11 demosu (chain/ içinden çalıştırın).")
    alt = ap.add_subparsers(dest="komut", required=True)
    d = alt.add_parser("doktor", help="ortamı denetler")
    d.add_argument("--python", default=varsayilan_python())
    alt.add_parser("liste", help="senaryoları ve sınırları gösterir")
    c = alt.add_parser("calistir", help="senaryo çalıştırır")
    c.add_argument("ad", nargs="*")
    c.add_argument("--hepsi", action="store_true", help="bütün senaryolar (koşulu olmayanlar atlanır)")
    c.add_argument("--ag", action="store_true", help="ağ gerektiren senaryolara izin ver")
    c.add_argument("--python", default=varsayilan_python())
    c.add_argument("--cikti", default=None, help="varsayılan demo-cikti/<UTC zaman>")
    v = alt.add_parser("surum", help="sürüm ve bağımlılık listesi")
    v.add_argument("--python", default=varsayilan_python())
    a = ap.parse_args(argv)
    os.chdir(CHAIN)
    veri = yukle()

    if a.komut == "liste":
        for s in veri["senaryolar"]:
            kosul = [x for x in (("ağ" if s.get("ag") else None), s.get("anahtar")) if x]
            print(f"{s['ad']:<18} {s['baslik']}" + (f"  [gerekir: {', '.join(kosul)}]" if kosul else ""))
            print(f"{'':<18} {s['is']}")
        print("\nDesteklenen sınırlar:")
        for x in veri["sinirlar"]:
            print(f"- {x}")
        return 0
    if a.komut == "doktor":
        sonuclar = doktor(a.python)
        for r in sonuclar:
            print(f"[{r['durum']:<5}] {r['denetim']}: {r['ayrinti']}")
            if r.get("cozum"):
                print(f"        ne yapmalı: {r['cozum']}")
        tamam = all(r["durum"] == "TAMAM" for r in sonuclar)
        print("\nOrtam hazır." if tamam else "\nOrtam hazır değil; yukarıdaki SORUN satırlarını giderin.")
        return 0 if tamam else 2
    if a.komut == "surum":
        print(json.dumps(surum(a.python), ensure_ascii=False, indent=2))
        return 0

    adlar = {s["ad"]: s for s in veri["senaryolar"]}
    secilen = list(adlar) if a.hepsi else a.ad
    if not secilen:
        print("Senaryo adı verin ya da --hepsi kullanın. Liste: demo.py liste")
        return 2
    bilinmeyen = [x for x in secilen if x not in adlar]
    if bilinmeyen:
        print(f"Bilinmeyen senaryo: {', '.join(bilinmeyen)}. Liste: demo.py liste")
        return 2
    if not Path(a.python).is_file():
        print(f"İşçi Python bulunamadı: {a.python}. Önce: demo.py doktor")
        return 2
    if not _yonetici():
        print("Yönetici (kök) yetkisi gerekli: işçi kafesi sınırları kurar ve işçiyi yetkisiz kullanıcıya düşürür. "
              "Linux/macOS'ta sudo, Windows'ta yönetici PowerShell; ortamı denetlemek için: demo.py doktor")
        return 2
    kok = Path(a.cikti) if a.cikti else CHAIN / "demo-cikti" / time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    hepsi = []
    for ad in secilen:
        s = adlar[ad]
        neden = _kosul(s, a.ag)
        if neden:
            hepsi.append({"senaryo": ad, "karar": "ATLANDI", "neden": neden})
            print(f"ATLANDI   {ad}: {neden}")
            continue
        r = kos(s, a.python, kok)
        hepsi.append(r)
        ek = f"durum {r.get('durum')}" + (f", durduğu adım {r['durdugu_adim']}" if r.get("durdugu_adim") else "") + \
             f", {r.get('isci')} işçi, {r['sure_ms']} ms"
        print(f"{r['karar']:<9} {ad}: {ek}")
        for x in r["sorunlar"]:
            print(f"          - {x}")
        print(f"          rapor: {kok / ad / 'rapor.html'}")
    (kok / "ozet.json").parent.mkdir(parents=True, exist_ok=True)
    (kok / "ozet.json").write_text(json.dumps({"format": "skillchain-demo-ozet/0.1", "sonuclar": hepsi},
                                              ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    koşan = [r for r in hepsi if r["karar"] != "ATLANDI"]
    basarili = all(r["karar"] == "ESLESTI" for r in koşan) and bool(koşan)
    print(f"\n{sum(r['karar'] == 'ESLESTI' for r in koşan)}/{len(koşan)} senaryo beklenenle eşleşti, "
          f"{len(hepsi) - len(koşan)} atlandı. Çıktılar: {kok}")
    return 0 if basarili else 1


if __name__ == "__main__":
    raise SystemExit(main())
