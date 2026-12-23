"""Leibniz testleri. Çalıştırma (chain/ içinden): python3 -m unittest leibniz.test_leibniz -v
Beklenenler elle yazıldı (ayrışımlar TRmorph çözümleme biçiminde); becerinin çıktısından türetilmedi."""
import unittest

from leibniz import zincir

B = lambda ad: zincir.beceri(ad).perform


def ayrisimlar(soz):
    r = B("leibniz-ayir")({"soz": soz})
    return {(a["kok"], a["tur"], tuple(a["ekler"]), tuple(a["parcalar"])) for a in r.get("ayrisimlar", [])}


class Ayir(unittest.TestCase):
    def test_kok_ve_ek_ayri(self):
        for soz, beklenen in [
                ("evlerde", ("ev", "N", ("pl", "loc"), ("ev", "ler", "de"))),
                ("kitabı", ("kitap", "N", ("acc",), ("kitab", "ı"))),
                ("okuldan", ("okul", "N", ("abl",), ("okul", "dan"))),
                ("geldim", ("gel", "V", ("past", "1s"), ("gel", "di", "m"))),
                ("bilmiyorum", ("bil", "V", ("neg", "cont", "1s"), ("bil", "mi", "yor", "um"))),
                ("burnu", ("burun", "N", ("p3s",), ("burn", "u"))),
                ("suyu", ("su", "N", ("acc",), ("su", "yu"))),
                ("bana", ("ben", "Prn:pers:1s", ("dat",), ("ban", "a")))]:
            self.assertIn(beklenen, ayrisimlar(soz), soz)

    def test_birden_cok_ayrisim_secilmez(self):
        a = ayrisimlar("kitabı")
        self.assertIn(("kitap", "N", ("acc",), ("kitab", "ı")), a)
        self.assertIn(("kitap", "N", ("p3s",), ("kitab", "ı")), a)

    def test_unlu_uyumuna_uymayan_soz_ayrilmaz(self):
        self.assertNotIn(("ev", "N", ("pl",), ("ev", "lar")), ayrisimlar("evlar"))
        self.assertNotIn(("kitap", "N", ("acc",), ("kitap", "ı")), ayrisimlar("kitapı"))

    def test_bilinmeyen_soz(self):
        self.assertEqual(B("leibniz-ayir")({"soz": "xyzq"}), {"durum": "bilmiyorum", "neden": "ayrisim-yok"})

    def test_gecersiz_girdi(self):
        for girdi in ({"soz": ""}, {"soz": "iki söz"}, {"soz": 5}, {}, {"soz": "ev", "dil": "tr"}):
            with self.assertRaises(ValueError):
                B("leibniz-ayir")(girdi)


class Sayi(unittest.TestCase):
    ASAL = {"a": 2, "b": 3, "c": 5}

    def test_carpim_ve_sira(self):
        self.assertEqual(B("leibniz-sayi")({"ozellikler": ["b", "a", "b"], "asallar": self.ASAL}),
                         {"durum": "tamam", "sira": ["b", "a", "b"], "sayi": "18"})
        self.assertEqual(B("leibniz-sayi")({"ozellikler": [], "asallar": self.ASAL}),
                         {"durum": "tamam", "sira": [], "sayi": "1"})

    def test_asalsiz_ozellik_bilmiyorum(self):
        self.assertEqual(B("leibniz-sayi")({"ozellikler": ["a", "x"], "asallar": self.ASAL}),
                         {"durum": "bilmiyorum", "neden": "asalsiz-ozellik", "ozellikler": ["x"]})

    def test_asal_olmayan_ya_da_yinelenen_sayi_gecersiz(self):
        for asallar in ({"a": 4}, {"a": 2, "b": 2}, {"a": 1}, {"a": "2"}):
            with self.assertRaises(ValueError):
                B("leibniz-sayi")({"ozellikler": ["a"], "asallar": asallar})


class Karsilar(unittest.TestCase):
    def k(self, isira, isayi, ssira, ssayi):
        return B("leibniz-karsilar")({"istenen": {"sira": isira, "sayi": isayi}, "saglanan": {"sira": ssira, "sayi": ssayi}})

    def test_boler_ve_sira_korunur(self):
        self.assertEqual(self.k(["a", "c"], "10", ["a", "b", "c"], "30"),
                         {"karsilar": True, "boler": True, "sira_korunur": True})

    def test_boler_ama_sira_bozuk(self):
        self.assertEqual(self.k(["c", "a"], "10", ["a", "b", "c"], "30"),
                         {"karsilar": False, "boler": True, "sira_korunur": False})

    def test_bolmez(self):
        self.assertEqual(self.k(["a", "a"], "4", ["a", "b"], "6"),
                         {"karsilar": False, "boler": False, "sira_korunur": False})

    def test_gecersiz_sayi(self):
        for sayi in ("0", "-3", "1.5", "07", ""):
            with self.assertRaises(ValueError):
                self.k(["a"], sayi, ["a"], "2")


