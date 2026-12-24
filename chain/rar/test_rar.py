"""RAR testleri. Çalıştırma (chain/ içinden): python3 -m unittest rar.test_rar -v
Beklenenler kitabın örneklerinden elle yazıldı (rar/RAR.md)."""
import unittest

from egitim import adim4

B = adim4.butunle_becerisi()


def _beceri(ad):
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location(ad.replace("-", "_"), Path(__file__).parent / "beceriler" / ad / "perform.py")
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul.perform


BAGLANIR = _beceri("rar-baglanir")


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


class Baglanir(unittest.TestCase):
    def b(self, istenen, saglanan):
        return BAGLANIR({"istenen": istenen, "saglanan": saglanan})

    def test_ayni_sirayla_gecen_baglanir(self):
        self.assertEqual(self.b(["a", "c"], ["a", "b", "c"]), {"baglanir": True, "eksik": []})
        self.assertEqual(self.b([], ["a"]), {"baglanir": True, "eksik": []})

    def test_sira_bozuksa_baglanmaz(self):
        self.assertEqual(self.b(["c", "a"], ["a", "b", "c"]), {"baglanir": False, "eksik": ["a"]})

    def test_olmayan_parca_baglanmaz(self):
        self.assertEqual(self.b(["a", "d"], ["a", "b", "c"]), {"baglanir": False, "eksik": ["d"]})

    def test_yinelenen_parca_o_kadar_kez_gecmeli(self):
        self.assertFalse(self.b(["a", "a"], ["a", "b"])["baglanir"])
        self.assertTrue(self.b(["a", "a"], ["a", "b", "a"])["baglanir"])

    def test_parca_tam_esitlikle_taninir(self):
        self.assertFalse(self.b(["Ev"], ["ev"])["baglanir"])

    def test_gecersiz_girdi(self):
        for girdi in ({"istenen": ["a"], "saglanan": []}, {"istenen": "a", "saglanan": ["a"]}, {"istenen": [""], "saglanan": ["a"]}, {}):
            with self.assertRaises(ValueError):
                BAGLANIR(girdi)


class LeibnizIleAyniKarar(unittest.TestCase):
    """Doğruluk: rar-baglanir, kaldırılan Leibniz kuralıyla aynı kararı verir. Leibniz kuralı burada bağımsız
    olarak yeniden yazıldı (asal çarpımı böler VE sıra korunur); karşılaştırma bütün dizilerde tek tek yapılır."""
    ASAL = {"a": 2, "b": 3, "c": 5, "d": 7}

    @classmethod
    def leibniz(cls, istenen, saglanan):
        carp = lambda d: __import__("math").prod(cls.ASAL[x] for x in d)
        kalan = iter(saglanan)
        return carp(saglanan) % carp(istenen) == 0 and all(x in kalan for x in istenen)

    def test_butun_diziler(self):
        import itertools
        diziler = [list(x) for n in range(0, 5) for x in itertools.product("abcd", repeat=n)]
        sayi = baglanan = 0
        for istenen in diziler:
            for saglanan in diziler[1:]:
                beklenen = self.leibniz(istenen, saglanan)
                self.assertEqual(BAGLANIR({"istenen": istenen, "saglanan": saglanan})["baglanir"], beklenen,
                                 (istenen, saglanan))
                sayi += 1
                baglanan += beklenen
        self.assertEqual(sayi, 341 * 340)          # 115.940 çift
        self.assertGreater(baglanan, 0)
        self.assertLess(baglanan, sayi)

    def test_boler_ama_sira_bozuk_baglanmaz(self):   # bölünmenin tek başına yetmediği durum
        self.assertTrue(2 * 3 % (3 * 2) == 0)
        self.assertFalse(BAGLANIR({"istenen": ["b", "a"], "saglanan": ["a", "b"]})["baglanir"])


if __name__ == "__main__":
    unittest.main()
