"""Kafesle ölçülen kapılar: SP04 (yalıtım), SP05 (CLI ve görev doğruluğu), SP06 (belirlenimcilik),
SP07 (Skill Runner). Kafes ve Runner deponundur (`chain/skillchain`); burada yalnız ölçüm ve karşılaştırma var.

Kök yetkisi gerekir (ad alanları, cgroup). Sağlanamazsa SP04 BLOCKED olur ve aday kodu çalıştırılmaz (§6).
"""
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK.parent / "chain"))
from skillchain import kafes  # noqa: E402
from skillchain.errors import RunnerError  # noqa: E402
from skillchain.runner import Catalog, Environment, Runner, _clean_env, _kill_group, _limits  # noqa: E402

GEREKSINIM = KOK / "gereksinimler" / "test-ortami.txt"
KANIT_ORTAMI = Path(os.environ.get("SKILLPACK_KANIT_ORTAMI", KOK / ".kanit-ortami"))
WHEELS = os.environ.get("SKILLPACK_WHEELS")
CLI = KOK / "runner" / "skill_runner.py"

# Sembolün gerçekten yürütüldüğünü gösteren iz sarmalayıcısı (§3, SP05): paket kodu değişmez,
# tool/main.py aynı yorumlayıcıyla __main__ olarak çalışır; çağrılan işlev adları stderr'e yazılır.
IZ = r"""
import json, runpy, sys
goruldu = set()
def iz(cerceve, olay, arg):
    if olay == "call" and cerceve.f_code.co_filename.endswith("tool/main.py"):
        goruldu.add(cerceve.f_code.co_name)
sys.setprofile(iz)
try:
    runpy.run_path("tool/main.py", run_name="__main__")
except SystemExit:
    pass
finally:
    sys.setprofile(None)
    sys.stderr.write(json.dumps(sorted(goruldu)))
"""


