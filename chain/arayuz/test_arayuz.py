"""Arayüz testleri. Çalıştırma (chain/ içinden): python3 -m unittest arayuz.test_arayuz -v
Beklenenler elle yazıldı; gösterim kuralları eski arayüzün kurallarıdır (arayuz/ARAYUZ.md)."""
import unittest

from arayuz import kopru


def satirlar(mesaj, **k):
    return kopru.goster(kopru.yuvalar(mesaj, **k))["satirlar"]


class Gosterim(unittest.TestCase):
    def setUp(self):      # sınamalar depodaki arşivle çalışır; yerel (depoya konmayan) web kaynakçası kullanılmaz
        from egitim import kaynakca
        kopru._BELLEK["kaynakca"] = kaynakca.yukle(yerel=False)
        # Öteki sınamalar satır sırasına bakar; dört vektör satırları kendi sınamalarında açılır (hesap hep yapılır).
        kopru.DORT_SATIR = False

    def tearDown(self):
        kopru.DORT_SATIR = True

    def test_dort_vektorun_kurali_ustanin_tumceleridir(self):    # usta: "Tamam kuralı ben yazacam bekle" + tümceler
        self.assertEqual({y["etiket"].split()[0]: y["kural"] for y in kopru.dort.YUVALAR}, {      # harfi harfine
            "Wittgenstein": ["Basit ve güvenilir tümceler <yazılan epistemeler> dogru ise işlevlidir",
                             "Dil gramere uyar.gramer neden-sonuc ilişkisi ile yazılır .",
                             "Kavram sadece istenen seyi yansıtır"],
            "Weisgerber": ["Gramer baglamı kurar.sözün dikte ettigi cevabı değiştirir.",
                           "Nesnel bir durum bildirme en tutarlı olandır.", "Mantık işlevseldir"],
            "Heidegger": ["Tümcenşn hitap ettigi nesneyi bilirler.", "Özne-nesne ilişkisini belirtir"],
            "Ponty": ["Olumsuz öznel kavrama hitaben öneri sunar.", "Olumlu kavrama karşıt öneri sunar."]})
        kopru.DORT_SATIR = True
        g = kopru.goster(kopru.yuvalar("Kant'ı anlat"))
        self.assertEqual([s for s in g["satirlar"] if s.split(" (")[0] in ("Wittgenstein", "Weisgerber", "Heidegger", "Ponty")], [
            "Wittgenstein (yapı, dil oyunu): kavramlar: kant + anlat",
            "Weisgerber (anlam, yön): gramer bağlamı: [N:prop acc | N:prop p3s] + [V imp 2s]",
            "Heidegger (istenen nesne): nesne: Kant'ı; özne: 2s (anlat)",
            "Ponty (öznel durum, öneri): bilmiyorum (oznel-kavram-ve-oneri-bilgisi-yok)"])
        for y in kopru.dort.YUVALAR:
            self.assertEqual(g["dort"][y["etiket"]]["kural"], y["kural"])
        self.assertEqual(kopru.yuvalar("Ben okula gidiyorum.")["dort"]["nesne"]["ozne"], [{"sozcuk": "gidiyorum", "kisi": "1s"}])
        self.assertEqual(kopru.yuvalar("xyzq wvvq")["dort"]["oyun"]["neden"], "kavram-yok")
        self.assertEqual(sorted(n for n in dir(kopru.dort) if not n.startswith("_")), ["YUVALAR", "vektorler", "yazi"])

    def test_vektor_yonerge_secim_ulakin(self):      # usta: "vektorlerin yönerge olduguny seçimin … <ulaga> ait"
        kaynak = ("Kant bir filozoftur. Kant'a göre bilgi deneyden doğar. Öğrenciler Kant'ı okur. "
                  "Kant'ın görüşü ünlüdür. Kant kimdir? Kant'ı anlat.")
        tur = kopru.yuvalar("Kant'ı anlat", data={"kaynak": kaynak})
        self.assertEqual(kopru.ulak_is_ve_konu(tur["dort"], tur["sozler"]), (["anlat"], ["Kant'ı"]))   # Q: Ulak seçer
        g = kopru.goster(tur)
        self.assertEqual(g["tumce"], "Kant bir filozoftur. Öğrenciler Kant'ı okur.")     # özne, nesne; durum bildirir
        self.assertIn("5 kuruldu, 2 tümceyi Ulak seçti", g["ulak"])        # "Kant'ı anlat." kurulamaz (iki yazılış)
        self.assertIn("Ulak Heidegger yönergesiyle 2, Weisgerber yönergesiyle 1 tümceyi almadı",
                      [s for s in g["satirlar"] if s.startswith("ulak adım")][0])
        tur = kopru.yuvalar("Kant'ı anlat", data={"kaynak": "Kant'a göre bilgi deneyden doğar."})
        self.assertEqual(kopru.goster(tur)["ulak"], "bilmiyorum (ulak-secmedi: 1 tümce kuruldu; Ulak Heidegger "
                                                    "yönergesiyle 1, Weisgerber yönergesiyle 0 tümceyi almadı)")
        # vektör dosyası seçim işlevi taşımaz
        self.assertEqual(sorted(n for n in dir(kopru.dort) if not n.startswith("_")), ["YUVALAR", "vektorler", "yazi"])

    def test_satir_sonu_tumce_bitirmez(self):      # usta: "Satır bölme hatasını da düzelt"
        from egitim import kaynakca
        metin = ("Kant, insanı bu anlamda bilmenin nesnel ve zorunlu koşulu kılarken,\n"
                 "şeylerin gerçekliklerini de kabul eder.\nBilgi Felsefesi\nKant bir filozoftur. Ali 18. yüzyılda\nyaşadı.")
        self.assertEqual(kaynakca.tumcelere_bol(metin), [
            "Kant, insanı bu anlamda bilmenin nesnel ve zorunlu koşulu kılarken, şeylerin gerçekliklerini de kabul eder.",
            "Bilgi Felsefesi", "Kant bir filozoftur.", "Ali 18. yüzyılda yaşadı."])

    def test_ustanin_ana_cumlesi_butun_ve_basta(self):      # usta: "arşive iktisat/ekonomi kat. Ana cümle=>…"
        import json
        from egitim import kaynakca
        d = json.loads((kaynakca.DATA / "00-usta-iktisat.json").read_text(encoding="utf-8"))
        self.assertEqual(d["ana_cumle"]["aynen"], ["Ekonominin uüzde 99 varsayım modellemesidir.", "Yüzde yüzü tutmaz",
                                                   "Yüzde 1 i kalır.", "Ki daha yaşanmadıgı için o da tuttu sayılmaz"])
        self.assertEqual(d["kural"]["aynen"], ["çelişki durumu bakıs açısı ve zamansal koşullar ili değişmektedir."])
        kopru._BELLEK["kaynakca"] = kaynakca.yukle(yerel=False) + d["tumceler"]
        g = kopru.goster(kopru.yuvalar("Ekonomiyi anlat"))
        self.assertEqual(g["tumce"], "Ekonominin yüzde 99 varsayım modellemesidir. Yüzde yüzü tutmaz. Yüzde 1'i kalır. "
                                     "Ki daha yaşanmadığı için o da tuttu sayılmaz.")
        self.assertIn("4 tümce ustanın ana cümlesi", g["ulak"])

    def test_ulak_soruyu_cevaplar(self):      # usta: "Sor=>ulak cevaplayacak"; soru sözü konuya girmez, iş "anlat"
        kaynak = "Kant bir filozoftur. Kant'a göre bilgi deneyden doğar."
        tur = kopru.yuvalar("Kant nedir?", data={"kaynak": kaynak})
        self.assertEqual(kopru.ulak_is_ve_konu(tur["dort"], tur["sozler"]), (["anlat"], ["Kant"]))
        self.assertEqual(kopru.goster(tur)["tumce"], "Kant bir filozoftur.")
        self.assertEqual(kopru.goster(kopru.yuvalar("Kant kimdir", data={"kaynak": kaynak}))["tumce"], "Kant bir filozoftur.")
        self.assertIsNone(kopru.goster(kopru.yuvalar("Zzqxw nedir?", data={"kaynak": kaynak}))["tumce"])   # tanınmayan söz

    def test_ilk_satir_iletidir_dort_yuva_ve_bilge_sirayla(self):
        s = satirlar("Konuşmasında sınıflandırma yapabilme")
        self.assertEqual(s[0], "Konuşmasında sınıflandırma yapabilme")
        self.assertEqual([x.split(":")[0] for x in s[1:]],
                         ["kök ve ek", "kararlı kök", "bütün", "kurulan", "model", "ulak", "bilge", "loki", "erdem"])
        self.assertEqual(s[2], "kararlı kök: kon + sın + yap")
        self.assertEqual(s[3], "bütün: 1 (3 parça)")
        self.assertIn("yapabilme = yap + abil + me (yap; abil, vn:inf, N)", s[1])

    def test_ogretilmis_cikti_taninir_araci_yoktur(self):   # eğitim arşivi: yöntem var, adımların araçları yok
        s = satirlar("Konuşmasında sınıflandırma yapabilme")
        self.assertEqual(s[5], "model: bilmiyorum (araç yok: kon, sın, yap)")
        self.assertEqual(s[6], "ulak: bilmiyorum (gereklilik-karsilanmadi)")      # Ulak bütün personalardan önce
        self.assertEqual(s[7], "bilge: görevi anladı; tanımladı; bildiği iş, gereklilik karşılanmadı, uygulamaz")

    def test_model_yuvasi_data_ile_cevap_verir(self):       # Ulak cevabı parçalardan kendi kurar
        g = kopru.goster(kopru.yuvalar("Bugün günlerden ne?", data={"gun": "pazar"}))
        self.assertEqual(g["tumce"], "Bugün pazar günüdür")
        self.assertEqual(g["cevap_turu"], "metin")
        self.assertEqual(g["satirlar"][-5:], ["model: Bugün pazar günüdür", "ulak: metin: Bugün pazar günüdür",
                                              "bilge: görevi anladı; tanımladı; bildiği iş, uygular",
                                              "loki: en basit: aktar(gun); en zor: aktar(gun); eksik: yok",
                                              "erdem: en mantıklı seçenek: aktar(gun); uyguladı"])
        self.assertEqual(g["baslik"], "Eşleştir")
        s = satirlar("Bugün günlerden ne?")
        self.assertEqual(s[-5], "model: bilmiyorum (data yok: gun)")
        self.assertEqual(s[-2:], ["loki: en basit: aktar(gun); en zor: aktar(gun); eksik: data gun",
                                  "erdem: gereklilik karşılanmadı, iş yok"])

    def test_eklenen_beceri_gercekten_calisir(self):        # "say" -> text-stats, Beceri Çalıştırıcısı ile
        from egitim import araclar
        if not araclar.isci_python():
            self.skipTest("işçi Python'u yok")
        g = kopru.goster(kopru.yuvalar("say", data={"text": "bir iki üç"}))
        self.assertEqual(__import__("json").loads(g["tumce"])["words"], 3)
        self.assertEqual(g["bilge"], "görevi anladı; tanımladı; bildiği iş, uygular")

    def test_eklenen_beceri_datasi_yoksa_uygulanmaz(self):
        s = satirlar("say")
        self.assertEqual(s[-5:-2], ["model: bilmiyorum (data yok: text)", "ulak: bilmiyorum (gereklilik-karsilanmadi)",
                                    "bilge: görevi anladı; tanımladı; bildiği iş, gereklilik karşılanmadı, uygulamaz"])
        self.assertEqual(s[-2:], ["loki: en basit: text-stats; en zor: text-stats; eksik: data text",
                                  "erdem: gereklilik karşılanmadı, iş yok"])

    def test_bilmedigi_is(self):
        s = satirlar("ev okul")
        self.assertEqual(s[-3:], ["bilge: görevi anlamadı; tanımlayamadı; bilmediği iş, uygulamaz",
                                  "loki: bekliyor", "erdem: bilmiyorum"])

    def test_loki_secenek_sunar_erdem_secer(self):          # belirle: altı beceri; dördü yalnız text ister
        from egitim import araclar
        if not araclar.isci_python():
            self.skipTest("işçi Python'u yok")
        g = kopru.goster(kopru.yuvalar("belirle", data={"text": "12.03.2024 tarihinde"}))
        self.assertTrue(g["loki"].startswith("en basit: text-extract-dates | text-extract-amounts | text-extract-emails"))
        self.assertIn("keyword-in-context: data keyword, data window, data ignore_case", g["loki"])
        self.assertEqual(g["erdem"], "eşit adımlı seçenekler, seçim yok: text-extract-dates | text-extract-amounts | "
                                     "text-extract-emails | text-extract-urls")
        g = kopru.goster(kopru.yuvalar("say", data={"text": "bir iki üç"}))
        self.assertEqual(g["erdem"], "en mantıklı seçenek: text-stats; uyguladı")
        self.assertEqual(g["loki"], "en basit: text-stats; en zor: text-stats; eksik: yok")

    def test_tumce_basi_buyuk_harf_kucuk_okunur(self):      # usta: "başlangıc büyük harf gerisi küçük"
        self.assertIn("Bir = bir", satirlar("Bir ev")[1])
        self.assertNotIn("Bir |", satirlar("Bir ev")[1])
        self.assertIn("Güneş", satirlar("ev Güneş")[1])      # sonraki söz yazıldığı gibi okunur

    def test_hicbir_yuva_vermediyse_yalniz_bilmiyorum(self):
        self.assertEqual(satirlar("xyzq wvvq"), ["xyzq wvvq", "bilmiyorum"])

    def test_bos_yere_bilmiyorum_yazilir(self):
        s = satirlar("ev xyzq")
        self.assertEqual(s[0], "ev xyzq")
        self.assertIn("xyzq = bilmiyorum", s[1])
        self.assertEqual(s[2], "kararlı kök: ev + bilmiyorum")
        self.assertEqual(s[3], "bütün: bilmiyorum")
        self.assertEqual(s[6:], ["ulak: bilmiyorum (tanimsiz-soz)", "bilge: görevi anlamadı; tanımlayamadı; bilmediği iş, uygulamaz",
                                 "loki: bekliyor", "erdem: bilmiyorum"])

    def test_kok_belirsizse_secim_yok_adaylar_yazilir(self):
        self.assertIn("açıklar = bilmiyorum (açık | açıkla)", satirlar("açıklar")[1])
        self.assertEqual(satirlar("açıklar")[2], "kararlı kök: aç")

    def test_ulak_cevabi_tasir_metin_ya_da_cikti(self):     # usta: "görevi komuta uygun cevap vermek.metin veya çıktı"
        g = kopru.goster(kopru.yuvalar("say", data={"text": "bir iki üç"}))
        self.assertEqual(g["cevap_turu"], "çıktı")
        self.assertEqual(g["ulak"], "çıktı: " + g["tumce"])
        g = kopru.goster(kopru.yuvalar("Ali kitabı okudu."))   # iletinin yeniden kurulması cevap sayılmaz; iş "oku"
        self.assertEqual((g["tumce"], g["cevap_turu"], g["ulak"]),     # bilinen bir iş, ama datası verilmedi
                         (None, None, "bilmiyorum (gereklilik-karsilanmadi)"))

    def test_ulak_kuramadigi_cevabi_yazmaz(self):           # iki yazılış: özel ad Çarşamba, cins ad çarşamba
        g = kopru.goster(kopru.yuvalar("Bugün günlerden ne?", data={"gun": "Çarşamba"}))
        self.assertEqual(g["satirlar"][-5:-3], ["model: Bugün Çarşamba günüdür",
                                                "ulak: bilmiyorum (cok-bicim: Çarşamba; Çarşamba | çarşamba)"])
        self.assertEqual((g["tumce"], g["cevap_turu"]), (None, None))

    KAYNAK = ("Kant bir filozoftur. Ali kitabı okudu. Kant'a göre bilgi, akıl ile deneyin birliğinden doğar. "
              "Kantçı etik ödevi savunur. Kant açıklar.")   # sınama için yazılmış tümceler

    def test_ulak_datadan_tumce_uretir(self):               # dosya S4: "Data ⇒ Anlık çekilir ⇒ Hafızada kullanılır."
        g = kopru.goster(kopru.yuvalar("Kant'ı anlat", data={"kaynak": self.KAYNAK}))
        # sırayla; konu dışı tümce yok. Ulak, Heidegger yönergesiyle Kant'ın özne ya da nesne olmadığı iki tümceyi
        # almaz ("Kant'a göre …", "Kantçı etik …").
        self.assertEqual(g["tumce"], "Kant bir filozoftur. Kant açıklar.")
        self.assertEqual(g["cevap_turu"], "metin")
        self.assertTrue(g["ulak"].endswith("(hafıza: 4 tümce konuyu taşıyor, 4 kuruldu, 2 tümceyi Ulak seçti)"))

    def test_ulak_konu_disi_datada_is_yapmaz(self):         # dosya S4: "Bilmiyorum = Konu hakkında olmayan datada…"
        g = kopru.goster(kopru.yuvalar("Kant'ı anlat", data={"kaynak": "Ali kitabı okudu. Çocuklar bahçede oynuyor."}))
        self.assertEqual((g["tumce"], g["ulak"]), (None, "bilmiyorum (konu-hafizada-yok)"))
        g = kopru.goster(kopru.yuvalar("Kant'ı anlat"))
        self.assertEqual((g["tumce"], g["ulak"]), (None, "bilmiyorum (konu-hafizada-yok)"))   # arşivde Kant yok

    def test_ulak_sira_anlami_belirler(self):               # dosya S7: "Sembol₁ + Sembol₂ = Anlam₁ / Sembol₂ + Sembol₁ = Anlam₂"
        kaynak = "Etik Kant için ödevdir. Kant etiği ödeve dayanır."
        g = kopru.goster(kopru.yuvalar("Kant etiğini anlat", data={"kaynak": kaynak}))
        self.assertEqual(g["tumce"], "Kant etiği ödeve dayanır.")       # ters sırada geçen tümce alınmaz

    def test_ulak_adimlari_q_k_v(self):     # dosya S8: Q ⇒ K (RAR + Q) ⇒ V (Q + K = Çıktı); S2 "[Neden-sonuç]"
        s = satirlar("Kant'ı anlat", data={"kaynak": "Kant bir filozoftur. Kant 18. yüzyılda yaşadı."})
        self.assertEqual(s[6], "ulak: metin: Kant bir filozoftur. Kant 18. yüzyılda yaşadı. "
                               "(hafıza: 2 tümce konuyu taşıyor, 2 kuruldu, 2 tümceyi Ulak seçti)")      # "18." tümce bitirmez
        self.assertEqual(s[7], "ulak adımları: Q ne istiyor (iş: anlat; konu: kant) ⇒ K ne yapmalıyım (RAR + Q: "
                               "1783 tümce hafızada, 2 tümceye konu bağlanıyor, 2 tümce parçalarından kuruldu; Ulak Heidegger "
                               "yönergesiyle 0, Weisgerber yönergesiyle 0 tümceyi almadı) ⇒ "
                               "V nasıl sıralanacak (Q + K = çıktı: bütün 1 (2 parça, hafızadaki sırayla); sınama geçti)")

    def test_ulak_datayi_netten_ceker(self):                # dosya S4: "Data = Anlık netten çekilir." (ağ taklit edilir)
        from arayuz import net
        asil, istenen = net.cek, []
        net.cek = lambda baslik: istenen.append(baslik) or "Kant bir filozoftur. Ali kitabı okudu."
        try:
            g = kopru.goster(kopru.yuvalar("Kant'ı anlat", net=True))
            self.assertEqual((istenen, g["tumce"]), (["Kant"], "Kant bir filozoftur."))
            self.assertIn("(net: çekildi; hafıza: 1 tümce konuyu taşıyor, 1 kuruldu, 1 tümceyi Ulak seçti)", g["ulak"])
            net.cek = lambda baslik: None
            self.assertEqual(kopru.goster(kopru.yuvalar("Kant'ı anlat", net=True))["ulak"],
                             "bilmiyorum (net: sayfa yok; konu-hafizada-yok)")

            def erisilemez(baslik):
                raise net.NetYok("429")
            net.cek = erisilemez
            self.assertEqual(kopru.goster(kopru.yuvalar("Kant'ı anlat", net=True))["ulak"],
                             "bilmiyorum (net: erişilemedi; konu-hafizada-yok)")
            net.cek = lambda baslik: istenen.append("data varken çağrıldı")
            kopru.yuvalar("Kant'ı anlat", data={"kaynak": "Kant bir filozoftur."}, net=True)   # data verildiyse net sorulmaz
            kopru.yuvalar("Kant'ı anlat")                                                      # net kapalıyken sorulmaz
            self.assertEqual(istenen, ["Kant"])
        finally:
            net.cek = asil

    def test_viki_yazimi_duz_yaziya_cevrilir(self):
        from arayuz import net
        self.assertEqual(net.duz("{{Kutu|a={{b}}}}\n== Baslik ==\n\'\'\'Kant\'\'\' bir [[filozof|filozoftur]].<ref>x</ref>\n"
                                 "* [[Etik]] yazdı.\n[[Kategori:Filozoflar]]\n{| \n| hucre\n|}"),
                         "Kant bir filozoftur.\nEtik yazdı.")

    def test_anlat_modelin_ogretilmis_yontemidir(self):     # ANTİ-JEPA s.1: "İşlem dönüşümü … ADIMA dönüştürülür."
        tur = kopru.yuvalar("Kant'ı anlat", data={"kaynak": "Kant bir filozoftur."})
        iz = [i["beceri"] for i in tur["model"]["iz"]]
        self.assertEqual(iz, ["mlm-parcala", "mlm-iliskilendir", "mlm-gereklilik", "mlm-esle", "arac:hafiza-bagla",
                              "arac:tumce-butunle", "mlm-topla", "mlm-sina"])       # sınayıcı çıktıyı denetler
        s = kopru.goster(tur)["satirlar"]
        self.assertEqual(s[5], "model: Kant bir filozoftur.")
        self.assertEqual(s[-3:], ["bilge: görevi anladı; tanımladı; bildiği iş, uygular",
                                  "loki: en basit: hafiza-bagla > tumce-butunle; en zor: hafiza-bagla > tumce-butunle; "
                                  "eksik: yok",
                                  "erdem: en mantıklı seçenek: hafiza-bagla > tumce-butunle; uyguladı"])

    def test_ulak_hafizadaki_arsivden_uretir(self):         # usta: "kural ekleme hafıza da arşivi baglasana"
        g = kopru.goster(kopru.yuvalar("Nezaketi anlat"))    # data yok; cevap arşivdeki eğitim tümcelerinden
        self.assertEqual(g["cevap_turu"], "metin")
        self.assertIn("Adap ve nezaket kurallarını sınıflandırır.", g["tumce"])
        self.assertIn("hafıza: ", g["ulak"])

    def test_ulak_kuramadigi_tumceyi_yazmaz(self):          # "sınıflandırma" iki yazılış verir
        g = kopru.goster(kopru.yuvalar("Kant'ı anlat", data={"kaynak": "Kant sınıflandırma yapar."}))
        self.assertEqual(g["ulak"], "bilmiyorum (kurulamadi: 1 tümce konuyu taşıyor, hiçbiri kurulamadı)")

    def test_kurulan_parcalardan_butun(self):               # tr-soz-kur paketi + RAR (rar/zincir.py)
        self.assertEqual(satirlar("Ali kitabı okudu.")[4], "kurulan: Ali kitabı okudu.")
        self.assertEqual(satirlar("Ben okula gidiyorum.")[4], "kurulan: Ben okula gidiyorum.")
        g = kopru.goster(kopru.yuvalar("Bugün günlerden ne?"))
        self.assertEqual(g["yuvalar"]["kurulan (parçalar -> söz -> tümce)"], {"durum": "gecti", "deger": "Bugün günlerden ne?"})

    def test_kurulan_secim_yapmaz(self):
        self.assertEqual(satirlar("açıklar")[4], "kurulan: Açıklar")      # kök belirsiz, iki aday da aynı sözü kurar
        self.assertEqual(satirlar("ev xyzq")[4], "kurulan: bilmiyorum (secim-yok: xyzq)")          # bilinmeyen söz
        self.assertEqual(satirlar("Konuşmasında sınıflandırma yapabilme")[4],                      # iki yazılış
                         "kurulan: bilmiyorum (cok-bicim: sınıflandırma; sınıflandırma | sınıflandırmak)")

    def test_yuvalarin_durumu(self):
        g = kopru.goster(kopru.yuvalar("Olmaz olmaz"))
        self.assertEqual([v["durum"] for v in g["yuvalar"].values()], ["gecti", "gecti", "gecti", "gecti", "bilmiyorum"])
        self.assertEqual(g["bilge"], "görevi anlamadı; tanımlayamadı; bilmediği iş, uygulamaz")
        self.assertEqual(g["yuvalar"]["bütün (RAR: 1 + 1 = 1)"]["deger"], "1 (2 parça)")

    def test_uzun_satir_bolunur_kisaltilmaz(self):
        ileti = " ".join(["evlerde"] * 40)
        s = satirlar(ileti)
        self.assertTrue(all(len(x) <= 500 for x in s))
        self.assertGreater(len(s), 5)
        self.assertEqual("".join(s)[:len(ileti)], ileti)

    def test_siniri_asan_ileti_baslamaz(self):
        with self.assertRaises(kopru.IletiCokBuyuk):
            kopru.yuvalar("a" * 4097)
        kopru.yuvalar("a" * 4096)
        for bos in ("", "   "):
            with self.assertRaises(ValueError):
                kopru.yuvalar(bos)


