"""F11 (PAT-15, PAT-54, PAT-55, PAT-58): uçtan uca demo testleri.

    SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/test_f11.py -v      # chain/ içinden, kök kullanıcıyla

Senaryo dosyası ve verisi, beklenen sonuçların bağımsız yeniden hesabı, demo komutunun bütün ağsız
senaryoları kesin kabul ölçütüyle geçmesi, bozuk beklentinin yakalanması, ağ/anahtar koşulunun istek
göndermeden atlanması, doktor ve sürüm listesi.
"""

import contextlib
import copy
import csv
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from decimal import Decimal
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))
sys.path.insert(0, str(CHAIN / "demo"))

import demo  # noqa: E402
from skillchain.runner import Catalog  # noqa: E402
from skillchain.validate import load_plan, validate_plan  # noqa: E402

PY = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)
VERI = json.loads((CHAIN / "demo" / "senaryolar.json").read_text(encoding="utf-8"))
SENARYO = {s["ad"]: s for s in VERI["senaryolar"]}


def sha(yol):
    return hashlib.sha256(Path(yol).read_bytes()).hexdigest()


def demo_kos(*argumanlar, env=None):
    return subprocess.run([PY, str(CHAIN / "demo" / "demo.py"), *argumanlar], cwd=CHAIN, capture_output=True,
                          text=True, timeout=900, env=env)


class SenaryoDosyasi(unittest.TestCase):
    def test_en_az_iki_agsiz_anahtarsiz_tamamlanan_senaryo(self):
        agsiz = [s for s in VERI["senaryolar"] if not s["ag"] and not s["anahtar"]
                 and s["beklenen"]["durum"] == "completed"]
        self.assertGreaterEqual(len(agsiz), 2)

    def test_planlar_gecerli_ve_veriler_var(self):
        katalog = Catalog()
        for s in VERI["senaryolar"]:
            with self.subTest(s["ad"]):
                self.assertEqual(validate_plan(load_plan(CHAIN / s["plan"]), katalog), [])
                for deger in s["girdiler"].values():
                    self.assertTrue((CHAIN / deger.lstrip("@")).is_file())
                if s["beklenen"]["durum"] == "completed":
                    self.assertTrue((CHAIN / s["beklenen"]["toplamlar"]).is_file())
                if s.get("servis"):
                    self.assertTrue((CHAIN / s["servis"]["yapilandirma"]).is_file())

    def test_sinirlar_yazili(self):
        self.assertGreaterEqual(len(VERI["sinirlar"]), 5)

    def test_fatura_beklenen_toplamlari_bagimsiz_hesap(self):
        """Beklenen dosya senaryodan bağımsız, doğrudan CSV'den kuruş hassasiyetinde yeniden hesaplanır."""
        metin = (CHAIN / "demo/veri/erp-faturalar-2026q1.csv").read_text(encoding="utf-8")
        toplam = {}
        for satir in csv.DictReader(io.StringIO(metin, newline=""), delimiter=";"):
            self.assertEqual(satir["para_birimi"], "TRY")
            ay = satir["tarih"][:7]
            toplam[ay] = toplam.get(ay, Decimal(0)) + Decimal(satir["tutar"])
        beklenen = json.loads((CHAIN / "demo/veri/erp-beklenen.json").read_text(encoding="utf-8"))
        self.assertEqual([{"month": m, "total": f"{v:.2f}"} for m, v in sorted(toplam.items())],
                         beklenen["monthly_totals"])
        self.assertEqual(f"{sum(toplam.values()):.2f}", beklenen["grand_total"])
        self.assertEqual(len(metin.splitlines()), 23)  # başlık + 22 belge, 2'si iade

    def test_hatali_dosya_yalniz_bir_tutarda_farkli(self):
        a = (CHAIN / "demo/veri/erp-faturalar-2026q1.csv").read_text(encoding="utf-8").splitlines()
        b = (CHAIN / "demo/veri/erp-virgullu-ondalik.csv").read_text(encoding="utf-8").splitlines()
        fark = [(x, y) for x, y in zip(a, b) if x != y]
        self.assertEqual(len(a), len(b))
        self.assertEqual(len(fark), 1)
        self.assertEqual(fark[0][0].replace("7800.00", "7.800,00"), fark[0][1])


