"""Doğrulayıcı kuralları (6.2.0-b, sıfır toplam, sürüm-b): sürüm sırayı ve izi değiştirmez; ağırlıktan bir şey silinmez; ilke yalnız
yanlışı tutar, ilkedeki adım atlanmaz, sıra vektörün seçimidir; doğru puanı yanlışı geçince yanlış ilkeden düşer; kümeler
birbirinin hafızasını okumaz; hiçbir çağrının çıktısı sonraki çağrıya geri verilmez; küme tablosu eşleştirici arşiviyle aynı."""
import copy
import json
import subprocess
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
VEKTORLER = {v["id"]: v for v in json.loads((KOK / "tests" / "vectors.json").read_text("utf-8"))}
SAY = "mantik/sayma"
ALT = "00000010"
ALT_ADAY = VEKTORLER["tipik-karar"]["input"]["aday"]
O4 = VEKTORLER["tipik-karar"]["input"]["ornek"]


def calistir(girdi):
    return subprocess.run([sys.executable, "-B", "tool/main.py"], input=json.dumps(girdi).encode("utf-8"),
                          cwd=KOK, capture_output=True, env={"PATH": "/usr/bin:/bin"}, timeout=10)


def cagir(girdi):
    r = calistir(girdi)
    assert r.returncode == 0, r.stdout
    return json.loads(r.stdout)["result"]


def alt_tur(hafiza, dogru):
    """Yalnız alt-dizi zincirinin zincir çağrısı."""
    deger = [[], [1], [2], [1, 2]] if dogru else [[1, 2], [2, 1]]
    return cagir({"aday": ALT_ADAY, "sonuc": {"durum": "cikti", "deger": deger}, "ornek": O4, "hafiza": hafiza})


def birlestir(hafiza, yeni):
    """Yürütücünün işi: dönen kümelerin hafızası eskisinin yerine yazılır."""
    h = copy.deepcopy(hafiza)
    h.update(yeni)
    return h


def test_surum_sirayi_ve_izi_degistirmez():
    g = copy.deepcopy(VEKTORLER["tipik-uc-aday"]["input"])
    once = cagir(g)["sira"]
    z = {"aday": copy.deepcopy(g["adaylar"][0]), "sonuc": {"durum": "cikti", "deger": {"A": True}}, "ornek": g["ornek"]}
    iz_once = cagir(z)["iz"]

    def degistir(d):
        if isinstance(d, dict):
            if "surum" in d:
                d["surum"] = "9.9.9"
            for x in d.values():
                degistir(x)
    degistir(g)
    degistir(z)
    assert cagir(g)["sira"] == once and cagir(z)["iz"] == iz_once


def test_surum_b_kalan_zincir_yazilmaz():
    """Sürüm-b (Onur 16 Ara 14:53): "Sadece sonuç yazılır. işlem sürecinde kayıt tutulmaz"."""
    h = {SAY: {"agirlik": {ALT: [11, 0]}, "ilke": []}}
    r = alt_tur(h, dogru=False)
    assert r == {"durum": "kaldi", "iz": [], "hafiza": {}}


def test_surum_b_islem_ve_zincir_siniri_yok():
    """Sürüm-b: "Zincir/işlem sınırı yok." İşlem sınırı yok; 100'den çok aday sıralanır. permutasyonlar'ın 16 öğe
    sınırı (Onur: "16 aday olsun") kalır."""
    m = _modul()
    assert m.MAKS_ADIM is None
    assert len(m._Yurut({}, None).degerlendir(["permutasyonlar", ["liste", *range(9)]], {})) == 362880
    import pytest
    with pytest.raises(m.Cozulemez):
        m._Yurut({}, None).degerlendir(["permutasyonlar", ["liste", *range(17)]], {})
    r = cagir({"adaylar": [ALT_ADAY] * 150, "ornek": O4})
    assert sorted(r["sira"]) == list(range(150))


def test_dogru_yanlisi_gecince_yanlis_duser_agirlik_silinmez():
    r = alt_tur({SAY: {"agirlik": {ALT: [0, 10]}, "ilke": []}}, dogru=True)
    assert r["hafiza"][SAY] == {"agirlik": {ALT: [11, 10]}, "ilke": []}


