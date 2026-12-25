"""Fabrika regresyonu: `fabrika/uret.py --denetle` ve `fabrika/hat.py hakem` bütün beceriler için.

Fabrikanın iki denetimi (yeniden kurma ve hakem) elle çalıştırılan komutlardı; bu takım onları regresyona bağlar.

- Kayıt tutarlılığı: her becerinin kilidi `tanim.py` ve `sozlesme.md` özetleriyle, hükmü kilit, `perform.py` ve
  katalogdaki arşivin özetiyle uyuşur; kayıtlı karar PASS'tir.
- Yeniden kurma: `uret.py --denetle` her arşivi yeniden kurar, katalogdakiyle bayt bayt aynıdır.
- Hakem: `hat.py hakem` her beceri için yeniden koşar; karar, vektör kararları ve paket pytest'i kayıtlı hükümle aynıdır.

Hakem `kayit/<ad>/hukum.json` ve katalog arşivini yeniden yazar; depo değişmesin diye fabrikanın geçici bir kopyasında
koşar (fabrika yollarını kendi konumundan çözer). Ek çalışma zamanı bağımlılığı (`EK_BAGIMLILIK`, ör. pypdf) isteyen
beceriler, bağımlılık kurulu değilse atlanır ve adlarıyla bildirilir.

İşçi ortamında pytest kurulu değilse vektör kararları yine karşılaştırılır; paket pytest'leri karşılaştırılamaz ve
`test_paket_pytestleri_karsilastirildi` atlanarak bunu bildirir.

Çalıştırma (chain/ içinden):
    SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/test_fabrika.py
"""

import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True  # tanım dosyaları yüklenirken beceri dizinlerine __pycache__ yazılmasın
CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))  # tanım dosyaları `fabrika.sema` içe aktarır
FABRIKA = CHAIN / "fabrika"
BECERILER = sorted(p.name for p in (FABRIKA / "beceriler").iterdir() if (p / "tanim.py").is_file())
PYTHON = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)
ARSIV_SATIRI = re.compile(r"(\S+\.zip) ([0-9a-f]{64})")


def sha(yol):
    return hashlib.sha256(Path(yol).read_bytes()).hexdigest()


def kayit(ad, dosya):
    return json.loads((FABRIKA / "kayit" / ad / dosya).read_text(encoding="utf-8"))


def ek_bagimliliklar(ad):
    """Tanımdaki EK_BAGIMLILIK adları (tanım, üreticinin yaptığı gibi modül olarak yüklenir)."""
    spec = importlib.util.spec_from_file_location(f"tanim_{ad.replace('-', '_')}", FABRIKA / "beceriler" / ad / "tanim.py")
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return [b["ad"] for b in getattr(modul, "EK_BAGIMLILIK", [])]


def kurulu_mu(dagitim):
    kod = "import importlib.util, sys; sys.exit(0 if importlib.util.find_spec(sys.argv[1]) else 1)"
    return subprocess.run([PYTHON, "-c", kod, dagitim], capture_output=True).returncode == 0


PYTEST_VAR = kurulu_mu("pytest")


def ozet(hukum):
    """Hükmün zamana bağlı olmayan kısmı: karar, sayım, vektör kararları, kurulan arşiv ve (işçi ortamında pytest
    varsa) paket pytest'inin çıkışı ile geçen test sayısı."""
    cli = hukum.get("cli") or {}
    o = {"karar": hukum.get("karar"), "sayim": hukum.get("sayim"), "kilit": hukum.get("kilit"),
         "perform_sha256": hukum.get("perform_sha256"),
         "vektorler": [(v["id"], v["karar"], v.get("cikis")) for v in hukum.get("vektorler", [])],
         "uret": cli.get("uret"), "arsiv": ARSIV_SATIRI.findall(cli.get("cikti", ""))}
    if PYTEST_VAR:
        o["pytest_cikis"] = (cli.get("pytest") or {}).get("cikis")
        o["pytest_gecen"] = re.sub(r" in [0-9.]+s.*$", "", (cli.get("pytest") or {}).get("ozet", ""))
    return o


class KayitTutarliligi(unittest.TestCase):
    def test_her_becerinin_kilidi_ve_hukmu_var(self):
        for ad in BECERILER:
            with self.subTest(beceri=ad):
                for dosya in ("kilit.json", "hukum.json"):
                    self.assertTrue((FABRIKA / "kayit" / ad / dosya).is_file(), dosya)
                for dosya in ("sozlesme.md", "perform.py"):
                    self.assertTrue((FABRIKA / "beceriler" / ad / dosya).is_file(), dosya)

    def test_kilit_tanim_ve_sozlesme_ozetleriyle_ayni(self):
        for ad in BECERILER:
            with self.subTest(beceri=ad):
                kilit = kayit(ad, "kilit.json")
                self.assertEqual(kilit["tanim_sha256"], sha(FABRIKA / "beceriler" / ad / "tanim.py"), "tanim.py kilitten sonra değişmiş")
                self.assertEqual(kilit["sozlesme_sha256"], sha(FABRIKA / "beceriler" / ad / "sozlesme.md"), "sozlesme.md kilitten sonra değişmiş")

    def test_hukum_pass_ve_kilit_perform_arsiv_ozetleriyle_ayni(self):
        for ad in BECERILER:
            with self.subTest(beceri=ad):
                hukum = kayit(ad, "hukum.json")
                self.assertEqual(hukum["karar"], "PASS")
                self.assertEqual(hukum["kilit"], kayit(ad, "kilit.json")["tanim_sha256"])
                self.assertEqual(hukum["perform_sha256"], sha(FABRIKA / "beceriler" / ad / "perform.py"), "perform.py hükümden sonra değişmiş")
                self.assertEqual(hukum["cli"]["pytest"]["cikis"], 0)
                arsivler = ARSIV_SATIRI.findall(hukum["cli"]["cikti"])
                self.assertEqual(len(arsivler), 1, hukum["cli"]["cikti"])
                arsiv, beklenen = arsivler[0]
                self.assertTrue((CHAIN / "catalog" / arsiv).is_file(), arsiv)
                self.assertEqual(sha(CHAIN / "catalog" / arsiv), beklenen, f"{arsiv} hükümdeki arşiv değil")


