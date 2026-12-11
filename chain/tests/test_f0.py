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


if __name__ == "__main__":
    unittest.main()
