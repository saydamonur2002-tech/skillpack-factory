"""Dil arayüzü ve çalışma mekaniği betiği (isleyis/isleyis.py) testleri.

Beklenen değerler koşudan sonra yazılmadı: (1) ve (2) önceden sabitlenmiş dosyalardan okunur, (3) ustanın kendi
verdiği karşılıklardır. Test kalırsa beklenen değiştirilmez.

    cd chain && PYTHONPATH=. python -m unittest tests.test_dil_arayuz
"""
import tempfile
import unittest
from pathlib import Path

from isleyis import isleyis

KOSU = Path(__file__).resolve().parent.parent / "runs" / "dil-arayuz-yurutucu"


def satirlar(komut, klasor):
    return isleyis.calistir(komut, klasor)


def kod(komut, klasor):
    return next((s[len("kod: "):] for s in satirlar(komut, klasor) if s.startswith("kod: ")), None)


def tumceler(dosya):
    for s in (KOSU / dosya).read_text(encoding="utf-8").splitlines():
        if s.strip() and not s.startswith("#"):
            yield [x.strip() for x in s.split("=>")]


class GundelikTumcedenC(unittest.TestCase):
    """Gündelik tümce -> C. Beklenenler dosyada, tablo yazılmadan önce sabitlendi."""

    def _dosya(self, dosya):
        with tempfile.TemporaryDirectory() as k:
            for tumce, beklenen in tumceler(dosya):
                with self.subTest(tumce=tumce):
                    cikan = kod(tumce, Path(k))
                    if beklenen == "bilmiyorum":
                        self.assertTrue(cikan is None or cikan.startswith("bilmiyorum"), cikan)
                    else:
                        self.assertEqual(" ".join((cikan or "(kod satırı yok)").split()), " ".join(beklenen.split()))

    def test_benim_yazdigim_12_tumce(self):
        self._dosya("deney-gundelik-c-tumceler.txt")

    def test_baskalarinin_yazdigi_14_tumce(self):
        self._dosya("deney-kume-14-tumce.txt")


class UstaninKarsiliklari(unittest.TestCase):
    """Ustanın 23 Aralık'ta kendi verdiği karşılıklar."""

    def setUp(self):
        self.gecici = tempfile.TemporaryDirectory()
        self.k = Path(self.gecici.name)

    def tearDown(self):
        self.gecici.cleanup()

    def test_x_esittir_1(self):   # "O bilir=> x= 1"
        self.assertIn("paragraf: O bilir", satirlar("x = 1;", self.k))

    def test_x_kucuktur_1(self):   # "Tanrı var ve gaybı bilir.  × küçüktür 1"
        self.assertIn("paragraf: Tanrı var ve gaybı bilir.", satirlar("x < 1", self.k))

    def test_loki_iki_secenek(self):   # "Basit=>tanrı var gaybı bilir." / "Zor=>o bilir ..."
        self.assertIn("loki: en basit: tanrı var gaybı bilir.; en zor: o bilir ...", satirlar("teleoloji", self.k))

    def test_bilinmeyene_bilmiyorum(self):   # 4. sayfa: "Bilmiyorum = konu hakkında olmayan datada iş yapılmaz"
        self.assertIn("tümce: bilmiyorum", satirlar("dosya nerede?", self.k))


if __name__ == "__main__":
    unittest.main()
