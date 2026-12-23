"""MLM testleri. Çalıştırma (chain/ içinden): python3 -m unittest mlm.test_mlm -v
Beklenenler elle yazıldı; modelin çıktısından türetilmedi."""
import copy
import json
import unittest
from pathlib import Path

from mlm import egitim, zincir

ORNEK = Path(__file__).resolve().parent / "ornek"
ARSIV = json.loads((ORNEK / "arsiv.json").read_text(encoding="utf-8"))
OLGULAR = json.loads((ORNEK / "olgular.json").read_text(encoding="utf-8"))
B = zincir.beceri


def buyut(girdi):
    return girdi["metin"].upper()


def arsiv_ile(*yontemler):
    a = copy.deepcopy(ARSIV)
    a["yontemler"] += list(yontemler)
    return a


IKI_ADIM = {"ad": "gun-buyuk", "anlam": "bugunun-gunu", "kalip": "BUGÜN {Y}",
            "adimlar": [{"is": "aktar", "data": "gun", "yer": "X"},
                        {"is": "arac", "arac": "buyut", "girdi": {"metin": {"yer": "X"}}, "yer": "Y"}]}
ARACLI_TEK = {"ad": "gun-arac", "anlam": "bugunun-gunu", "kalip": "{Y}",
              "adimlar": [{"is": "arac", "arac": "buyut", "girdi": {"metin": {"data": "gun"}}, "yer": "Y"}]}


class Olcu(unittest.TestCase):
    """Ustanın ölçüsü: z tam karşılanan; birden çoksa en az adımlı; hiçbiri karşılamıyorsa bilmiyorum."""

    def esle(self, *y):
        return B("mlm-esle")({"anlam": "a", "yontemler": [
            {"ad": ad, "anlam": anlam, "karsilandi": k, "adim_sayisi": n} for ad, anlam, k, n in y]})

    def test_tek_karsilanan(self):
        self.assertEqual(self.esle(("p", "a", True, 3), ("q", "a", False, 1)), {"durum": "tamam", "yontem": "p"})

    def test_birden_cok_en_az_adimli(self):
        self.assertEqual(self.esle(("p", "a", True, 3), ("q", "a", True, 2), ("r", "a", False, 1)),
                         {"durum": "tamam", "yontem": "q"})

    def test_hicbiri_karsilamiyor(self):
        self.assertEqual(self.esle(("p", "a", False, 1), ("q", "a", False, 2)),
                         {"durum": "bilmiyorum", "neden": "gereklilik-karsilanmadi", "yontemler": ["p", "q"]})

    def test_anlama_yontem_yok(self):
        self.assertEqual(self.esle(("p", "b", True, 1)),
                         {"durum": "bilmiyorum", "neden": "yontem-yok", "yontemler": []})

    def test_esit_adimda_secim_yapilmaz(self):
        self.assertEqual(self.esle(("p", "a", True, 2), ("q", "a", True, 2)),
                         {"durum": "bilmiyorum", "neden": "esit-adimli-yontemler", "yontemler": ["p", "q"]})

    def test_gereklilik_tam_ya_da_degil(self):
        r = B("mlm-gereklilik")({"yontemler": [{"ad": "p", "data": ["gun", "ay"], "araclar": ["t"]}],
                                 "data": ["gun"], "araclar": []})
        self.assertEqual(r, {"yontemler": [{"ad": "p", "karsilandi": False, "eksik_data": ["ay"], "eksik_arac": ["t"]}]})


class Zincir(unittest.TestCase):
    def test_ornek_olgular(self):
        rapor = egitim.sina(ARSIV, OLGULAR)
        self.assertTrue(all(o["uydu"] for o in rapor["olgular"]))
        self.assertEqual(rapor["puan"], {"is": 2, "hata": 0, "bilmiyorum": 3})

    def test_bilmiyorum_nedenleri(self):
        neden = lambda komut, data: zincir.tur(komut, data, ARSIV)["neden"]
        self.assertEqual(neden("Yarın günlerden ne?", {"gun": "Salı"}), "tanimsiz-soz")
        self.assertEqual(neden("günlerden Bugün ne?", {"gun": "Salı"}), "bagintisiz-dizi")
        self.assertEqual(neden("Bugün günlerden ne?", {"ay": "Mart"}), "gereklilik-karsilanmadi")

    def test_araci_olmayan_yontem_karsilanmaz(self):
        # iki yöntem aynı anlamda; araç yokken yalnız tek adımlı aktarma karşılanır
        t = zincir.tur("Bugün günlerden ne?", {"gun": "Salı"}, arsiv_ile(IKI_ADIM))
        self.assertEqual((t["durum"], t["metin"]), ("gecti", "Bugün Salı günüdür"))

    def test_ikisi_karsilanir_en_az_adimli_secilir(self):
        t = zincir.tur("Bugün günlerden ne?", {"gun": "Salı"}, arsiv_ile(IKI_ADIM), {"buyut": buyut})
        self.assertEqual((t["durum"], t["metin"]), ("gecti", "Bugün Salı günüdür"))

    def test_arac_adimi_ve_yer_zinciri(self):
        a = copy.deepcopy(ARSIV)
        a["yontemler"] = [IKI_ADIM]
        t = zincir.tur("Bugün günlerden ne?", {"gun": "sali"}, a, {"buyut": buyut})
        self.assertEqual((t["durum"], t["metin"]), ("gecti", "BUGÜN SALI"))
        self.assertEqual([i["beceri"] for i in t["iz"]],
                         ["mlm-parcala", "mlm-iliskilendir", "mlm-gereklilik", "mlm-esle", "arac:buyut", "mlm-topla",
                          "mlm-sina"])

    def test_esit_adimli_iki_yontem_bilmiyorum(self):
        t = zincir.tur("Bugün günlerden ne?", {"gun": "Salı"}, arsiv_ile(ARACLI_TEK), {"buyut": buyut})
        self.assertEqual((t["durum"], t["neden"]), ("bilmiyorum", "esit-adimli-yontemler"))

    def test_arac_hatasi(self):
        def bozuk(girdi):
            raise ValueError("yapamadim")
        a = copy.deepcopy(ARSIV)
        a["yontemler"] = [ARACLI_TEK]
        t = zincir.tur("Bugün günlerden ne?", {"gun": "Salı"}, a, {"buyut": bozuk})
        self.assertEqual((t["durum"], t["metin"], t["neden"]), ("kaldi", None, "arac-hatasi"))

    def test_ayni_girdi_ayni_cikti(self):
        bir = zincir.tur("Bugün günlerden ne?", {"gun": "Salı"}, ARSIV)
        self.assertEqual(json.dumps(bir, sort_keys=True),
                         json.dumps(zincir.tur("Bugün günlerden ne?", {"gun": "Salı"}, ARSIV), sort_keys=True))

    def test_sonraki_yere_basvuran_yontem_reddedilir(self):
        bozuk = {"ad": "b", "anlam": "bugunun-gunu", "kalip": "{Y}",
                 "adimlar": [{"is": "arac", "arac": "buyut", "girdi": {"metin": {"yer": "Y"}}, "yer": "Y"}]}
        with self.assertRaises(ValueError):
            zincir.tur("Bugün günlerden ne?", {"gun": "Salı"}, arsiv_ile(bozuk))