class Zincir(unittest.TestCase):
    def test_kalip_soze_baglanir(self):
        bagli = zincir.baglanan(["<N>", "<pl>", "<loc>"], "evlerde")
        self.assertIn(("ev", ["pl", "loc"]), [(o["kok"], o["ekler"]) for o in bagli])
        self.assertEqual(zincir.baglanan(["<N>", "<loc>", "<pl>"], "evlerde"), [])     # sıra bozuk
        self.assertEqual(zincir.baglanan(["<N>", "<pl>", "<abl>"], "evlerde"), [])     # bölmez

    def test_kok_de_ozelliktir(self):
        self.assertTrue(zincir.baglanan(["kok:ev", "<loc>"], "evlerde"))
        self.assertEqual(zincir.baglanan(["kok:okul", "<loc>"], "evlerde"), [])

    def test_sayi_asallarin_carpimi(self):
        tablo = zincir.asallar()
        o = next(o for o in zincir.soz_sayilari("evler")["ogeler"] if o["tur"] == "N" and o["ekler"] == ["pl"])
        self.assertEqual(int(o["sayi"]), tablo["kok:ev"] * tablo["<N>"] * tablo["<pl>"])
        self.assertEqual(len(set(tablo.values())), len(tablo))

    def test_bilinmeyen(self):
        self.assertEqual(zincir.soz_sayilari("xyzq")["durum"], "bilmiyorum")
        self.assertEqual(zincir.kalip_sayisi(["<yok>"])["neden"], "asalsiz-ozellik")


class KokDegistirme(unittest.TestCase):
    """Beklenenler Eratalay (2019) makalesinden (leibniz/kaynak/kok-degistirme.md); becerinin çıktısından değil."""

    def zamir(self, soz):
        return {(k, t, e, p) for k, t, e, p in ayrisimlar(soz) if t.startswith("Prn:pers")}

    def test_yonelmede_kok_degisir(self):      # s. 38
        self.assertIn(("ben", "Prn:pers:1s", ("dat",), ("ban", "a")), self.zamir("bana"))
        self.assertIn(("sen", "Prn:pers:2s", ("dat",), ("san", "a")), self.zamir("sana"))
        self.assertEqual(self.zamir("bene"), set())
        self.assertEqual(self.zamir("sene"), set())

    def test_yalniz_yonelmede(self):           # s. 42: "sanda değil sende"
        self.assertIn(("sen", "Prn:pers:2s", ("loc",), ("sen", "de")), self.zamir("sende"))
        self.assertIn(("ben", "Prn:pers:1s", ("loc",), ("ben", "de")), self.zamir("bende"))
        self.assertEqual(self.zamir("sanda"), set())
        self.assertEqual(self.zamir("banda"), set())

    def test_cogul_kiside_degismez(self):      # s. 44
        self.assertIn(("biz", "Prn:pers:1p", ("dat",), ("biz", "e")), self.zamir("bize"))
        self.assertIn(("siz", "Prn:pers:2p", ("dat",), ("siz", "e")), self.zamir("size"))
        self.assertEqual(ayrisimlar("biza"), set())
        self.assertEqual(ayrisimlar("siza"), set())

    def test_degisen_ses_anlam_tasimaz(self):  # s. 45: kök aynı kalır, sayıya aynı asal girer
        tablo = zincir.asallar()
        bagli = zincir.baglanan(["kok:ben", "<dat>"], "bana")
        self.assertTrue(any(o["tur"] == "Prn:pers:1s" for o in bagli))
        o = next(o for o in zincir.soz_sayilari("bana")["ogeler"] if o["tur"] == "Prn:pers:1s" and o["ekler"] == ["dat"])
        self.assertEqual(int(o["sayi"]), tablo["kok:ben"] * tablo["<Prn:pers:1s>"] * tablo["<dat>"])
        self.assertEqual(zincir.baglanan(["kok:sen", "<dat>"], "bana"), [])


class OlDizisi(unittest.TestCase):
    """Bacanlı 2022, s. 3'teki söz dizisi (leibniz/kaynak/ol-dizisi.md). Beklenen: O ve mu dışındaki her söz ol kökündendir."""
    SOZLER = ["Ol", "Olmaz", "olmaz", "olsun", "Olur", "Olsun", "olur", "Olmuş", "Olamaz", "Olmamış", "Olabilir", "Oldu",
              "olmuştur", "olmuş", "Olduysa", "Olmadıysa", "Olmazsa", "olmasın", "Olursa", "olabilir", "olamaz", "Olan",
              "oldu"]

    def test_hepsinde_ol_koku_bulunur(self):
        self.assertEqual(len(set(self.SOZLER)), 23)
        for soz in self.SOZLER:
            self.assertTrue(any(k == "ol" and t == "V" for k, t, _, _ in ayrisimlar(soz)), soz)

    def test_ek_dizileri(self):
        self.assertIn(("ol", "V", ("neg", "past", "3s", "cpl:cond"), ("Ol", "ma", "dı", "ysa")), ayrisimlar("Olmadıysa"))
        self.assertIn(("ol", "V", ("abil", "aor"), ("ol", "abil", "ir")), ayrisimlar("olabilir"))
        self.assertIn(("ol", "V", ("evid", "3s", "dir"), ("ol", "muş", "tur")), ayrisimlar("olmuştur"))


