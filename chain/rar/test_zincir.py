"""RAR zinciri sınaması: parçalardan söz (tr-soz-kur paketi, gerçek çalıştırıcı), sözlerden bütün (rar-butunle).
Beklenen tümceler elle yazıldı. İşçi ortamı (SKILLCHAIN_WORKER_PYTHON ya da /home/py312) yoksa sınamalar atlanır."""
import subprocess
import sys
import unittest
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))
from egitim import araclar   # noqa: E402
from rar import zincir       # noqa: E402


def P(deginge, kokses, kalan, tur, ekler):
    return {"deginge": deginge, "kokses": kokses, "kalan": kalan, "tur": tur, "ekler": ekler}


BEN, OKULA = P("b", "en", "", "Prn:pers:1s", []), P("", "ok", "ul", "N", ["dat"])
GIDIYORUM = P("g", "it", "", "V", ["cont", "1s"])
ALI, KITABI, OKUDU = P("", "al", "i", "N:prop", []), P("k", "it", "ap", "N", ["acc"]), P("", "ok", "u", "V", ["past", "3s"])


@unittest.skipUnless(araclar.isci_python() and araclar.paket("tr-soz-kur"), "işçi ortamı ya da paket yok")
class Zincir(unittest.TestCase):
    def test_parcalardan_tumce(self):
        r = zincir.tumce_kur([BEN, OKULA, GIDIYORUM])
        self.assertEqual(r["anlam"], "Ben okula gidiyorum.")
        self.assertEqual(r["butun"]["deger"], 1)
        self.assertEqual(r["butun"]["parca_sayisi"], 3)
        self.assertEqual([s["parcalar"] for s in r["sozler"]], [["ben"], ["okul", "a"], ["gid", "iyor", "um"]])
        self.assertEqual([s["kararli_kok"] for s in r["sozler"]], ["ben", "ok", "git"])

    def test_sira_girdideki_siradir(self):
        self.assertEqual(zincir.tumce_kur([ALI, KITABI, OKUDU])["anlam"], "Ali kitabı okudu.")
        self.assertEqual(zincir.tumce_kur([KITABI, ALI, OKUDU], "?")["anlam"], "Kitabı Ali okudu?")

    def test_kurulamayan_soz_zinciri_durdurur(self):
        r = zincir.tumce_kur([BEN, P("z", "ıv", "q", "N", []), GIDIYORUM])
        self.assertEqual(r, {"durum": "bilmiyorum", "neden": "kok-yok", "sira": 2, "bicimler": []})
        r = zincir.tumce_kur([P("", "ev", "", "N", ["past"])])
        self.assertEqual((r["neden"], r["sira"]), ("ek-dizisi-yok", 1))

    def test_gecersiz_parca(self):
        with self.assertRaises(ValueError):
            zincir.tumce_kur([P("", "e", "v", "N", [])])
        with self.assertRaises(ValueError):
            zincir.tumce_kur([], ".")

    def test_paket_yeniden_kurulunca_ayni(self):
        r = subprocess.run([araclar.isci_python(), "fabrika/beceriler/tr-soz-kur/paketle.py", "--denetle"],
                           cwd=str(CHAIN), capture_output=True)
        self.assertEqual(r.returncode, 0, r.stdout.decode())


if __name__ == "__main__":
    unittest.main()
