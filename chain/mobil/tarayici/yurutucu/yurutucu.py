"""Yürütücü (tarifname: yürütücü 50; yöntem adımları S1-S9).

Bir örnek için: eşleştiriciden aday zincirleri alır, doğrulayıcının sıra çağrısıyla deneme sırasını alır, sıradaki
zinciri adım adım çalıştırır, doğrulayıcının zincir çağrısıyla sonucu doğrulatır; ilk geçen zincirin sonucu
çıktıdır, hiçbiri geçmezse sonuç yoktur ("bilmiyorum"). Küme hafızalarını doğrulayıcının döndürdüğü haliyle yazar.

Bütün paket çağrıları (eşleştirici, doğrulayıcı ve zincirin her adımı) beceri çalıştırıcısından (skillchain.runner,
tarifname 210, adımlar R1-R5) geçer: ad + sürüm + arşiv özetiyle katalogdan bulunur, girdi şemayla doğrulanır,
yalıtılmış tek işçi süreçte çalışır, yanıt şemayla doğrulanır. Yürütücü paket kodu yüklemez, dil kararı vermez,
tahmin yapmaz; paketler arasında yalnız JSON taşır. Doğrulayıcının çıktısı hiçbir paketin girdisine verilmez.

bag/bagla.sh'ın (kabuk + jq) aynı akışıdır; fark, paketlerin doğrudan değil çalıştırıcıyla çağrılmasıdır.

Kullanım: python3 -B yurutucu.py <katalog> <bag klasörü> <hafıza klasörü>      stdin: {"mesaj": "..."}
  mesaj "{" ile başlıyorsa örneğin kendisidir: {"kume", "sorgu", "ornek": {"girdi", "vektor"}}
  mesaj bag/ornekler altındaki bir örneğin adıysa ("kok-bulma") o örnek alınır; "ornekler" adları listeler
  başka her mesaj: sohbet turu; bag/sohbet-plani.json yürütülür (sohbet.py), cevap planın kurduğu tümcedir
Çıktı (stdout): {"metin": okunacak cevap ya da özet, "ornekler": [her örneğin izi]}
"""

import copy
import threading
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

from skillchain import runner as calistirici