class Beceriler(unittest.TestCase):
    def test_sira_anlamin_parcasi(self):
        b = [{"semboller": ["s1", "s2"], "anlam": "anlam1"}, {"semboller": ["s2", "s1"], "anlam": "anlam2"}]
        il = B("mlm-iliskilendir")
        self.assertEqual(il({"semboller": ["s1", "s2"], "bagintilar": b}), {"durum": "tamam", "anlam": "anlam1"})
        self.assertEqual(il({"semboller": ["s2", "s1"], "bagintilar": b}), {"durum": "tamam", "anlam": "anlam2"})
        self.assertEqual(il({"semboller": ["s1"], "bagintilar": b}), {"durum": "bilmiyorum", "neden": "bagintisiz-dizi"})

    def test_celisen_baginti_gecersiz(self):
        with self.assertRaises(ValueError):
            B("mlm-iliskilendir")({"semboller": ["s"], "bagintilar": [
                {"semboller": ["s"], "anlam": "a"}, {"semboller": ["s"], "anlam": "b"}]})

    def test_parcala(self):
        self.assertEqual(B("mlm-parcala")({"komut": " a  b ", "dil": {"a": "A", "b": "B"}}),
                         {"durum": "tamam", "parcalar": [{"sira": 1, "soz": "a", "sembol": "A"},
                                                         {"sira": 2, "soz": "b", "sembol": "B"}]})
        self.assertEqual(B("mlm-parcala")({"komut": "a c B c", "dil": {"a": "A", "b": "B"}}),
                         {"durum": "bilmiyorum", "neden": "tanimsiz-soz", "sozler": ["c", "B", "c"]})
        with self.assertRaises(ValueError):
            B("mlm-parcala")({"komut": "   ", "dil": {}})

    def test_topla(self):
        self.assertEqual(B("mlm-topla")({"kalip": "{a}-{b}-{a}", "yerler": {"a": "1", "b": "{a}", "c": "x"}}),
                         {"metin": "1-{a}-1"})
        for kalip in ("{yok}", "a } b", "{a} {", "{a b}"):
            with self.assertRaises(ValueError):
                B("mlm-topla")({"kalip": kalip, "yerler": {"a": "1"}})

    def test_sina(self):
        s = lambda **k: B("mlm-sina")({"kalip": "Bugün {X} günüdür", "adim_yerleri": ["X"],
                                       "yerler": {"X": {"deger": "Salı", "kaynak": "data"}},
                                       "metin": "Bugün Salı günüdür", **k})
        self.assertEqual(s(), {"durum": "gecti"})
        self.assertEqual(s(metin="Bugün Cuma günüdür"), {"durum": "kaldi", "neden": "metin-uymuyor"})
        self.assertEqual(s(metin="Bugün Salı günüdür."), {"durum": "kaldi", "neden": "metin-uymuyor"})
        self.assertEqual(s(adim_yerleri=[]), {"durum": "kaldi", "neden": "adimsiz-yer"})
        self.assertEqual(s(yerler={"X": {"deger": "Salı", "kaynak": "tahmin"}}), {"durum": "kaldi", "neden": "kaynaksiz-yer"})

    def test_puanla(self):
        self.assertEqual(B("mlm-puanla")({"kayitlar": ["gecti", "kaldi", "bilmiyorum", "gecti"]}),
                         {"is": 3, "hata": 1, "bilmiyorum": 1})
        self.assertEqual(B("mlm-puanla")({"kayitlar": []}), {"is": 0, "hata": 0, "bilmiyorum": 0})

    def test_beceriler_yalniz_standart_kutuphane(self):
        for dosya in sorted((Path(zincir.__file__).parent / "beceriler").glob("*/perform.py")):
            for satir in dosya.read_text(encoding="utf-8").splitlines():
                if satir.startswith(("import ", "from ")):
                    self.assertEqual(satir, "import re", dosya.parent.name)


if __name__ == "__main__":
    unittest.main()