def test_ilkedeki_yanlis_dogru_onde_olunca_silinir():
    r = alt_tur({SAY: {"agirlik": {ALT: [0, 10]}, "ilke": [ALT]}}, dogru=True)
    assert r["hafiza"][SAY] == {"agirlik": {ALT: [11, 10]}, "ilke": []}


def test_yanlis_onde_kalirsa_ilkede_kalir():
    r = alt_tur({SAY: {"agirlik": {ALT: [0, 20]}, "ilke": [ALT]}}, dogru=True)
    assert r["hafiza"][SAY] == {"agirlik": {ALT: [11, 20]}, "ilke": [ALT]}


def test_ilkedeki_koordinat_atlanmaz_puan_sirayi_degistirmez():
    """İlkede yanlış duran zincir atlanmaz; kodda ölçü yok, puan sırayı değiştirmez."""
    g = copy.deepcopy(VEKTORLER["tipik-en-basit-yol"]["input"])
    r1 = cagir(g)["sira"]
    g["hafiza"] = {}
    assert r1 == cagir(g)["sira"] == [0, 1]


def test_ornek_secim_girdi_sirasini_degistirmez():
    g = copy.deepcopy(VEKTORLER["tipik-uc-aday"]["input"])
    r1 = cagir(g)["sira"]
    g["hafiza"] = {"mantik/sat-opt": {"agirlik": {"01000011": [0, 30]}, "ilke": ["01000011"]}}
    assert cagir(g)["sira"] == r1 == [0, 1, 2]


def test_dokunulmayan_kume_hafizasi_donmez_ve_degismez():
    g = copy.deepcopy(VEKTORLER["tipik-karar"]["input"])
    g["hafiza"] = {"mantik/sat-opt": {"agirlik": {"01000011": [0, 10]}, "ilke": ["01000011"]}}
    assert set(cagir(g)["hafiza"]) == {SAY}


def test_sifir_toplam_sira_ciktisi_yalniz_sira():
    """Onur: "Girdi=>çıktı döngümde sıfır toplam olması lazım". Sıra çağrısının çıktısı aday listesini taşımaz:
    100 adayda yalnız 100 sayı döner."""
    g = {"adaylar": [ALT_ADAY] * 100, "ornek": O4}
    r = calistir(g)
    assert r.returncode == 0
    sonuc = json.loads(r.stdout)["result"]
    assert set(sonuc) == {"sira"} and sorted(sonuc["sira"]) == list(range(100))
    assert len(r.stdout) < 500


def test_sifir_toplam_zincir_cagrisi_aday_sayisindan_bagimsiz():
    """Zincir çağrısının girdisi ve çıktısı yalnız o zincirindir; aday sayısı büyüse de büyümez, önceki çıktı
    geri verilmez."""
    r = cagir({"aday": ALT_ADAY, "sonuc": {"durum": "cikti", "deger": [[], [1], [2], [1, 2]]}, "ornek": O4})
    assert set(r) == {"durum", "iz", "hafiza"}
    assert "adaylar" not in json.dumps(r)
    for alan in ("onceki", "sonuclar", "kesildi", "sorgu", "yazilan"):
        g = {"aday": ALT_ADAY, "sonuc": {"durum": "hata"}, "ornek": O4, alan: {}}
        assert calistir(g).returncode == 2


def test_girdi_cikti_girdi_cikti_uctan_uca():
    """Sıra çağrısı -> dpll kaldı (yazılmaz) -> cdcl geçti (yalnız o yazılır)."""
    g = VEKTORLER["tipik-uc-aday"]["input"]
    sira = cagir(g)["sira"]
    r1 = cagir({"aday": g["adaylar"][sira[0]], "sonuc": {"durum": "cikti", "deger": {"A": False, "B": False}},
                "ornek": g["ornek"]})
    assert r1 == {"durum": "kaldi", "iz": [], "hafiza": {}}
    r2 = cagir({"aday": g["adaylar"][sira[1]], "sonuc": {"durum": "cikti", "deger": {"B": True}}, "ornek": g["ornek"]})
    assert r2["durum"] == "gecti" and r2["hafiza"] == {
        "mantik/normal-bicim": {"agirlik": {"00000000": [11, 0]}, "ilke": []},
        "mantik/sat-opt": {"agirlik": {"01000011": [11, 0]}, "ilke": []}}


def _yalin(d):
    if "baslangic" in d:
        return d
    a = {k: v for k, v in d["adim"].items() if k not in ("surum", "manifest_sha256", "archive_sha256")}
    a["girdiler"] = {k: _yalin(v) for k, v in a["girdiler"].items()}
    return {"adim": a}