def jcs_bayt(v):
    return (json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def paket_cikar(zip_yolu, ad, hedef=None):
    """Kafeste `nobody`'nin okuyabileceği salt okunur çalışma kopyası."""
    hedef = Path(hedef or tempfile.mkdtemp(prefix="sp-kopya-"))
    hedef.chmod(0o755)
    with zipfile.ZipFile(zip_yolu) as z:
        for i in z.infolist():
            yol = hedef / i.filename
            yol.parent.mkdir(parents=True, exist_ok=True, mode=0o755)
            yol.write_bytes(z.read(i))
            yol.chmod(0o444)
    for d in [p for p in (hedef / ad).rglob("*") if p.is_dir()] + [hedef / ad]:
        d.chmod(0o555)
    return hedef / ad


def kopyayi_sil(kok):
    for p in [kok.parent, *kok.parent.rglob("*")]:
        p.chmod(0o755 if p.is_dir() else 0o644)
    shutil.rmtree(kok.parent, ignore_errors=True)


def kafeste(komut, *, python, paket_koku=None, limits, girdi=b"", env=None, sure=30):
    """Komutu deponun kafesinde, Runner'ın kullandığı sınırlarla çalıştırır."""
    limits = dict({"cpu_ms": 10000, "memory_bytes": 268435456, "processes": 1}, **limits)
    cage = kafes.Kafes(limits, python_yolu=python, paket_koku=paket_koku)
    zaman = False
    try:
        arg = cage.hazirla(komut, env or _clean_env(kafes.EV))
        proc = subprocess.Popen(arg, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                env=_clean_env("/nonexistent"), pass_fds=(cage.durum_w,), preexec_fn=_limits(limits))
        cage.baslatildi()
        try:
            out, err = proc.communicate(girdi, timeout=sure)
        except subprocess.TimeoutExpired:
            zaman = True
            _kill_group(proc)
            cage.oldur()
            out, err = proc.communicate(timeout=10)
        durum, ihlal = cage.durum(), cage.ihlaller()
        kalan = 0                     # öldürmeden sonra cgroup'ta yaşayan süreç kalmamalı
        for yol in cage.cgroup:
            try:
                kalan += len((yol / "cgroup.procs").read_text().split())
            except OSError:
                pass
    finally:
        cage.oldur()
        cage.temizle()
    return {"out": out, "err": err, "durum": durum, "ihlal": ihlal, "zaman_asimi": zaman, "kalan_surec": kalan}


# ======================================================================= SP04
class Olcum:
    """Fabrika koşusu başına bir kez ölçülür; her paketin SP04 kanıtına aynı kayıt girer."""

    def __init__(self, python):
        self.python = python
        self.durum, self.neden, self.kayit = "BLOCKED", "", {}
        if os.geteuid() != 0:
            self.neden = "Kafes kök yetkisi istiyor (ad alanları, cgroup); yalıtım ölçülemedi."
            return
        try:
            self._olc()
        except (kafes.KafesHatasi, RunnerError, OSError, subprocess.SubprocessError) as exc:
            self.durum, self.neden = "BLOCKED", f"Kafes kurulamadı: {type(exc).__name__} {getattr(exc, 'code', exc)}"

    def _olc(self):
        env = Environment(self.python)
        try:
            env.check_isolation()
            yalitim_ok = True
        except RunnerError:
            yalitim_ok = False
        self.kayit["yalitim_olcumu"] = env.last_isolation
        kontrol = {}
        r = kafeste([self.python, "-c", "while True: pass"], python=self.python, limits={}, sure=2)
        kontrol["duvar_saati_sonlandirma"] = r["zaman_asimi"] and r["kalan_surec"] == 0 and r["out"] == b""
        r = kafeste([self.python, "-c", "while True: pass"], python=self.python, limits={"cpu_ms": 1000}, sure=15)
        kontrol["islemci_siniri"] = not r["zaman_asimi"] and (r["durum"] or {}).get("tur") == "sinyal"
        r = kafeste([self.python, "-c", "b = b'x' * (512 << 20)"], python=self.python,
                    limits={"memory_bytes": 128 << 20}, sure=30)
        kontrol["bellek_siniri_gozetmen_dogruladi"] = "memory_limit" in r["ihlal"]
        r = kafeste([self.python, "-c", "import os\ntry:\n    os.fork()\nexcept OSError:\n    pass"],
                    python=self.python, limits={"processes": 1}, sure=15)
        kontrol["surec_siniri_gozetmen_dogruladi"] = "process_limit" in r["ihlal"]
        self.kayit["kaynak_kontrolleri"] = kontrol
        self.kayit["cevrimdisi_kurulum"] = self._cevrimdisi_kur()
        kurulum_ok = self.kayit["cevrimdisi_kurulum"].get("sonuc") == "PASS"
        tamam = yalitim_ok and all(env.last_isolation.values()) and all(kontrol.values())
        if not tamam:               # ortamın kusuru paketin kusuru değildir: FAIL değil BLOCKED
            bozuk = [k for k, v in {**env.last_isolation, **kontrol}.items() if not v]
            self.durum = "BLOCKED"
            self.neden = f"Kafes ölçümünde tutmayan denetim: {', '.join(bozuk) or 'yalıtım ölçümü'}; aday kod çalıştırılmadı."
        elif not kurulum_ok:
            self.durum = "BLOCKED"
            self.neden = f"Yalıtım ve kaynak denetimleri geçti; çevrimdışı kurulum: {self.kayit['cevrimdisi_kurulum'].get('neden')}"
        else:
            self.durum = "PASS"
            self.neden = (f"{len(env.last_isolation)} yalıtım ve {len(kontrol)} kaynak denetimi kafeste geçti; "
                          "test ortamı ağsız ad alanında hash'le kuruldu.")

    def _cevrimdisi_kur(self):
        if not WHEELS or not Path(WHEELS).is_dir():
            return {"sonuc": "BLOCKED", "neden": "SKILLPACK_WHEELS ile çevrimdışı wheel deposu verilmedi."}
        if KANIT_ORTAMI.exists():
            shutil.rmtree(KANIT_ORTAMI)
        adimlar = [
            ["unshare", "--net", "--", self.python, "-m", "venv", str(KANIT_ORTAMI)],
            ["unshare", "--net", "--", str(KANIT_ORTAMI / "bin/python"), "-m", "pip", "install", "-q",
             "--disable-pip-version-check", "--no-index", "--find-links", WHEELS, "--no-deps", "--require-hashes",
             "-r", str(GEREKSINIM)],
        ]
        for adim in adimlar:
            r = subprocess.run(adim, capture_output=True, text=True)
            if r.returncode != 0:
                return {"sonuc": "FAIL", "neden": f"çevrimdışı adım başarısız: {adim[3]} {r.stderr[-300:]}"}
        surumler = subprocess.run([str(KANIT_ORTAMI / "bin/python"), "-c",
                                   "import importlib.metadata as m;print(' '.join(f'{n}={m.version(n)}' "
                                   "for n in ['iniconfig','packaging','pluggy','pytest']))"],
                                  capture_output=True, text=True).stdout.strip()
        return {"sonuc": "PASS", "ag": "unshare --net (ağ ad alanı boş)", "kurulan": surumler}

    @property
    def test_python(self):
        return str(KANIT_ORTAMI / "bin/python")


# ======================================================================= SP05–SP07
def _gercek_dogruluk(vektorler, sonuc, manifest):
    bagimsiz = set()
    for x in vektorler:
        if x["oracle"]["kind"] == "independent" and sonuc[x["id"]]:
            bagimsiz.update(x["covers"])
    gerekli = set(manifest["input_partitions"]) | set(manifest["boundaries"]) | set(manifest["known_edge_cases"])
    if gerekli <= bagimsiz:
        return "bagimsiz"
    return "kismi" if bagimsiz else "sozlesme"


def sp05(olcum, zip_yolu, ad, surum, ozet, katalog_zip):
    kok = paket_cikar(zip_yolu, ad)
    satir, h = [], []
    try:
        manifest = json.loads((kok / "manifest.json").read_text("utf-8"))
        vektorler = json.loads((kok / "tests/vectors.json").read_text("utf-8"))
        # 1) adayın pytest dosyası, kafeste, çevrimdışı kurulan test ortamıyla
        r = kafeste([olcum.test_python, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_contract.py"],
                    python=olcum.test_python, paket_koku=kok, limits={"processes": 64, "memory_bytes": 1 << 30}, sure=180)
        son = r["out"].decode("utf-8", "replace").strip().splitlines()[-1:] or ["çıktı yok"]
        pytest_ok = (r["durum"] or {}).get("tur") == "cikis" and r["durum"]["kod"] == 0
        satir.append(f"pytest (kafeste): {son[0]}")
        if not pytest_ok:
            h.append("adayın pytest dosyası geçmedi")
            satir.append(r["out"].decode("utf-8", "replace")[-2500:])
        # 2) doğrulayıcının kendi betiği: her vektör gerçek Runner (kafes) üzerinden
        sonuc = {}
        with Runner(Catalog(katalog_zip), Environment(olcum.python)) as runner:
            for x in vektorler:
                ham = json.dumps(x["input"], ensure_ascii=False).encode("utf-8")
                kod, govde = runner.call(ad, surum, ozet, ham)
                sonuc[x["id"]] = (kod, govde) == (x["expected_exit"], jcs_bayt(x["expected"]))
                satir.append(f"vektör {x['id']}: {'EŞLEŞTİ' if sonuc[x['id']] else 'FARKLI'} (çıkış {kod})")
        if not all(sonuc.values()):
            h.append("vektör farkı: " + ", ".join(k for k, v in sonuc.items() if not v))
        # 3) yürütülen sembolün kanıtı
        ilk = next(x for x in vektorler if x["case"] == "typical")
        r = kafeste([olcum.python, "-B", "-c", IZ], python=olcum.python, paket_koku=kok, limits={},
                    girdi=json.dumps(ilk["input"], ensure_ascii=False).encode("utf-8"))
        try:
            cagrilan = json.loads(r["err"].decode("utf-8").strip().splitlines()[-1])
        except (ValueError, IndexError):
            cagrilan = []
        sembol = manifest["implementation"]["symbol"]
        satir.append(f"çağrılan işlevler ({ilk['id']}): {cagrilan}")
        if sembol not in cagrilan:
            h.append(f"sembol {sembol} yürütülmedi")
        # 4) truth_level gerçek kıyaslardan
        hesap = _gercek_dogruluk(vektorler, sonuc, manifest)
        satir.append(f"truth_level: künye={manifest['truth_level']} hesaplanan={hesap}")
        if hesap != manifest["truth_level"]:
            h.append(f"truth_level uyuşmazlığı ({manifest['truth_level']} != {hesap})")
        return ("FAIL" if h else "PASS"), "; ".join(h) or "pytest, vektörler, sembol izi ve truth_level kafeste doğrulandı.", \
            "\n".join(satir) + "\n", (hesap if not h else None)
    finally:
        kopyayi_sil(kok)


def sp06(olcum, zip_yolu, ad, surum, ozet, katalog_zip):
    satir, h = [], []
    kok = paket_cikar(zip_yolu, ad)
    try:
        vektorler = json.loads((kok / "tests/vectors.json").read_text("utf-8"))
        secilen = [x for x in vektorler if x["case"] == "typical"] + [next(x for x in vektorler if x["case"] == "invalid")]
        with Runner(Catalog(katalog_zip), Environment(olcum.python)) as runner:
            for x in secilen:
                ham = json.dumps(x["input"], ensure_ascii=False).encode("utf-8")
                a, b = runner.call(ad, surum, ozet, ham), runner.call(ad, surum, ozet, ham)
                satir.append(f"{x['id']}: iki ayrı işçi {'aynı bayt' if a == b else 'FARKLI'}")
                if a != b:
                    h.append(f"{x['id']} iki koşuda farklı")
            ilk = secilen[0]
            temel = runner.call(ad, surum, ozet, json.dumps(ilk["input"], ensure_ascii=False).encode("utf-8"))
        # anahtar sırası ters, başka geçici yol, saat dilimi, yerel ayar, hash tohumu
        ikinci = paket_cikar(zip_yolu, ad, tempfile.mkdtemp(prefix="sp-baska-yol-"))
        try:
            ters = json.dumps(dict(reversed(list(ilk["input"].items()))), ensure_ascii=False).encode("utf-8")
            env = dict(_clean_env(kafes.EV), TZ="Asia/Tokyo", LC_ALL="C", LANG="C", PYTHONHASHSEED="4242")
            r = kafeste([olcum.python, "-B", "tool/main.py"], python=olcum.python, paket_koku=ikinci, limits={},
                        girdi=ters, env=env)
        finally:
            kopyayi_sil(ikinci)
        kod = r["durum"]["kod"] if (r["durum"] or {}).get("tur") == "cikis" else None
        esit = (kod, r["out"]) == temel
        satir.append(f"{ilk['id']}: ters anahtar + başka yol + TZ/LC/hash tohumu {'aynı bayt' if esit else 'FARKLI'}")
        if not esit:
            h.append("ortam varyasyonunda fark")
    finally:
        kopyayi_sil(kok)
    return ("FAIL" if h else "PASS"), "; ".join(h) or "Temiz süreçlerde ve ortam varyasyonunda kanonik baytlar eşleşti.", \
        "\n".join(satir) + "\n"


def cli(ad, surum, ozet, ham, mod="aday", katalog=None):
    env = {"SKILL_RUNNER_MOD": mod, "SKILL_RUNNER_PYTHON": os.environ.get("SKILL_RUNNER_PYTHON", "")}
    if katalog:
        env["SKILL_RUNNER_KATALOG"] = str(katalog)
    r = subprocess.run([sys.executable, str(CLI), "run", ad, surum, ozet], input=ham, capture_output=True, env=env,
                       timeout=60)
    return r.returncode, r.stdout, "isci: baslatildi" in r.stderr.decode()


def sp07(olcum, zip_yolu, ad, surum, ozet, uyum):
    satir, h = [], []
    kok = paket_cikar(zip_yolu, ad)
    try:
        vektorler = json.loads((kok / "tests/vectors.json").read_text("utf-8"))
        ilk = next(x for x in vektorler if x["case"] == "typical")
        ham = json.dumps(ilk["input"], ensure_ascii=False).encode("utf-8")
        r = kafeste([olcum.python, "-B", "tool/main.py"], python=olcum.python, paket_koku=kok, limits={}, girdi=ham)
        dogrudan = (r["durum"]["kod"] if (r["durum"] or {}).get("tur") == "cikis" else None, r["out"])
    finally:
        kopyayi_sil(kok)
    kod, govde, isci = cli(ad, surum, ozet, ham)
    ok = (kod, govde) == dogrudan and kod == 0 and isci
    satir.append(f"geçerli ({ilk['id']}): çıkış {kod}, işçi {'açıldı' if isci else 'açılmadı'}, doğrudan çağrıyla "
                 f"{'aynı bayt' if (kod, govde) == dogrudan else 'FARKLI'}")
    if not ok:
        h.append("geçerli Runner çağrısı doğrudan çağrıyla eşleşmedi")
    kod, govde, isci = cli(ad, surum, ozet, b'{"sema_disi_alan":1}')
    ok = kod == 2 and json.loads(govde)["error"]["code"] == "INVALID_INPUT" and not isci
    satir.append(f"şema dışı istek: çıkış {kod}, işçi {'açıldı' if isci else 'açılmadı'}")
    if not ok:
        h.append("şema dışı istek INVALID_INPUT/işçisiz değil")
    satir.append(f"Runner §7.4 uyumluluk kanıtı: {uyum['durum']} ({uyum['yol']})")
    if h:
        return "FAIL", "; ".join(h), "\n".join(satir) + "\n"
    if uyum["durum"] != "PASS":   # Runner'ın kusuru adayın kusuru değildir
        return "BLOCKED", f"Paket çağrıları doğru; kullanılan Runner'ın §7.4 kanıtı {uyum['durum']}: " \
            + ", ".join(uyum["hatali"]), "\n".join(satir) + "\n"
    return ("FAIL" if h else "PASS"), "; ".join(h) or "Gerçek Runner çağrısı ve §7.4 uyumluluk kanıtı doğrulandı.", \
        "\n".join(satir) + "\n"


# ======================================================================= §7.4 Runner uyumluluğu
# Kusurlu fikstür paketler: liste-say'ın künyesi ve şeması aynen, yalnız işlev gövdesi kusurlu.
# Bunlar arşive ve kataloğa girmez; yalnız Runner'ın her kusuru doğru sınıfladığını ölçer.
FIKSTURLER = {
    "uyuyan": ("import time\n    time.sleep(60)\n    return {'adet': 0}", (3, "TIMEOUT"), "wall_timeout"),
    "bellek-yiyen": ("parca = [bytearray(1 << 20) for _ in range(2048)]\n    return {'adet': len(parca)}",
                     (3, "RESOURCE_LIMIT"), "memory_limit"),
    "catallanan": ("import os\n    pid = os.fork()\n    if pid == 0:\n        os._exit(0)\n    return {'adet': 0}",
                   (3, "RESOURCE_LIMIT"), "process_limit"),
    "bozuk-cikti": ("return {'adet': 'uc'}", (3, "INTERNAL_ERROR"), "output_schema_mismatch"),
    "fazla-stdout": ("print('ek satir')\n    return {'adet': 0}", (3, "INTERNAL_ERROR"), "malformed_output"),
    "cikis-uyusmazligi": ("import os, sys\n    sys.stdout.buffer.write('{\"error\":{\"code\":\"INVALID_INPUT\",\"message\":"
                          "\"Girdi koşulları karşılanmadı.\"},\"ok\":false}\\n'.encode())\n    sys.stdout.flush()\n"
                          "    os._exit(0)", (3, "INTERNAL_ERROR"), "exit_code_mismatch"),
    "sahte-kaynak-hatasi": ("import os, sys\n    sys.stdout.buffer.write('{\"error\":{\"code\":\"RESOURCE_LIMIT\",\"message\":"
                            "\"Çalışma kaynağı sınırı aşıldı.\"},\"ok\":false}\\n'.encode())\n    sys.stdout.flush()\n"
                            "    os._exit(3)", (3, "INTERNAL_ERROR"), "unverified_operational_error"),
}


def _kod(govde):
    try:
        return json.loads(govde)["error"]["code"]
    except (ValueError, KeyError, TypeError):
        return None


def uyumluluk(olcum, temiz_tanimlar, paket_dosyalari, zip_yaz, surum, py_surum):
    """§7.4: Runner kusurlu paketleri ve Runner tarafı hataları doğru sınıflıyor mu? Bir kez ölçülür."""
    import copy
    import hashlib
    satir, h = [], []
    dizin = Path(tempfile.mkdtemp(prefix="sp-uyum-"))
    try:
        zdizin = dizin / "zip"
        zdizin.mkdir()
        ozetler, temiz = {}, {}
        for t in temiz_tanimlar:
            z = zdizin / f"{t['ad']}-{surum}.zip"
            zip_yaz(t["ad"], paket_dosyalari(t, py_surum), z)
            temiz[t["ad"]] = (hashlib.sha256(z.read_bytes()).hexdigest(), z, t)
        temel_tanim = next(t for t in temiz_tanimlar if t["ad"] == "liste-say")
        for ad, (govde, _, _) in FIKSTURLER.items():
            t = copy.deepcopy(temel_tanim)
            t["ad"] = f"fikstur-{ad}"
            t["kod"] = f"def {t['sembol']}(girdi):\n    {govde}"
            z = zdizin / f"{t['ad']}-{surum}.zip"
            zip_yaz(t["ad"], paket_dosyalari(t, py_surum), z)
            ozetler[ad] = hashlib.sha256(z.read_bytes()).hexdigest()
        ham = b'{"liste":[1,2,3]}'
        with Runner(Catalog(zdizin), Environment(olcum.python)) as runner:
            # iki farklı şemalı temiz paket: geçerli girdide işçi tam bir kez açılır, baytlar doğrudan çağrıyla aynı;
            # bozuk JSON / şema dışı / 65.537 bayt istekte işçi açılmaz
            for ad, (ozet, z, t) in temiz.items():
                girdi = json.dumps(next(x for x in t["vektorler"] if x["case"] == "typical")["input"],
                                   ensure_ascii=False).encode("utf-8")
                kok = paket_cikar(z, ad)
                try:
                    r = kafeste([olcum.python, "-B", "tool/main.py"], python=olcum.python, paket_koku=kok, limits={},
                                girdi=girdi)
                finally:
                    kopyayi_sil(kok)
                once = runner.workers_started
                kod, govde = runner.call(ad, surum, ozet, girdi)
                ok = (kod, govde) == (0, r["out"]) and runner.workers_started == once + 1
                satir.append(f"{ad} geçerli: çıkış {kod}, işçi +{runner.workers_started - once}, doğrudan çağrıyla "
                             f"{'aynı bayt' if govde == r['out'] else 'FARKLI'} {'TAMAM' if ok else 'HATALI'}")
                if not ok:
                    h.append(f"{ad} geçerli")
                for durum, ham_, beklenen in (("bozuk-json", b'{"x":', (2, "INVALID_JSON")),
                                              ("sema-disi", b'{"tanimsiz":1}', (2, "INVALID_INPUT")),
                                              ("cok-buyuk", b" " * 65537, (2, "INPUT_TOO_LARGE"))):
                    once = runner.workers_started
                    kod, govde = runner.call(ad, surum, ozet, ham_)
                    ok = (kod, _kod(govde)) == beklenen and runner.workers_started == once
                    satir.append(f"{ad} {durum}: {(kod, _kod(govde))} işçi +{runner.workers_started - once} "
                                 f"{'TAMAM' if ok else 'HATALI'}")
                    if not ok:
                        h.append(f"{ad} {durum}")
            for ad, (_, beklenen, neden) in FIKSTURLER.items():
                kod, govde = runner.call(f"fikstur-{ad}", surum, ozetler[ad], ham)
                bulunan = (kod, _kod(govde))
                gozlem = runner.last_call.get("cause")
                ok = bulunan == beklenen and gozlem == neden
                satir.append(f"{ad}: {bulunan} neden={gozlem} beklenen={beklenen}/{neden} {'TAMAM' if ok else 'HATALI'}")
                if not ok:
                    h.append(ad)
            # §5 tablosu: NOT_FOUND = katalogda ad ve sürüm yok; REJECTED = özet/bütünlük denetimi başarısız
            for ad, cagri, beklenen in (
                    ("eksik-paket", ("fikstur-yok", surum, "0" * 64), (4, "PACKAGE_NOT_FOUND")),
                    ("eksik-surum", ("fikstur-uyuyan", "9.9.9", "1" * 64), (4, "PACKAGE_NOT_FOUND")),
                    ("yanlis-ozet", ("fikstur-uyuyan", surum, ozetler["bozuk-cikti"]), (4, "PACKAGE_REJECTED"))):
                once = runner.workers_started
                kod, govde = runner.call(*cagri, ham)
                ok = (kod, _kod(govde)) == beklenen and runner.workers_started == once
                satir.append(f"{ad}: {(kod, _kod(govde))} işçi +{runner.workers_started - once} beklenen={beklenen} "
                             f"{'TAMAM' if ok else 'HATALI'}")
                if not ok:
                    h.append(ad)
            # bulgu (kapıyı etkilemez): katalogda olmayan sürüm + başka sürümün özeti. Runner paketi özetle
            # bulup künye uyuşmazlığından REJECTED verir; §5'in harfi NOT_FOUND der, §7.4 ikisini de kabul eder.
            kod, govde = runner.call("fikstur-uyuyan", "9.9.9", ozetler["uyuyan"], ham)
            satir.append(f"not: olmayan sürüm + var olan özet: {(kod, _kod(govde))} (§7.4 'ilgili NOT_FOUND veya REJECTED')")
        # yayın modunda yetkisiz (REJECTED) paket: sarmalayıcı işçi açmadan reddeder
        (dizin / "katalog.json").write_text(json.dumps({"paketler": [
            {"name": "fikstur-bozuk-cikti", "version": surum, "archive_sha256": ozetler["bozuk-cikti"],
             "karar": "REJECTED"}]}), "utf-8")
        kod, govde, isci = cli("fikstur-bozuk-cikti", surum, ozetler["bozuk-cikti"], ham, mod="yayin", katalog=dizin)
        ok = (kod, _kod(govde), isci) == (4, "PACKAGE_REJECTED", False)
        satir.append(f"yetkisiz-paket: {(kod, _kod(govde))} işçi={'açıldı' if isci else 'açılmadı'} {'TAMAM' if ok else 'HATALI'}")
        if not ok:
            h.append("yetkisiz-paket")
        # künyedekinden farklı Python sürümü: RUNNER_UNAVAILABLE
        hedef = subprocess.run([olcum.python, "-c", "import sys;print('%d.%d' % sys.version_info[:2])"],
                               capture_output=True, text=True).stdout.strip()
        baska = next((p for p in ("/usr/bin/python3.12", "/usr/bin/python3.11", "/usr/bin/python3.13", "/usr/bin/python3.10")
                      if Path(p).exists() and not p.endswith(hedef)), None)
        if baska is None:
            satir.append("yanlis-python: başka sürüm yorumlayıcı yok, ölçülemedi")
            h.append("yanlis-python ölçülemedi")
        else:
            with Runner(Catalog(zdizin), Environment(baska)) as runner:
                kod, govde = runner.call("fikstur-bozuk-cikti", surum, ozetler["bozuk-cikti"], ham)
            ok = (kod, _kod(govde)) == (4, "RUNNER_UNAVAILABLE") and runner.workers_started == 0
            satir.append(f"yanlis-python ({Path(baska).name}): {(kod, _kod(govde))} işçi={runner.workers_started} "
                         f"{'TAMAM' if ok else 'HATALI'}")
            if not ok:
                h.append("yanlis-python")
    finally:
        shutil.rmtree(dizin, ignore_errors=True)
    return {"durum": "FAIL" if h else "PASS", "yol": "fabrika/yalitim.py FIKSTURLER", "satirlar": satir, "hatali": h}


def zipten_oku(zip_yolu, ad, yol):
    with zipfile.ZipFile(zip_yolu) as z:
        return z.read(f"{ad}/{yol}")


__all__ = ["Olcum", "sp05", "sp06", "sp07", "cli", "kafeste", "paket_cikar", "kopyayi_sil", "zipten_oku", "io"]
