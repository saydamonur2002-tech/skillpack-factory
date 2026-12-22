"""Sohbet turu: bag/sohbet-plani.json'u yürütür (bag/sohbet.sh'ın aynı akışı; fark, her paketin beceri
çalıştırıcısıyla çağrılmasıdır).

Plan adımları sırayla yürür; her adımın koşulu, girdisi ve cevabı planda jq ifadesidir ve skillpack-json-alan-secme
paketiyle (jq dili; öteki paketler gibi beceri çalıştırıcısından) hesaplanır. Burada dil kararı ve ifade yorumu
yok; telefonda jq programı yok. Adım türleri sohbet.sh'taki gibidir:
  paket    : girdi = ifade(durum); paketin künye özeti plandakiyle tutmalı; sonuç durum[id]
  yuvalar  : girdi metni planın yuva örneklerine; her yuva yürütücünün S1-S9 akışıyla (eşleştirici, doğrulayıcı)
  cagrilar : [{paket, girdi, alan}] listesi; her öğe sırayla çalışır, öğeye deger = sonuç[alan] eklenir
  esle     : {sorgu, girdi, vektor}; zinciri eşleştirici bulur, doğrulayıcı sıralar ve doğrular
  leibniz  : sözcük listesi; bag/leibniz-kimlik.sh her sözcüğün koordinatını verir (paket değil, betik)
  tanim    : çalışmış adımların paketlerinin SKILL.md'sindeki "Tek işi:" satırı, yoksa description
  dur      : koşul tutarsa cevap ve oturum yazılır, tur biter
sohbet.sh'tan bilinen farklar: yuvalar sırayla çalışır (orada birlikte başlar) ve kalıcı küme hafızasını kullanır
(orada her yuva hafızanın geçici kopyasıyla çalışır); ağ isteyen paketler yalıtımda çalışmaz.
"""

import copy
import shutil
import tempfile
import threading
import hashlib
import io
import json
import os
import re
import subprocess
import zipfile
from pathlib import Path

ES_AD, DG_AD = "skillpack-eslestirici-dil", "skillpack-zincir-dogrulayici-dil"
KLASOR_ADI = {"skillpack-eslestirici": ES_AD, "skillpack-zincir-dogrulayici": DG_AD}
# Planın jq ifadelerini hesaplayan paket: skillpack-json-alan-secme 0.1.0 (dil-skillpack/paketler), künye özetiyle sabit.
SECICI_OZET = "b1aeaeb7c9599b944502b403b4d4adc1fca58c9275dcf2b547210a406bcd008d"
GRUP = 5   # ayrı ifadelerle: bir çağrıda hesaplanan adım sayısı (adım başına 3 ifade; paket sınırı 16 ifade)
GRUP_BIRLESIK = 16   # birleşik ifadeyle: adım başına tek ifade
IFADE_SINIRI = 8192  # paketin ifade uzunluğu sınırı


class IfadeHatasi(Exception):
    """Seçici paket çağrısı tamamlanamadı (katalogda yok ya da çalıştırıcı hatası)."""


def hafiza_ekle(hedef, ilk, son):
    """Bir kolun hafızasındaki (son) başlangıca (ilk) göre değişikliği hedefe ekler; değişen kümeleri döndürür.
    Ağırlıklar fark kadar artar; ilke listesine eklenen eklenir, silinen silinir; öteki alanlar kolun değerini alır."""
    degisen = set()
    for kume, s in son.items():
        i = ilk.get(kume) or {}
        if s == i:
            continue
        degisen.add(kume)
        h = hedef.setdefault(kume, {})
        for alan, deger in s.items():
            eski = i.get(alan)
            if deger == eski:
                continue
            if alan == "agirlik" and isinstance(deger, dict):
                ha = h.setdefault("agirlik", {})
                for ko, puan in deger.items():
                    e = (eski or {}).get(ko) or [0] * len(puan)
                    if puan != e:
                        m = ha.get(ko) or [0] * len(puan)
                        ha[ko] = [a + (b - c) for a, b, c in zip(m, puan, e)]
                h["agirlik"] = dict(sorted(ha.items()))   # doğrulayıcının yazdığı sıra (JCS): anahtara göre
            elif alan == "ilke" and isinstance(deger, list):
                hi = h.setdefault("ilke", [])
                for x in deger:
                    if x not in (eski or []) and x not in hi:
                        hi.append(x)
                for x in (eski or []):
                    if x not in deger and x in hi:
                        hi.remove(x)
            else:
                h[alan] = deger
    return degisen


