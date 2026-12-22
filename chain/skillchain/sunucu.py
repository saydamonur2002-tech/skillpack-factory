"""Beceri Fabrikası sunucusu (F8, PAT-42): izin verilen işleri HTTP üzerinden başlatır ve sonucunu verir.

Yalnız Python standart kütüphanesi. Sunucu yalnız geri döngü adresinde (127.0.0.1 / ::1) dinler;
başka adres verilirse başlamaz. İnternete açmak bu prototipin kapsamında değildir.

Uçlar (hepsi JSON; `/v1/saglik` dışındakiler `Authorization: Bearer <anahtar>` ister):

    GET  /v1/saglik                 hazır mı, yalıtım ölçümü geçti mi (kimlik istemez, veri vermez)
    GET  /v1/kimlik                 anahtarın kimliği ve kapsamları                (herhangi kapsam)
    GET  /v1/isler                  izin verilen işler ve girdi şemaları           (kosu:oku)
    POST /v1/kosular                {"is": "...", "girdiler": {...}} -> 202        (kosu:baslat)
    GET  /v1/kosular/<id>           durum ve adım özeti                            (kosu:oku, sahibi)
    GET  /v1/kosular/<id>/sonuc     çıktı dosyaları (base64 + SHA-256)             (kosu:oku, sahibi)
    POST /v1/kosular/<id>/iptal     koşuyu iptal eder                              (kosu:baslat, sahibi)

Kimlikler: `anahtar-ekle` komutu rastgele 256 bitlik anahtar üretir, yalnız bir kez yazar; dosyada
anahtarın SHA-256 özeti, kimlik adı ve kapsamları durur. Karşılaştırma sabit sürelidir.

Kabul kapısı (PAT-18): sunucu açılırken ve her paket hazırlığında kafes yalıtımı ölçülür. Ölçüm
geçmezse koşu isteği 503 `YALITIM_YOK` ile reddedilir; hiçbir paket kodu çalıştırılmaz.

Yalnız sunucu yapılandırmasındaki işler (plan dosyası + SHA-256) çalışır; istek plan, paket,
yol, komut veya yorumlayıcı seçemez. İstek gövdesi en çok 256 KiB, katı JSON (yinelenen anahtar
yok) ve aşağıdaki şemaya uymalıdır; girdiler planın bildirdiği şemalarla ayrıca denetlenir.
Erişim kaydı yalnız yöntem, yol kalıbı, durum kodu ve kimlik adını yazar; gövde ve anahtar yazılmaz.
"""

import argparse
import base64
import hashlib
import hmac
import ipaddress
import json
import os
import queue
import re
import secrets
import shutil
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from . import dil_kopru
from .execute import run_plan
from .runner import DEFAULT_CATALOG, Catalog, Environment, Runner, RunnerError
from .sozlesme import Dogrulayici, json_coz
from .validate import load_plan, validate_plan

SURUM = "skillpack-sunucu/0.1"
GOVDE_SINIRI = 256 * 1024
SONUC_SINIRI = 8 * 1024 * 1024
KAPSAMLAR = ("kosu:baslat", "kosu:oku")
KOSU_ID_RE = re.compile(r"^k-[0-9a-f]{32}$")
AD_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}$")
DRAFT = "https://json-schema.org/draft/2020-12/schema"

ISTEK_SEMASI = {
    "$schema": DRAFT, "type": "object", "additionalProperties": False, "required": ["is", "girdiler"],
    "properties": {
        "is": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]{0,62}$"},
        "girdiler": {"type": "object"},
    },
}
HATA_METNI = {
    "YETKISIZ": "Geçerli bir erişim anahtarı gerekli.",
    "YASAK": "Bu anahtarın bu işlem için yetkisi yok.",
    "BULUNAMADI": "Kaynak bulunamadı.",
    "GECERSIZ_ISTEK": "İstek gövdesi geçerli JSON değil veya istek şemasına uymuyor.",
    "DESTEKLENMEYEN_TUR": "İçerik türü application/json olmalı.",
    "UZUNLUK_GEREKLI": "Content-Length başlığı gerekli.",
    "COK_BUYUK": "İstek gövdesi boyut sınırını aştı.",
    "GECERSIZ_GIRDI": "Girdiler işin bildirdiği şemaya uymuyor.",
    "BILINMEYEN_IS": "Bu iş sunucuda izinli değil.",
    "KUYRUK_DOLU": "Kuyruk dolu; daha sonra yeniden deneyin.",
    "YALITIM_YOK": "Yalıtım sağlanamadı; dış kaynak kod çalıştırma ertelendi.",
    "HAZIR_DEGIL": "Koşu henüz bitmedi.",
    "SONUC_YOK": "Koşu başarıyla bitmedi; sonuç yok.",
    "YONTEM_YOK": "Bu uç bu yöntemi desteklemiyor.",
}
HTTP_KODU = {"YETKISIZ": 401, "YASAK": 403, "BULUNAMADI": 404, "GECERSIZ_ISTEK": 400, "DESTEKLENMEYEN_TUR": 415,
             "UZUNLUK_GEREKLI": 411, "COK_BUYUK": 413, "GECERSIZ_GIRDI": 422, "BILINMEYEN_IS": 422,
             "KUYRUK_DOLU": 429, "YALITIM_YOK": 503, "HAZIR_DEGIL": 409, "SONUC_YOK": 409, "YONTEM_YOK": 405}