def test_sira_cagrisi_surumsuz_ozetsiz_plan():
    """Sürüm ve özet doğrulayıcıda kullanılmaz: planlar onlarsız gelince sıra aynı; yanlış biçimli özet yine geçersiz."""
    g = copy.deepcopy(VEKTORLER["tipik-uc-aday"]["input"])
    once = cagir(g)["sira"]
    g["adaylar"] = [{"adim_sayisi": a["adim_sayisi"], "plan": _yalin(a["plan"])} for a in g["adaylar"]]
    assert cagir(g)["sira"] == once
    g["adaylar"][0]["plan"]["adim"]["manifest_sha256"] = "abc"
    assert calistir(g).returncode == 2


def test_kaldirilan_sinirlar():
    """Onur'un sözünden gelmeyen sınırlar kaldırıldı: plan derinliği 6, vektör derinliği 64, 16 değişken,
    tekrar eleme, durum listesi."""
    m = _modul()
    for ad in ("MAKS_DEGISKEN", "_tekrar_var", "DURUMLAR", "_ilk_cagri", "_onceki_oku"):
        assert not hasattr(m, ad)
    derin = ["deger"]
    for _ in range(70):
        derin = ["degil", derin]
    m.vektor_denetle(derin, {"dizi": [1, 2]})                     # 64'ten derin vektör kabul
    assert m.vektore_uyar(derin, {"dizi": [1, 2]}, True)            # 70 kez değil: True