class Tur:
    def __init__(self, y, katalog, bag, oturum_dosyasi, persona, mesaj):
        self.y, self.katalog, self.bag = y, Path(katalog), Path(bag)
        self.oturum_dosyasi = Path(oturum_dosyasi)
        self.plan = json.loads((self.bag / "sohbet-plani.json").read_text(encoding="utf-8"))
        self.tan = self.plan["tanimlar"]
        self.secici = y.dizin.get(SECICI_OZET)
        oturum = {"baglam": None, "kayit": [], "tur_no": 0}
        if self.oturum_dosyasi.is_file():
            oturum.update(json.loads(self.oturum_dosyasi.read_text(encoding="utf-8")))
        self.s = {"mesaj": mesaj, "oturum": oturum,
                  "persona": (oturum.get("persona") or self.plan["varsayilan_persona"]) if persona == "-" else persona,
                  "plan": {k: self.plan.get(k) for k in ("anlat", "paragraf_hedef", "grafik")}, "iz": [], "ks": {}}
        self.sira = 0
        self.kayit = []
        self.birlesik = True

    # ---- planın ifadeleri: skillpack-json-alan-secme paketi (jq dili), öteki paketler gibi beceri çalıştırıcısından
    def sec(self, ifadeler):
        """İfadeleri durum üzerinde hesaplar; her ifade için (değer var mı, değer). Çıktısız ve hatalı ifade yok sayılır."""
        girdi = {"veri": self.s, "tanimlar": self.tan, "ifadeler": ifadeler}
        kod, yanit = (3, {}) if self.secici is None else self.y.cagir(self.secici, girdi, "ifade")
        if kod != 0:
            raise IfadeHatasi((yanit.get("error") or {}).get("code") or "secici-yok")
        return [(r["durum"] == "deger", r.get("deger")) for r in yanit["result"]["sonuclar"]]

    def ifadeler(self, adim):
        """Adımın üç ifadesi: koşul; sonra dur adımında oturum ve cevap, öteki türlerde girdi ve kaynak sıraları."""
        kosul = f"({adim.get('kosul') or 'true'}) | if . then 1 else 0 end"
        if adim["tur"] == "dur":
            no = self.s["oturum"]["tur_no"] + 1
            ek = json.dumps({"adim": adim["id"], "kayit": f"{self.oturum_dosyasi.name}.kayit/{no:04d}.jsonl"})
            return [kosul, f"({adim['oturum']}) + {{tur_no:{no}}}",
                    f"({adim['cevap']}) + {{arketip:.persona, iz:.iz}} + {ek}"]
        return [kosul, adim["girdi"],
                f"({adim.get('kaynak') or '[]'}) as $ids | [$ids[] as $i | (.ks[$i] // [])[]] | unique"]

    def birlesik_ifade(self, adim):
        """Adımın üç ifadesi tek jq ifadesinde: koşul 1 ise [[ikinci ifadenin ilk çıktısı], [üçüncünün ilk çıktısı]]
        (çıktısız ya da hatalı ifade için boş dizi), değilse 0. Koşulu tutmayan adımın öteki ifadeleri hesaplanmaz.
        İfadelerin kendisi değişmez; yalnız jq'nun as/if/limit/try yapılarıyla yan yana konur."""
        k, a, b = self.ifadeler(adim)
        e = (f"({k}) as $__kosul | if $__kosul == 1 then [[limit(1; try ({a}) catch empty)], "
             f"[limit(1; try ({b}) catch empty)]] else 0 end")
        return e if len(e) <= IFADE_SINIRI else '"ayri"'

    @staticmethod
    def birlesik_coz(x):
        """Birleşik ifadenin sonucundan (koşul, ikinci, üçüncü). Beklenen biçimde değilse None: adım ayrı hesaplanır."""
        var, v = x
        if var and type(v) is int and v == 0:
            return [(True, 0), (False, None), (False, None)]
        if var and isinstance(v, list) and len(v) == 2 and all(isinstance(e, list) and len(e) <= 1 for e in v):
            return [(True, 1)] + [(True, e[0]) if e else (False, None) for e in v]
        return None

    def grup_hesapla(self, adimlar, i):
        """i. adımdan başlayan adımların (koşul, ikinci, üçüncü) üçlüleri; durum değişmedikçe geçerlidir.
        Önce birleşik ifadeyle 16 adım tek çağrıda; çağrı tamamlanamazsa turun kalanında ayrı ifadelerle 5 adım."""
        if self.birlesik:
            grup = adimlar[i:i + GRUP_BIRLESIK]
            try:
                r = self.sec([self.birlesik_ifade(a) for a in grup])
            except IfadeHatasi:
                self.birlesik = False
            else:
                return {i + j: self.birlesik_coz(x) for j, x in enumerate(r)}
        grup = adimlar[i:i + GRUP]
        r = self.sec([x for a in grup for x in self.ifadeler(a)])
        return {i + j: r[3 * j:3 * j + 3] for j in range(len(grup))}

    # ---- yürütme kaydı
    def yeni_sira(self):
        self.sira += 1
        return self.sira

    def calisti(self, n, paket, kaynaklar, anahtar):
        self.s["iz"].append({"sira": n, "paket": paket, "kaynaklar": kaynaklar})
        self.s["ks"][anahtar] = self.s["ks"].get(anahtar, []) + [n]

    def kayit_yaz(self, cagri, n, kaynaklar, **ek):
        self.kayit.append({"tur": "calistirildi", "paket": KLASOR_ADI.get(cagri["klasor"], cagri["klasor"]),
                           "surum": cagri["surum"], "girdi_sha256": cagri["girdi_sha256"],
                           "cikti_sha256": cagri["cikti_sha256"], "cikis": cagri["cikis"], "sira": n,
                           "kaynaklar": kaynaklar, **ek})

    # ---- adım türleri
    def paket(self, ad, girdi, kaynaklar, anahtar):
        ozet = self.plan["paketler"].get(ad, "")
        kayit = self.y.dizin.get(ozet)
        if kayit is None or kayit["klasor"] != ad:
            return {"durum": "hata", "neden": "ozet-tutmuyor", "paket": ad}
        kod, yanit = self.y.cagir(kayit, girdi, "plan")
        n = self.yeni_sira()
        self.kayit_yaz(self.y.cagrilar[-1], n, kaynaklar)
        self.calisti(n, ad, kaynaklar, anahtar)
        sonuc = yanit.get("result")
        return yanit if sonuc is None or sonuc is False else sonuc

    def ornek(self, ad, ornek_dosyasi, kaynaklar, anahtar, esle):
        """Bir örneği yürütücüyle koşar; çağrılarını sırayla kayda ve ize işler (sohbet.sh yuva_kos / esle_kos)."""
        return self.ornek_isle(self.y.ornek_kos(ad, ornek_dosyasi), kaynaklar, anahtar, esle)

    def ornek_isle(self, k, kaynaklar, anahtar, esle):
        onceki, anahtar_sirasi = 0, {}
        for c in k["cagrilar"]:
            n = self.yeni_sira()
            paket = KLASOR_ADI.get(c["klasor"], c["klasor"])
            if c["rol"] == "eslestirici":
                ka = kaynaklar if esle else []
            elif c["rol"] == "dogrulayici-sira":
                ka = [onceki] if esle else []
            elif c["rol"] == "dogrulayici-zincir":
                ka = [onceki]
            elif esle and (c["girdi_anahtarlari"] or len(anahtar_sirasi) or self._cok_adimli(k, c)):
                ka = sorted(set([anahtar_sirasi[a] for a in c["girdi_anahtarlari"] if a in anahtar_sirasi]
                                + (kaynaklar if c["baslangic_girdisi"] else [])))
                anahtar_sirasi[c["anahtar"]] = n
            else:
                ka = [onceki] if esle else kaynaklar
            self.kayit_yaz(c, n, ka)
            self.calisti(n, paket, ka, f"{anahtar}.{paket}")
            if c["rol"] == "adim" and not esle:
                self.s["ks"][anahtar] = [n]
            onceki = n
        if esle:
            self.s["ks"][anahtar] = [onceki]
        return k

    @staticmethod
    def _cok_adimli(k, cagri):
        return any(d.get("adim_sayisi", 1) > 1 for d in k["denemeler"])

    def yuvalar(self, metin, kaynaklar, kimlik):
        """Yuvalar birbirinden bağımsızdır ve eş zamanlı koşar (sohbet.sh yuva_kos gibi): her yuva, başlangıçtaki
        hafızanın kendi kopyasıyla çalışır. Bitince çağrılar yuva sırasıyla kayda ve ize işlenir; her yuvanın
        hafızada yaptığı değişiklik (ağırlık artışı, ilke ekleme/silme) yine yuva sırasıyla asıl hafızaya eklenir."""
        yuva, sonuc = self.plan["yuva"], {}
        ilk = self.y.hafiza_oku()
        gecici = Path(tempfile.mkdtemp(prefix="yuva-", dir=str(self.y.hafiza_klasoru.parent)))
        isler = []
        try:
            for ad, cikti in yuva["yuvalar"].items():
                klasor = gecici / ad
                klasor.mkdir()
                for dosya in self.y.hafiza_klasoru.glob("*.json"):
                    shutil.copy(dosya, klasor / dosya.name)
                kol = self.y.kol(klasor)
                dosya = {"kume": yuva["kume"], "sorgu": dict(yuva["sorgu"], cikti=cikti),
                         "ornek": {"girdi": {"dil": "tr", "tumce": metin, "metin": metin}, "vektor": yuva["vektor"]}}
                kutu = {}

                def kos(kol=kol, cikti=cikti, dosya=dosya, kutu=kutu):
                    try:
                        kutu["k"] = kol.ornek_kos(f"yuva-{cikti}", dosya)
                    except BaseException as hata:
                        kutu["hata"] = hata
                is_ = threading.Thread(target=kos)
                is_.start()
                isler.append((ad, kol, kutu, is_))
            for _, _, _, is_ in isler:
                is_.join()
            yeni = copy.deepcopy(ilk)
            degisen = set()
            for ad, kol, kutu, _ in isler:
                if "hata" in kutu:
                    raise kutu["hata"]
                k = kutu["k"]
                self.y.cagrilar.extend(k["cagrilar"])
                self.ornek_isle(k, kaynaklar, f"{kimlik}.{ad}", esle=False)
                degisen |= hafiza_ekle(yeni, ilk, kol.hafiza_oku())
                yanit = k.get("son_paket_yaniti") or {}
                deger = yanit.get("result")
                sonuc[ad] = {} if deger is None or deger is False else deger
            if degisen:
                self.y.hafiza_yaz({kume: yeni[kume] for kume in degisen})
        finally:
            for dosya in gecici.rglob("*"):
                if dosya.is_file():
                    os.chmod(dosya, 0o600)
            shutil.rmtree(gecici, ignore_errors=True)
        return sonuc

    def esle(self, girdi, kaynaklar, kimlik):
        k = self.ornek(f"esle-{kimlik}", {"kume": "", "sorgu": girdi["sorgu"],
                                          "ornek": {"girdi": girdi["girdi"], "vektor": girdi["vektor"]}},
                       kaynaklar, kimlik, esle=True)
        return {"durum": "cikti", "deger": k["deger"]} if k["durum"] == "gecti" else {"durum": "bilmiyorum"}

    def leibniz(self, sozcukler, kaynaklar, kimlik):
        satirlar = []
        for w in sozcukler:
            w = re.sub("[.,?!«»]", "", str(w))
            for buyuk, kucuk in zip("ÇŞĞÜÖİI", "çşğüöiı"):
                w = w.replace(buyuk, kucuk)
            satirlar.append("".join(chr(ord(h) + 32) if "A" <= h <= "Z" else h for h in w))
        girdi = ("\n".join(satirlar) + "\n").encode("utf-8") if satirlar else b""
        ortam = dict(os.environ, MASSIVE=self.plan["leibniz"]["massive"])
        p = subprocess.run(["sh", str(self.bag / self.plan["leibniz"]["betik"]), "tr"], input=girdi,
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env=ortam, timeout=120)
        sonuc = {}
        for satir in p.stdout.decode("utf-8", "replace").split("\n"):
            e = re.match(r"^([^ ]+) (.*)$", satir)
            if e:
                sonuc[e.group(1)] = e.group(2)
        n = self.yeni_sira()
        self.kayit.append({"sira": n, "tur": "calistirildi", "paket": "leibniz-kimlik.sh",
                           "surum": "betik (paket değil; Leibniz okuyucu sor_leibniz her küme dosyası için ayrı süreç)",
                           "girdi_sha256": hashlib.sha256(girdi).hexdigest(),
                           "cikti_sha256": hashlib.sha256(p.stdout).hexdigest(), "cikis": p.returncode,
                           "kaynaklar": kaynaklar})
        self.s["ks"][kimlik] = [n]
        return sonuc

    def tanim(self, adimlar):
        sonuc = []
        for a in adimlar:
            metin = self._skill_md(a.get("paket", ""))
            t = None
            if metin is not None:
                e = re.search(r"^Tek işi: (.*)$", metin, re.M)
                if e and e.group(1):
                    t = e.group(1)
                else:
                    e = re.search(r'^description: "?(.*)$', metin, re.M)
                    t = re.sub(r'"$', "", e.group(1)) if e else None
            sonuc.append(dict(a, tanim=t or None))
        return sonuc

    def _skill_md(self, paket):
        if paket in (ES_AD, DG_AD):
            yol = self.bag / paket / "SKILL.md"
            return yol.read_text(encoding="utf-8") if yol.is_file() else None
        kayit = next((k for k in self.y.dizin.values() if k["klasor"] == paket), None)
        if kayit is None:
            return None
        try:
            with zipfile.ZipFile(self.katalog / f"{kayit['ad']}-{kayit['surum']}.zip") as z:
                return z.read(f"{kayit['ad']}/SKILL.md").decode("utf-8")
        except (OSError, KeyError, zipfile.BadZipFile):
            return None

    # ---- planı yürüt
    def kos(self):
        adimlar, i, hazir = self.plan["adimlar"], 0, {}
        while i < len(adimlar):
            try:
                if i not in hazir:
                    # Durum değişmedikçe sıradaki adımların ifadeleri tek çağrıda hesaplanır (atlanan adım durumu değiştirmez).
                    hazir = self.grup_hesapla(adimlar, i)
                adim, uclu = adimlar[i], hazir[i]
                if uclu is None:   # birleşik ifade değer vermedi (koşul ya da sayı sınırı hatası): üç ifade ayrı ayrı
                    uclu = self.sec(self.ifadeler(adim))
            except IfadeHatasi as e:
                return {"tumce": None, "neden": "ifade-hesaplanamadi", "hata": str(e)}
            kosul, ikinci, ucuncu = uclu
            i += 1
            kimlik, tur = adim["id"], adim["tur"]
            if kosul != (True, 1):
                continue
            if tur == "dur":
                if not (ikinci[0] and ucuncu[0]):
                    return {"tumce": None, "neden": "cevap-hesaplanamadi", "adim": kimlik}
                oturum, cevap = ikinci[1], ucuncu[1]
                self.oturum_dosyasi.parent.mkdir(parents=True, exist_ok=True)
                self.oturum_dosyasi.write_text(json.dumps(oturum, ensure_ascii=False) + "\n", encoding="utf-8")
                kayit_klasoru = Path(str(self.oturum_dosyasi) + ".kayit")
                kayit_klasoru.mkdir(exist_ok=True)
                (kayit_klasoru / f"{oturum['tur_no']:04d}.jsonl").write_text(
                    "".join(json.dumps(k, ensure_ascii=False) + "\n" for k in self.kayit), encoding="utf-8")
                return cevap
            if not ikinci[0]:
                continue   # sohbet.sh'ta da girdisi hesaplanamayan adım sonuç yazmaz
            girdi, ks = ikinci[1], ucuncu[1] if ucuncu[0] else []
            hazir = {}   # bu adım durumu değiştirir; sonraki adımların ifadeleri yeniden hesaplanır
            if tur == "paket":
                self.s[kimlik] = self.paket(adim["paket"], girdi, ks, kimlik)
            elif tur == "yuvalar":
                self.s[kimlik] = self.yuvalar(girdi if isinstance(girdi, str) else json.dumps(girdi), ks, kimlik)
            elif tur == "leibniz":
                self.s[kimlik] = self.leibniz(girdi, ks, kimlik)
            elif tur == "esle":
                self.s[kimlik] = self.esle(girdi, ks, kimlik)
            elif tur == "cagrilar":
                sonuc = []
                for oge in girdi:
                    c = self.paket(oge["paket"], oge["girdi"], ks, kimlik)
                    deger = c.get(oge["alan"]) if isinstance(c, dict) else None
                    sonuc.append(dict(oge, deger=None if deger is False else deger))
                self.s[kimlik] = sonuc
            elif tur == "tanim":
                self.s[kimlik] = self.tanim(girdi)
        return {"tumce": None, "neden": "plan-bitti-dur-yok"}


def tur(y, katalog, bag, oturum_dosyasi, persona, mesaj):
    return Tur(y, katalog, bag, oturum_dosyasi, persona, mesaj).kos()


def metin(cevap):
    """Ekranda okunacak cevap: planın kurduğu tümce; paragraf varsa o da. Tümce yoksa 'bilmiyorum'."""
    parcalar = []
    if cevap.get("tumce"):
        parcalar.append(str(cevap["tumce"]))
    paragraf = cevap.get("paragraf")
    if isinstance(paragraf, dict):
        yazi = paragraf.get("paragraf") or paragraf.get("metin")
        if isinstance(yazi, str) and yazi:
            parcalar.append(yazi)
    if not parcalar:
        return "Bilmiyorum." + (f" ({cevap['neden']})" if cevap.get("neden") else "")
    return "\n\n".join(parcalar)
