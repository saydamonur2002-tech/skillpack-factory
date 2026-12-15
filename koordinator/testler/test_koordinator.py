"""Koordinatör testleri. Önce (kök olarak, kafes için): .dogrulayici/bin/python fabrika/uret.py
Çalıştırma (koordinator/ içinden): .dogrulayici/bin/python -m pytest -q testler
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK))
sys.path.insert(0, str(KOK / "fabrika"))
sys.path.insert(0, str(KOK.parent / "chain"))
from skillchain.sozlesme import ecma_derle as derle  # noqa: E402
from uret import desteklenmeyen_oge  # noqa: E402
from yurutucu import Bilmiyorum, Yurutucu  # noqa: E402

KATALOG = json.loads((KOK / "katalog/katalog.json").read_text("utf-8"))
SHA = {p["name"]: p["archive_sha256"] for p in KATALOG["paketler"]}
KARAR = {p["name"]: p["karar"] for p in KATALOG["paketler"]}
RUNNER = [sys.executable, str(KOK / "runner/skill_runner.py"), "run"]


def runner(arg, ham, mod="aday"):
    ortam = {"SKILL_RUNNER_MOD": mod}
    if "SKILL_RUNNER_PYTHON" in os.environ:
        ortam["SKILL_RUNNER_PYTHON"] = os.environ["SKILL_RUNNER_PYTHON"]
    r = subprocess.run(RUNNER + arg, input=ham, capture_output=True, env=ortam, timeout=30)
    return r.returncode, json.loads(r.stdout), r.stderr.decode()


# ------------------------------------------------------------------ katalog ve kanıt
def test_katalog_kararlari():
    assert set(SHA) == {"metin-ayir", "liste-permutasyon", "liste-altdizi", "liste-say", "liste-sirala",
                        "liste-birlestir", "tarih-bul", "skillpack-eslestirici"}
    # SP04–SP07 kafeste ölçüldü; SP09 (usta onayı, imza) yok -> en fazla TECHNICALLY_ACCEPTED
    assert KARAR.pop("tarih-bul") == "REJECTED", "saplama SP05'te yakalanmalı"
    assert set(KARAR.values()) == {"TECHNICALLY_ACCEPTED"}


def test_on_test_saplamayi_yakalar():
    on = (KOK / "raporlar/tarih-bul-1.0.0.on-test.txt").read_text("utf-8")
    assert "failed" in on
    for ad in SHA:
        if ad != "tarih-bul":
            assert "passed" in (KOK / f"raporlar/{ad}-1.0.0.on-test.txt").read_text("utf-8")


def test_arsiv_benzersizlik_ve_ozet_paylasimi():
    satir = [json.loads(s) for s in (KOK / "arsiv.jsonl").read_text("utf-8").splitlines()]
    anahtar = [(s["kume"], s["islev_etiketi"]) for s in satir]
    assert len(anahtar) == len(set(anahtar))
    sirala = [s for s in satir if s["kimlik"] == "liste-sirala@1.0.0"]
    assert len(sirala) == 2 and len({s["ozet"] for s in sirala}) == 1 and len({s["kume"] for s in sirala}) == 2
    red = json.loads((KOK / "raporlar/arsiv-reddedilen.json").read_text("utf-8"))
    # tarih-bul SP05'te REJECTED olduğu için arşive hiç girmez; ikinci permütasyon eş anlamlı olduğu için
    assert [(r["kimlik"], r["neden"].split(":")[0]) for r in red] == [
        ("tarih-bul@1.0.0", "katalogda yok veya REJECTED"), ("liste-permutasyon@1.0.0", "es anlamli islev")]


def test_dogrulama_raporlari_sema_alanlari():
    for ad in SHA:
        r = json.loads((KOK / f"raporlar/{ad}-1.0.0.validation.json").read_text("utf-8"))
        assert set(r["checks"]) == {f"SP0{i}" for i in range(1, 10)}
        for k, c in r["checks"].items():
            assert c["status"] in ("PASS", "FAIL", "BLOCKED") and c["reason"]
            if c["status"] == "PASS":
                assert c["evidence"], k
        assert r["checks"]["SP09"]["status"] == "BLOCKED"
        assert r["checks"]["SP04"]["status"] == r["checks"]["SP08"]["status"] == "PASS"
        beklenen = "FAIL" if ad == "tarih-bul" else "PASS"
        assert r["checks"]["SP05"]["status"] == beklenen, (ad, r["checks"]["SP05"]["reason"])
        assert r["checks"]["SP06"]["status"] == r["checks"]["SP07"]["status"] == "PASS", ad
        assert r["truth_level"] == (None if ad == "tarih-bul" else json.loads(
            (KOK / "katalog/kopya" / SHA[ad] / ad / "manifest.json").read_text("utf-8"))["truth_level"])


def test_sp04_kanitinda_her_denetim_dogru():
    kanit = json.loads((KOK / "raporlar/kanit/liste-say-1.0.0/SP04.txt").read_text("utf-8"))
    assert len(kanit["yalitim_olcumu"]) == 19 and all(kanit["yalitim_olcumu"].values())
    assert set(kanit["kaynak_kontrolleri"]) == {"duvar_saati_sonlandirma", "islemci_siniri",
                                                "bellek_siniri_gozetmen_dogruladi", "surec_siniri_gozetmen_dogruladi"}
    assert all(kanit["kaynak_kontrolleri"].values())
    assert kanit["cevrimdisi_kurulum"]["sonuc"] == "PASS"


def test_sp07_runner_uyumluluk_kaniti():
    kanit = (KOK / "raporlar/kanit/liste-say-1.0.0/SP07.txt").read_text("utf-8")
    for durum in ("uyuyan", "bellek-yiyen", "catallanan", "bozuk-cikti", "fazla-stdout", "cikis-uyusmazligi",
                  "sahte-kaynak-hatasi", "eksik-paket", "yanlis-ozet", "yetkisiz-paket", "yanlis-python"):
        satir = next(s for s in kanit.splitlines() if s.startswith(durum))
        assert satir.endswith("TAMAM"), satir


# ------------------------------------------------------------------ ECMA-262 desenleri
@pytest.mark.parametrize("desen,deger,beklenen", [
    ("^[a-z0-9_]+$", "abc", True), ("^[a-z0-9_]+$", "abc\n", False),
    ("^[0-9]{4}$", "2026\n", False), ("^[0-9]+$", "٣", False), ("a$", "ba", True),
])
def test_ecma_desen(desen, deger, beklenen):
    assert bool(derle(desen).search(deger)) is beklenen


def test_desteklenmeyen_desen_ogeleri():
    assert desteklenmeyen_oge("^a.b$") == "."
    assert desteklenmeyen_oge(r"\s") == r"\s"
    assert desteklenmeyen_oge("^[.]$") is None
    assert desteklenmeyen_oge(r"\\s") is None


# ------------------------------------------------------------------ Skill Runner hata yolları
def test_runner_hata_yollari():
    s = SHA["liste-say"]
    assert runner(["liste-say", "1.0.0"], b"{}")[:2] == (4, {"ok": False, "error": {
        "code": "RUNNER_USAGE", "message": "Çalıştırıcı komutu geçersiz."}})
    assert runner(["liste-say", "9.9.9", s], b"{}")[1]["error"]["code"] == "PACKAGE_NOT_FOUND"
    kod, govde, tani = runner(["liste-say", "1.0.0", s], b'{"liste":[1],"liste":[2]}')
    assert (kod, govde["error"]["code"], "baslatilmadi" in tani) == (2, "INVALID_JSON", True)
    kod, govde, _ = runner(["liste-say", "1.0.0", s], b'{"liste":[' + b"0," * 40000 + b"0]}")
    assert (kod, govde["error"]["code"]) == (2, "INPUT_TOO_LARGE")
    assert runner(["liste-say", "1.0.0", s], b'{"liste":[1,2]}')[:2] == (0, {"ok": True, "result": {"adet": 2}})
    # yayın modu: RELEASE_READY değil -> reddedilir, işçi açılmaz
    kod, govde, tani = runner(["liste-say", "1.0.0", s], b'{"liste":[1]}', mod="yayin")
    assert (kod, govde["error"]["code"], "baslatilmadi" in tani) == (4, "PACKAGE_REJECTED", True)


def test_runner_sondaki_lf_reddi():
    istek = {"uygulama": "metin_araclari\n", "girdiler": {"metin": "metin"}, "cikti": "tamsayi"}
    kod, govde, tani = runner(["skillpack-eslestirici", "1.0.0", SHA["skillpack-eslestirici"]],
                              json.dumps(istek).encode())
    assert (kod, govde["error"]["code"], "baslatilmadi" in tani) == (2, "INVALID_INPUT", True)


def test_runner_kurcalanmis_arsivi_reddeder(tmp_path):
    """Runner kodu ZIP'ten açar ve arşivi özetiyle bulur: ZIP'te tek bayt değişince o özetli paket yoktur."""
    import shutil
    kopya = tmp_path / "katalog"
    kopya.mkdir()
    shutil.copytree(KOK / "katalog/zip", kopya / "zip")
    shutil.copyfile(KOK / "katalog/katalog.json", kopya / "katalog.json")
    p = next(p for p in KATALOG["paketler"] if p["name"] == "liste-say")
    hedef = kopya / p["zip"]
    veri = bytearray(hedef.read_bytes())
    veri[len(veri) // 2] ^= 0x01
    hedef.write_bytes(bytes(veri))
    ortam = {"SKILL_RUNNER_MOD": "aday", "SKILL_RUNNER_KATALOG": str(kopya)}
    if "SKILL_RUNNER_PYTHON" in os.environ:
        ortam["SKILL_RUNNER_PYTHON"] = os.environ["SKILL_RUNNER_PYTHON"]
    r = subprocess.run(RUNNER + ["liste-say", "1.0.0", p["archive_sha256"]], input=b'{"liste":[1]}',
                       capture_output=True, env=ortam)
    assert (r.returncode, json.loads(r.stdout)["error"]["code"]) == (4, "PACKAGE_NOT_FOUND")
    assert "isci: baslatilmadi" in r.stderr.decode()


# ------------------------------------------------------------------ yürütücü ve BİLMİYORUM kapısı
def coz(girdiler, cikti, ornekler, mod="aday"):
    return Yurutucu(mod).coz("metin_araclari", girdiler, cikti, ornekler, maks_derinlik=3)


def test_ayirt_edici_orneklerle_permutasyon_sayisi():
    secilen, dogrulama = coz({"metin": "ifade"}, "tamsayi", [{"girdi": {"metin": "a b c"}, "beklenen": 6},
                                                             {"girdi": {"metin": "x y"}, "beklenen": 2}])
    plan = secilen["plan"]["adim"]
    assert (plan["paket"], plan["girdiler"]["liste"]["adim"]["paket"]) == ("liste-say", "liste-permutasyon")
    assert plan["archive_sha256"] == SHA["liste-say"]
    assert "durdu" in dogrulama["durma_testi"]


def test_bilinen_zayiflik_zayif_ornek():
    """Belgelenmiş açık (TASARIM §10/1): tek örnek 'a b' -> 2 kelime sayısını seçtirir."""
    secilen, _ = coz({"metin": "metin"}, "tamsayi", [{"girdi": {"metin": "a b"}, "beklenen": 2}])
    assert secilen["plan"]["adim"]["girdiler"]["liste"]["adim"]["paket"] == "metin-ayir"


@pytest.mark.parametrize("girdiler,cikti,ornekler,mod,neden", [
    ({"metin": "metin"}, "tamsayi", [{"girdi": {"metin": "a"}, "beklenen": 1}], "yayin", "eşleştirici çağrılamadı"),
    ({"liste": "kelime_listesi"}, "liste_listesi", [{"girdi": {"liste": []}, "beklenen": [[]]}], "aday", "belirsiz"),
    ({"metin": "metin"}, "tarih", [{"girdi": {"metin": "15 Aralık 2026"}, "beklenen": "2026-12-15"}], "aday", "zinciri yok"),
    ({"metin": "metin"}, "tamsayi", [{"girdi": {"metin": "a b c"}, "beklenen": 42}], "aday", "hiçbiri örneklerle"),
    ({"metin": "metin"}, "tamsayi", [], "aday", "örnek yok"),
], ids=["yayin-modu", "belirsiz", "zincir-yok", "dogrulama-yok", "ornek-yok"])
def test_bilmiyorum_kapisi(girdiler, cikti, ornekler, mod, neden):
    with pytest.raises(Bilmiyorum, match=neden):
        coz(girdiler, cikti, ornekler, mod)
