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

import concurrent.futures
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
ONGORU = False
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
        self.iz_no = {}        # yürütme kaydındaki sıra -> izdeki sıra
        self.havuz = None      # öngörülen ve eş zamanlı koşan adımların iş parçacıkları
        self.ongoru = {}       # adım kimliği -> (girdi anahtarı, işler): girdisi şimdiden belli olan sonraki adımlar
        self.atik = []         # girdisi sonradan değiştiği için kullanılmayan işler
        self.atilan = 0        # bunların yaptığı çağrı sayısı (kayda girmez)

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

    def ize(self, n, paket, kaynaklar):
        """İze bir adım ekler. İz, anlatılan işlerin sırasıdır: adımlar 1'den sırayla sayılır, kaynakları da iz
        sırasıyla gösterilir. Yürütme kaydının (her çağrı bir satır) kendi sırası ayrıdır; iz_no ikisini bağlar."""
        k = sorted({self.iz_no[x] for x in kaynaklar if x in self.iz_no})
        self.s["iz"].append({"sira": len(self.s["iz"]) + 1, "paket": paket, "kaynaklar": k})
        self.iz_no[n] = len(self.s["iz"])

    def calisti(self, n, paket, kaynaklar, anahtar, cikis=0):
        if cikis != 4:   # çalıştırıcının çalıştıramadığı paket (çıkış 4) "çalıştı" diye anlatılmaz; kayıtta durur
            self.ize(n, paket, kaynaklar)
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
        return self.paket_isle(ad, self.paket_ham(ad, girdi, self.y.hafiza_oku()), kaynaklar, anahtar)

    def paket_ham(self, ad, girdi, ilk):
        """Plan adımının paketi tarifnamedeki yoldan çalışır (S2-S9): plandaki sorgu (istenen çıktı etiketi, girdi
        etiketleri, işlev) eşleştiriciye gider; eşleştirici arşivden aday zinciri çıkarır, doğrulayıcı adayı sıraya
        alır, adım ilgili paketi çağırır, doğrulayıcı sonucu vektördeki kurala göre kabul ya da reddeder; reddedilen
        koordinat küme hafızasına yazılır. Kendi kolunda ve hafızanın verilen kopyasıyla (ilk) koşar."""
        sorgu = self.plan["sorgular"].get(ad)
        if sorgu is None:
            return None
        hafiza = copy.deepcopy(ilk)
        kol = self.y.kol(hafiza=hafiza)
        k = kol.ornek_kos(ad, {"kume": "", "sorgu": sorgu,
                               "ornek": {"girdi": girdi, "vektor": self.plan["sorgu_vektoru"]}})
        return k, ilk, hafiza

    def paket_isle(self, ad, ham, kaynaklar, anahtar):
        """Sonucu plan sırası geldiğinde kayda, ize ve hafızaya işler. Adımın sonucu, çalışan paketin yanıtıdır.
        Kayıtta her çağrı (eşleştirici, doğrulayıcı, adım) kendi satırındadır; izde yalnız çalışan paket anlatılır."""
        if ham is None:
            return {"durum": "hata", "neden": "sorgu-yok", "paket": ad}
        k, ilk, son = ham
        self.y.cagrilar.extend(k["cagrilar"])
        onceki, siralar, adim_izi = 0, [], None
        for c in k["cagrilar"]:
            n = self.yeni_sira()
            paket = KLASOR_ADI.get(c["klasor"], c["klasor"])
            ka = kaynaklar if c["rol"] == "adim" else [onceki] if c["rol"] == "dogrulayici-zincir" else []
            self.kayit_yaz(c, n, ka)
            siralar.append(n)
            if c["rol"] == "adim":
                if c["cikis"] != 4:
                    self.ize(n, paket, ka)
                    adim_izi = self.iz_no[n]
                self.s["ks"][anahtar] = self.s["ks"].get(anahtar, []) + [n]
            self.s["ks"][f"{anahtar}.{paket}"] = self.s["ks"].get(f"{anahtar}.{paket}", []) + [n]
            onceki = n
        if adim_izi is not None:
            for n in siralar:
                self.iz_no.setdefault(n, adim_izi)
        yeni = self.y.hafiza_oku()
        degisen = hafiza_ekle(yeni, ilk, son)
        if degisen:
            self.y.hafiza_yaz({kume: yeni[kume] for kume in degisen})
        yanit = k.get("son_paket_yaniti")
        if yanit is None:   # eşleştirici aday vermedi, aday katalogda yok ya da doğrulayıcı hiçbirini sıraya almadı
            return {"durum": "hata", "neden": k.get("neden") or "aday-calismadi", "paket": ad}
        sonuc = yanit.get("result")
        return yanit if sonuc is None or sonuc is False else sonuc

    # ---- eş zamanlı yürütme: girdisi belli olan adım, sırası gelmeden başlatılır
    def is_ver(self, islev, *a):
        if self.havuz is None:
            self.havuz = concurrent.futures.ThreadPoolExecutor(max_workers=6)
        return self.havuz.submit(islev, *a)

    def baslat(self, adim, girdi):
        """Adımın çağrılarını başlatır; işlerin listesini verir. Yalnız durumu değiştirmeyen türler (paket, leibniz,
        cagrilar): sonuçları yalnız girdiye bağlıdır. cagrilar adımının çağrıları birbirinden bağımsızdır."""
        if adim["tur"] == "paket":
            return [self.is_ver(self.paket_ham, adim["paket"], girdi, self.y.hafiza_oku())]
        if adim["tur"] == "leibniz":
            return [self.is_ver(self.leibniz_ham, girdi)]
        ilk = self.y.hafiza_oku()   # hafızanın bu andaki hali: çağrıların hepsi aynı kopyadan başlar
        return [self.is_ver(self.paket_ham, oge["paket"], oge["girdi"], ilk) for oge in girdi]

    def al(self, adim, girdi):
        """Sırası gelen adımın işleri: öngörüyle başlatılmışsa ve girdisi aynıysa onlar, değilse şimdi başlatılır."""
        o = self.ongoru.pop(adim["id"], None)
        if o is not None:
            if o[0] == json.dumps(girdi, ensure_ascii=False, sort_keys=True):
                return o[1]
            self.atik.extend(o[1])
        return self.baslat(adim, girdi)

    def basvurular(self, adim):
        """Adımın ifadelerinde adı geçen durum alanları (tanımların içindekilerle birlikte)."""
        metin = " ".join(str(adim.get(k) or "") for k in ("kosul", "girdi", "kaynak"))
        tanimlar = dict(re.findall(r"def ([a-z_0-9]+)[^:]*: (.*?);(?= def |$)", self.tan))
        eklenen = set()
        while True:
            yeni = [ad for ad in tanimlar if ad not in eklenen and re.search(rf"(?<![.\w$]){ad}(?!\w)", metin)]
            if not yeni:
                break
            for ad in yeni:
                eklenen.add(ad)
                metin += " " + tanimlar[ad]
        return set(re.findall(r"\.([a-z][a-z0-9_]*)", metin)) | set(re.findall(r'"([a-z][a-z0-9-]*)', metin))

    def ongor(self, adimlar, simdiki, hazir):
        """Şimdiki adım koşarken, ifadeleri şimdiki durumda hesaplanmış sonraki adımlardan koşulu tutan, girdisi belli
        olan ve ifadeleri aradaki hiçbir adımın sonucuna bakmayanları başlatır. Sonuç, adımın sırası geldiğinde ve
        gerçek girdisi öngörülenle aynıysa kullanılır; kayıt ve iz yine plan sırasıyla yazılır."""
        aradaki = {adimlar[simdiki]["id"], "iz"}   # sonucu henüz belli olmayan adımlar
        for j in range(simdiki + 1, len(adimlar)):
            if j not in hazir:
                break
            adim, u = adimlar[j], hazir[j]
            bagimli = bool(self.basvurular(adim) & aradaki)
            kosmaz = u is not None and u[0] == (True, 0) and not bagimli   # koşulu tutmuyor ve artık değişemez
            if adim["tur"] == "dur":
                if not kosmaz:
                    break   # tur burada bitebilir: ötesindeki adımın işi olmayabilir, başlatılmaz
                continue
            if kosmaz:
                continue
            if (u is not None and u[0] == (True, 1) and u[1][0] and adim["tur"] in ("paket", "leibniz", "cagrilar")
                    and adim["id"] not in self.ongoru and not bagimli
                    and (adim["tur"] != "cagrilar" or isinstance(u[1][1], list))):
                try:
                    self.ongoru[adim["id"]] = (json.dumps(u[1][1], ensure_ascii=False, sort_keys=True),
                                               self.baslat(adim, u[1][1]))
                except (TypeError, KeyError):
                    pass
            aradaki.add(adim["id"])

    def bitir(self):
        """Tur biterken kullanılmayan işleri bekler (çalıştırıcı kapanmadan önce bitsinler) ve çağrılarını sayar."""
        for isler in [self.atik] + [o[1] for o in self.ongoru.values()]:
            for f in isler:
                try:
                    f.result()
                    self.atilan += 1
                except Exception:
                    pass
        self.ongoru, self.atik = {}, []
        if self.havuz is not None:
            self.havuz.shutdown()
            self.havuz = None
        self.y.atilan = getattr(self.y, "atilan", 0) + self.atilan

    def ornek(self, ad, ornek_dosyasi, kaynaklar, anahtar, esle):
        """Bir örneği yürütücüyle koşar; çağrılarını sırayla kayda ve ize işler (sohbet.sh yuva_kos / esle_kos)."""
        return self.ornek_isle(self.y.ornek_kos(ad, ornek_dosyasi), kaynaklar, anahtar, esle)

    def ornek_isle(self, k, kaynaklar, anahtar, esle, yuva_izi=None):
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
            # İz: doğrulayıcı anlatılmaz; yuvanın çağrıları tek "eşleştirici" adımıdır (yuvalar bunu yazar).
            # Anlatılmayan çağrının kayıt sırası, bağlı olduğu iz adımına bağlanır (kaynak gösterimi kopmasın).
            if yuva_izi is not None:
                self.iz_no[n] = yuva_izi
            elif c["rol"].startswith("dogrulayici"):
                if onceki in self.iz_no:
                    self.iz_no[n] = self.iz_no[onceki]
            elif c["cikis"] != 4:
                self.ize(n, paket, ka)
            self.s["ks"][f"{anahtar}.{paket}"] = self.s["ks"].get(f"{anahtar}.{paket}", []) + [n]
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
            # İzde yuvaların hepsi tek adımdır: "eslestirici (dört yuva)".
            sayi = {1: "bir", 2: "iki", 3: "üç", 4: "dört", 5: "beş"}.get(len(isler), str(len(isler)))
            k_iz = sorted({self.iz_no[x] for x in kaynaklar if x in self.iz_no})
            self.s["iz"].append({"sira": len(self.s["iz"]) + 1, "paket": f"eslestirici ({sayi} yuva)", "kaynaklar": k_iz})
            yuva_izi = len(self.s["iz"])
            for ad, kol, kutu, _ in isler:
                if "hata" in kutu:
                    raise kutu["hata"]
                k = kutu["k"]
                self.y.cagrilar.extend(k["cagrilar"])
                self.ornek_isle(k, kaynaklar, f"{kimlik}.{ad}", esle=False, yuva_izi=yuva_izi)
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
        return self.leibniz_isle(self.leibniz_ham(sozcukler), kaynaklar, kimlik)

    def leibniz_ham(self, sozcukler):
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
        return girdi, p

    def leibniz_isle(self, ham, kaynaklar, kimlik):
        girdi, p = ham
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
        if paket.startswith("eslestirici ("):   # izdeki "eslestirici (dört yuva)" adımı: eşleştiricinin tanımı
            paket = ES_AD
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
        try:
            return self.kos_ic()
        finally:
            self.bitir()

    def kos_ic(self):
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
            onceki, hazir = hazir, {}   # bu adım durumu değiştirir; sonraki adımların ifadeleri yeniden hesaplanır
            isler = None
            if tur in ("paket", "leibniz") or (tur == "cagrilar" and isinstance(girdi, list)):
                isler = self.al(adim, girdi)
            # Öngörü kapalı (22 Ara): tarifnamede adımların sırası gelmeden başlatılması yok; eş zamanlı koşan
            # yalnız vektörlerdir ([0032]: yuvalar). Her plan adımı sırası gelince, hafızanın o andaki haliyle koşar.
            if ONGORU:
                self.ongor(adimlar, i - 1, onceki)
            if tur == "paket":
                self.s[kimlik] = self.paket_isle(adim["paket"], isler[0].result(), ks, kimlik)
            elif tur == "yuvalar":
                self.s[kimlik] = self.yuvalar(girdi if isinstance(girdi, str) else json.dumps(girdi), ks, kimlik)
            elif tur == "leibniz":
                self.s[kimlik] = self.leibniz_isle(isler[0].result(), ks, kimlik)
            elif tur == "esle":
                self.s[kimlik] = self.esle(girdi, ks, kimlik)
            elif tur == "cagrilar":
                sonuc = []
                for oge, f in zip(girdi, isler):
                    c = self.paket_isle(oge["paket"], f.result(), ks, kimlik)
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