DIL_ISTEK_SEMASI = {
    "$schema": DRAFT, "type": "object", "additionalProperties": False, "required": ["mesaj"],
    "properties": {"mesaj": {"type": "string", "minLength": 1, "maxLength": 2000}},
}
BITMIS = {"tamamlandi", "basarisiz", "iptal"}


class ApiHatasi(Exception):
    def __init__(self, kod):
        super().__init__(kod)
        self.kod = kod


# ---------------------------------------------------------------- kimlikler
def _ozet(anahtar):
    return hashlib.sha256(anahtar.encode("utf-8")).hexdigest()


def anahtar_ekle(dosya, ad, kapsamlar):
    """Yeni anahtar üretir; düz anahtarı döner (yalnız bir kez gösterilir), dosyaya özeti yazılır."""
    if not AD_RE.match(ad):
        raise ValueError("ad")
    if not kapsamlar or any(k not in KAPSAMLAR for k in kapsamlar):
        raise ValueError("kapsam")
    dosya = Path(dosya)
    kayitlar = json.loads(dosya.read_text(encoding="utf-8")) if dosya.exists() else {"kimlikler": []}
    if any(k["ad"] == ad for k in kayitlar["kimlikler"]):
        raise ValueError("ad-var")
    anahtar = "spk_" + secrets.token_urlsafe(32)
    kayitlar["kimlikler"].append({"ad": ad, "anahtar_sha256": _ozet(anahtar), "kapsamlar": sorted(set(kapsamlar))})
    gecici = dosya.with_suffix(".tmp")
    fd = os.open(gecici, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as h:
        json.dump(kayitlar, h, ensure_ascii=False, indent=2)
    os.replace(gecici, dosya)
    os.chmod(dosya, 0o600)
    return anahtar


class Kimlikler:
    def __init__(self, dosya):
        veri = json.loads(Path(dosya).read_text(encoding="utf-8"))
        self._liste = []
        for k in veri["kimlikler"]:
            if not AD_RE.match(k["ad"]) or not re.fullmatch(r"[0-9a-f]{64}", k["anahtar_sha256"]):
                raise ValueError("kimlik dosyası bozuk")
            if any(s not in KAPSAMLAR for s in k["kapsamlar"]):
                raise ValueError("kimlik dosyası bozuk")
            self._liste.append(k)

    def dogrula(self, baslik):
        """Authorization başlığından kimliği bulur; yoksa None. Bütün kayıtlar sabit sürede taranır."""
        if not baslik or not baslik.startswith("Bearer ") or len(baslik) > 200:
            return None
        sunulan = _ozet(baslik[len("Bearer "):].strip()).encode()
        bulunan = None
        for k in self._liste:
            if hmac.compare_digest(sunulan, k["anahtar_sha256"].encode()):
                bulunan = k
        return bulunan


# ---------------------------------------------------------------- işler ve koşular
class Is:
    """Yapılandırmadaki izinli iş: plan dosyası SHA-256 ile sabitlenir ve açılışta doğrulanır."""

    def __init__(self, kimlik, plan_yolu, plan_sha256, katalog):
        veri = Path(plan_yolu).read_bytes()
        if hashlib.sha256(veri).hexdigest() != plan_sha256:
            raise ValueError(f"plan özeti uyuşmuyor: {kimlik}")
        self.kimlik = kimlik
        self.plan_bytes = veri
        self.plan = load_plan(plan_yolu)
        sorunlar = validate_plan(self.plan, katalog)
        if sorunlar:
            raise ValueError(f"plan doğrulanamadı: {kimlik}")
        girdiler = self.plan.get("inputs", {})
        self.girdi_semasi = {
            "$schema": DRAFT, "type": "object", "additionalProperties": False, "required": sorted(girdiler),
            "properties": {ad: tanim["schema"] for ad, tanim in girdiler.items()},
        }
        self.aciklama = self.plan.get("description", "")


class Kosu:
    def __init__(self, kimlik, is_, sahip, girdiler):
        self.kimlik = kimlik
        self.is_ = is_
        self.sahip = sahip
        self.girdiler = girdiler
        self.durum = "kuyrukta"
        self.olusturma = time.time()
        self.iptal = threading.Event()
        self.log = None
        self.cikti_dizini = None

    def ozet(self):
        govde = {"kosu_id": self.kimlik, "is": self.is_.kimlik, "durum": self.durum}
        if self.log is not None:
            govde["run_id"] = self.log.get("run_id")
            govde["kayit_durumu"] = self.log.get("status")
            govde["adimlar"] = [{"id": a.get("step"), "durum": a.get("status"), "deneme": a.get("attempts")}
                                for a in self.log.get("report", {}).get("steps", [])]
            hata = self.log.get("failure")
            if hata:
                govde["hata"] = {ad: hata.get(k) for ad, k in (("sinif", "error_class"), ("kod", "error_code"),
                                                               ("neden", "cause"), ("yer", "where"),
                                                               ("yonlendirme", "guidance")) if hata.get(k)}
        return govde


class Sunucu:
    def __init__(self, kimlikler, isler, veri_dizini, worker_python, *, katalog=None, isci_sayisi=2,
                 kuyruk=8, kisi_basi=4):
        self.kimlikler = kimlikler
        self.isler = isler
        self.veri = Path(veri_dizini)
        self.veri.mkdir(parents=True, exist_ok=True)
        os.chmod(self.veri, 0o700)
        self.worker_python = worker_python
        self.katalog = katalog or Catalog(DEFAULT_CATALOG)
        self.kosular = {}
        self.kilit = threading.Lock()
        self.kuyruk = queue.Queue(maxsize=kuyruk)
        self.kisi_basi = kisi_basi
        self.yalitim = None
        self.dil_katmani, self.dil_python = None, ""
        self.olc()
        self.iscilar = [threading.Thread(target=self._isci, daemon=True) for _ in range(isci_sayisi)]
        for t in self.iscilar:
            t.start()

    def olc(self):
        """Kafes yalıtımını ölçer; sonucu sakla (kabul kapısı)."""
        ortam = Environment(self.worker_python)
        try:
            ortam.check_isolation()
            self.yalitim = {"gecti": True, "denetimler": len(ortam.last_isolation)}
        except RunnerError:
            self.yalitim = {"gecti": False, "basarisiz": sorted(k for k, v in ortam.last_isolation.items() if not v)}
        return self.yalitim

    def baslat(self, sahip, is_kimligi, girdiler):
        if not self.yalitim or not self.yalitim["gecti"]:
            raise ApiHatasi("YALITIM_YOK")
        is_ = self.isler.get(is_kimligi)
        if is_ is None:
            raise ApiHatasi("BILINMEYEN_IS")
        if not Dogrulayici(is_.girdi_semasi).is_valid(girdiler):
            raise ApiHatasi("GECERSIZ_GIRDI")
        kosu = Kosu("k-" + secrets.token_hex(16), is_, sahip, girdiler)
        with self.kilit:
            aktif = sum(1 for k in self.kosular.values() if k.sahip == sahip and k.durum not in BITMIS)
            if aktif >= self.kisi_basi:
                raise ApiHatasi("KUYRUK_DOLU")
            try:
                self.kuyruk.put_nowait(kosu)
            except queue.Full:
                raise ApiHatasi("KUYRUK_DOLU")
            self.kosular[kosu.kimlik] = kosu
        return kosu

    def dil_vektoru(self, sahip, mesaj, sure=60):
        """dil-katmani işini (genel LLM katmanı + dört yuva) koşturur, bitince adım çıktılarını döner; olmazsa None."""
        kosu = self.baslat(sahip, "dil-katmani", {"dil": "tr", "ileti": mesaj})
        son = time.monotonic() + sure
        while kosu.durum not in BITMIS and time.monotonic() < son:
            time.sleep(0.05)
        if kosu.durum != "tamamlandi":
            return None
        return {k["name"]: json.loads((kosu.cikti_dizini / k["file"]).read_text(encoding="utf-8"))
                for k in kosu.log["outputs"]}

    def bul(self, sahip, kosu_id):
        # Başka kimliğin koşusu "yok" sayılır (varlığı da sızmasın).
        if not KOSU_ID_RE.match(kosu_id):
            raise ApiHatasi("BULUNAMADI")
        with self.kilit:
            kosu = self.kosular.get(kosu_id)
        if kosu is None or kosu.sahip != sahip:
            raise ApiHatasi("BULUNAMADI")
        return kosu

    def _isci(self):
        while True:
            kosu = self.kuyruk.get()
            try:
                self._calistir(kosu)
            finally:
                self.kuyruk.task_done()

    def _calistir(self, kosu):
        if kosu.iptal.is_set():
            kosu.durum = "iptal"
            return
        kosu.durum = "calisiyor"
        kosu.cikti_dizini = Path(tempfile.mkdtemp(prefix=kosu.kimlik + "-", dir=self.veri))
        try:
            runner = Runner(self.katalog, Environment(self.worker_python))
        except RunnerError:
            kosu.durum = "basarisiz"
            return
        try:
            log = run_plan(kosu.is_.plan, kosu.is_.plan_bytes, kosu.girdiler, runner, kosu.cikti_dizini,
                           cancel=kosu.iptal)
        finally:
            runner.close()
        kosu.girdiler = None  # iş verisi bellekte tutulmaz
        kosu.log = log
        (kosu.cikti_dizini / "run-log.json").write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n",
                                                         encoding="utf-8", newline="\n")
        kosu.durum = {"completed": "tamamlandi", "cancelled": "iptal"}.get(log["status"], "basarisiz")

    def sonuc(self, kosu):
        if kosu.durum not in BITMIS:
            raise ApiHatasi("HAZIR_DEGIL")
        if kosu.durum != "tamamlandi":
            raise ApiHatasi("SONUC_YOK")
        ciktilar, toplam = {}, 0
        for kayit in kosu.log["outputs"]:
            veri = (kosu.cikti_dizini / kayit["file"]).read_bytes()
            toplam += len(veri)
            if toplam > SONUC_SINIRI:
                raise ApiHatasi("COK_BUYUK")
            ciktilar[kayit["name"]] = {"dosya": kayit["file"], "boyut": len(veri),
                                       "sha256": hashlib.sha256(veri).hexdigest(),
                                       "icerik_base64": base64.b64encode(veri).decode("ascii")}
        return {"kosu_id": kosu.kimlik, "run_id": kosu.log["run_id"], "ciktilar": ciktilar}

    def bekle(self):
        self.kuyruk.join()