# Depodaki doğrulayıcının sürümü "6.2.2-b"dir. Çalıştırıcı yalnız üç sayılı sürüm kabul eder (Standart v3.0.0) ve
# bu sürümü RUNNER_USAGE ile reddeder. Paket değiştirilmedi; yalnız bu yürütücüde, SemVer'in ön sürüm ekine
# ("-b") izin verilir. Ad + sürüm + arşiv özeti tam eşleşmesi ve öteki bütün denetimler aynen işler.
calistirici.SEMVER_RE = re.compile(
    r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(-[0-9A-Za-z-]+(\.[0-9A-Za-z-]+)*)?$")

ESLESTIRICI = "skillpack-eslestirici"
DOGRULAYICI = "skillpack-zincir-dogrulayici"


def jcs_ozet(deger):
    return hashlib.sha256(json.dumps(deger, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False).encode("utf-8")).hexdigest()


class Yurutucu:
    def __init__(self, katalog, hafiza_klasoru, python):
        self.dizin = json.loads((Path(katalog) / "dizin.json").read_text(encoding="utf-8"))
        self.ada_gore = {}
        for kayit in self.dizin.values():
            self.ada_gore.setdefault(kayit["ad"], kayit)
        self.hafiza_klasoru = Path(hafiza_klasoru)
        self.hafiza_klasoru.mkdir(parents=True, exist_ok=True)
        for dosya in self.hafiza_klasoru.glob("*.json"):
            os.chmod(dosya, 0o400)
        self.ortam = calistirici.Environment(python)
        self.runner = calistirici.Runner(calistirici.Catalog(katalog), self.ortam)
        self.cagrilar = []
        self.son_yanit = {}
        self._hazirla_kilidi = threading.Lock()

    def kapat(self):
        self.runner.close()

    def kol(self, hafiza_klasoru=None, hafiza=None):
        """Eş zamanlı koşacak bir örnek için kol: katalog ve hazırlanmış paketler ortak; çağrı listesi, son yanıt,
        çalıştırıcının çağrı teşhisi ve hafıza klasörü kola özeldir. Paket hazırlama (doğrulama, açma) kilitlidir."""
        k = copy.copy(self)
        k.runner = copy.copy(self.runner)
        asil = self.runner.prepare

        def hazirla(*a):
            with self._hazirla_kilidi:
                return asil(*a)
        k.runner.prepare = hazirla
        k.cagrilar, k.son_yanit = [], {}
        if hafiza is not None:   # hafıza kolda bellekte durur (çağıranın verdiği kopya); dosyaya kol yazmaz
            def yaz(yeni):
                hafiza.update(yeni or {})
                return sorted(yeni or {})
            k.hafiza_oku, k.hafiza_yaz = (lambda: copy.deepcopy(hafiza)), yaz
        else:
            k.hafiza_klasoru = Path(hafiza_klasoru)
        return k

    # ---- çalıştırıcı üzerinden tek çağrı
    def cagir(self, kayit, girdi, rol, **ek):
        ham = json.dumps(girdi, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        t = time.monotonic()
        kod, govde = self.runner.call(kayit["ad"], kayit["surum"], kayit["arsiv_sha256"], ham)
        try:
            yanit = json.loads(govde)
        except ValueError:
            yanit = {"ok": False}
        self.cagrilar.append({
            "rol": rol, "paket": kayit["ad"], "surum": kayit["surum"], "arsiv_sha256": kayit["arsiv_sha256"],
            "girdi_sha256": hashlib.sha256(ham).hexdigest(), "cikti_sha256": hashlib.sha256(govde).hexdigest(),
            "cikis": kod, "ms": round((time.monotonic() - t) * 1000),
            "hata": None if kod == 0 else (yanit.get("error") or {}).get("code"),
            "neden": self.runner.last_call.get("cause"), "klasor": kayit["klasor"], **ek})
        self.son_yanit = yanit
        return kod, yanit

    # ---- küme hafızaları (70): küme başına ayrı dosya
    def hafiza_oku(self):
        hafiza = {}
        for dosya in sorted(self.hafiza_klasoru.glob("*.json")):
            hafiza.update(json.loads(dosya.read_text(encoding="utf-8")))
        return hafiza

    def hafiza_yaz(self, hafiza):
        yazilan = []
        for kume in sorted(hafiza or {}):
            hedef = self.hafiza_klasoru / (kume.replace("/", "_") + ".json")
            gecici = hedef.with_suffix(".yeni")
            gecici.write_text(json.dumps({kume: hafiza[kume]}, ensure_ascii=False, separators=(",", ":")) + "\n",
                              encoding="utf-8")
            os.chmod(gecici, 0o400)   # işçi süreçler hafızayı yazmak için açamasın (kafes_android açıklaması)
            os.replace(gecici, hedef)
            yazilan.append(kume)
        return yazilan

    # ---- S4: zinciri adım adım çalıştır (iç içe plan, derinlik önce; aynı alt adım bir kez çalışır)
    def adim_kos(self, adim, girdi, bellek, iz):
        anahtar = jcs_ozet({k: v for k, v in adim.items() if k != "cikti_alani"})[:16]
        alan = adim["cikti_alani"]
        if anahtar not in bellek:
            kayit = self.dizin.get(adim.get("manifest_sha256")) if "manifest_sha256" in adim else None
            if kayit is None and "archive_sha256" in adim:
                kayit = next((k for k in self.dizin.values() if k["arsiv_sha256"] == adim["archive_sha256"]), None)
            if kayit is None or kayit["klasor"] != adim["paket"] or kayit["surum"] != adim.get("surum", kayit["surum"]):
                iz.append({"paket": adim["paket"], "hata": "katalogda-yok"})
                bellek[anahtar] = None
                return False, None
            paket_girdisi, alt_anahtarlar, baslangictan = {}, set(), False
            for ad, kaynak in sorted(adim["girdiler"].items()):
                if "baslangic" in kaynak:
                    paket_girdisi[ad] = girdi.get(kaynak["baslangic"])
                    baslangictan = True
                else:
                    tamam, deger = self.adim_kos(kaynak["adim"], girdi, bellek, iz)
                    if not tamam:
                        bellek[anahtar] = None
                        return False, None
                    paket_girdisi[ad] = deger
                    alt_anahtarlar.add(jcs_ozet({k: v for k, v in kaynak["adim"].items() if k != "cikti_alani"})[:16])
            kod, yanit = self.cagir(kayit, paket_girdisi, "adim", anahtar=anahtar,
                                    girdi_anahtarlari=sorted(alt_anahtarlar), baslangic_girdisi=baslangictan)
            iz.append({"paket": kayit["ad"], "surum": kayit["surum"], "cikis": kod,
                       "hata": self.cagrilar[-1]["hata"]})
            bellek[anahtar] = yanit.get("result") if kod == 0 and yanit.get("ok") is True else None
        sonuc = bellek[anahtar]
        if not isinstance(sonuc, dict) or alan not in sonuc:
            return False, None
        return True, sonuc[alan]

    # ---- S1-S9: bir örnek
    def ornek_kos(self, ad, ornek_dosyasi):
        ornek = ornek_dosyasi["ornek"]
        kayit = {"ad": ad, "istenen": ornek_dosyasi["sorgu"].get("cikti"), "denemeler": [], "durum": "bilmiyorum"}
        ilk = len(self.cagrilar)
        try:
            return self._ornek_kos(ornek_dosyasi, ornek, kayit)
        finally:
            kayit["cagrilar"] = self.cagrilar[ilk:]   # bu örneğin çalıştırıcı çağrıları, sırayla

    def _ornek_kos(self, ornek_dosyasi, ornek, kayit):
        # S2: eşleştirici istenen çıktı etiketinden geriye doğru aday zincirleri listeler
        kod, yanit = self.cagir(self.ada_gore[ESLESTIRICI], ornek_dosyasi["sorgu"], "eslestirici")
        if kod != 0 or yanit.get("ok") is not True:
            kayit["neden"] = f"eşleştirici çıkış {kod} {self.cagrilar[-1]['hata'] or ''}".strip()
            return kayit
        adaylar = yanit["result"]["adaylar"]
        kayit["aday_sayisi"] = len(adaylar)
        # S3: doğrulayıcının sıra çağrısı deneme sırasını verir
        kod, yanit = self.cagir(self.ada_gore[DOGRULAYICI],
                                {"adaylar": adaylar, "ornek": ornek, "hafiza": self.hafiza_oku()}, "dogrulayici-sira")
        if kod != 0 or yanit.get("ok") is not True:
            kayit["neden"] = f"doğrulayıcı (sıra) çıkış {kod} {self.cagrilar[-1]['hata'] or ''}".strip()
            return kayit
        sira = yanit["result"].get("sira") or []
        kayit["sira"] = sira
        for i in sira:
            aday = adaylar[i]
            iz = []
            tamam, deger = self.adim_kos(aday["plan"]["adim"], ornek.get("girdi") or {}, {}, iz)   # S4
            if iz and "cikis" in iz[-1]:
                kayit["son_paket_yaniti"] = self.son_yanit
            sonuc = {"durum": "cikti", "deger": deger} if tamam else {"durum": "hata"}
            # S5-S6: doğrulayıcının zincir çağrısı doğrulama yönergesini sonuç üzerinde çalıştırır
            kod, yanit = self.cagir(self.ada_gore[DOGRULAYICI],
                                    {"aday": aday, "sonuc": sonuc, "ornek": ornek, "hafiza": self.hafiza_oku()},
                                    "dogrulayici-zincir")
            sonuc_govdesi = yanit.get("result") if kod == 0 and yanit.get("ok") is True else {}
            durum = sonuc_govdesi.get("durum", "hata")
            guncellenen = self.hafiza_yaz(sonuc_govdesi.get("hafiza"))                            # S7: hafıza
            kayit["denemeler"].append({"aday": i, "adim_sayisi": aday.get("adim_sayisi", 1), "adimlar": iz, "sonuc": sonuc, "dogrulama": durum,
                                       "hafiza": guncellenen})
            if durum == "gecti":                                                                  # S7: çıktı
                kayit["durum"] = "gecti"
                kayit["deger"] = deger
                break                                                                             # S8: değilse sıradaki
        return kayit                                                                              # S9: sonuç yok


def ornekleri_sec(mesaj, bag):
    """Çağıranın (10) mesajından örnek(ler). Örnekleri ve yuva tanımlarını bag klasörü verir; burada seçim yok."""
    metin = mesaj.strip()
    ornekler = Path(bag) / "ornekler"
    if metin.startswith("{"):
        return [("mesajdaki örnek", json.loads(metin))]
    if metin == "ornekler":
        return None
    if metin and all(h.islower() or h.isdigit() or h == "-" for h in metin) and (ornekler / f"{metin}.json").is_file():
        return [(metin, json.loads((ornekler / f"{metin}.json").read_text(encoding="utf-8")))]
    return "sohbet"


def kisa(deger, sinir=600):
    yazi = deger if isinstance(deger, str) else json.dumps(deger, ensure_ascii=False)
    return yazi if len(yazi) <= sinir else yazi[:sinir] + "…"


def ozet(kayitlar):
    satirlar = []
    for k in kayitlar:
        satirlar.append(f"**{k['ad']}** (istenen çıktı: {k['istenen']})")
        if "aday_sayisi" in k:
            satirlar.append(f"- eşleştirici: {k['aday_sayisi']} aday zincir; deneme sırası: "
                            f"{', '.join(str(i) for i in k.get('sira', [])) or 'yok'}")
        for d in k["denemeler"]:
            zincir = " → ".join(f"{a['paket']} {a.get('surum', '')}".strip()
                                + ("" if a.get("cikis") == 0 else f" (çıkış {a.get('cikis', '-')} {a.get('hata') or ''})")
                                for a in d["adimlar"]) or "adım yok"
            satirlar.append(f"- aday {d['aday']}: {zincir}; doğrulama: {d['dogrulama']}"
                            + (f"; hafıza yazıldı: {', '.join(d['hafiza'])}" if d["hafiza"] else ""))
        if k["durum"] == "gecti":
            satirlar.append(f"- çıktı: {kisa(k['deger'])}")
        else:
            satirlar.append("- sonuç yok: bilmiyorum" + (f" ({k['neden']})" if k.get("neden") else ""))
        satirlar.append("")
    return "\n".join(satirlar).strip()


def tur_kos(katalog, bag, hafiza, istek, tut):
    """Bir mesajı yürütür. tut: yürütücüyü mesajlar arasında saklayan sözlük ({} ise iş bitince kapatılır)."""
    secilen = ornekleri_sec(str(istek.get("mesaj", "")), bag)
    if secilen is None:
        adlar = sorted(p.stem for p in (Path(bag) / "ornekler").glob("*.json"))
        return {"metin": "Örnekler: " + ", ".join(adlar), "ornekler": []}
    y = tut.get("y")
    if y is None:
        python = os.environ.get("SKILLCHAIN_WORKER_PYTHON") or sys.executable
        y = tut["y"] = Yurutucu(katalog, hafiza, python)
    ilk = len(y.cagrilar)
    if secilen == "sohbet":
        import sohbet
        cevap = sohbet.tur(y, katalog, bag, Path(hafiza).parent / "oturum" / "tarayici.json",
                           str(istek.get("persona", "-")), str(istek.get("mesaj", "")))
        cikti = {"metin": sohbet.metin(cevap), "cevap": cevap, "ornekler": []}
    else:
        kayitlar = [y.ornek_kos(ad, ornek) for ad, ornek in secilen]
        cikti = {"metin": ozet(kayitlar), "ornekler": kayitlar}
    cikti["cagrilar"] = y.cagrilar[ilk:]
    cikti["yalitim"] = y.ortam.last_isolation
    del y.cagrilar[:]   # sürekli kipte çağrı listesi birikmez
    return cikti


def main(argv):
    """yurutucu.py <katalog> <bag> <hafıza>            : stdin'de tek istek (JSON), stdout'ta tek yanıt.
    yurutucu.py --surekli <katalog> <bag> <hafıza>  : stdin'de her satır bir istek, her isteğe tek satır yanıt.
    Sürekli kipte çalıştırıcı ve paketlerin doğrulanmış salt okunur kopyaları mesajlar arasında açık kalır (her mesajda
    arşivleri yeniden doğrulayıp açmamak için). Paket sonucu, oturum ya da hafıza bellekte tutulmaz; her çağrı yine
    kendi kafesinde ayrı süreçtir ve hafıza her çağrıda dosyadan okunur."""
    surekli = argv[:1] == ["--surekli"]
    katalog, bag, hafiza = argv[1:] if surekli else argv
    tut = {}
    try:
        if not surekli:
            istek = json.loads(sys.stdin.buffer.read(calistirici.INPUT_LIMIT + 1).decode("utf-8"))
            sys.stdout.write(json.dumps(tur_kos(katalog, bag, hafiza, istek, tut), ensure_ascii=False) + "\n")
            return 0
        while True:
            satir = sys.stdin.buffer.readline(calistirici.INPUT_LIMIT + 1)
            if not satir:
                return 0
            try:
                cikti = tur_kos(katalog, bag, hafiza, json.loads(satir.decode("utf-8")), tut)
            except Exception as hata:   # tek mesajın hatası süreci düşürmez; yanıt yine tek satırdır
                import traceback
                traceback.print_exc()
                cikti = {"metin": f"Yürütücü hatası: {type(hata).__name__}", "ornekler": [], "hata": True}
            sys.stdout.write(json.dumps(cikti, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    finally:
        if tut.get("y") is not None:
            tut["y"].kapat()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