class EskiYer(unittest.TestCase):
    """Arayüz eski yolunda (skillchain/dil_kopru.py) ve eski imzasıyla çağrılır; sunucunun /v1/dil yolu bunu kullanır."""

    def test_eski_imza(self):
        from skillchain import dil_kopru
        tur = dil_kopru.yuvalar("kullanılmayan-katalog", "Konuşmasında sınıflandırma yapabilme", "kullanılmayan-python",
                                "kullanılmayan-hafıza")
        g = dil_kopru.goster(tur)
        self.assertEqual(g["baslik"], "Eşleştir")
        self.assertEqual(g["satirlar"][0], "Konuşmasında sınıflandırma yapabilme")
        self.assertEqual(g["satirlar"][2], "kararlı kök: kon + sın + yap")
        self.assertEqual(g["satirlar"], kopru.goster(kopru.yuvalar("Konuşmasında sınıflandırma yapabilme"))["satirlar"])

    def test_sinir_ve_dil(self):
        from skillchain import dil_kopru
        with self.assertRaises(dil_kopru.IletiCokBuyuk):
            dil_kopru.yuvalar(None, "a" * 4097, None, None)
        with self.assertRaises(ValueError):
            dil_kopru.yuvalar(None, "ev", None, None, dil="en")

    def test_sunucu_yolu_tanimli(self):
        kaynak = (__import__("pathlib").Path(__file__).parent.parent / "skillchain" / "sunucu.py").read_text(encoding="utf-8")
        self.assertIn('parca == ["dil"] and yontem == "POST"', kaynak)
        self.assertIn("dil_kopru.goster(tur)", kaynak)


if __name__ == "__main__":
    unittest.main()
