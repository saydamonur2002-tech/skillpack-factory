"""F10 (PAT-57): lisans ve güvenlik kapısının kendisini sınar.

Her test geçici bir git deposuna gerçek katalogdan bir paket kopyalar, tek bir kusur ekler ve
kapının bunu doğru kontrol ve önem derecesiyle bulduğunu, istisna olmadan KALDI dediğini doğrular.
Ayrıca gerçek depoda kapının (istisnalarla) GECTI dediğini doğrular.
"""

import hashlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

CHAIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CHAIN / "kalite"))
import kapi  # noqa: E402

KAYNAK = CHAIN / "catalog" / "sales-monthly-total-0.1.1.zip"


def paketi_oku(yol):
    zf = zipfile.ZipFile(yol)
    return {i.filename: zf.read(i) for i in zf.infolist()}


def paketi_yaz(yol, uyeler, ozetleri_yenile=True):
    kok = next(iter(uyeler)).split("/")[0]
    if ozetleri_yenile:
        m = json.loads(uyeler[f"{kok}/manifest.json"])
        m["files_sha256"] = {a[len(kok) + 1:]: hashlib.sha256(v).hexdigest()
                             for a, v in uyeler.items() if a != f"{kok}/manifest.json"}
        uyeler[f"{kok}/manifest.json"] = json.dumps(m).encode()
    with zipfile.ZipFile(yol, "w") as zf:
        for ad, veri in sorted(uyeler.items()):
            zf.writestr(ad, veri)