class Kokses(unittest.TestCase):
    """Beklenenler Göktaş 2020'nin kendi ayırdığı biçimlerdir (leibniz/kaynak/kokses.md)."""
    KITAP = [("ben", "b", "en"), ("sen", "s", "en"), ("yeni", "y", "en"), ("yer", "y", "er"), ("yan", "y", "an"),
             ("kapı", "k", "ap"), ("kan", "k", "an"), ("tan", "t", "an"), ("san", "s", "an"), ("ban", "b", "an"),
             ("sık", "s", "ık"), ("kıs", "k", "ıs"), ("tek", "t", "ek"), ("bek", "b", "ek"), ("sek", "s", "ek"),
             ("yok", "y", "ok"), ("yoğ", "y", "oğ"), ("çoğ", "ç", "oğ"), ("bil", "b", "il"), ("sil", "s", "il"),
             ("ger", "g", "er"), ("ek", "", "ek"), ("en", "", "en")]

    def test_kitabin_bicimleri(self):
        for kok, deginge, kokses in self.KITAP:
            r = B("kokses-ayir")({"kok": kok})
            self.assertEqual((r["durum"], r["deginge"], r["kokses"], r["kararli_kok"]),
                             ("tamam", deginge, kokses, deginge + kokses), kok)

    def test_kalan_ve_buyuk_harf(self):
        self.assertEqual(B("kokses-ayir")({"kok": "Kapı"}),
                         {"durum": "tamam", "deginge": "k", "kokses": "ap", "kararli_kok": "kap", "kalan": "ı"})
        self.assertEqual(B("kokses-ayir")({"kok": "İş"})["kararli_kok"], "iş")
        self.assertEqual(B("kokses-ayir")({"kok": "Isı"})["kararli_kok"], "ıs")

    def test_yapiya_uymayan_kok(self):
        for kok in ("su", "o", "ve", "tren", "Kur’an", "a"):
            self.assertEqual(B("kokses-ayir")({"kok": kok}), {"durum": "bilmiyorum", "neden": "yapi-uymuyor"}, kok)

    def test_ol_dizisi_tek_kararli_koke_iner(self):   # ol-dizisi.md: ölçünün kaçırdığı 9 yazılış dahil 23'ü de
        from egitim import adim3
        ayir, kokses = B("leibniz-ayir"), B("kokses-ayir")
        for soz in OlDizisi.SOZLER:
            a = adim3.soz_adimi(soz, ayir({"soz": soz})["ayrisimlar"], kokses)
            self.assertEqual((a["durum"], a["kararli_kok"]), ("tek", "ol"), soz)


class Okuma(unittest.TestCase):
    """Beklenenler kitabın sayfalarından (leibniz/veri/kokses-okuma.json ile aynı kaynak, elle yazıldı)."""

    def test_kitabin_okudugu_deginge_ve_kokses(self):
        r = B("kokses-okuma")({"deginge": "b", "kokses": "en"})
        self.assertEqual((r["deginge"]["durum"], r["deginge"]["sayfa"], r["kokses"]["durum"], r["kokses"]["sayfa"]),
                         ("tamam", 26, "tamam", 19))
        self.assertIn("özneyi getirip yerleştirecektir", r["kokses"]["soz"])

    def test_kitabin_okumadigi_icin_bilmiyorum(self):
        r = B("kokses-okuma")({"deginge": "t", "kokses": "ap"})     # t' ve "-ap" için kitapta okuma yok
        self.assertEqual(r, {"deginge": {"durum": "bilmiyorum"}, "kokses": {"durum": "bilmiyorum"}})
        self.assertEqual(B("kokses-okuma")({"deginge": "", "kokses": "ol"})["deginge"], {"durum": "yok"})

    def test_r_deginge_degildir(self):
        r = B("kokses-okuma")({"deginge": "r", "kokses": "en"})["deginge"]
        self.assertEqual((r["durum"], r["sayfa"]), ("deginge-degil", 29))

    def test_sabit_ve_uyumlu_sesler(self):
        tur = lambda s: B("ses-turu")({"ses": s}).get("tur")
        self.assertEqual([tur(s) for s in "aeıiuü"], ["sabit", "sabit", "uyumlu", "uyumlu", "uyumlu", "uyumlu"])
        for s in "oökâ":
            self.assertEqual(B("ses-turu")({"ses": s}), {"durum": "bilmiyorum"}, s)

    def test_zincir(self):
        r = zincir.kararli("kapı")
        self.assertEqual((r["kararli_kok"], r["okuma"]["deginge"]["sayfa"], r["okuma"]["kokses"]["durum"]),
                         ("kap", 28, "bilmiyorum"))
        self.assertEqual(zincir.kararli("su")["durum"], "bilmiyorum")


if __name__ == "__main__":
    unittest.main()
