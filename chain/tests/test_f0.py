"""F0 (PAT-150): koşu kaydındaki kaynak alanları ve dış sınır vakası denetçisi.

    SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/test_f0.py -v      # chain/ içinden, kök kullanıcıyla

Kaynak/maliyet eşiği her koşu için işlemci süresi, bellek ve çıktı boyutunun kaydını ister: aylık satış
senaryosunun run-log'unda her adımın ve koşunun bu alanları taşıdığı, ücretli çağrının 0 olduğu sınanır.
Sınır vakası denetçisinin yanlış beklentiyi yakaladığı da sınanır (denetçi her şeyi geçirmesin diye).
"""

import base64
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))
sys.path.insert(0, str(CHAIN / "kalite"))

import f0_esik  # noqa: E402
import f0_platform  # noqa: E402
from skillchain.xlsx_check import read_sheets  # noqa: E402

PY = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)


class KosuKaydiKaynak(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="f0-kaynak-")
        os.chmod(cls.tmp.name, 0o755)
        p = subprocess.run([PY, "demo/demo.py", "calistir", "aylik-satis", "--python", PY, "--cikti", cls.tmp.name],
                           cwd=CHAIN, capture_output=True, text=True, timeout=600)
        cls.cikti = p.stdout + p.stderr
        loglar = sorted(Path(cls.tmp.name).rglob("run-log.json"))
        cls.log = json.loads(loglar[0].read_text()) if loglar else None

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_kosu_eslesti(self):
        self.assertIn("ESLESTI", self.cikti)
        self.assertIsNotNone(self.log)

    def test_her_adim_cpu_ve_bellek_tasir(self):
        adimlar = self.log["steps"]
        self.assertTrue(adimlar)
        for s in adimlar:
            with self.subTest(s.get("id")):
                self.assertGreater(s["cpu_ms"], 0)
                self.assertGreater(s["max_rss_kb"], 0)
                for d in s.get("attempts", []):
                    self.assertIn("cpu_ms", d)
                    self.assertIn("max_rss_kb", d)

    def test_kosu_ozeti(self):
        r = self.log["resources"]
        adimlar = self.log["steps"]
        self.assertEqual(r["workers_cpu_ms"], sum(s["cpu_ms"] for s in adimlar))
        self.assertEqual(r["workers_max_rss_kb"], max(s["max_rss_kb"] for s in adimlar))
        self.assertGreater(r["executor_cpu_ms"], 0)
        self.assertGreater(r["executor_max_rss_kb"], 0)
        self.assertGreater(r["output_bytes"], 0)
        self.assertEqual(r["external_calls"], 0)


def _xlsx_govde(sayfa, satirlar):
    """En küçük XLSX (yalnız denetçi testi için): inlineStr metin hücreleri."""
    ns = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    rns = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    hucre = "".join("<row>" + "".join(f'<c t="inlineStr"><is><t>{d}</t></is></c>' for d in r) + "</row>"
                    for r in satirlar)
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        z.writestr("xl/workbook.xml", f'<workbook xmlns="{ns}" xmlns:r="{rns}"><sheets>'
                   f'<sheet name="{sayfa}" sheetId="1" r:id="rId1"/></sheets></workbook>')
        z.writestr("xl/_rels/workbook.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/'
                   '2006/relationships"><Relationship Id="rId1" Target="worksheets/sheet1.xml"/></Relationships>')
        z.writestr("xl/worksheets/sheet1.xml", f'<worksheet xmlns="{ns}"><sheetData>{hucre}</sheetData></worksheet>')
    return json.dumps({"ok": True, "result": {"xlsx_base64": base64.b64encode(b.getvalue()).decode()}}).encode()