# ---------------------------------------------------------------- HTTP katmanı
class Isleyici(BaseHTTPRequestHandler):
    server_version = SURUM
    sys_version = ""
    protocol_version = "HTTP/1.1"
    timeout = 10  # yavaş istemci (slowloris) koruması

    @property
    def uyg(self):
        return self.server.uygulama

    def log_message(self, fmt, *args):  # varsayılan erişim kaydı yolu ve istemci adresini yazar; kapatıldı
        pass

    def _kaydet(self, kod):
        kalip = re.sub(r"k-[0-9a-f]{32}", "<id>", self.path.split("?")[0])[:80]
        kimlik = getattr(self, "_kimlik", None)
        self.server.erisim_kaydi.append({"yontem": self.command, "yol": kalip, "kod": kod,
                                         "kimlik": kimlik["ad"] if kimlik else None})

    def _gonder(self, kod, govde, ek_baslik=None):
        veri = json.dumps(govde, ensure_ascii=False, sort_keys=True).encode("utf-8") + b"\n"
        self.send_response(kod)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(veri)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        for ad, deger in (ek_baslik or {}).items():
            self.send_header(ad, deger)
        self.end_headers()
        self.wfile.write(veri)
        self._kaydet(kod)

    def _hata(self, kod):
        ek = {"WWW-Authenticate": 'Bearer realm="skillpack"'} if kod == "YETKISIZ" else None
        if kod == "YONTEM_YOK":
            ek = {"Allow": "GET, POST"}
        self.close_connection = True
        self._gonder(HTTP_KODU[kod], {"hata": {"kod": kod, "mesaj": HATA_METNI[kod]}}, ek)

    def _kimlik_ve_kapsam(self, kapsam=None):
        self._kimlik = self.uyg.kimlikler.dogrula(self.headers.get("Authorization"))
        if self._kimlik is None:
            raise ApiHatasi("YETKISIZ")
        if kapsam and kapsam not in self._kimlik["kapsamlar"]:
            raise ApiHatasi("YASAK")
        return self._kimlik

    def _govde(self, sema=ISTEK_SEMASI):
        if self.headers.get("Transfer-Encoding"):
            raise ApiHatasi("UZUNLUK_GEREKLI")
        uzunluk = self.headers.get("Content-Length")
        if uzunluk is None or not uzunluk.isdigit():
            raise ApiHatasi("UZUNLUK_GEREKLI")
        if int(uzunluk) > GOVDE_SINIRI:
            raise ApiHatasi("COK_BUYUK")
        tur = (self.headers.get("Content-Type") or "").split(";")[0].strip().lower()
        if tur != "application/json":
            raise ApiHatasi("DESTEKLENMEYEN_TUR")
        ham = self.rfile.read(int(uzunluk))
        try:
            if ham.startswith(b"\xef\xbb\xbf"):
                raise ValueError("bom")
            istek = json_coz(ham.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            raise ApiHatasi("GECERSIZ_ISTEK")
        if not Dogrulayici(sema).is_valid(istek):
            raise ApiHatasi("GECERSIZ_ISTEK")
        return istek

    def _yonlendir(self, yontem):
        yol = self.path.split("?")[0]
        parca = [p for p in yol.split("/") if p]
        if parca[:1] != ["v1"]:
            raise ApiHatasi("BULUNAMADI")
        parca = parca[1:]
        if parca == ["saglik"] and yontem == "GET":
            y = self.uyg.yalitim or {}
            return 200, {"durum": "hazir" if y.get("gecti") else "yalitim_yok", "surum": SURUM,
                         "yalitim_gecti": bool(y.get("gecti"))}
        if parca == ["kimlik"] and yontem == "GET":
            k = self._kimlik_ve_kapsam()
            return 200, {"kimlik": k["ad"], "kapsamlar": k["kapsamlar"]}
        if parca == ["isler"] and yontem == "GET":
            self._kimlik_ve_kapsam("kosu:oku")
            return 200, {"isler": [{"is": i.kimlik, "aciklama": i.aciklama, "girdi_semasi": i.girdi_semasi}
                                   for i in sorted(self.uyg.isler.values(), key=lambda x: x.kimlik)]}
        if parca == ["kosular"] and yontem == "POST":
            k = self._kimlik_ve_kapsam("kosu:baslat")
            istek = self._govde()
            kosu = self.uyg.baslat(k["ad"], istek["is"], istek["girdiler"])
            return 202, kosu.ozet()
        if parca == ["dil"] and yontem == "POST" and self.uyg.dil_katmani:
            # Mesaj dil katmanına gider; zinciri o seçer. Cevabı divkit-cevap işi şablona yerleştirir.
            k = self._kimlik_ve_kapsam("kosu:baslat")
            istek = self._govde(DIL_ISTEK_SEMASI)
            # Akış (usta 20 Ara): dil -> genel LLM katmanı ve dört yuva (dil-katmani işi) -> arayüz -> kullanıcı.
            vektor = self.uyg.dil_vektoru(k["ad"], istek["mesaj"]) if "dil-katmani" in self.uyg.isler else None
            metin = vektor["genel"]["text"] if vektor and "genel" in vektor else istek["mesaj"]
            kayit = {"durum": "eslestirme", "paket": None, "deger": None}  # ayrı karar sorusu yok
            # Arayüz eşleştiriciye dört yuvanın vektörünü sorar (etiketler dil-aktarma.json "eslestirme").
            esles = dil_kopru.yuvalar(self.uyg.dil_katmani, metin, self.uyg.dil_python)
            girdi = dil_kopru.aktar(kayit, vektor or {}, esles=esles) if vektor is not None or esles \
                else dil_kopru.divkit_girdileri(kayit)
            kosu = self.uyg.baslat(k["ad"], "divkit-cevap", girdi)
            return 202, dict(kosu.ozet(), dil={k2: kayit[k2] for k2 in ("durum", "paket", "deger")},
                             vektor=vektor, eslestirici={e: {k2: v[k2] for k2 in ("durum", "paket", "deger")}
                                                         for e, v in esles.items()})
        if len(parca) >= 2 and parca[0] == "kosular":
            if len(parca) == 2 and yontem == "GET":
                k = self._kimlik_ve_kapsam("kosu:oku")
                return 200, self.uyg.bul(k["ad"], parca[1]).ozet()
            if len(parca) == 3 and parca[2] == "sonuc" and yontem == "GET":
                k = self._kimlik_ve_kapsam("kosu:oku")
                return 200, self.uyg.sonuc(self.uyg.bul(k["ad"], parca[1]))
            if len(parca) == 3 and parca[2] == "iptal" and yontem == "POST":
                k = self._kimlik_ve_kapsam("kosu:baslat")
                kosu = self.uyg.bul(k["ad"], parca[1])
                kosu.iptal.set()
                return 202, kosu.ozet()
        known = parca in (["saglik"], ["kimlik"], ["isler"], ["kosular"])
        raise ApiHatasi("YONTEM_YOK" if known else "BULUNAMADI")

    def _isle(self, yontem):
        self._kimlik = None
        try:
            kod, govde = self._yonlendir(yontem)
            self._gonder(kod, govde)
        except ApiHatasi as exc:
            self._hata(exc.kod)

    def do_GET(self):
        self._isle("GET")

    def do_POST(self):
        self._isle("POST")

    def _desteklenmez(self):
        self._hata("YONTEM_YOK")

    do_PUT = do_DELETE = do_PATCH = do_HEAD = do_OPTIONS = _desteklenmez


class HttpSunucu(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, adres, uygulama):
        host = adres[0]
        if not ipaddress.ip_address(host).is_loopback:
            raise ValueError("Sunucu yalnız geri döngü adresinde dinler (127.0.0.1 veya ::1).")
        if ":" in host:
            self.address_family = __import__("socket").AF_INET6
        super().__init__(adres, Isleyici)
        self.uygulama = uygulama
        self.erisim_kaydi = []


def yapilandirma_yukle(dosya, katalog):
    veri = json.loads(Path(dosya).read_text(encoding="utf-8"))
    kok = Path(dosya).resolve().parent
    isler = {}
    for kayit in veri["isler"]:
        if not AD_RE.match(kayit["is"]):
            raise ValueError("iş kimliği")
        isler[kayit["is"]] = Is(kayit["is"], kok / kayit["plan"], kayit["plan_sha256"], katalog)
    return isler


def main(argv=None):
    ap = argparse.ArgumentParser(prog="skillchain.sunucu")
    alt = ap.add_subparsers(dest="komut", required=True)
    a = alt.add_parser("anahtar-ekle", help="Yeni erişim anahtarı üretir ve bir kez yazar")
    a.add_argument("--kimlikler", required=True)
    a.add_argument("--ad", required=True)
    a.add_argument("--kapsam", action="append", choices=KAPSAMLAR, required=True)
    s = alt.add_parser("calistir", help="Sunucuyu başlatır")
    s.add_argument("--kimlikler", required=True)
    s.add_argument("--isler", required=True)
    s.add_argument("--veri", required=True)
    s.add_argument("--adres", default="127.0.0.1")
    s.add_argument("--port", type=int, default=8765)
    s.add_argument("--worker-python", default=sys.executable)
    s.add_argument("--dil-katmani", help="dil kataloğu (arşivler + dizin.json, ör. chain/dil/katalog); verilirse POST /v1/dil açılır")
    s.add_argument("--dil-python", help="dil paketlerinin işçi yorumlayıcısı (verilmezse --worker-python)")
    args = ap.parse_args(argv)
    if args.komut == "anahtar-ekle":
        print(anahtar_ekle(args.kimlikler, args.ad, args.kapsam))
        return 0
    katalog = Catalog(DEFAULT_CATALOG)
    uyg = Sunucu(Kimlikler(args.kimlikler), yapilandirma_yukle(args.isler, katalog), args.veri,
                 args.worker_python, katalog=katalog)
    uyg.dil_katmani, uyg.dil_python = args.dil_katmani, args.dil_python or args.worker_python
    httpd = HttpSunucu((args.adres, args.port), uyg)
    print(json.dumps({"dinliyor": f"{args.adres}:{httpd.server_address[1]}", "yalitim": uyg.yalitim},
                     ensure_ascii=False), flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
