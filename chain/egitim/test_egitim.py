"""Eğitim testleri. Çalıştırma (chain/ içinden): python3 -m unittest egitim.test_egitim -v
Beklenenler elle yazıldı."""
import unittest

from egitim import adim, adim2

A = lambda kok, tur, *ekler: {"kok": kok, "tur": tur, "ekler": list(ekler), "parcalar": []}


class Sec(unittest.TestCase):
    def test_tek_ayrisim(self):
        self.assertEqual(adim2.sec([A("tahmin", "N", "loc")]),
                         {"durum": "tek", "kok": "tahmin", "tur": "N", "ekler": ["loc"], "aday": 1})

    def test_en_az_ekli_secilir(self):
        r = adim2.sec([A("ev", "N", "la", "V", "aor"), A("ev", "N", "pl"), A("ev", "N", "pl", "0", "V")])
        self.assertEqual((r["durum"], r["ekler"]), ("tek", ["pl"]))

    def test_esitlikte_kok_ayniysa_kok_belli(self):
        r = adim2.sec([A("içerik", "N", "p2s", "dat"), A("içerik", "N", "p3s", "dat"), A("içerik", "N", "p3s", "dat", "0")])
        self.assertEqual(r, {"durum": "kok-belli", "kok": "içerik", "tur": None, "ekler": None, "aday": 2})

    def test_esitlikte_kok_farkliysa_secim_yok(self):
        r = adim2.sec([A("ben", "Prn:pers:1s", "dat"), A("ban", "N", "dat")])
        self.assertEqual((r["durum"], r["kok"], r["aday"]), ("kok-belirsiz", None, 2))

    def test_ayrisim_yok(self):
        self.assertEqual(adim2.sec([])["durum"], "bilmiyorum")


class Tumce(unittest.TestCase):
    D = lambda self, *durumlar: adim2.tumce_durumu([{"durum": d} for d in durumlar])

    def test_durumlar(self):
        self.assertEqual(self.D("tek", "tek"), "tam")
        self.assertEqual(self.D("tek", "kok-belli"), "kok-dizisi")
        self.assertEqual(self.D("tek", "kok-belirsiz"), "bilmiyorum")
        self.assertEqual(self.D("tek", "bilmiyorum", "kok-belli"), "bilmiyorum")
        self.assertEqual(self.D(), "bilmiyorum")

    def test_soz_siniri(self):
        self.assertEqual(adim.sozler("Dinlediğinin/izlediğinin yüzey anlamını (5 kez) belirleyebilme."),
                         ["Dinlediğinin", "izlediğinin", "yüzey", "anlamını", "kez", "belirleyebilme"])

    def test_kaynak_okunur(self):
        t = adim.tumceler()
        self.assertEqual(len(t), 1781)
        self.assertEqual(t[0]["tumce"], "Evrendeki mükemmel düzene ilişkin akıl yürütebilme")


if __name__ == "__main__":
    unittest.main()