class SinirDenetcisi(unittest.TestCase):
    vaka = {"beklenen_cikis": 0, "beklenen_sayfalar": {"Sheet1": [["a", "b"]]}}

    def test_dogru_yanit_gecer(self):
        self.assertEqual(f0_esik.sinir_kontrol(self.vaka, 0, _xlsx_govde("Sheet1", [["a", "b"]]), read_sheets), [])

    def test_yanlis_hucre_yakalanir(self):
        self.assertTrue(f0_esik.sinir_kontrol(self.vaka, 0, _xlsx_govde("Sheet1", [["a", "c"]]), read_sheets))

    def test_yanlis_sayfa_ve_cikis_yakalanir(self):
        self.assertTrue(f0_esik.sinir_kontrol(self.vaka, 0, _xlsx_govde("Sayfa", [["a", "b"]]), read_sheets))
        self.assertTrue(f0_esik.sinir_kontrol(self.vaka, 2, _xlsx_govde("Sheet1", [["a", "b"]]), read_sheets))

    def test_hata_beklenirken_basari_yakalanir(self):
        v = {"beklenen_cikis": 2, "beklenen_hata": "INVALID_INPUT"}
        self.assertTrue(f0_esik.sinir_kontrol(v, 0, _xlsx_govde("Sheet1", [["a"]]), read_sheets))
        dogru = json.dumps({"ok": False, "error": {"code": "INVALID_INPUT"}}).encode()
        self.assertEqual(f0_esik.sinir_kontrol(v, 2, dogru, read_sheets), [])

    def test_vakalar_uc_beceriyi_ve_iki_yonu_kapsar(self):
        from f0_sinir import vakalar
        v = vakalar()
        self.assertEqual({x["beceri"] for x in v}, {"sales-xlsx-write", "xlsx-import-csv", "xlsx-create-workbook"})
        for ad in {x["beceri"] for x in v}:
            with self.subTest(ad):
                self.assertTrue(any(x["beceri"] == ad and x["beklenen_cikis"] == 0 for x in v))
                self.assertTrue(any(x["beceri"] == ad and x["beklenen_cikis"] == 2 for x in v))


class UstaKaydiDenetcisi(unittest.TestCase):
    """§9.2 dış usta kaydı: özet, durum, süre ve alanlar denetlenir; künye pending kalır."""

    def setUp(self):
        self.arsiv = b"PK-ornek-arsiv"
        self.kayit = {"role": "usta", "authority_id": "Sydm", "archive_sha256": f0_esik.sha256(self.arsiv),
                      "standard_version": "3.0.0", "region": None, "status": "approved",
                      "issued_at": "2026-12-11T16:50:52Z", "expires_at": None, "evidence_id": "kanit-1"}

    def _denetle(self, kayit, arsiv=None, simdi="2026-12-12T00:00:00Z"):
        with tempfile.TemporaryDirectory() as d:
            if kayit is not None:
                (Path(d) / "p-0.1.0.usta.json").write_text(json.dumps(kayit), encoding="utf-8")
            return f0_esik.onay_denetle("p", "0.1.0", arsiv or self.arsiv, dizin=d, simdi=simdi)[0]

    def test_gecerli_kayit_gecer(self):
        self.assertTrue(self._denetle(self.kayit))

    def test_kayit_yoksa_ya_da_ozet_farkliysa_gecmez(self):
        self.assertFalse(self._denetle(None))
        self.assertFalse(self._denetle(self.kayit, arsiv=b"baska-arsiv"))

    def test_ret_sure_ve_eksik_alan_gecmez(self):
        self.assertFalse(self._denetle(dict(self.kayit, status="rejected")))
        self.assertFalse(self._denetle(dict(self.kayit, expires_at="2026-12-11T23:59:59Z")))
        eksik = dict(self.kayit)
        del eksik["evidence_id"]
        self.assertFalse(self._denetle(eksik))

    def test_ornek_paketlerin_kaydi_var_ve_kunye_pending(self):
        for liste in f0_esik.ORNEKLEM.values():
            for ad, surum, kaynak in liste:
                arsiv = f0_esik.arsiv_bayti(kaynak)
                with zipfile.ZipFile(io.BytesIO(arsiv)) as z:
                    self.assertEqual(json.loads(z.read(f"{ad}/manifest.json"))["usta_onayi"], "pending")
                self.assertTrue(f0_esik.onay_denetle(ad, surum, arsiv)[0], ad)