class YenidenKurma(unittest.TestCase):
    def test_denetle_her_arsiv_bayt_bayt_ayni(self):
        ortam = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        p = subprocess.run([PYTHON, "fabrika/uret.py", "--denetle", *BECERILER], cwd=CHAIN, env=ortam,
                           capture_output=True, text=True, timeout=1500)
        satirlar = p.stdout.splitlines()
        farkli = [s for s in satirlar if " ayni " not in s]
        self.assertEqual(p.returncode, 0, "\n".join(farkli) + p.stderr[-2000:])
        self.assertEqual(farkli, [])
        self.assertEqual(len(satirlar), len(BECERILER))
        # Kurulan özetler hükümde kayıtlı arşiv özetleridir.
        kurulan = {ad: ozet_ for ad, ozet_ in (s.replace(" ayni ", " ").split() for s in satirlar)}
        for ad in BECERILER:
            arsiv, beklenen = ARSIV_SATIRI.findall(kayit(ad, "hukum.json")["cli"]["cikti"])[0]
            with self.subTest(beceri=ad):
                self.assertEqual(kurulan.get(arsiv), beklenen)


class Hakem(unittest.TestCase):
    """`hat.py hakem` geçici kopyada yeniden koşar; sonuç kayıtlı hükümle karşılaştırılır."""

    @classmethod
    def setUpClass(cls):
        cls._gecici = tempfile.TemporaryDirectory(prefix="fabrika-regresyon-")
        kok = Path(cls._gecici.name)
        cls.kopya = kok / "chain"
        shutil.copytree(FABRIKA, cls.kopya / "fabrika", ignore=shutil.ignore_patterns("__pycache__"))
        (cls.kopya / "skillchain").mkdir()
        for dosya in ("__init__.py", "sozlesme.py"):
            shutil.copyfile(CHAIN / "skillchain" / dosya, cls.kopya / "skillchain" / dosya)
        (cls.kopya / "sarmalayici").mkdir()
        shutil.copyfile(CHAIN / "sarmalayici" / "ana.py", cls.kopya / "sarmalayici" / "ana.py")
        (cls.kopya / "catalog").mkdir()  # uret.py'nin künye tabanı; öteki arşivleri hakem kendisi kurar
        shutil.copyfile(CHAIN / "catalog" / "sales-csv-read-0.1.1.zip", cls.kopya / "catalog" / "sales-csv-read-0.1.1.zip")
        cls.tmp = kok / "tmp"  # hakemin açtığı paket dizinleri burada kalır, kopyayla birlikte silinir
        cls.tmp.mkdir()
        cls.ek = {ad: ek_bagimliliklar(ad) for ad in BECERILER}
        cls.eksik = {d: not kurulu_mu(d) for d in sorted({d for liste in cls.ek.values() for d in liste})}

    @classmethod
    def tearDownClass(cls):
        cls._gecici.cleanup()

    def _hakem(self, ad):
        ortam = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", TMPDIR=str(self.tmp))
        p = subprocess.run([PYTHON, "fabrika/hat.py", "hakem", ad], cwd=self.kopya, env=ortam, capture_output=True,
                           text=True, timeout=600)
        yeni = json.loads((self.kopya / "fabrika" / "kayit" / ad / "hukum.json").read_text(encoding="utf-8"))
        return p.returncode, (p.stdout + p.stderr)[-1500:], yeni

    def _kos(self, adlar):
        with ThreadPoolExecutor(max_workers=max(1, min(8, os.cpu_count() or 1))) as havuz:
            sonuclar = dict(zip(adlar, havuz.map(self._hakem, adlar)))
        for ad in adlar:
            kod, cikti, yeni = sonuclar[ad]
            with self.subTest(beceri=ad):
                self.assertEqual(kod, 0, cikti)
                self.assertEqual(yeni.get("karar"), "PASS", cikti)
                self.assertEqual(ozet(yeni), ozet(kayit(ad, "hukum.json")), "hakem sonucu kayıtlı hükümden farklı")

    def test_hakem_kayitli_hukumle_ayni(self):
        adlar = [ad for ad in BECERILER if not self.ek[ad]]
        self.assertTrue(adlar)
        self._kos(adlar)

    def test_paket_pytestleri_karsilastirildi(self):
        """Hakem her paketin kendi pytest'ini de koşar; pytest yoksa bu kısım karşılaştırılamaz ve bunu bildirir."""
        if not PYTEST_VAR:
            self.skipTest("işçi ortamında pytest kurulu değil; paket pytest sonuçları kayıtlı hükümle karşılaştırılmadı")

    def test_hakem_ek_bagimlilikli_beceriler(self):
        adlar = [ad for ad in BECERILER if self.ek[ad]]
        if not adlar:
            self.skipTest("ek bağımlılıklı beceri yok")
        yok = sorted(d for d, eksik in self.eksik.items() if eksik)
        if yok:
            self.skipTest(f"kurulu değil: {', '.join(yok)}; atlanan {len(adlar)} beceri: {', '.join(adlar)}")
        self._kos(adlar)


if __name__ == "__main__":
    unittest.main()
