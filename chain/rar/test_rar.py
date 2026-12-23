"""RAR testleri. Çalıştırma (chain/ içinden): python3 -m unittest rar.test_rar -v
Beklenenler kitabın örneklerinden elle yazıldı (rar/RAR.md)."""
import unittest

from egitim import adim4

B = adim4.butunle_becerisi()


class Butunle(unittest.TestCase):
    def test_mavi_kus(self):                       # s. 129: "Mavi" 1, "kuş" 1; "Mavi kuş" 1
        self.assertEqual(B({"parcalar": ["mavi", "kuş"]}),
                         {"deger": 1, "parca_sayisi": 2, "bag": "+", "degil": False,
                          "parcalar": [{"sira": 1, "parca": "mavi", "deger": 1}, {"sira": 2, "parca": "kuş", "deger": 1}]})

    def test_parca_sayisi_degeri_degistirmez(self):  # 1 + 1 = 1
        for n in (1, 2, 7):
            self.assertEqual(B({"parcalar": ["a"] * n})["deger"], 1)

    def test_degil_ayirmaz(self):                  # s. 130: p, q ve değil bütünlenerek 1'e eşitlenir
        r = B({"parcalar": ["örek", "mantık", "değil"]})
        self.assertEqual((r["deger"], r["parca_sayisi"], r["degil"]), (1, 3, True))
        self.assertEqual([p["deger"] for p in r["parcalar"]], [1, 1, 1])
        self.assertTrue(B({"parcalar": ["p", "q", "Değil"]})["degil"])

    def test_sira_korunur(self):
        self.assertEqual([p["parca"] for p in B({"parcalar": ["kuş", "mavi"]})["parcalar"]], ["kuş", "mavi"])

    def test_gecersiz_girdi(self):
        for girdi in ({"parcalar": []}, {"parcalar": [""]}, {"parcalar": "mavi"}, {}, {"parcalar": ["a"], "agirlik": 2}):
            with self.assertRaises(ValueError):
                B(girdi)


if __name__ == "__main__":
    unittest.main()