class DemoKomutu(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gecici = tempfile.TemporaryDirectory(prefix="f11-")
        cls.kok = Path(cls.gecici.name) / "kosu"
        ortam = {k: v for k, v in os.environ.items() if k != "GITHUB_TOKEN"}
        cls.p = demo_kos("calistir", "--hepsi", "--ag", "--python", PY, "--cikti", str(cls.kok), env=ortam)
        cls.ozet = json.loads((cls.kok / "ozet.json").read_text(encoding="utf-8"))
        cls.sonuc = {r["senaryo"]: r for r in cls.ozet["sonuclar"]}

    @classmethod
    def tearDownClass(cls):
        cls.gecici.cleanup()

    def test_agsiz_senaryolar_eslesir(self):
        self.assertEqual(self.p.returncode, 0, self.p.stdout + self.p.stderr)
        for ad in ("aylik-satis", "erp-disa-aktarim", "virgullu-ondalik"):
            with self.subTest(ad):
                self.assertEqual(self.sonuc[ad]["karar"], "ESLESTI", self.sonuc[ad])
                self.assertEqual(self.sonuc[ad]["sorunlar"], [])

    def test_anahtarsiz_github_senaryosu_istek_gondermeden_atlanir(self):
        self.assertEqual(self.sonuc["github-satis"]["karar"], "ATLANDI")
        self.assertIn("GITHUB_TOKEN", self.sonuc["github-satis"]["neden"])
        self.assertFalse((self.kok / "github-satis").exists())

    def test_xlsx_ozetleri_sabit(self):
        self.assertEqual(self.sonuc["aylik-satis"]["xlsx_sha256"], SENARYO["aylik-satis"]["beklenen"]["xlsx_sha256"])
        self.assertEqual(self.sonuc["erp-disa-aktarim"]["xlsx_sha256"],
                         SENARYO["erp-disa-aktarim"]["beklenen"]["xlsx_sha256"])
        self.assertIsNone(self.sonuc["virgullu-ondalik"]["xlsx_sha256"])

    def test_durma_ayrintisi(self):
        r = self.sonuc["virgullu-ondalik"]
        self.assertEqual((r["durum"], r["durdugu_adim"], r["isci"]), ("stopped", "oku", 2))
        log = json.loads((self.kok / "virgullu-ondalik" / "run-log.json").read_text(encoding="utf-8"))
        self.assertEqual(log["failure"]["error_code"], "INVALID_INPUT")
        self.assertEqual(log["not_run"], ["topla", "yaz"])

    def test_rapor_ekrani_ve_dosyalar(self):
        for ad in ("aylik-satis", "erp-disa-aktarim", "virgullu-ondalik"):
            with self.subTest(ad):
                d = self.kok / ad
                for dosya in ("run-log.json", "rapor.txt", "rapor.html", "sonuc.json"):
                    self.assertTrue((d / dosya).is_file(), dosya)
                h = (d / "rapor.html").read_text(encoding="utf-8")
                self.assertIn("Desteklenen sınırlar", h)
                self.assertIn("Kabul: ESLESTI", h)
        h = (self.kok / "erp-disa-aktarim" / "rapor.html").read_text(encoding="utf-8")
        self.assertIn("<td>2026-02</td><td>16885.54</td>", h)
        self.assertIn("Neden durdu", (self.kok / "virgullu-ondalik" / "rapor.html").read_text(encoding="utf-8"))

    def test_kayitlarda_sizinti_yok(self):
        for ad in ("aylik-satis", "erp-disa-aktarim", "virgullu-ondalik"):
            p = subprocess.run([PY, "-m", "skillchain.report", str(self.kok / ad / "run-log.json"), "--sizinti"],
                               cwd=CHAIN, capture_output=True, text=True, timeout=60)
            self.assertEqual(p.returncode, 0, p.stdout)

    def test_bozuk_beklenti_yakalanir(self):
        """Kabul ölçütü gerçekten denetler: yanlış özet, yanlış durum ve yanlış işçi sayısı ESLESMEDI verir."""
        s = copy.deepcopy(SENARYO["erp-disa-aktarim"])
        log = json.loads((self.kok / s["ad"] / "run-log.json").read_text(encoding="utf-8"))
        cikti = self.kok / s["ad"]
        self.assertEqual(demo.karsilastir(s, log, cikti, 4), [])
        s["beklenen"]["xlsx_sha256"] = "0" * 64
        self.assertTrue(any("XLSX özeti" in x for x in demo.karsilastir(s, log, cikti, 4)))
        self.assertTrue(any("işçi" in x for x in demo.karsilastir(s, log, cikti, 3)))
        s = copy.deepcopy(SENARYO["virgullu-ondalik"])
        s["beklenen"]["durdugu_adim"] = "topla"
        log = json.loads((self.kok / s["ad"] / "run-log.json").read_text(encoding="utf-8"))
        self.assertTrue(demo.karsilastir(s, log, self.kok / s["ad"], 2))
        s = copy.deepcopy(SENARYO["aylik-satis"])
        s["beklenen"]["toplamlar"] = "demo/veri/erp-beklenen.json"
        log = json.loads((self.kok / s["ad"] / "run-log.json").read_text(encoding="utf-8"))
        self.assertIn("aylık toplamlar beklenenden farklı", demo.karsilastir(s, log, self.kok / s["ad"], 3))

    def test_dolu_cikti_dizinine_yazmaz(self):
        p = demo_kos("calistir", "aylik-satis", "--python", PY, "--cikti", str(self.kok))
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("zaten var", p.stdout + p.stderr)


class DigerKomutlar(unittest.TestCase):
    def test_doktor_bu_ortamda_hazir(self):
        p = demo_kos("doktor", "--python", PY)
        self.assertEqual(p.returncode, 0, p.stdout)
        self.assertIn("[TAMAM] kafesli_cagri", p.stdout)

    def test_doktor_eksik_python_yol_gosterir(self):
        p = demo_kos("doktor", "--python", "/home/yok/bin/python")
        self.assertEqual(p.returncode, 2)
        self.assertIn("ne yapmalı", p.stdout)

    def test_bilinmeyen_senaryo(self):
        p = demo_kos("calistir", "yok-boyle", "--python", PY)
        self.assertEqual(p.returncode, 2)

    def test_kok_olmayan_kullanici_kosmadan_durur(self):
        with tempfile.TemporaryDirectory() as d, \
                contextlib.redirect_stdout(io.StringIO()) as out, \
                unittest.mock.patch.object(demo.os, "geteuid", return_value=30033):
            kod = demo.main(["calistir", "aylik-satis", "--python", PY, "--cikti", str(Path(d) / "c")])
            self.assertEqual(kod, 2)
            self.assertFalse((Path(d) / "c").exists())
        self.assertIn("Yönetici (kök) yetkisi gerekli", out.getvalue())

    def test_surum_listesi_katalogla_ayni(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(demo.main(["surum", "--python", PY]), 0)
        v = json.loads(out.getvalue())
        self.assertEqual(v["isci_python"].split(".")[:2], ["3", "12"])
        arsivler = {p["arsiv"]: p["sha256"] for p in v["paketler"]}
        for ad in ("csv-select-columns-0.1.1.zip", "sales-csv-read-0.1.1.zip", "sales-monthly-total-0.1.1.zip",
                   "sales-xlsx-write-0.1.2.zip"):
            self.assertEqual(arsivler[ad], sha(CHAIN / "catalog" / ad))
        self.assertEqual(v["bagimliliklar"]["xlsxwriter"], "3.2.9")
        self.assertIn("plans/erp-aylik-xlsx.plan.json", v["planlar"])


if __name__ == "__main__":
    unittest.main()
