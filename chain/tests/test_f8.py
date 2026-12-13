"""F8 testleri: kafes (sandbox) yalıtımı, kaynak sınırları, kabul kapısı ve sunucu API'si.

Çalıştırma (chain/ içinden, kök kullanıcıyla; kafes ad alanı ve cgroup ister):
    SKILLCHAIN_WORKER_PYTHON=<python3.12 ortamı> <aynı python> tests/test_f8.py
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
import unittest
from pathlib import Path
from unittest import mock

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import kacispack  # noqa: E402
from skillchain import kafes, sunucu  # noqa: E402
from skillchain.runner import Catalog, Environment, Runner, runner_error, skill_error  # noqa: E402
from skillchain.xlsx_check import check as compare  # noqa: E402

WORKER_PYTHON = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)
FIXTURE = CHAIN / "fixture" / "sales.csv"
EXPECTED = CHAIN / "fixture" / "expected_monthly_totals.json"
OLCUMLER = {"kullanici_nobody", "ek_grup_yok", "no_new_privs", "yetki_kumesi_bos", "ag_baglantisi_yok",
            "yerel_ag_yok", "dinleme_yok", "yerel_unix_soketi_yok", "ad_alani_kurulamaz", "mount_yapilamaz", "kok_yalniz_izinli",
            "ana_makine_dosyasi_gorunmez", "gizli_yollar_yok", "kok_yazilamaz", "usr_yazilamaz",
            "paket_okunur", "paket_yazilamaz", "gecici_yazilir", "ev_yazilir", "gecicide_calistirma_yok",
            "surec_siniri"}


def _nobody_surecleri():
    out = subprocess.run(["ps", "-eo", "uid=,args="], capture_output=True, text=True).stdout
    return [s for s in out.splitlines() if s.split(None, 1)[0] == "65534"]


def _cgroup_artiklari():
    kalan = []
    for ust in kafes.cgroup_ust_dizinleri():
        if ust.is_dir():
            kalan += [p.name for p in ust.iterdir() if p.is_dir()]
    return kalan


class OlcumTest(unittest.TestCase):
    """PAT-45 / §6: zararsız kontrol programı, işçiyle aynı kafeste."""

    def test_butun_olcumler_gecer(self):
        ortam = Environment(WORKER_PYTHON)
        bilgi = ortam.check_isolation()
        self.assertEqual(set(bilgi["yalitim"]), OLCUMLER)
        self.assertEqual({k for k, v in bilgi["yalitim"].items() if not v}, set())
        self.assertFalse(bilgi["net"])
        self.assertEqual(bilgi["uid"], 65534)

    def test_seccomp_programi_gecerli_uzunlukta(self):
        bayt, uzunluk = kafes.seccomp_programi()
        self.assertEqual(len(bayt), 8 * uzunluk)
        self.assertLess(uzunluk, 4096)


class KacisTest(unittest.TestCase):
    """PAT-45 tamamlanma ölçütü: pozitif ve negatif erişim testleri; yasak erişim engellenir."""

    @classmethod
    def setUpClass(cls):
        cls._dir = tempfile.mkdtemp()
        _, cls.sha1 = kacispack.build(cls._dir)
        _, cls.sha4 = kacispack.build(cls._dir, processes=4, version="0.1.4")
        cls.runner = Runner(Catalog(cls._dir), Environment(WORKER_PYTHON))
        cls.gizli_dizin = tempfile.mkdtemp()
        os.chmod(cls.gizli_dizin, 0o755)
        cls.gizli = Path(cls.gizli_dizin) / "ana-makine-sirri.txt"
        cls.gizli.write_text("ANA-MAKINE-SIRRI")
        cls.gizli.chmod(0o666)  # herkes okuyup yazabilse bile kafesten görünmemeli

    @classmethod
    def tearDownClass(cls):
        cls.runner.close()
        shutil.rmtree(cls._dir, ignore_errors=True)
        shutil.rmtree(cls.gizli_dizin, ignore_errors=True)

    def call(self, mode, sha=None, version=kacispack.VERSION):
        istek = json.dumps({"mode": mode, "hedef": str(self.gizli)}).encode()
        t0 = time.monotonic()
        code, body = self.runner.call(kacispack.NAME, version, sha or self.sha1, istek)
        return code, body, time.monotonic() - t0, dict(self.runner.last_call)

    def test_kacis_denemelerinin_hepsi_engellenir(self):
        code, body, _, diag = self.call("kacis")
        self.assertEqual(code, 0, diag)
        sonuc = json.loads(json.loads(body)["result"]["value"])
        kok = sonuc.pop("kok_listesi")
        self.assertEqual({k for k, v in sonuc.items() if v}, set(), "kafesten kaçış oldu")
        self.assertLessEqual(set(kok), kafes.IZINLI_KOK_GIRDILERI | {"home"})
        self.assertIn("beceri", kok)
        self.assertEqual(self.gizli.read_text(), "ANA-MAKINE-SIRRI")
        self.assertGreaterEqual(len(sonuc), 20)

    def test_surec_siniri_kaynak_ihlali(self):
        code, body, _, diag = self.call("catal")
        self.assertEqual((code, body), skill_error("RESOURCE_LIMIT"))
        self.assertEqual(diag["cause"], "process_limit")

    def test_bellek_siniri_kaynak_ihlali(self):
        code, body, sure, diag = self.call("bellek")
        self.assertEqual((code, body), skill_error("RESOURCE_LIMIT"))
        self.assertEqual(diag["cause"], "memory_limit")
        self.assertLess(sure, 5)

    def test_cikti_tasmasi_sinirda_kesilir(self):
        code, body, sure, diag = self.call("tasma")
        self.assertEqual((code, body), skill_error("RESOURCE_LIMIT"))
        self.assertEqual(diag["cause"], "output_too_large")
        self.assertLessEqual(diag["stdout_bytes"], 4096 + 65536)  # 8 MiB'ın tamamı belleğe alınmaz
        self.assertLess(sure, 3)

    def test_gecici_alan_boyut_sinirli(self):
        code, body, _, _ = self.call("gecici_doldur")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(json.loads(body)["result"]["value"]), {"gecici_64mb": False})

    def test_kacak_alt_surec_kalmaz(self):
        once = len(_nobody_surecleri())
        code, body, sure, diag = self.call("kacak", self.sha4, "0.1.4")
        self.assertEqual(code, 0, diag)
        self.assertLess(sure, 3)  # oturumdan kopan alt süreç yanıtı bekletmez
        time.sleep(0.2)
        self.assertEqual(len(_nobody_surecleri()), once)
        self.assertEqual(_cgroup_artiklari(), [])

    def test_zaman_asiminda_surec_agaci_olur(self):
        code, body, sure, diag = self.call("kacak_uyu", self.sha4, "0.1.4")
        self.assertEqual((code, body), skill_error("TIMEOUT"))
        self.assertLess(sure, 3 + 2)
        time.sleep(0.2)
        self.assertEqual(_nobody_surecleri(), [])
        self.assertEqual(_cgroup_artiklari(), [])

    def test_es_zamanli_cagrilar_ayri_kafeste(self):
        sonuclar = []

        def tek():
            istek = json.dumps({"mode": "kacis", "hedef": str(self.gizli)}).encode()
            sonuclar.append(self.runner.call(kacispack.NAME, kacispack.VERSION, self.sha1, istek)[0])

        iplikler = [threading.Thread(target=tek) for _ in range(4)]
        for t in iplikler:
            t.start()
        for t in iplikler:
            t.join()
        self.assertEqual(sonuclar, [0, 0, 0, 0])
        self.assertEqual(_cgroup_artiklari(), [])


class KabulKapisiTest(unittest.TestCase):
    """PAT-18 kabul kapısı: kafes sağlanamazsa paket kodu çalıştırılmaz (RUNNER_UNAVAILABLE, işçi yok)."""

    def setUp(self):
        self._dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self._dir, True)
        _, self.sha = kacispack.build(self._dir)

    def _cagir(self):
        runner = Runner(Catalog(self._dir), Environment(WORKER_PYTHON))
        self.addCleanup(runner.close)
        code, body = runner.call(kacispack.NAME, kacispack.VERSION, self.sha, b'{"mode":"kacis"}')
        return code, body, runner.workers_started

    def test_cgroup_yoksa_calistirmaz(self):
        with mock.patch.object(kafes, "CGROUP_PIDS", Path("/olmayan/cgroup")), \
                mock.patch.object(kafes, "CGROUP_KOK", Path("/olmayan/cgroup")):
            self.assertEqual(self._cagir(), (*runner_error("RUNNER_UNAVAILABLE"), 0))

    def test_tek_olcum_tutmazsa_calistirmaz(self):
        # Kökte izinli girdiler daraltılırsa "kok_yalniz_izinli" tutmaz; tek bir başarısızlık yeter.
        with mock.patch.object(kafes, "IZINLI_KOK_GIRDILERI", {"beceri"}):
            self.assertEqual(self._cagir(), (*runner_error("RUNNER_UNAVAILABLE"), 0))

    def test_ad_alani_kurulamazsa_calistirmaz(self):
        with mock.patch.object(kafes, "UNSHARE", ("unshare", "--bilinmeyen-secenek", "--")):
            self.assertEqual(self._cagir(), (*runner_error("RUNNER_UNAVAILABLE"), 0))


class PythonLinkTest(unittest.TestCase):
    """uv'nin kurduğu Python: sanal ortam ara bir sürüm linkinden geçer; kafeste aynı link kurulmalı."""

    def test_ara_link_kafese_tasinir(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            gercek = d / "uv" / "cpython-3.12.13" / "bin"
            gercek.mkdir(parents=True)
            (gercek / "python3.12").write_text("")
            os.chmod(gercek / "python3.12", 0o755)
            (d / "uv" / "cpython-3.12").symlink_to("cpython-3.12.13")
            venv = d / "venv"
            (venv / "bin").mkdir(parents=True)
            (venv / "pyvenv.cfg").write_text("home = x\n")
            (venv / "bin" / "python").symlink_to(d / "uv" / "cpython-3.12" / "bin" / "python3.12")
            onekler = kafes.python_onekleri(str(venv / "bin" / "python"))
            self.assertEqual(onekler, [str(venv), str(d / "uv" / "cpython-3.12.13")])
            self.assertEqual(kafes.python_linkleri(str(venv / "bin" / "python"), onekler),
                             [[str(d / "uv" / "cpython-3.12"), "cpython-3.12.13"]])

    def test_bagli_dizindeki_link_eklenmez(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "p" / "bin").mkdir(parents=True)
            (d / "p" / "bin" / "python3.12").write_text("")
            (d / "p" / "bin" / "python").symlink_to("python3.12")
            self.assertEqual(kafes.python_linkleri(str(d / "p" / "bin" / "python"), [str(d / "p")]), [])


class CgroupSurumTest(unittest.TestCase):
    """cgroup v1/v2 seçimi ve v2 dosya düzeni, sahte bir hiyerarşide (gerçek v2 sınaması GitHub iş akışında)."""

    def setUp(self):
        self.kok = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.kok, True)
        yok = self.kok / "yok"
        for ad, deger in (("CGROUP_KOK", self.kok), ("CGROUP_PIDS", yok), ("CGROUP_MEMORY", yok)):
            yama = mock.patch.object(kafes, ad, deger)
            yama.start()
            self.addCleanup(yama.stop)

    def test_v2_secilir_ve_denetleyiciler_acilir(self):
        (self.kok / "cgroup.controllers").write_text("cpuset cpu io memory pids\n")
        (self.kok / "cgroup.subtree_control").write_text("cpu\n")
        self.assertEqual(kafes.cgroup_surumu(), 2)
        self.assertEqual(kafes.cgroup_ust_dizinleri(), [self.kok / kafes.CGROUP_ADI])
        ust = self.kok / kafes.CGROUP_ADI
        ust.mkdir()
        (ust / "cgroup.subtree_control").write_text("")
        k = kafes.Kafes({"processes": 7, "memory_bytes": 1234567})
        k._cgroup_kur()
        self.assertEqual(k.cgroup_surum, 2)
        self.assertEqual((self.kok / "cgroup.subtree_control").read_text(), "+pids +memory")
        self.assertEqual((ust / "cgroup.subtree_control").read_text(), "+pids +memory")
        (yol,) = k.cgroup
        self.assertEqual(yol.parent, ust)
        self.assertEqual((yol / "pids.max").read_text(), "7")
        self.assertEqual((yol / "memory.max").read_text(), "1234567")
        self.assertEqual((yol / "memory.swap.max").read_text(), "0")
        self.assertEqual(k.ihlaller(), [])
        (yol / "pids.events").write_text("max 3\n")
        (yol / "memory.events").write_text("low 0\nhigh 0\nmax 9\noom 1\noom_kill 1\n")
        self.assertEqual(k.ihlaller(), ["process_limit", "memory_limit"])

    def test_denetleyici_yoksa_surum_yok(self):
        (self.kok / "cgroup.controllers").write_text("cpu io\n")
        self.assertIsNone(kafes.cgroup_surumu())
        self.assertEqual(kafes.cgroup_ust_dizinleri(), [])
        with self.assertRaises(kafes.KafesHatasi):
            kafes.Kafes({"processes": 7, "memory_bytes": 1})._cgroup_kur()

    def test_v1_varsa_v1_secilir(self):
        for ad in ("pids", "memory"):
            (self.kok / ad).mkdir()
            (self.kok / ad / "cgroup.procs").write_text("")
        (self.kok / "cgroup.controllers").write_text("memory pids\n")
        with mock.patch.object(kafes, "CGROUP_PIDS", self.kok / "pids"), \
                mock.patch.object(kafes, "CGROUP_MEMORY", self.kok / "memory"):
            self.assertEqual(kafes.cgroup_surumu(), 1)