class UcSistemKarsilastirma(unittest.TestCase):
    """f0_platform: aynı girdi üç sistemde aynı çıktı; fark ve ölçümü eksik adım yakalanır."""

    def setUp(self):
        self.veri = {
            "platform": "Linux", "python": "3.12.13", "sorunlar": [],
            "ciktilar": {"aylik-satis/aylik-satis.xlsx": "a" * 64, "aylik-satis/aylik_toplamlar.json": "b" * 64},
            "sonuclar": {"aylik-satis": {"karar": "ESLESTI", "durum": "completed", "durdugu_adim": None, "isci": 3,
                                         "xlsx_sha256": "a" * 64}},
            "adimlar": {"aylik-satis": [{"id": "yaz", "beceri": "sales-xlsx-write", "surum": "0.1.2",
                                         "durum": "basarili", "hata": None, "cikis": 0, "istek_sha256": "c" * 64,
                                         "yanit_sha256": "d" * 64}]},
            "zincir": {"kez": 20, "eslesen": 20, "xlsx": ["a" * 64]},
            "kaynak": {"aylik-satis": {"adimlar": [{"id": "yaz", "durum": "basarili", "cpu_ms": 130,
                                                    "max_rss_kb": 26000}], "toplam": {}}},
        }

    def kopya(self, **degisiklik):
        v = json.loads(json.dumps(self.veri))
        v.update(degisiklik)
        return v

    def test_uc_sistem_ayni_gecer(self):
        gecti, rapor = f0_platform.karsilastir_veri({"linux": self.veri, "macos": self.kopya(platform="Darwin"),
                                                     "windows": self.kopya(platform="Windows")})
        self.assertTrue(gecti, rapor)
        self.assertEqual(rapor["karar"], "AYNI")

    def test_farkli_xlsx_yakalanir(self):
        win = self.kopya(platform="Windows")
        win["ciktilar"]["aylik-satis/aylik-satis.xlsx"] = "e" * 64
        win["adimlar"]["aylik-satis"][0]["yanit_sha256"] = "f" * 64
        gecti, rapor = f0_platform.karsilastir_veri({"linux": self.veri, "windows": win})
        self.assertFalse(gecti)
        self.assertEqual(rapor["farklar"]["ciktilar"]["windows"], ["aylik-satis/aylik-satis.xlsx"])
        self.assertIn("adimlar", rapor["farklar"])

    def test_olcumu_eksik_adim_ve_tek_sistem_gecmez(self):
        mac = self.kopya(platform="Darwin")
        mac["kaynak"]["aylik-satis"]["adimlar"][0]["max_rss_kb"] = None
        gecti, rapor = f0_platform.karsilastir_veri({"linux": self.veri, "macos": mac})
        self.assertFalse(gecti)
        self.assertEqual(rapor["sistemler"]["macos"]["olcum_eksik"], ["aylik-satis/yaz"])
        self.assertFalse(f0_platform.karsilastir_veri({"linux": self.veri})[0])

    def test_sistem_ici_sorun_gecmez(self):
        gecti, _ = f0_platform.karsilastir_veri({"linux": self.veri,
                                                  "macos": self.kopya(sorunlar=["2. demo koşusu ilkinden farklı"])})
        self.assertFalse(gecti)

    def test_xlsx_yazici_her_sistemde_unix_baytini_yazar(self):
        """sales-xlsx-write 0.1.2: Windows'un ZIP yazıcısını taklit et; çıktı Linux'takiyle aynı kalmalı."""
        with zipfile.ZipFile(CHAIN / "catalog" / "sales-xlsx-write-0.1.2.zip") as z:
            kod = z.read("sales-xlsx-write/tool/main.py").decode("utf-8")
            vektor = json.loads(z.read("sales-xlsx-write/tests/vectors.json"))[0]
        ad_alani = {}
        exec(compile(kod.split("\nimport json\n")[0], "main.py", "exec"), ad_alani)  # yalnız perform bölümü
        kurucu = zipfile.ZipInfo.__init__

        def windows_gibi(self, *a, **k):
            kurucu(self, *a, **k)
            self.create_system = 0
        istek = vektor.get("input", vektor.get("request"))
        try:
            zipfile.ZipInfo.__init__ = windows_gibi
            sonuc = ad_alani["perform"](istek)
            ham = io.BytesIO()
            with zipfile.ZipFile(ham, "w") as z:
                z.writestr("x", b"y")
            self.assertEqual(ham.getvalue()[ham.getvalue().rfind(b"PK\x01\x02") + 5], 0)  # taklit tuttu
        finally:
            zipfile.ZipInfo.__init__ = kurucu
        self.assertEqual(sonuc, vektor["expected"]["result"])


if __name__ == "__main__":
    unittest.main()