class KapiTestleri(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="kapi-test-"))
        (self.tmp / "chain" / "catalog").mkdir(parents=True)
        (self.tmp / "chain" / "servis").mkdir()
        shutil.copy(CHAIN / "requirements-runtime.txt", self.tmp / "chain")
        self.paket = self.tmp / "chain" / "catalog" / KAYNAK.name
        shutil.copy(KAYNAK, self.paket)
        subprocess.run(["git", "init", "-q", str(self.tmp)], check=True)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def kos(self):
        subprocess.run(["git", "-C", str(self.tmp), "add", "-A"], check=True)
        return kapi.calistir(self.tmp, istisna_yolu=None)

    def bul(self, rapor, kontrol, onem, parca):
        for b in rapor["bulgular"]:
            if b["kontrol"] == kontrol and b["onem"] == onem and parca in b["mesaj"]:
                return b
        self.fail(f"{kontrol}/{onem} '{parca}' bulunamadı: {json.dumps(rapor['bulgular'], ensure_ascii=False)}")

    def degistir(self, fonk, ozetleri_yenile=True):
        u = paketi_oku(self.paket)
        fonk(u)
        paketi_yaz(self.paket, u, ozetleri_yenile)

    def manifest(self, fonk):
        def f(u):
            k = "sales-monthly-total/manifest.json"
            m = json.loads(u[k])
            fonk(m)
            u[k] = json.dumps(m).encode()
        return f

    def test_temiz_paket_gecer(self):
        r = self.kos()
        self.assertEqual(r["ozet"]["karar"], "GECTI", r["bulgular"])
        self.assertEqual(r["bulgular"], [])

    def test_ekilmis_token_kritik(self):
        self.degistir(lambda u: u.__setitem__("sales-monthly-total/tool/not.txt",
                                              b"token: ghp_" + b"Z" * 36))
        r = self.kos()
        b = self.bul(r, "D-SIR", "kritik", "api_anahtari")
        self.assertNotIn("ghp_", json.dumps(r))  # değer rapora yazılmaz
        self.assertEqual(b["durum"], "acik")
        self.assertEqual(r["ozet"]["karar"], "KALDI")

    def test_depoda_ozel_anahtar_ve_sir_dosyasi(self):
        (self.tmp / "chain" / "servis" / "id_rsa").write_text("-----BEGIN OPENSSH " + "PRIVATE KEY-----\nx\n")
        r = self.kos()
        self.bul(r, "D-SIR", "kritik", "ozel_anahtar")
        self.bul(r, "D-IZIN", "yuksek", "sır dosyası")

    def test_gpl_bileseni_reddedilir(self):
        def gpl(m):
            m["license"]["components"][0]["declared_expression"] = "GPL-3.0-only"
            m["license"]["components"][0]["effective_spdx"] = ["GPL-3.0-only"]
        self.degistir(self.manifest(gpl))
        self.bul(self.kos(), "K-LISANS", "yuksek", "izin listesi dışı lisans: GPL-3.0-only")

    def test_or_dali_secilmemis(self):
        def ikisi(m):
            for b in m["license"]["components"]:
                if b["id"] == "packaging":
                    b["effective_spdx"] = ["Apache-2.0", "BSD-2-Clause"]
        self.degistir(self.manifest(ikisi))
        self.bul(self.kos(), "K-LISANS", "orta", "OR ifadesinde tek dal")

    def test_lisans_dosyasi_eksik(self):
        self.degistir(lambda u: u.pop("sales-monthly-total/NOTICE"))
        self.bul(self.kos(), "K-LISANS", "yuksek", "zorunlu lisans dosyası")

    def test_ozet_bozulmasi_kritik(self):
        self.degistir(lambda u: u.__setitem__("sales-monthly-total/tool/main.py",
                                              u["sales-monthly-total/tool/main.py"] + b"\n# x\n"),
                      ozetleri_yenile=False)
        self.bul(self.kos(), "K-OZET", "kritik", "özeti künyeyle uyuşmuyor")

    def test_envantersiz_dosya(self):
        def ekle(u):
            m = json.loads(u["sales-monthly-total/manifest.json"])
            u["sales-monthly-total/tool/gizli.py"] = b"x = 1\n"
            u["sales-monthly-total/manifest.json"] = json.dumps(m).encode()
        self.degistir(ekle, ozetleri_yenile=False)
        self.bul(self.kos(), "K-OZET", "yuksek", "envanterinde yok")

    def test_guvensiz_arsiv_yolu(self):
        self.degistir(lambda u: u.__setitem__("sales-monthly-total/../kacak.txt", b"x"), ozetleri_yenile=False)
        self.bul(self.kos(), "K-ARSIV", "kritik", "güvensiz")

    def test_ag_ve_surec_ice_aktarma(self):
        self.degistir(lambda u: u.__setitem__(
            "sales-monthly-total/tool/main.py",
            u["sales-monthly-total/tool/main.py"] + b"\nimport urllib.request\nimport subprocess\n"))
        r = self.kos()
        self.bul(r, "K-IZIN", "yuksek", "ag: urllib.request")
        self.bul(r, "K-IZIN", "yuksek", "surec: subprocess")

    def test_koken_kimlikli_adres(self):
        def kaynak(m):
            m["implementation"]["kind"] = "upstream_adapted"
            m["source"] = {"repository": "https://kisi:parola@example.com/r", "commit": "abc"}
        self.degistir(self.manifest(kaynak))
        r = self.kos()
        self.bul(r, "K-KOKEN", "yuksek", "kimliksiz HTTPS")
        self.bul(r, "K-KOKEN", "yuksek", "40 haneli")

    def test_sabitlenmemis_bagimlilik_ve_onay(self):
        def bozuk(m):
            m["runtime"]["dependencies"][0]["sha256"] = ""
            m["usta_onayi"] = "approved"
        self.degistir(self.manifest(bozuk))
        r = self.kos()
        self.bul(r, "K-BAGIMLI", "orta", "sabitlenmemiş")
        self.bul(r, "K-ONAY", "orta", "pending")

    def test_servis_satir_ici_kimlik_ve_tavansiz_ucret(self):
        (self.tmp / "chain" / "servis" / "servisler.x.json").write_text(json.dumps({"servisler": {
            "a": {"taban": "http://api.example.com", "kimlik": "satir-ici-anahtar", "ucretli": True,
                  "kota": {"cagri": 1, "pencere_s": 1}}}}))
        r = self.kos()
        self.bul(r, "D-SERVIS", "kritik", "satır içi")
        self.bul(r, "D-SERVIS", "yuksek", "düz HTTP")
        self.bul(r, "D-SERVIS", "yuksek", "harcama tavanı")

    def test_kilit_satiri_sabitlenmemis(self):
        with open(self.tmp / "chain" / "requirements-runtime.txt", "a") as f:
            f.write("requests>=2\n")
        self.bul(self.kos(), "D-KILIT", "orta", "sabitlenmemiş")

    def test_istisna_gerekceyle_isaretlenir(self):
        self.degistir(lambda u: u.__setitem__("sales-monthly-total/tool/not.txt", b"ghp_" + b"Q" * 36))
        ist = [{"kontrol": "D-SIR", "yer": ".*tool/not\\.txt", "gerekce": "deneme"}]
        subprocess.run(["git", "-C", str(self.tmp), "add", "-A"], check=True)
        k = kapi.Kapi(self.tmp, ist)
        k.paketleri_tara()
        k.depoyu_tara()
        b = [x for x in k.bulgular if x["kontrol"] == "D-SIR"][0]
        self.assertEqual((b["durum"], b["gerekce"]), ("istisna", "deneme"))
        self.assertEqual(k.ozet()["karar"], "GECTI")

    def test_gecersiz_tckn_bulgu_degil_gecerli_bulgu(self):
        self.assertFalse(kapi._tc_gecerli("12345678901"))
        self.assertTrue(kapi._tc_gecerli("1000000014" + "6"))  # parçalı: kapı bu dosyayı da tarar


class GercekDepo(unittest.TestCase):
    def test_gercek_depo_istisnalarla_gecer(self):
        r = kapi.calistir(CHAIN.parent, CHAIN / "kalite" / "istisnalar.json")
        self.assertEqual(r["ozet"]["karar"], "GECTI", [b for b in r["bulgular"] if b["durum"] == "acik"])
        self.assertEqual(r["ozet"]["kullanilmayan_istisna"], [])
        package_count = sum(len(list((CHAIN.parent / folder).glob("*.zip"))) for folder in kapi.KATALOGLAR)
        self.assertEqual(r["ozet"]["taranan"]["arsiv"], package_count)
        for b in r["bulgular"]:
            if b["durum"] == "istisna":
                self.assertTrue(b.get("gerekce"), b)


if __name__ == "__main__":
    unittest.main()