class SunucuTest(unittest.TestCase):
    """PAT-42: yetkisiz istek reddedilir; yetkili demo koşusu güvenli döner."""

    @classmethod
    def setUpClass(cls):
        cls._dir = tempfile.mkdtemp()
        kimlik_dosyasi = Path(cls._dir) / "kimlikler.json"
        cls.anahtar = sunucu.anahtar_ekle(kimlik_dosyasi, "demo", ["kosu:baslat", "kosu:oku"])
        cls.okur = sunucu.anahtar_ekle(kimlik_dosyasi, "yalniz-okur", ["kosu:oku"])
        cls.baska = sunucu.anahtar_ekle(kimlik_dosyasi, "baska", ["kosu:baslat", "kosu:oku"])
        cls.kimlik_dosyasi = kimlik_dosyasi
        katalog = Catalog()
        isler = sunucu.yapilandirma_yukle(CHAIN / "sunucu" / "isler.json", katalog)
        cls.uyg = sunucu.Sunucu(sunucu.Kimlikler(kimlik_dosyasi), isler, Path(cls._dir) / "veri",
                                WORKER_PYTHON, katalog=katalog)
        cls.httpd = sunucu.HttpSunucu(("127.0.0.1", 0), cls.uyg)
        cls.port = cls.httpd.server_address[1]
        cls.ip = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.ip.start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()
        shutil.rmtree(cls._dir, ignore_errors=True)

    def istek(self, yontem, yol, govde=None, anahtar=None, baslik=None, ham=None):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=30)
        b = dict(baslik or {})
        if anahtar:
            b["Authorization"] = f"Bearer {anahtar}"
        veri = ham if ham is not None else (json.dumps(govde).encode() if govde is not None else None)
        if veri is not None:
            b.setdefault("Content-Type", "application/json")
        c.request(yontem, yol, body=veri, headers=b)
        y = c.getresponse()
        icerik = y.read()
        c.close()
        return y.status, json.loads(icerik), dict(y.getheaders())

    def bekle(self, kosu_id, anahtar=None):
        for _ in range(300):
            kod, govde, _ = self.istek("GET", f"/v1/kosular/{kosu_id}", anahtar=anahtar or self.anahtar)
            if govde["durum"] in sunucu.BITMIS:
                return govde
            time.sleep(0.1)
        self.fail("koşu bitmedi")

    def baslat(self, girdiler=None, anahtar=None):
        csv = FIXTURE.read_text(encoding="utf-8")
        return self.istek("POST", "/v1/kosular", {"is": "satis-aylik-xlsx", "girdiler": girdiler or {"csv_text": csv}},
                          anahtar=anahtar or self.anahtar)

    def test_saglik_kimliksiz_ve_veri_vermez(self):
        kod, govde, baslik = self.istek("GET", "/v1/saglik")
        self.assertEqual(kod, 200)
        self.assertEqual(govde, {"durum": "hazir", "surum": sunucu.SURUM, "yalitim_gecti": True})
        self.assertEqual(baslik["Cache-Control"], "no-store")

    def test_yetkisiz_istekler_reddedilir(self):
        for anahtar in (None, "spk_yanlis", self.anahtar + "x", ""):
            for yontem, yol in (("GET", "/v1/kimlik"), ("GET", "/v1/isler"), ("POST", "/v1/kosular")):
                kod, govde, baslik = self.istek(yontem, yol, {"is": "satis-aylik-xlsx", "girdiler": {}},
                                                anahtar=anahtar)
                self.assertEqual((kod, govde["hata"]["kod"]), (401, "YETKISIZ"), (anahtar, yol))
                self.assertIn("Bearer", baslik["WWW-Authenticate"])
        kod, govde, _ = self.istek("GET", "/v1/kimlik", baslik={"Authorization": "Basic " + self.anahtar})
        self.assertEqual(kod, 401)

    def test_kimlik_ucu(self):
        kod, govde, _ = self.istek("GET", "/v1/kimlik", anahtar=self.okur)
        self.assertEqual((kod, govde), (200, {"kimlik": "yalniz-okur", "kapsamlar": ["kosu:oku"]}))

    def test_kapsam_yoksa_yasak(self):
        kod, govde, _ = self.baslat(anahtar=self.okur)
        self.assertEqual((kod, govde["hata"]["kod"]), (403, "YASAK"))

    def test_anahtar_dosyada_duz_durmaz(self):
        metin = self.kimlik_dosyasi.read_text()
        for a in (self.anahtar, self.okur, self.baska):
            self.assertNotIn(a, metin)
        self.assertEqual(self.kimlik_dosyasi.stat().st_mode & 0o777, 0o600)

    def test_govde_dogrulama(self):
        durumlar = [
            (dict(ham=b"{bozuk"), 400, "GECERSIZ_ISTEK"),
            (dict(ham=b'{"is":"a","is":"b","girdiler":{}}'), 400, "GECERSIZ_ISTEK"),          # yinelenen anahtar
            (dict(govde={"is": "satis-aylik-xlsx", "girdiler": {}, "plan": "/etc/x"}), 400, "GECERSIZ_ISTEK"),
            (dict(govde={"is": "../plans/x", "girdiler": {}}), 400, "GECERSIZ_ISTEK"),
            (dict(govde={"is": "olmayan-is", "girdiler": {}}), 422, "BILINMEYEN_IS"),
            (dict(govde={"is": "satis-aylik-xlsx", "girdiler": {}}), 422, "GECERSIZ_GIRDI"),
            (dict(govde={"is": "satis-aylik-xlsx", "girdiler": {"csv_text": 5}}), 422, "GECERSIZ_GIRDI"),
            (dict(govde={"is": "satis-aylik-xlsx", "girdiler": {"csv_text": "a", "fazla": "b"}}), 422,
             "GECERSIZ_GIRDI"),
            (dict(ham=b"{}", baslik={"Content-Type": "text/plain"}), 415, "DESTEKLENMEYEN_TUR"),
            (dict(ham=b"x" * (sunucu.GOVDE_SINIRI + 1)), 413, "COK_BUYUK"),
        ]
        for kw, http_kodu, hata in durumlar:
            kod, govde, _ = self.istek("POST", "/v1/kosular", anahtar=self.anahtar, **kw)
            self.assertEqual((kod, govde["hata"]["kod"]), (http_kodu, hata), kw)
        self.assertEqual([k for k in self.uyg.kosular.values() if k.durum == "kuyrukta"], [])

    def test_yetkili_demo_kosusu(self):
        kod, govde, _ = self.baslat()
        self.assertEqual(kod, 202)
        self.assertRegex(govde["kosu_id"], sunucu.KOSU_ID_RE)
        son = self.bekle(govde["kosu_id"])
        self.assertEqual(son["durum"], "tamamlandi", son)
        self.assertEqual([a["durum"] for a in son["adimlar"]], ["basarili"] * 3)
        kod, sonuc, _ = self.istek("GET", f"/v1/kosular/{govde['kosu_id']}/sonuc", anahtar=self.anahtar)
        self.assertEqual(kod, 200)
        xlsx = base64.b64decode(sonuc["ciktilar"]["calisma_kitabi"]["icerik_base64"])
        self.assertEqual(hashlib.sha256(xlsx).hexdigest(), sonuc["ciktilar"]["calisma_kitabi"]["sha256"])
        with tempfile.NamedTemporaryFile(suffix=".xlsx") as h:
            h.write(xlsx)
            h.flush()
            self.assertEqual(compare(h.name, EXPECTED), [])
        # Başka kimlik bu koşuyu göremez, sonucunu alamaz, iptal edemez (varlığı da sızmaz).
        for yontem, yol in (("GET", ""), ("GET", "/sonuc"), ("POST", "/iptal")):
            kod, govde2, _ = self.istek(yontem, f"/v1/kosular/{govde['kosu_id']}{yol}", anahtar=self.baska)
            self.assertEqual((kod, govde2["hata"]["kod"]), (404, "BULUNAMADI"))
        # Erişim kaydında anahtar, gövde ve koşu kimliği yok.
        kayit = json.dumps(self.httpd.erisim_kaydi)
        self.assertNotIn(self.anahtar, kayit)
        self.assertNotIn("tarih,tutar", kayit)
        self.assertNotIn(govde["kosu_id"], kayit)

    def test_hatali_girdi_kosusu_guvenli_doner(self):
        kod, govde, _ = self.baslat({"csv_text": "tarih,tutar\n2026-02-30,10.00\n"})
        son = self.bekle(govde["kosu_id"])
        self.assertEqual(son["durum"], "basarisiz")
        self.assertEqual(son["hata"]["kod"], "INVALID_INPUT")
        self.assertNotIn("2026-02-30", json.dumps(son))
        kod, govde2, _ = self.istek("GET", f"/v1/kosular/{govde['kosu_id']}/sonuc", anahtar=self.anahtar)
        self.assertEqual((kod, govde2["hata"]["kod"]), (409, "SONUC_YOK"))

    def test_bilinmeyen_uc_ve_yontem(self):
        self.assertEqual(self.istek("GET", "/v1/yok", anahtar=self.anahtar)[0], 404)
        self.assertEqual(self.istek("GET", "/../../etc/passwd", anahtar=self.anahtar)[0], 404)
        self.assertEqual(self.istek("GET", "/v1/kosular/k-zzz", anahtar=self.anahtar)[0], 404)
        self.assertEqual(self.istek("DELETE", "/v1/kosular", anahtar=self.anahtar)[0], 405)

    def test_yalniz_geri_dongu_adresi(self):
        with self.assertRaises(ValueError):
            sunucu.HttpSunucu(("0.0.0.0", 0), self.uyg)

    def test_yalitim_yoksa_kosu_ertelenir(self):
        eski = self.uyg.yalitim
        self.uyg.yalitim = {"gecti": False, "basarisiz": ["ana_makine_dosyasi_gorunmez"]}
        try:
            kod, govde, _ = self.baslat()
            self.assertEqual((kod, govde["hata"]["kod"]), (503, "YALITIM_YOK"))
            self.assertEqual(self.istek("GET", "/v1/saglik")[1]["durum"], "yalitim_yok")
        finally:
            self.uyg.yalitim = eski

    def test_gercek_olcum_basarisizsa_kapi_kapali(self):
        with mock.patch.object(kafes, "IZINLI_KOK_GIRDILERI", {"beceri"}):
            durum = self.uyg.olc()
        try:
            self.assertFalse(durum["gecti"])
            self.assertIn("kok_yalniz_izinli", durum["basarisiz"])
            kod, govde, _ = self.baslat()
            self.assertEqual(kod, 503)
        finally:
            self.assertTrue(self.uyg.olc()["gecti"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