def _modul():
    import importlib.util
    spec = importlib.util.spec_from_file_location("dogrulayici", KOK / "tool" / "main.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_vektor_ozellige_bakar():
    """Kural koddaki sabit bir işlev değil; örneğin vektörü (matematiksel yönerge) yürütülür."""
    m = _modul()
    assert not hasattr(m, "KURALLAR") and not hasattr(m, "kurala_uyar")
    Y = json.loads((KOK / "assets" / "vektorler.json").read_text("utf-8"))["vektorler"]

    def u(tur, girdi, deger):
        m.vektor_denetle(Y[tur]["yonerge"], girdi)
        return m.vektore_uyar(Y[tur]["yonerge"], girdi, deger)
    assert u("tatmin-karari", {"ifade": "P & ~P"}, False)
    assert not u("tatmin-karari", {"ifade": "A <=> B"}, False)
    assert u("gecerlilik-karari", {"ifade": "~~P <=> P"}, True)
    assert u("cnf-esdeger", {"ifade": "A <=> B"}, "((B | ~A) & (A | ~B))")
    assert not u("cnf-esdeger", {"ifade": "A <=> B"}, "(A <=> B)")          # eşdeğer ama CNF değil
    assert not u("cnf-esdeger", {"ifade": "A <=> B"}, "(A | B)")            # CNF ama eşdeğer değil
    assert u("model-saglar", {"ifade": "A & ~B"}, {"A": True, "B": False})
    assert not u("model-saglar", {"ifade": "A & ~B"}, {"A": True})          # B açık kalınca sağlamaz
    assert u("model-saglar", {"ifade": "P & ~P"}, None)
    tablo = [{"girdi": [0, 0], "deger": "True"}, {"girdi": [0, 1], "deger": "False"},
             {"girdi": [1, 0], "deger": "True"}, {"girdi": [1, 1], "deger": "True"}]
    assert u("dogruluk-tablosu", {"ifade": "x ==> y", "degiskenler": ["y", "x"]}, tablo)
    assert not u("dogruluk-tablosu", {"ifade": "x ==> y", "degiskenler": ["x", "y"]}, tablo)
    assert u("alt-diziler", {"dizi": [1, 2]}, [[2], [], [1, 2], [1]])
    # vektör örnekle değişir: aynı doğrulayıcı başka bir yönergeyi de yürütür
    assert m.vektore_uyar(["esit", ["uzunluk", ["deger"]], ["us2", ["uzunluk", ["girdi", "dizi"]]]], {"dizi": [1, 2]}, [0, 0, 0, 0])


def test_secim_permutasyon_vektorde():
    """Sıra kodda değil: vektörün seçim yönergesi adayların bir permütasyonunu döndürür."""
    m = _modul()
    S = json.loads((KOK / "assets" / "vektorler.json").read_text("utf-8"))["vektorler"]["tatmin-karari"]["secim"]
    adaylar = [{"adim_sayisi": 1, "sira": 0, "geri": []}, {"adim_sayisi": 2, "sira": 3, "geri": []}]
    assert m.permutasyon_sec(S, {}, adaylar) == [0, 3]              # örnek: eşleştiricinin sırası, ekleme yok
    assert m.permutasyon_sec(["al", ["permutasyonlar", S], 1], {}, adaylar) == [3, 0]
    import pytest
    with pytest.raises(m.GirdiHatasi):
        m.permutasyon_sec(["liste", 0, 0], {}, adaylar)
    with pytest.raises(m.GirdiHatasi):
        m.permutasyon_sec(["deger"], {}, adaylar)


def test_yurutulemeyen_vektor_tahmin_edilmez():
    m = _modul()
    import pytest
    with pytest.raises(m.GirdiHatasi):
        m.vektore_uyar(["hesapla", ["formul", ["girdi", "f"]], ["liste"]], {"f": "A"}, True)


def test_kume_tablosu_kaynakla_uyumlu():
    t = json.loads((KOK / "assets" / "kumeler.json").read_text("utf-8"))
    assert "60bcefb5" in t["_kaynak"]
    assert len(t["paketler"]) == 108 and all(t["paketler"].values())
    assert all(len(v) <= 16 for v in t["kumeler"].values())    # paket sırası 4 bite sığar


def test_secim_ilkeyi_gorur():
    """Vektör ilkeye bağlı: seçim her adımın o kümenin ilkesinde olup olmadığını (ilkede) görür.
    Bu seçim, gördüğü ilkede değerleri (sırası ne olursa olsun) beklenenle aynıysa gördüğü sırayı döndürür,
    değilse geçersiz liste. Vektörler adayları kaydırılmış sırayla gördüğü için karşılaştırma kume_esit ile."""
    g = copy.deepcopy(VEKTORLER["tipik-en-basit-yol"]["input"])      # alt dizi ilkede, permütasyon değil
    kimlik = ["esle", "a", ["adaylar"], ["al", ["ad", "a"], "sira"]]
    gorulen = ["esle", "a", ["adaylar"], ["esle", "s", ["al", ["ad", "a"], "geri"], ["al", ["ad", "s"], "ilkede"]]]
    g["ornek"]["vektor"]["secim"] = ["eger", ["kume_esit", gorulen, ["liste", ["liste", True], ["liste", False]]], kimlik, ["liste"]]
    assert len(cagir(g)["sira"]) == 2
    g["hafiza"] = {}                                                  # ilke boş: beklenen tutmaz, seçim geçersiz
    r = subprocess.run([sys.executable, "-B", "tool/main.py"], input=json.dumps(g).encode("utf-8"),
                       cwd=KOK, capture_output=True, env={"PATH": "/usr/bin:/bin"}, timeout=10)
    assert r.returncode == 2


def test_secim_koordinat_puanini_yalniz_girdi_olarak_gorur():
    """Koordinat puanı seçime serbest girdi olarak verilir: bu seçim gördüğü koordinat_puani değerleri (sırası ne
    olursa olsun) beklenenle aynıysa gördüğü sırayı döndürür, değilse geçersiz liste. Puana bakmayan seçimde sıra aynı kalır."""
    g = copy.deepcopy(VEKTORLER["tipik-en-basit-yol"]["input"])      # puanlar -10, 11
    kimlik = ["esle", "a", ["adaylar"], ["al", ["ad", "a"], "sira"]]
    gorulen = ["esle", "a", ["adaylar"], ["al", ["ad", "a"], "koordinat_puani"]]
    g["ornek"]["vektor"]["secim"] = ["eger", ["kume_esit", gorulen, ["liste", -10, 11]], kimlik, ["liste"]]
    r1 = cagir(g)
    assert len(r1["sira"]) == 2
    g["ornek"]["vektor"]["secim"] = kimlik
    assert cagir(g)["sira"] == r1["sira"] == [0, 1]


def test_vektor_kume_dagilimlarini_girdi_olarak_gorur():
    """Her kümenin doğru-yanlış dağılımı (zincirin geçmediği kümeler de) vektöre girdi olarak verilir: bu yönerge
    gördüğü dagilim değerleri hafızadakiyle aynıysa eşleştirici sırasını döndürür, değilse geçersiz liste."""
    g = copy.deepcopy(VEKTORLER["tipik-en-basit-yol"]["input"])
    tablo = g["hafiza"][SAY]["agirlik"]
    kimlik = ["esle", "a", ["adaylar"], ["al", ["ad", "a"], "sira"]]
    gorulen = ["esle", "a", ["adaylar"], ["al", ["al", ["ad", "a"], "dagilim"], SAY]]
    nesne = ["nesne_kur", ["liste"] + sorted(tablo), ["liste"] + [["liste"] + tablo[k] for k in sorted(tablo)]]
    beklenen = ["liste", nesne, nesne]                                 # iki aday da aynı kümeden geçer
    g["ornek"]["vektor"]["secim"] = ["eger", ["esit", gorulen, beklenen], kimlik, ["liste"]]
    assert len(cagir(g)["sira"]) == 2
    tum = ["esle", "a", ["adaylar"], ["uzunluk", ["anahtarlar", ["al", ["ad", "a"], "dagilim"]]]]
    g["ornek"]["vektor"]["secim"] = ["eger", ["esit", tum, ["liste", 22, 22]], kimlik, ["liste"]]
    assert len(cagir(g)["sira"]) == 2                                  # küme tablosunun 22 kümesi de görünür


def test_uzun_formul_ic_ice_cagri_sinirina_takilmaz():
    """"Düzelt" (16 Ara 09:15): 1.210 parçalı CNF okunamıyordu. Okuyucu ve formül işlemleri yığınla çalışır."""
    m = _modul()
    uzun = " & ".join(["(P | ~Q | R)"] * 1210)
    e = m._formul(uzun)
    assert m._cnf_mi(e) and sorted(m._degiskenler(e)) == ["P", "Q", "R"]
    assert m._deger(e, {"P": False, "Q": True, "R": False}) is False
    assert m._deger(e, {"P": True, "Q": True, "R": False}) is True
    assert m._deger(m._formul("~" * 3000 + "P"), {"P": True}) is True
    assert m._deger(m._formul("(" * 3000 + "P ==> Q" + ")" * 3000), {"P": True, "Q": False}) is False
    # sağa bağlanma ve <== eskisi gibi
    assert m._formul("P ==> Q <== R") == ("==>", ("v", "P"), ("==>", ("v", "R"), ("v", "Q")))
    assert m._formul("~P & Q | R") == ("|", ("&", ("~", ("v", "P")), ("v", "Q")), ("v", "R"))
    import pytest
    for bozuk in ("", "P Q", "& P", "()", "(P", "P)", "~", "P &"):
        with pytest.raises(m.Cozulemez):
            m._formul(bozuk)


def test_cnf_mi_sabit_true():
    """Onur (16 Ara 13:18): "Saysın" — doğrulayıcı "True" sonucunu da CNF sayar."""
    m = _modul()
    assert m._cnf_mi(m._formul("True")) is True
    assert m._cnf_mi(m._formul("False")) is False
    assert m._cnf_mi(m._formul("P & True")) is False


def test_alt_diziler_tekrarsiz():
    """Onur (16 Ara 13:00, 14:16): tekrar eden alt dizi bir kez. ["A","A"] için [[],["A"],["A","A"]] geçer, tekrarlı hali geçmez."""
    aday = {"adim_sayisi": 1, "plan": {"adim": {"cikti_alani": "alt_diziler", "girdiler": {"dizi": {"baslangic": "dizi"}}, "paket": "alt-dizi-uretimi"}}}
    yonerge = ["ve", ["esit", ["tur", ["deger"]], "liste"], ["kume_esit", ["deger"], ["alt_diziler", ["girdi", "dizi"]]]]
    ornek = {"girdi": {"dizi": ["A", "A"]}, "vektor": {"secim": ["esle", "a", ["adaylar"], ["al", ["ad", "a"], "sira"]], "yonerge": yonerge}}
    tek = cagir({"aday": aday, "ornek": ornek, "sonuc": {"durum": "cikti", "deger": [[], ["A"], ["A", "A"]]}})
    assert tek["durum"] == "gecti"
    cift = cagir({"aday": aday, "ornek": ornek, "sonuc": {"durum": "cikti", "deger": [[], ["A"], ["A"], ["A", "A"]]}})
    assert cift["durum"] != "gecti"
