"""F9 testleri: servis adaptörü (izin listesi, kimlik bilgisi, kota, harcama tavanı, zaman aşımı, 429,
yeniden deneme, iptal) ve servisten gelen veriyle zincir koşusu. Yalnız makine içi sahte servis kullanılır.

Çalıştırma (chain/ içinden, kök kullanıcıyla; zincir testleri F8 kafesini kullanır):
    SKILLCHAIN_WORKER_PYTHON=<python3.12 ortamı> <aynı python> tests/test_f9.py
"""

import contextlib
import copy
import email.utils
import hashlib
import io
import json
import os
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from sahte_servis import SahteServis  # noqa: E402
from skillchain import execute, redact, servis  # noqa: E402
from skillchain.servis import ServisBaglantisi, ServisHatasi, dogrula_yapilandirma  # noqa: E402

WORKER_PYTHON = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)
FIXTURE = CHAIN / "fixture" / "sales.csv"
PLAN = CHAIN / "plans" / "satis-aylik-xlsx.plan.json"
XLSX_F6 = "bc9bdcf2e178ad8f209e1c64287b199fbca1cc954cf0f5eed725d273ad60c4d5"
ANAHTAR = "f9-test-anahtari-" + hashlib.sha256(b"f9").hexdigest()[:24]
DAR_ANAHTAR = "f9-dar-anahtar-" + hashlib.sha256(b"dar").hexdigest()[:24]


def yapilandirma(port, gizli, **degisen):
    s = {
        "taban": f"http://127.0.0.1:{port}",
        "yalniz_yerel": True,
        "kimlik": {"kaynak": "dosya", "yol": str(gizli / "anahtar")},
        "uclar": {
            "aylik-satis": {"yontem": "GET", "yol": "/v1/satis.csv", "kapsam": "satis:oku", "tur": "metin"},
            "yanki": {"yontem": "GET", "yol": "/v1/yanki", "kapsam": "satis:oku", "tur": "metin"},
        },
        "zaman_asimi_ms": 2000,
        "en_fazla_yanit_bayti": 65536,
        "kota": {"cagri": 100, "pencere_s": 60},
        "yeniden_deneme": {"en_fazla_deneme": 3, "bekleme_ms": 50, "retry_after_tavani_ms": 2000},
        "ucretli": True,
        "ucret": {"birim": "0.01", "para_birimi": "USD", "tavan": "1.00", "donem": "gun"},
        "defter": str(gizli / "defter.json"),
    }
    for k, v in degisen.items():
        if v is None:
            s.pop(k, None)
        else:
            s[k] = v
    return {"format": "skillchain-servis/0.1", "izinli_hostlar": ["127.0.0.1"], "servisler": {"satis-sahte": s}}


def kodlar(problems):
    return {p["kod"] for p in problems}


