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


class BuyukHarf(unittest.TestCase):
    """Usta: "başlangıc büyük harf gerisi küçük"."""

    def setUp(self):
        from leibniz import zincir
        self.ayir = zincir.beceri("leibniz-ayir").perform
        self.kokler = lambda soz, ilk: {a["kok"] for a in adim.ayristir(self.ayir, soz, ilk)}

    def test_ilk_soz_kucuk_okunur(self):
        self.assertEqual(self.kokler("Bir", True), {"bir"})
        self.assertIn("Bir", self.kokler("Bir", False))          # tümce içinde yazıldığı gibi: özel ad da aday
        self.assertEqual(self.kokler("Yazısında", True), {"yazı"})

    def test_kucuk_okunamayan_ilk_soz_yazildigi_gibi(self):
        self.assertEqual(self.kokler("Türkiye’nin", True), {"Türkiye"})
        self.assertEqual(self.kokler("Atatürk’ün", True), {"Atatürk"})

    def test_kucuk_karsiligi_olan_ozel_ad_tumce_basinda_kucuk_okunur(self):   # kuralın bedeli
        self.assertEqual(self.kokler("Güneş", True), {"güneş"})
        self.assertEqual(self.kokler("Güneş", False), {"güneş", "Güneş"})


class Arsiv(unittest.TestCase):
    """egitim/arsiv/arsiv.json (egitim/arsivle.py ile kurulur). Beklenenler elle yazıldı."""

    @classmethod
    def setUpClass(cls):
        import json
        from egitim import arsivle
        from mlm import zincir
        cls.arsiv = json.loads(arsivle.ARSIV.read_text(encoding="utf-8"))
        cls.tur = lambda self, komut, data=None, araclar=None: zincir.tur(arsivle.komut_yaz(komut), data or {}, cls.arsiv, araclar)

    def test_ogrenme_ciktisi_taninir_araci_yoktur(self):
        t = self.tur("Konuşmasında sınıflandırma yapabilme")
        self.assertEqual((t["durum"], t["neden"]), ("bilmiyorum", "gereklilik-karsilanmadi"))
        z = next(i["sonuc"] for i in t["iz"] if i["beceri"] == "mlm-gereklilik")
        c = next(i["sonuc"] for i in t["iz"] if i["beceri"] == "mlm-esle")
        self.assertEqual(next(y["eksik_arac"] for y in z["yontemler"] if y["ad"] == c["yontemler"][0]), ["kon", "sın", "yap"])

    def test_araclar_verilirse_adimlar_sirayla_yurur(self):   # test araçları: yalnız sırayı göstermek için
        iz = []
        arac = lambda ad: (lambda girdi: iz.append(ad) or (girdi.get("onceki", "") + ">" + ad).lstrip(">"))
        t = self.tur("Konuşmasında sınıflandırma yapabilme", araclar={k: arac(k) for k in ("kon", "sın", "yap")})
        self.assertEqual((t["durum"], t["metin"], iz), ("gecti", "kon>sın>yap", ["kon", "sın", "yap"]))

    def test_sira_degisirse_taninmaz(self):
        self.assertEqual(self.tur("sınıflandırma Konuşmasında yapabilme")["neden"], "bagintisiz-dizi")

    def test_egitimde_gecmeyen_soz(self):
        self.assertEqual(self.tur("Konuşmasında sınıflandırma zxqv")["neden"], "tanimsiz-soz")
        self.assertEqual(self.tur("Konuşmasında sınıflandırma okul")["neden"], "bagintisiz-dizi")   # söz öğretilmiş, dizi yok

    def test_bilgi_tumcesi_taninir_yontemi_yoktur(self):     # felsefe-mantık notlarından: bağıntı var, yöntem yazılmadı
        t = self.tur("O halde her insan güvenilirdir.")
        self.assertEqual((t["durum"], t["neden"]), ("bilmiyorum", "yontem-yok"))

    def test_gun_sorusu_yeniden_ogretildi(self):
        t = self.tur("Bugün günlerden ne?", {"gun": "Cuma"})
        self.assertEqual((t["durum"], t["metin"]), ("gecti", "Bugün Cuma günüdür"))
        self.assertEqual(self.tur("Bugün günlerden ne?")["neden"], "gereklilik-karsilanmadi")


class Araclar(unittest.TestCase):
    """Eklenen beceriler (egitim/araclar.py). Beklenenler elle yazıldı; çağrılar gerçek Beceri Çalıştırıcısıyla."""

    @classmethod
    def setUpClass(cls):
        import json
        from egitim import araclar, arsivle
        from mlm import zincir
        if not araclar.isci_python():
            raise unittest.SkipTest("işçi Python'u yok")
        cls.arsiv = json.loads(arsivle.ARSIV.read_text(encoding="utf-8"))
        arac = araclar.araclar()
        cls.tur = lambda self, komut, data: zincir.tur(komut, data, cls.arsiv, arac)
        cls.json = json

    def test_tek_becerili_eylem(self):                       # say -> text-stats
        t = self.tur("say", {"text": "bir iki üç"})
        self.assertEqual((t["durum"], self.json.loads(t["metin"])["words"]), ("gecti", 3))

    def test_olcu_gerekliligi_karsilanan_beceriyi_secer(self):   # karşılaştır: üç beceri, yalnız birinin datası var
        t = self.tur("karşılaştır", {"old": "a\nb", "new": "a\nc"})
        self.assertEqual(t["durum"], "gecti")
        self.assertEqual(next(i["sonuc"]["yontem"] for i in t["iz"] if i["beceri"] == "mlm-esle"),
                         "eylem:karşılaştır:text-diff-lines")

    def test_birden_cok_karsilanirsa_secim_yok(self):        # belirle: altı beceriden dördü yalnız "text" ister
        t = self.tur("belirle", {"text": "12.03.2024 tarihinde"})
        self.assertEqual((t["durum"], t["neden"]), ("bilmiyorum", "esit-adimli-yontemler"))

    def test_data_yoksa_uygulanmaz(self):
        self.assertEqual(self.tur("say", {})["neden"], "gereklilik-karsilanmadi")

    def test_beceri_reddederse_sonuc_uydurulmaz(self):       # karşılaştır/percent-change: bozuk tablo
        t = self.tur("çöz", {"table": "bozuk", "variables": "[]", "constant_column": "c", "decimals": "2", "rounding": "half_up"})
        self.assertEqual((t["durum"], t["metin"], t["neden"]), ("kaldi", None, "arac-hatasi"))

    def test_her_beceri_kendi_vektoruyle(self):              # sinama-araclar.json: 68 çiftin sonucu
        rapor = self.json.loads((__import__("pathlib").Path(__file__).parent / "arsiv" / "sinama-araclar.json").read_text(encoding="utf-8"))
        self.assertEqual(len(rapor), 68)
        self.assertEqual({r["sonuc"] for r in rapor}, {"gecti", "secim-yok"})
        self.assertEqual(sum(r["sonuc"] == "gecti" for r in rapor), 56)


if __name__ == "__main__":
    unittest.main()
