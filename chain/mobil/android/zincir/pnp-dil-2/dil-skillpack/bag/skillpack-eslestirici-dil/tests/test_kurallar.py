"""Arşiv ve sözlük kuralları (1.1.0): benzersizlik, sıra bilgisi, eş anlamlı etiket, çıktı ve arama sınırı.

Kural ihlalleri pakette gelen gerçek arşivde bulunmadığı için, ihlal testleri paketin geçici bir
kopyasında arşivi veya sözlüğü değiştirerek gerçek CLI üzerinde çalışır.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
SIFIR_ORTAM = {"PATH": "/usr/bin:/bin"}
IC_HATA = (json.dumps({"error": {"code": "INTERNAL_ERROR", "message": "İşlev tamamlanamadı."}, "ok": False},
                      ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")


def cagir(girdi, kok=KOK):
    r = subprocess.run([sys.executable, "-B", "tool/main.py"], input=json.dumps(girdi).encode("utf-8"),
                       cwd=kok, capture_output=True, env=SIFIR_ORTAM, timeout=10)
    return r.returncode, r.stdout, r.stderr.decode("utf-8")


def kopya(tmp_path):
    hedef = tmp_path / KOK.name
    shutil.copytree(KOK, hedef, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    return hedef


def satirlar(kok):
    return [json.loads(s) for s in (kok / "assets" / "arsiv.jsonl").read_text("utf-8").splitlines() if s]


def satir_yaz(kok, liste):
    (kok / "assets" / "arsiv.jsonl").write_text(
        "".join(json.dumps(s, ensure_ascii=False, sort_keys=True) + "\n" for s in liste), "utf-8")


TEMEL = {"cikti": "kelime_listesi", "girdiler": {"metin": "ifade"}, "maks_derinlik": 2,
         "uygulama": "metin_araclari"}


def test_gercek_arsiv_benzersiz():
    """Bağımsız denetim: aynı küme ve işlevde iki ayrı paket yok (aynı paketin iki çağrı biçimi serbest)."""
    gorulen = {}
    for s in satirlar(KOK):
        anahtar = (s["kume"], s["islev_etiketi"])
        assert gorulen.setdefault(anahtar, s["kimlik"]) == s["kimlik"], anahtar


def test_gercek_arsiv_102_paket():
    paket = {s["kimlik"] for s in satirlar(KOK) if not s["kume"].startswith(("metin_araclari/", "tablo_araclari/"))}
    assert len(paket) == 102


def test_ikinci_kayit_hata_verir(tmp_path):
    kok = kopya(tmp_path)
    liste = satirlar(kok)
    ikinci = dict(liste[0], kimlik="metin-ayir-ikiz@1.0.0")   # aynı küme, aynı işlev, başka paket
    satir_yaz(kok, liste + [ikinci])
    kod, cikti, hata = cagir(TEMEL, kok)
    assert (kod, cikti) == (3, IC_HATA)
    assert "benzersizlik" in hata


def test_ayni_islev_baska_kumede_serbest():
    """liste-sirala iki kümede ayrı kayıt; tablo_araclari kendi zincirini kurar."""
    kod, cikti, _ = cagir({"cikti": "sirali_kelime_listesi", "girdiler": {"l": "kelime_listesi"},
                           "maks_derinlik": 1, "uygulama": "tablo_araclari"})
    sonuc = json.loads(cikti)["result"]["adaylar"]
    assert kod == 0 and [a["plan"]["adim"]["paket"] for a in sonuc] == ["liste-sirala"]


def _sira_kopyasi(tmp_path):
    kok = kopya(tmp_path)
    soz = json.loads((kok / "assets" / "sozluk.json").read_text("utf-8"))
    buyuk = max(soz["ozellikler"].values())
    yeni = [p for p in range(buyuk + 1, buyuk + 200) if all(p % q for q in range(2, int(p ** 0.5) + 1))][:3]
    soz["ozellikler"].update({"t_tablo": yeni[0], "t_ad": yeni[1], "t_sayi": yeni[2]})
    soz["etiketler"]["ad_sayi_tablosu"] = ["t_tablo", "t_ad", "t_sayi"]
    soz["etiketler"]["sayi_ad_tablosu"] = ["t_tablo", "t_sayi", "t_ad"]   # aynı çarpım, ters sıra
    (kok / "assets" / "sozluk.json").write_text(json.dumps(soz, ensure_ascii=False), "utf-8")
    satir = dict(satirlar(kok)[0], kimlik="ad-say@1.0.0", kume="metin_araclari/deneme",
                 islev_etiketi="sayma", girdi={"metin": "metin"}, cikti={"tablo": "ad_sayi_tablosu"})
    satir_yaz(kok, satirlar(kok) + [satir])
    return kok


def test_sira_carpimdan_ayri(tmp_path):
    kok = _sira_kopyasi(tmp_path)
    istek = {"girdiler": {"metin": "metin"}, "maks_derinlik": 1, "uygulama": "metin_araclari"}
    kod, cikti, _ = cagir(dict(istek, cikti="ad_sayi_tablosu"), kok)
    assert kod == 0 and len(json.loads(cikti)["result"]["adaylar"]) == 1
    kod, cikti, _ = cagir(dict(istek, cikti="sayi_ad_tablosu"), kok)       # çarpım bölünür, sıra tutmaz
    assert kod == 0 and json.loads(cikti)["result"]["adaylar"] == []


def test_es_anlamli_etiket_hata_verir(tmp_path):
    kok = kopya(tmp_path)
    soz = json.loads((kok / "assets" / "sozluk.json").read_text("utf-8"))
    soz["etiketler"]["sozcuk_dizisi"] = list(soz["etiketler"]["kelime_listesi"])
    (kok / "assets" / "sozluk.json").write_text(json.dumps(soz, ensure_ascii=False), "utf-8")
    kod, cikti, hata = cagir(TEMEL, kok)
    assert (kod, cikti) == (3, IC_HATA) and "eş anlamlı" in hata


def test_yayin_modu_bos():
    """yayin yalnız RELEASE_READY alır; arşivde usta onaylı paket henüz yok."""
    kod, cikti, _ = cagir(dict(TEMEL, kabul="yayin"))
    assert kod == 0 and json.loads(cikti)["result"] == {"adaylar": [], "kesildi": False}


def test_testsiz_paket_gelistirmede_yok(tmp_path):
    """Testi olmayan paket (on_test YOK) varsayılan modda zincire girmez; test geçince girer."""
    istek = {"cikti": "sure(yil)", "girdiler": {"g": "guc(W)", "r": "guc-rampasi(yil)", "i": "enerji-isi-listesi"},
             "maks_derinlik": 1, "uygulama": "uzay"}
    kod, cikti, _ = cagir(istek)
    assert kod == 0 and json.loads(cikti)["result"]["adaylar"] == []
    kok = kopya(tmp_path)
    liste = satirlar(kok)
    for s in liste:
        if s["islev_etiketi"] == "guc-paylastirma":
            assert s["kanit"]["on_test"] == "YOK"
            s["kanit"] = dict(s["kanit"], on_test="PASS")
    satir_yaz(kok, liste)
    kod, cikti, _ = cagir(istek, kok)
    paketler = {a["plan"]["adim"]["paket"] for a in json.loads(cikti)["result"]["adaylar"]}
    assert kod == 0 and paketler == {"guc-paylastirma"}


def test_cikti_siniri():
    kod, cikti, _ = cagir({"cikti": "tatmin-karari", "girdiler": {"f": "onerme-formulu@aima"},
                           "maks_derinlik": 5, "maks_aday": 50, "uygulama": "mantik"})
    assert kod == 0 and len(cikti) <= 65537


def test_agir_sorgu_bos_donmez():
    # Arama sınırı derin bir seviyede aşılsa da kısa zincirler gelmeli; yanıt boş dönmemeli.
    kod, cikti, _ = cagir({"cikti": "fol-ifadesi@aima", "girdiler": {"x": "fol-ifadesi@aima",
                           "y": "fol-ifadesi@aima"}, "maks_aday": 50, "maks_derinlik": 5, "uygulama": "mantik"})
    assert kod == 0
    sonuc = json.loads(cikti)["result"]
    assert sonuc["kesildi"] is True
    assert sonuc["adaylar"] and sonuc["adaylar"][0]["adim_sayisi"] == 1