class Temel(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="f9-")
        self.gizli = Path(self._tmp.name)
        anahtar = self.gizli / "anahtar"
        fd = os.open(anahtar, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        os.write(fd, (ANAHTAR + "\n").encode())
        os.close(fd)
        self.servis = SahteServis({ANAHTAR: {"satis:oku"}, DAR_ANAHTAR: {"baska:oku"}}, FIXTURE.read_bytes())
        self.servis.__enter__()

    def tearDown(self):
        self.servis.__exit__(None, None, None)
        self._tmp.cleanup()

    def cfg(self, **degisen):
        return yapilandirma(self.servis.port, self.gizli, **degisen)

    def baglan(self, **kw):
        return ServisBaglantisi(self.cfg(**kw.pop("degisen", {})), **kw)

    def hata(self, baglanti, uc="aylik-satis", cancel=None):
        with self.assertRaises(ServisHatasi) as ctx:
            baglanti.getir("satis-sahte", uc, cancel)
        return ctx.exception


class YapilandirmaTest(Temel):
    def test_ornek_yapilandirma_gecerli(self):
        for ad in ("servisler.ornek.json", "servisler.github.json", "servisler.github-acik.json"):
            cfg = json.loads((CHAIN / "servis" / ad).read_text(encoding="utf-8"))
            self.assertEqual(dogrula_yapilandirma(cfg), [], ad)

    def test_ucretli_serviste_tavan_ve_kota_zorunlu(self):  # F9 kabul kapısı
        self.assertIn("HARCAMA_TAVANI_YOK", kodlar(dogrula_yapilandirma(self.cfg(ucret=None))))
        self.assertIn("KOTA_YOK", kodlar(dogrula_yapilandirma(self.cfg(kota=None))))
        with self.assertRaises(servis.YapilandirmaHatasi):
            ServisBaglantisi(self.cfg(ucret=None, kota=None))
        # Ücretsiz servis kotasız ve ücretsiz yüklenebilir; ücretsize ücret yazılamaz.
        self.assertEqual(dogrula_yapilandirma(self.cfg(ucretli=False, ucret=None, kota=None, defter=None)), [])
        self.assertIn("UCRET", kodlar(dogrula_yapilandirma(self.cfg(ucretli=False))))
        self.assertIn("UCRETLI", kodlar(dogrula_yapilandirma(self.cfg(ucretli="bilinmiyor"))))
        self.assertIn("UCRET", kodlar(dogrula_yapilandirma(self.cfg(
            ucret={"birim": "0", "para_birimi": "USD", "tavan": "1", "donem": "gun"}))))

    def test_izin_listesi_ve_adres_kurallari(self):
        p = self.servis.port
        self.assertIn("IZIN_DISI_ADRES", kodlar(dogrula_yapilandirma(self.cfg(taban=f"http://127.0.0.2:{p}"))))
        self.assertIn("TABAN", kodlar(dogrula_yapilandirma(self.cfg(taban=f"http://a:b@127.0.0.1:{p}"))))
        self.assertIn("TABAN", kodlar(dogrula_yapilandirma(self.cfg(taban=f"http://127.0.0.1:{p}/?k=1"))))
        cfg = self.cfg(yalniz_yerel=False, taban="http://api.ornek.test")
        cfg["izinli_hostlar"].append("api.ornek.test")
        self.assertIn("TLS_GEREKLI", kodlar(dogrula_yapilandirma(cfg)))
        cfg = self.cfg(taban="https://api.ornek.test")
        cfg["izinli_hostlar"].append("api.ornek.test")
        self.assertIn("YEREL", kodlar(dogrula_yapilandirma(cfg)))
        uclar = {"yaz": {"yontem": "POST", "yol": "/v1/satis", "kapsam": "satis:yaz", "tur": "json"}}
        self.assertIn("YONTEM", kodlar(dogrula_yapilandirma(self.cfg(uclar=uclar))))
        uclar = {"x": {"yontem": "GET", "yol": "/v1/../gizli", "kapsam": "satis:oku", "tur": "metin"}}
        self.assertIn("YOL", kodlar(dogrula_yapilandirma(self.cfg(uclar=uclar))))
        uclar = {"x": {"yontem": "GET", "yol": "/v1/satis.csv?anahtar=1", "kapsam": "satis:oku", "tur": "metin"}}
        self.assertIn("YOL", kodlar(dogrula_yapilandirma(self.cfg(uclar=uclar))))
        depoda = {"kaynak": "dosya", "yol": str(CHAIN / "anahtar.txt")}
        self.assertIn("KIMLIK_DEPODA", kodlar(dogrula_yapilandirma(self.cfg(kimlik=depoda))))
        self.assertIn("DEFTER", kodlar(dogrula_yapilandirma(self.cfg(defter=str(CHAIN / "defter.json")))))
        self.assertIn("ZAMAN_ASIMI", kodlar(dogrula_yapilandirma(self.cfg(zaman_asimi_ms=60000))))
        self.assertIn("BILINMEYEN_ALAN", kodlar(dogrula_yapilandirma(self.cfg(cerez="a=b"))))

    def test_vekil_ve_kabul_alanlari(self):
        cfg = self.cfg(yalniz_yerel=False, taban="https://api.ornek.test", vekil="ortam")
        cfg["izinli_hostlar"].append("api.ornek.test")
        self.assertEqual(dogrula_yapilandirma(cfg), [])
        for kotu in ("http://10.0.0.1:3128", "https://127.0.0.1:3128", "http://u:p@127.0.0.1:3128", "socks"):
            cfg["servisler"]["satis-sahte"]["vekil"] = kotu
            self.assertIn("VEKIL", kodlar(dogrula_yapilandirma(cfg)), kotu)
        self.assertIn("VEKIL", kodlar(dogrula_yapilandirma(self.cfg(vekil="ortam"))))  # yerel serviste vekil yok
        uclar = {"x": {"yontem": "GET", "yol": "/v1/satis.csv", "kapsam": "satis:oku", "tur": "metin",
                       "kabul": "text/csv\r\nX-Ek: 1"}}
        self.assertIn("KABUL", kodlar(dogrula_yapilandirma(self.cfg(uclar=uclar))))

    def test_ortamdaki_vekil_geri_dongu_degilse_istek_gitmez(self):
        cfg = self.cfg(yalniz_yerel=False, taban="https://api.ornek.test", vekil="ortam")
        cfg["izinli_hostlar"].append("api.ornek.test")
        b = ServisBaglantisi(cfg, environ={"HTTPS_PROXY": "http://10.1.2.3:3128"},
                             resolver=lambda h, p, type=None: [(2, 1, 6, "", ("140.82.114.6", p))])
        self.assertEqual(self.hata(b).kod, "IZIN_DISI_ADRES")
        self.assertFalse(b.kayitlar[-1]["gonderildi"])

    def test_tanimsiz_uc_aga_cikmaz(self):
        b = self.baglan()
        self.assertEqual(self.hata(b, "tanimsiz").kod, "SERVIS_TANIMSIZ")
        with self.assertRaises(ServisHatasi):
            b.getir("baska-servis", "aylik-satis")
        self.assertEqual(self.servis.sayi(), 0)

    def test_yerel_olmayan_serviste_ozel_adres_reddedilir(self):
        cfg = self.cfg(yalniz_yerel=False, taban="https://api.ornek.test")
        cfg["izinli_hostlar"].append("api.ornek.test")
        for ip in ("10.0.0.5", "127.0.0.1", "169.254.169.254", "192.168.1.1", "::1"):
            def resolver(host, port, type=None, ip=ip):
                return [(2, 1, 6, "", (ip, port))]
            b = ServisBaglantisi(cfg, resolver=resolver)
            self.assertEqual(self.hata(b).kod, "IZIN_DISI_ADRES", ip)
            self.assertFalse(b.kayitlar[-1]["gonderildi"])
        self.assertEqual(self.servis.sayi(), 0)


class KimlikTest(Temel):
    def test_basarili_getir_ve_kayit(self):
        b = self.baglan()
        deger, kayit = b.getir("satis-sahte", "aylik-satis")
        self.assertEqual(deger, FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(len(kayit), 1)
        k = kayit[0]
        self.assertEqual((k["kod"], k["http"], k["gonderildi"], k["ucret"]), ("TAMAM", 200, True, "0.01"))
        self.assertEqual(k["yanit_sha256"], hashlib.sha256(FIXTURE.read_bytes()).hexdigest())
        self.assertEqual(self.servis.istekler, [("/v1/satis.csv", True, ["satis:oku"])])

    def test_kimlik_dosyasi_guvenli_olmali(self):
        anahtar = self.gizli / "anahtar"
        os.chmod(anahtar, 0o644)
        b = self.baglan()
        self.assertEqual(self.hata(b).kod, "KIMLIK_IZNI")
        ozet = b.ozet()["satis-sahte"]  # gönderilmeyen istek kota ve harcama tüketmez
        self.assertEqual((ozet["kota"]["kullanilan"], ozet["harcama"]["harcanan"]), (0, "0"))
        os.chmod(anahtar, 0o600)
        bag = self.gizli / "bag"
        os.symlink(anahtar, bag)
        b = self.baglan(degisen={"kimlik": {"kaynak": "dosya", "yol": str(bag)}})
        self.assertEqual(self.hata(b).kod, "KIMLIK_IZNI")
        b = self.baglan(degisen={"kimlik": {"kaynak": "dosya", "yol": str(self.gizli / "yok")}})
        self.assertEqual(self.hata(b).kod, "KIMLIK_YOK")
        bozuk = self.gizli / "bozuk"
        fd = os.open(bozuk, os.O_WRONLY | os.O_CREAT, 0o600)
        os.write(fd, b"satir1-uzun-anahtar\r\nX-Ek: baslik\n")
        os.close(fd)
        b = self.baglan(degisen={"kimlik": {"kaynak": "dosya", "yol": str(bozuk)}})
        self.assertEqual(self.hata(b).kod, "KIMLIK_BICIMI")  # başlık enjeksiyonu yok
        self.assertEqual(self.servis.sayi(), 0)

    def test_ortam_degiskeninden_kimlik(self):
        spec = {"kaynak": "env", "ad": "SATIS_SAHTE_ANAHTAR"}
        b = self.baglan(degisen={"kimlik": spec}, environ={"SATIS_SAHTE_ANAHTAR": ANAHTAR})
        self.assertEqual(b.getir("satis-sahte", "aylik-satis")[1][0]["kod"], "TAMAM")
        b = self.baglan(degisen={"kimlik": spec}, environ={})
        self.assertEqual(self.hata(b).kod, "KIMLIK_YOK")

    def test_en_az_ayricalik_kapsam_disi_anahtar_reddedilir(self):
        spec = {"kaynak": "env", "ad": "DAR"}
        b = self.baglan(degisen={"kimlik": spec}, environ={"DAR": DAR_ANAHTAR})
        e = self.hata(b)
        self.assertEqual((e.kod, len(e.kayitlar), e.kayitlar[0]["http"]), ("YETKI_REDDI", 1, 403))
        b = self.baglan(degisen={"kimlik": None, "ucretli": False, "ucret": None, "kota": None, "defter": None})
        self.assertEqual(self.hata(b).kod, "YETKI_REDDI")  # anahtarsız 401, yeniden denenmez

    def test_anahtar_hicbir_ciktida_gorunmez(self):
        b = self.baglan()
        b.getir("satis-sahte", "aylik-satis")
        deger, _ = b.getir("satis-sahte", "yanki")  # servis anahtarı gövdede geri yansıtıyor
        self.assertIn(ANAHTAR, deger)               # iş verisine girdi, ama:
        metin = json.dumps({"kayit": b.kayitlar, "ozet": b.ozet()}, ensure_ascii=False)
        self.assertNotIn(ANAHTAR, metin)
        self.assertNotIn(hashlib.sha256(ANAHTAR.encode()).hexdigest(), metin)
        self.assertEqual(redact.find_leaks(metin, b.sirlar), [])
        self.assertEqual(repr(servis.oku_kimlik(b.cfg["servisler"]["satis-sahte"]["kimlik"])), "Sir(***)")
        e = self.hata(self.baglan(degisen={"kimlik": {"kaynak": "env", "ad": "DAR"}}, environ={"DAR": DAR_ANAHTAR}))
        self.assertNotIn(DAR_ANAHTAR, str(e) + repr(e) + json.dumps(e.kayitlar))


class EvdsBicimiTest(Temel):
    """EVDS parametreyi yolun içinde (`=` ve `&`) ve anahtarı önek olmadan `key` başlığında ister."""

    YOL = "/evds/series=TP.DK.USD.A.YTL&startDate=10-12-2026&endDate=10-12-2026&type=json"

    def evds(self, kimlik, environ):
        uclar = {"usd": {"yontem": "GET", "yol": self.YOL, "kapsam": "satis:oku", "tur": "json"}}
        return self.baglan(degisen={"uclar": uclar, "kimlik": kimlik}, environ=environ)

    def test_yolda_esittir_ve_ve_isareti_gecerli(self):
        cfg = self.cfg(uclar={"usd": {"yontem": "GET", "yol": self.YOL, "kapsam": "satis:oku", "tur": "json"}})
        self.assertEqual(dogrula_yapilandirma(cfg), [])
        for kotu in ("/evds/x?series=A", "/evds/x#a", "/evds/a%0d%0a", "/evds/a b", "/evds/../gizli", "evds/x=1"):
            cfg = self.cfg(uclar={"u": {"yontem": "GET", "yol": kotu, "kapsam": "satis:oku", "tur": "json"}})
            self.assertIn("YOL", kodlar(dogrula_yapilandirma(cfg)), kotu)

    def test_anahtar_key_basliginda_oneksiz_gider(self):
        spec = {"kaynak": "env", "ad": "EVDS_API_KEY", "baslik": "key"}
        deger, kayit = self.evds(spec, {"EVDS_API_KEY": ANAHTAR}).getir("satis-sahte", "usd")
        self.assertEqual(deger["items"][0], {"Tarih": "10-12-2026", "TP_DK_USD_A_YTL": "50.97760000"})
        self.assertEqual(self.servis.istekler[-1], (self.YOL, True, ["satis:oku"]))
        self.assertEqual(servis.kimlik_basligi(spec), ("key", None))
        self.assertEqual(servis.kimlik_basligi({"kaynak": "env", "ad": "A"}), ("Authorization", "Bearer"))
        self.assertNotIn(ANAHTAR, json.dumps(kayit))

    def test_bearer_ile_giden_anahtari_evds_reddeder(self):
        e = self.hata(self.evds({"kaynak": "env", "ad": "EVDS_API_KEY"}, {"EVDS_API_KEY": ANAHTAR}), "usd")
        self.assertEqual((e.kod, e.kayitlar[0]["http"]), ("YETKI_REDDI", 401))

    def test_baslik_ve_onek_denetimi(self):
        for b in ("Host", "content-length", "Cookie", "Proxy-Authorization", "x y", "key\r\nX: 1", "", 5):
            cfg = self.cfg(kimlik={"kaynak": "env", "ad": "A", "baslik": b})
            self.assertIn("KIMLIK_BASLIGI", kodlar(dogrula_yapilandirma(cfg)), b)
        for o in ("Bearer x", "", "1abc"):
            cfg = self.cfg(kimlik={"kaynak": "env", "ad": "A", "baslik": "Authorization", "onek": o})
            self.assertIn("KIMLIK_BASLIGI", kodlar(dogrula_yapilandirma(cfg)), o)
        for spec in ({"kaynak": "env", "ad": "A", "baslik": "key"},
                     {"kaynak": "env", "ad": "A", "baslik": "Authorization", "onek": "Token"},
                     {"kaynak": "dosya", "yol": "/guvenli/x", "baslik": "X-Api-Key", "onek": None}):
            self.assertEqual(dogrula_yapilandirma(self.cfg(kimlik=spec)), [], spec)

    def test_turkce_harfli_degisken_adi_reddedilir(self):
        # Ortamdaki `EVDS_APİ_KEY` (noktalı İ) ne ENV_RE'ye uyar ne de EVDS_API_KEY ile aynı addır.
        cfg = self.cfg(kimlik={"kaynak": "env", "ad": "EVDS_AP\u0130_KEY", "baslik": "key"})
        self.assertIn("KIMLIK", kodlar(dogrula_yapilandirma(cfg)))
        e = self.hata(self.evds({"kaynak": "env", "ad": "EVDS_API_KEY", "baslik": "key"},
                                {"EVDS_AP\u0130_KEY": ANAHTAR}), "usd")
        self.assertEqual((e.kod, self.servis.sayi()), ("KIMLIK_YOK", 0))  # istek ağa çıkmadı


class KotaTest(Temel):
    def test_zaman_asimi(self):
        self.servis.program = [("uyku", 1.5)] * 3
        b = self.baglan(degisen={"zaman_asimi_ms": 300})
        t0 = time.monotonic()
        e = self.hata(b)
        sure = time.monotonic() - t0
        self.assertEqual((e.kod, len(e.kayitlar)), ("ZAMAN_ASIMI", 3))
        self.assertLess(sure, 3 * 0.3 + 0.05 + 0.1 + 1.0)

    def test_429_retry_after_beklenir(self):
        self.servis.program = [("durum", 429, {"Retry-After": "1"})]
        b = self.baglan()
        t0 = time.monotonic()
        deger, kayit = b.getir("satis-sahte", "aylik-satis")
        self.assertGreaterEqual(time.monotonic() - t0, 0.95)
        self.assertEqual([k["kod"] for k in kayit], ["SERVIS_KISITLADI", "TAMAM"])
        self.assertEqual((kayit[0]["retry_after_ms"], kayit[0]["bekleme_ms"]), (1000, 1000))
        self.assertEqual(deger, FIXTURE.read_text(encoding="utf-8"))

    def test_429_http_tarihli_retry_after(self):
        when = email.utils.formatdate(time.time() + 1, usegmt=True)
        self.servis.program = [("durum", 429, {"Retry-After": when})]
        _, kayit = self.baglan().getir("satis-sahte", "aylik-satis")
        self.assertEqual([k["kod"] for k in kayit], ["SERVIS_KISITLADI", "TAMAM"])
        self.assertLessEqual(kayit[0]["retry_after_ms"], 2000)

    def test_429_tavani_asan_bekleme_yapilmaz(self):
        self.servis.program = [("durum", 429, {"Retry-After": "30"})]
        t0 = time.monotonic()
        e = self.hata(self.baglan())
        self.assertLess(time.monotonic() - t0, 1.0)
        self.assertEqual((e.kod, len(e.kayitlar)), ("SERVIS_KISITLADI", 1))
        self.assertTrue(e.kayitlar[0]["bekleme_tavani_asildi"])

    def test_github_tarzi_403_kota_siniri(self):
        reset = str(int(time.time()) + 1)
        self.servis.program = [("durum", 403, {"X-RateLimit-Remaining": "0", "X-RateLimit-Limit": "60",
                                               "X-RateLimit-Reset": reset})]
        _, kayit = self.baglan().getir("satis-sahte", "aylik-satis")
        self.assertEqual([k["kod"] for k in kayit], ["SERVIS_KISITLADI", "TAMAM"])
        self.assertEqual((kayit[0]["servis_kalan_kota"], kayit[0]["servis_kota_siniri"]), (0, 60))
        self.servis.program = [("durum", 403, {"X-RateLimit-Remaining": "0",
                                               "X-RateLimit-Reset": str(int(time.time()) + 3600)})]
        e = self.hata(self.baglan())
        self.assertEqual((e.kod, len(e.kayitlar)), ("SERVIS_KISITLADI", 1))  # tavanı aşan bekleme yok

    def test_evds_tarzi_sifir_sinirli_403_yetki_reddidir(self):
        # Gerçek EVDS anahtarsız istekte 403 ile Limit/Remaining/Reset hepsi 0 gönderir.
        self.servis.program = [("durum", 403, {"X-RateLimit-Limit": "0", "X-RateLimit-Remaining": "0",
                                               "X-RateLimit-Reset": "0"})]
        e = self.hata(self.baglan())
        self.assertEqual((e.kod, len(e.kayitlar), self.servis.sayi()), ("YETKI_REDDI", 1, 1))

    def test_kabul_basligi_gonderilir(self):
        uclar = {"aylik-satis": {"yontem": "GET", "yol": "/v1/satis.csv", "kapsam": "satis:oku", "tur": "metin",
                                 "kabul": "text/csv"}}
        self.baglan(degisen={"uclar": uclar}).getir("satis-sahte", "aylik-satis")
        self.baglan().getir("satis-sahte", "aylik-satis")
        self.assertEqual(self.servis.kabuller, ["text/csv", "*/*"])

    def test_5xx_sinirli_yeniden_deneme(self):
        self.servis.program = [("durum", 500, {})] * 5
        e = self.hata(self.baglan())
        self.assertEqual((e.kod, len(e.kayitlar)), ("SERVIS_HATASI", 3))
        self.assertEqual(self.servis.sayi(), 3)
        self.servis.program = [("durum", 503, {"Retry-After": "0"})]
        _, kayit = self.baglan().getir("satis-sahte", "aylik-satis")
        self.assertEqual([k["kod"] for k in kayit], ["SERVIS_HATASI", "TAMAM"])

    def test_yerel_kota_doldugunda_istek_gitmez_ve_kalicidir(self):
        saat = [1_800_000_000.0]
        kota = {"cagri": 2, "pencere_s": 60}
        b = self.baglan(degisen={"kota": kota}, clock=lambda: saat[0])
        b.getir("satis-sahte", "aylik-satis")
        b.getir("satis-sahte", "aylik-satis")
        e = self.hata(b)
        self.assertEqual(e.kod, "KOTA_DOLDU")
        self.assertFalse(e.kayitlar[-1]["gonderildi"])
        self.assertEqual(self.servis.sayi(), 2)
        b2 = self.baglan(degisen={"kota": kota}, clock=lambda: saat[0])  # yeni süreç gibi: defter kalıcı
        self.assertEqual(self.hata(b2).kod, "KOTA_DOLDU")
        self.assertEqual(b2.ozet()["satis-sahte"]["kota"], {"kullanilan": 2, "sinir": 2, "pencere_s": 60})
        saat[0] += 61
        b2.getir("satis-sahte", "aylik-satis")
        self.assertEqual(self.servis.sayi(), 3)
        self.assertEqual(os.stat(self.gizli / "defter.json").st_mode & 0o777, 0o600)

    def test_harcama_tavani_gonderilen_her_istegi_sayar(self):
        saat = [1_800_000_000.0]
        ucret = {"birim": "0.40", "para_birimi": "USD", "tavan": "1.00", "donem": "gun"}
        b = self.baglan(degisen={"ucret": ucret}, clock=lambda: saat[0])
        self.servis.program = [("durum", 429, {"Retry-After": "0"})]
        _, kayit = b.getir("satis-sahte", "aylik-satis")    # 2 istek gönderildi: 0.80
        self.assertEqual(len(kayit), 2)
        e = self.hata(b)
        self.assertEqual(e.kod, "HARCAMA_TAVANI")
        self.assertEqual(self.servis.sayi(), 2)
        h = b.ozet()["satis-sahte"]["harcama"]
        self.assertEqual((h["harcanan"], h["tavan"], h["donem"]), ("0.80", "1.00", "gun"))
        saat[0] += 86400                                     # ertesi gün dönem sıfırlanır
        b.getir("satis-sahte", "aylik-satis")
        self.assertEqual(b.ozet()["satis-sahte"]["harcama"]["harcanan"], "0.40")

    def test_kosu_donemli_tavan(self):
        ucret = {"birim": "0.50", "para_birimi": "EUR", "tavan": "0.50", "donem": "kosu"}
        b = self.baglan(degisen={"ucret": ucret})
        b.getir("satis-sahte", "aylik-satis")
        self.assertEqual(self.hata(b).kod, "HARCAMA_TAVANI")
        self.assertEqual(self.servis.sayi(), 1)

    def test_eszamanli_cagrilar_kotayi_asamaz(self):
        kota = {"cagri": 5, "pencere_s": 600}
        sonuc, kilit = [], threading.Lock()

        def is_parcasi():
            b = self.baglan(degisen={"kota": kota})
            for _ in range(3):
                try:
                    b.getir("satis-sahte", "aylik-satis")
                    kod = "TAMAM"
                except ServisHatasi as exc:
                    kod = exc.kod
                with kilit:
                    sonuc.append(kod)

        ts = [threading.Thread(target=is_parcasi) for _ in range(4)]
        for t in ts:
            t.start()
        for t in ts:
            t.join()
        self.assertEqual((sonuc.count("TAMAM"), sonuc.count("KOTA_DOLDU")), (5, 7))
        self.assertEqual(self.servis.sayi(), 5)


class SinirTest(Temel):
    def test_iptal_retry_after_beklemesinde(self):
        self.servis.program = [("durum", 429, {"Retry-After": "2"})]
        cancel = threading.Event()
        threading.Timer(0.3, cancel.set).start()
        t0 = time.monotonic()
        e = self.hata(self.baglan(), cancel=cancel)
        self.assertLess(time.monotonic() - t0, 1.0)
        self.assertEqual(e.kod, "IPTAL")
        self.assertEqual(self.servis.sayi(), 1)

    def test_iptal_istek_surerken(self):
        self.servis.program = [("uyku", 3)]
        cancel = threading.Event()
        threading.Timer(0.3, cancel.set).start()
        t0 = time.monotonic()
        e = self.hata(self.baglan(degisen={"zaman_asimi_ms": 8000}), cancel=cancel)
        self.assertLess(time.monotonic() - t0, 1.5)
        self.assertEqual((e.kod, len(e.kayitlar)), ("IPTAL", 1))

    def test_yonlendirme_izlenmez(self):
        hedef = f"http://127.0.0.2:{self.servis.port}/v1/satis.csv"
        self.servis.program = [("durum", 302, {"Location": hedef})]
        e = self.hata(self.baglan())
        self.assertEqual((e.kod, len(e.kayitlar)), ("YONLENDIRME_REDDI", 1))
        self.assertEqual(self.servis.sayi(), 1)

    def test_yanit_boyut_siniri(self):
        self.servis.program = [("buyuk", 70000)]
        self.assertEqual(self.hata(self.baglan()).kod, "YANIT_BUYUK")
        self.servis.program = [("parcali", 70000)]  # Content-Length yok
        self.assertEqual(self.hata(self.baglan()).kod, "YANIT_BUYUK")

    def test_bozuk_yanit(self):
        self.servis.program = [("bozuk",)]
        self.assertEqual(self.hata(self.baglan()).kod, "YANIT_BOZUK")

    def test_kapali_port_baglanti_hatasi(self):
        import socket
        s = socket.socket()
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
        s.close()
        b = self.baglan(degisen={"taban": f"http://127.0.0.1:{port}"})
        e = self.hata(b)
        self.assertEqual((e.kod, len(e.kayitlar)), ("BAGLANTI_HATASI", 3))


class ZincirTest(Temel):
    def calistir(self, out, *ek, plan=PLAN):
        cfg_path = self.gizli / "servisler.json"
        cfg_path.write_text(json.dumps(self.cfg()), encoding="utf-8")
        argv = [str(plan), "--out", str(out), "--worker-python", WORKER_PYTHON, "--servisler", str(cfg_path)]
        argv += [str(a) for a in ek]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = execute.main(argv)
        log = json.loads((Path(out) / "run-log.json").read_text(encoding="utf-8"))
        return code, log

    def tum_dosyalar(self, out):
        return b"".join(p.read_bytes() for p in Path(out).rglob("*") if p.is_file())

    def test_servisten_gelen_csv_ile_zincir(self):
        out = self.gizli / "kosu"
        code, log = self.calistir(out, "--servis-girdisi", "csv_text=satis-sahte/aylik-satis")
        self.assertEqual((code, log["status"], log["worker_starts"]), (0, "completed", 3))
        xlsx = (out / "aylik-satis.xlsx").read_bytes()
        self.assertEqual(hashlib.sha256(xlsx).hexdigest(), XLSX_F6)  # dosyadan verilen koşuyla aynı
        sv = log["service"]
        self.assertEqual(sv["girdiler"], [{"girdi": "csv_text", "servis": "satis-sahte", "uc": "aylik-satis"}])
        self.assertEqual([c["kod"] for c in sv["cagrilar"]], ["TAMAM"])
        self.assertEqual(sv["cagrilar"][0]["yanit_sha256"], hashlib.sha256(FIXTURE.read_bytes()).hexdigest())
        self.assertEqual(sv["durum"]["satis-sahte"]["harcama"]["harcanan"], "0.01")
        hepsi = self.tum_dosyalar(out)
        self.assertNotIn(ANAHTAR.encode(), hepsi)
        self.assertNotIn(hashlib.sha256(ANAHTAR.encode()).hexdigest().encode(), hepsi)
        self.assertEqual(redact.find_leaks((out / "run-log.json").read_text(encoding="utf-8"), [ANAHTAR]), [])

    def test_servis_hatasinda_adim_calismaz(self):
        self.servis.program = [("durum", 403, {})]
        out = self.gizli / "kosu-hata"
        code, log = self.calistir(out, "--servis-girdisi", "csv_text=satis-sahte/aylik-satis")
        self.assertEqual((code, log["status"], log["worker_starts"]), (1, "service_failed", 0))
        self.assertEqual(log["failure"]["error_class"], "servis")
        self.assertEqual(log["failure"]["error_code"], "YETKI_REDDI")
        self.assertEqual(log["not_run"], ["oku", "topla", "yaz"])
        self.assertFalse((out / "aylik-satis.xlsx").exists())
        self.assertNotIn(ANAHTAR.encode(), self.tum_dosyalar(out))

    def test_bozuk_planda_servise_istek_gitmez(self):
        bozuk = CHAIN / "plans" / "bozuk"
        plan = sorted(bozuk.glob("*.plan.json"))[0]
        out = self.gizli / "kosu-bozuk"
        code, log = self.calistir(out, "--servis-girdisi", "csv_text=satis-sahte/aylik-satis", plan=plan)
        self.assertEqual(log["status"], "rejected")
        self.assertEqual(self.servis.sayi(), 0)

    def test_gizli_girdinin_yanit_ozeti_yazilmaz(self):
        plan = json.loads(PLAN.read_text(encoding="utf-8"))
        plan = copy.deepcopy(plan)
        plan["inputs"]["csv_text"]["sensitive"] = True
        yol = self.gizli / "gizli.plan.json"
        yol.write_text(json.dumps(plan, ensure_ascii=False), encoding="utf-8")
        out = self.gizli / "kosu-gizli"
        code, log = self.calistir(out, "--servis-girdisi", "csv_text=satis-sahte/aylik-satis", plan=yol)
        self.assertEqual(log["status"], "completed")
        self.assertNotIn("yanit_sha256", log["service"]["cagrilar"][0])
        self.assertNotIn(hashlib.sha256(FIXTURE.read_bytes()).hexdigest(),
                         (out / "run-log.json").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=1)
