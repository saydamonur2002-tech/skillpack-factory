"""Dil arayüzü, yeni modele aktarılmış hali (23 Aralık 2026; usta: "modele aktar").

Eski arayüzün (claude/adoring-babbage-t5q5z7 dalı, chain/skillchain/dil_kopru.py) sözleşmesi korunur:
  yuvalar(mesaj, ...) -> tur        ileti dört yuvaya verilir
  goster(tur)         -> {"baslik", "metin", "satirlar", "tumce", "yuvalar": etiket -> {durum, deger}}
Başlık, ileti bayt sınırı ve satır sınırı eski arayüzün değerleridir (ayar.json). Gösterim kuralları da aynıdır:
ilk satır iletidir; her yuva bir satırdır ("<yuva adı>: <değer>"); boş kalan yere "bilmiyorum" yazılır; hiçbir yuva
bir şey vermediyse iletiden sonra yalnız "bilmiyorum" yazılır; uzun satır sınırda bölünür, kısaltılmaz; sabit tümce
yoktur. Sınırı aşan ileti kesilmez, tur başlamaz (IletiCokBuyuk).

Değişen, yuvaların kendisidir. Eski dört yuva (oyun, anlam, nesne, öznel; yürütücü ve paket kataloğuyla) yerine yeni
modelin dört adımı durur; hepsi bu depodaki becerilerdir, yürütücü ve katalog kullanılmaz:
  kök ve ek     her söz leibniz-ayir ile ayrılır; ustanın ölçüsüyle (en az ekli; eşitlikte seçim yok) seçilir
  kararlı kök   seçilen köklerin kararlı kökü (kokses-ayir); tümcenin kararlı kök dizisi
  bütün         dizi RAR ile bütünlenir (rar-butunle): her parça 1, bağ artı, bütün 1
  kurulan       seçilen parçalardan sözler yeniden kurulur (tr-soz-kur paketi) ve RAR ile tümceye bütünlenir
  model         ileti komut olarak MLM zincirine verilir (arşiv ve data ile): yöntem seçilirse çıktı metni
Arayüz karar vermez ve işi yapmaz; becerilerin sonucunu taşır ve yazar.
"""
import itertools
import json
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent))
from egitim import adim, adim2, adim3, adim4  # noqa: E402
from egitim import araclar as arac_kaydi      # noqa: E402
from egitim import kaynakca                   # noqa: E402
from arayuz import net as net_kaynagi         # noqa: E402
from leibniz import zincir as kok_zinciri     # noqa: E402
from mlm import zincir as model_zinciri       # noqa: E402
from rar import zincir as soz_zinciri         # noqa: E402

AYAR = BURASI / "ayar.json"
_BELLEK = {}
ARSIV = BURASI.parent / "egitim" / "arsiv" / "arsiv.json"   # eğitim adımlarından kurulan arşiv (egitim/arsivle.py)


class IletiCokBuyuk(Exception):
    """İleti bayt sınırını aşıyor. İleti kesilmez; tur hiç başlamaz."""


def _ayir(metin):
    """Metnin sözleri -> (söz kayıtları, kararlı kök kayıtları). Tümcenin ilk sözü küçük harfle okunur."""
    ayir, kokses = kok_zinciri.beceri("leibniz-ayir").perform, kok_zinciri.beceri("kokses-ayir").perform
    sozler, kararli = [], []
    for n, soz in enumerate(adim.sozler(metin)):
        ayrisimlar = adim.ayristir(ayir, soz, n == 0)   # tümcenin ilk sözü küçük harfle okunur
        en_az = min((len(a["ekler"]) for a in ayrisimlar), default=None)
        secim = adim2.sec(ayrisimlar)
        sozler.append(dict(secim, soz=soz, parcalar=next(
            (a["parcalar"] for a in ayrisimlar if secim["durum"] == "tek" and len(a["ekler"]) == en_az), None),
            adaylar=sorted({a["kok"] for a in ayrisimlar if len(a["ekler"]) == en_az}),
            aday_ayrisimlar=[{"kok": a["kok"], "tur": a["tur"], "ekler": a["ekler"]} for a in ayrisimlar
                             if len(a["ekler"]) == en_az]))
        kararli.append(adim3.soz_adimi(soz, ayrisimlar, kokses))
    return sozler, kararli


def yuvalar(mesaj, data=None, arsiv=None, araclar=None, ayar=None, net=False):
    """Bir tur. Dönüş: {"metin": ileti, "sozler": [söz kaydı], "kararli": [söz kaydı], "butun": bütün | None,
    "model": MLM turu | None}. data: {ad: metin} (model yuvası için; arayüz datayı kendisi çekmez).
    arsiv verilmezse eğitim adımlarından kurulan arşiv kullanılır (egitim/arsiv/arsiv.json; usta onaylı değildir)."""
    ayar = ayar or json.loads(AYAR.read_text(encoding="utf-8"))
    if not isinstance(mesaj, str) or not mesaj.strip():
        raise ValueError("mesaj")
    if len(mesaj.encode("utf-8")) > ayar["ileti_sinir_bayt"]:
        raise IletiCokBuyuk()
    kokses = kok_zinciri.beceri("kokses-ayir").perform
    sozler, kararli = _ayir(mesaj)
    butun = None
    if kararli and all(k["durum"] == "tek" for k in kararli):
        butunle = adim4.butunle_becerisi()
        butun = dict(butunle({"parcalar": [k["kararli_kok"] for k in kararli]}),
                     degil=butunle({"parcalar": [s["soz"] for s in sozler]})["degil"])
    kurulan = kur(mesaj, sozler, kokses)
    if arsiv is None:
        if "arsiv" not in _BELLEK:
            _BELLEK["arsiv"] = json.loads(ARSIV.read_text(encoding="utf-8"))
        arsiv = _BELLEK["arsiv"]
    if araclar is None:   # eklenmiş beceriler (egitim/araclar.py); işçi ortamı yoksa boş kalır
        if "araclar" not in _BELLEK:
            _BELLEK["araclar"] = arac_kaydi.araclar() if arac_kaydi.KAYIT.is_file() else {}
        araclar = _BELLEK["araclar"]
    try:   # komut modele eğitimdeki söz sınırıyla verilir (noktalama atılmış sözler)
        model = model_zinciri.tur(" ".join(adim.sozler(mesaj)), data or {}, arsiv, araclar)
    except ValueError:
        model = None
    ulak_kurulan = None     # Ulak cevabı kendi kurar: modelin düz yazı sonucu parçalarından yeniden kurulur
    if model and model["durum"] == "gecti" and model["metin"] and not _yapili(model["metin"]):
        ulak_kurulan = kur(model["metin"], _ayir(model["metin"])[0], kokses) or {
            "durum": "bilmiyorum", "neden": "soz-yok", "sira": 0, "bicimler": []}
        ulak_kurulan["kaynak_sozler"] = adim.sozler(model["metin"])
    uretilen = None        # model sonuç vermediyse Ulak kaynaktan tümce üretir
    # Model komutu tanıyıp yöntemini bulduysa (bildiği iş) cevap modelin yolundan gelir; Ulak hafızadan üretmez.
    if not (model and model["durum"] == "gecti" and model["metin"]) and not model_durumu(model)["tanimladi"]:
        uretilen = uret(sozler, data or {}, ayar, net)
    return {"metin": mesaj, "sozler": sozler, "kararli": kararli, "butun": butun, "model": model, "kurulan": kurulan, "uretilen": uretilen,
            "ulak_kurulan": ulak_kurulan,
            "secenekler": secenekler(model, arsiv)}


ADAY_SINIRI = 8      # bir söz için denenecek en çok aday ayrışım (her biri bir çalıştırıcı çağrısıdır)


def kur(mesaj, sozler, kokses):
    """Parçalardan bütün (usta: "kelime işlemci … paketle … RAR MİMARİSİNİ bagla"; "Modele bağla"): her sözün
    ayrışımı (kök, tür, ekler) kökses-ayir ile değinge + kökses + kalan'a ayrılır, tr-soz-kur paketi sözü yeniden
    kurar, rar-butunle sözleri tümceye bütünler (rar/zincir.py).
    Seçim yapılmaz: söz tek ayrışımlıysa o kurulur; değilse en az ekli adayların HEPSİ kurulur ve yalnız hepsi aynı
    sözü veriyorsa söz belli sayılır (hangi aday seçilirse seçilsin sonuç aynıdır). Adayları farklı söz veren söz
    (cok-bicim), ayrışımı olmayan ya da aday sayısı sınırı aşan söz (secim-yok) kurulmaz; o zaman tümce de kurulmaz.
    Dönüş: {"durum": "tamam", "anlam", "butun", "sozler"} | {"durum": "bilmiyorum", "neden", "sira", "bicimler"}."""
    def bilmiyorum(neden, sira, bicimler=()):
        return {"durum": "bilmiyorum", "neden": neden, "sira": sira, "bicimler": list(bicimler)}

    if not sozler:
        return None
    kurulanlar = []
    for sira, s in enumerate(sozler, 1):
        if not 1 <= len(s["aday_ayrisimlar"]) <= ADAY_SINIRI:
            return bilmiyorum("secim-yok", sira)
        sonuclar = []
        for a in s["aday_ayrisimlar"]:
            kok = a["kok"].replace("I", "ı").replace("İ", "i").lower()
            k = kokses({"kok": kok})
            parca = dict({"deginge": k["deginge"], "kokses": k["kokses"], "kalan": k["kalan"]}
                         if k["durum"] == "tamam" else {"deginge": "", "kokses": "", "kalan": kok},
                         tur=a["tur"], ekler=a["ekler"])
            try:
                r = soz_zinciri.soz_kur(parca)
            except ValueError:      # kök harfleri ya da yapısı paketin girdi biçimine uymuyor
                return bilmiyorum("parca-uymuyor", sira)
            if r is None:
                return bilmiyorum("arac-yok", 0)
            if r["durum"] != "tamam":
                return bilmiyorum(r["neden"], sira, r["bicimler"])
            sonuclar.append(r)
        yazilislar = sorted({r["soz"] for r in sonuclar})
        if len(yazilislar) > 1:
            return bilmiyorum("cok-bicim", sira, yazilislar)
        kurulanlar.append(sonuclar[0] if len(sonuclar) == 1 else dict(sonuclar[0], parcalar=[sonuclar[0]["soz"]]))
    bitis = mesaj.rstrip()[-1] if mesaj.rstrip()[-1] in ".?!" else ""
    return soz_zinciri.butunle(kurulanlar, bitis)


def _yol(yontem):
    """Yöntemin adımlarının yazısı: araç adları ve aktarmalar, sırayla."""
    return " > ".join(a["arac"] if a["is"] == "arac" else "aktar(" + a["data"] + ")" for a in yontem["adimlar"])


def secenekler(model, arsiv):
    """Komutun anlamı için arşivdeki bütün yöntemler (gerekliliği karşılansın ya da karşılanmasın):
    [{"ad", "yol", "adim", "karsilandi", "eksik_data", "eksik_arac"}]; anlam yoksa boş liste."""
    if not model:
        return []
    iz = {i["beceri"]: i["sonuc"] for i in model["iz"]}
    anlam = iz.get("mlm-iliskilendir", {}).get("anlam")
    if not anlam:
        return []
    z = {y["ad"]: y for y in iz.get("mlm-gereklilik", {}).get("yontemler", [])}
    return [{"ad": y["ad"], "yol": _yol(y), "adim": len(y["adimlar"]), "karsilandi": z[y["ad"]]["karsilandi"],
             "eksik_data": z[y["ad"]]["eksik_data"], "eksik_arac": z[y["ad"]]["eksik_arac"]}
            for y in arsiv["yontemler"] if y["anlam"] == anlam and y["ad"] in z]


def uret(sozler, data, ayar=None, net=False):
    """Ulak tümce üretir. Kurallar yalnız ustanın dosyasındandır ("Model İşleyiş Tasarımım", 23 Aralık 2026):
      S9 "Girdi ⇒ Komuttur. → Anlam ⇒ Çıktıdır."
      S2 "Soru ⇒ Gramer. Cevap şekli [?] ⇒ Data aktarılır."        komutun eylemi iştir, öteki sözleri konudur;
                                                                   cevap datanın aktarılmasıdır
      S4 "Data ⇒ Anlık çekilir ⇒ Hafızada kullanılır."             kaynak o an data ile verilir ("kaynak" alanı)
                                                                   ve hafızada arşivle (eğitim tümceleri) birlikte durur
      S4 "Girdi: Parça 1 (Data) ... Girdi: Parça α"                data tümcelere, tümceler söze, söz kök ve eke ayrılır
      S4 "Bilmiyorum = Konu hakkında olmayan datada iş yapılmaz."  konuyu taşımayan tümce alınmaz; hiçbiri taşımıyorsa
                                                                   ya da data yoksa "bilmiyorum"
      S1 "X (girdi) ⇒ { Parça 1, 2, ... x } → dağıtık kod → Çıktı" her tümce parçalarından yeniden kurulur
      S2 "Sıralı mantıkla yapılır." / "Ana işlemde (toparlama) ⇒ Birleştirilir."   datadaki sırayla, arka arkaya
      S7 "Sembol₁ + Sembol₂ = Anlam₁ / Sembol₂ + Sembol₁ = Anlam₂"  konu sözleri tümcede komuttaki sırayla geçmelidir;
                                                                   ters sırada geçen tümce başka anlamdır, alınmaz
      S3 "Öncelik yoktur."                                         tümceler arasında seçme ya da sıralama yapılmaz
    Dosyada olmayan hiçbir sınır ya da seçim eklenmez: söz sayısı sınırı yok, sıklık yok.
    Okuma (Claude'un): "konuyu taşımak" = konu sözlerinin kökleri tümcede komuttaki sırayla geçer (arada söz olabilir). Kurulamayan tümce
    (bir sözü iki yazılış veren ya da ayrılamayan) yazılmaz; sayısı bildirilir.
    Dönüş: None (komutta konu yok ya da data verilmedi) | {"durum", "neden", "anlam", "bulunan", "kurulan", "yazilan", "konu"}."""
    eylem = lambda s: bool(s["aday_ayrisimlar"]) and all(a["tur"].split(":")[0] == "V" for a in s["aday_ayrisimlar"])
    konu = [s for s in sozler if not eylem(s)]
    if not konu or not all(s["aday_ayrisimlar"] for s in konu):
        return None      # konu sözü yok ya da ayrılamayan söz var: neyin istendiği belli değil
    net_durumu = None
    if net and not (isinstance(data.get("kaynak"), str) and data["kaynak"].strip()):
        # S4 "[AI SDK] ⇒ Data = Anlık netten çekilir." Başlık: konu sözlerinin kökleri, komuttaki sırayla. Her sözün
        # kökü belli olmalıdır (adaylar tek kökte birleşmeli); değilse başlık seçilmez, netten çekilmez.
        adlar = [sorted({a["kok"] for a in s["aday_ayrisimlar"]}) for s in konu]
        if all(len(a) == 1 for a in adlar):
            try:
                metin = net_kaynagi.cek(" ".join(a[0] for a in adlar))
                net_durumu = "çekildi" if metin else "sayfa yok"
                if metin:
                    data = dict(data, kaynak=metin)
            except net_kaynagi.NetYok:
                net_durumu = "erişilemedi"
        else:
            net_durumu = "başlık belirsiz"
    # Hafıza: o an verilen data ("kaynak") ve ona bağlı arşiv (eğitim tümceleri; egitim/kaynakca.py). Usta:
    # "kural ekleme hafıza da arşivi baglasana". Aynı eşleşme ikisinde de çalışır; önce data, sonra arşiv, sırayla.
    if "kaynakca" not in _BELLEK:
        _BELLEK["kaynakca"] = kaynakca.yukle()
    hafiza = (kaynakca.metinden(data["kaynak"]) if isinstance(data.get("kaynak"), str) and data["kaynak"].strip()
              else []) + _BELLEK["kaynakca"]
    if not hafiza:
        return None      # hafıza boş: Ulak üretmez; satırında modelin nedeni yazılır
    sonuc = {"durum": "bilmiyorum", "neden": None, "anlam": None, "bulunan": 0, "kurulan": 0, "yazilan": 0,
             "konu": [s["soz"] for s in konu], "net": net_durumu}
    kokler = [{kaynakca.kucuk(a["kok"]) for a in s["aday_ayrisimlar"]} for s in konu]
    # S8 "K ⇒ Ne yapmalıyım? ⇒ Leibniz + Q" (usta: "Liebnex=RAR oldu"): K = RAR + Q. Konunun kökleri (Q) tümcenin kök
    # dizisine RAR ile bağlanır mı (rar-baglanir: parçalar aynı sırayla geçer, arada başka parça olabilir). Bu aynı
    # zamanda S7'dir: sıra anlamı belirler. Bir sözün birden çok aday kökü varsa her seçenek ayrı sorulur.
    baglanir = soz_zinciri.beceri("rar-baglanir")

    def sirayla(k):
        saglanan = [kok for soz_kokleri in k["dizi"] for kok in soz_kokleri]
        return bool(saglanan) and any(baglanir({"istenen": list(secenek), "saglanan": saglanan})["baglanir"]
                                      for secenek in itertools.product(*[sorted(kume) for kume in kokler]))

    bulunan = [k for k in hafiza if sirayla(k)]
    yazilan = []
    for k in bulunan:      # aynı tümce hafızada iki kez duruyorsa bir kez yazılır
        if k["kurulan"] and k["kurulan"] not in yazilan:
            yazilan.append(k["kurulan"])
    # S2 "Görevler çeşitli adımlara bölünür. ⇒ Kural dizilimi tanımlanır [Neden-sonuç]. ⇒ Sıralı mantıkla yapılır.
    #     ⇒ Ana işlemde (toparlama) ⇒ Birleştirilir."  Her adımın sonucu bir sonrakinin nedenidir (girdisidir).
    # S1 "Temel parçada → sabit bağıntı" / "İlişki parçada": konunun temel parçası köktür, ilişkisi ekleridir.
    # S8 "V ⇒ Nasıl sıralanacak? ⇒ Q + K = Çıktı": kurulan tümceler hafızadaki sırayla RAR ile bütünlenir
    # (rar-butunle: her parça 1, bağ artı, bütün 1); çıktı o bütünün yazısıdır.
    butun = soz_zinciri.beceri("rar-butunle")({"parcalar": yazilan}) if yazilan else None
    sonuc["butun"] = butun
    sonuc["adimlar"] = [      # S8: Q ⇒ K ⇒ V; her adımın sonucu sonrakinin nedenidir (S2 "[Neden-sonuç]")
        {"adim": "Q ne istiyor", "sonuc": "iş: " + (", ".join(s["soz"] for s in sozler if eylem(s)) or "yok") +
         "; konu: " + " + ".join("/".join(sorted(kume)) for kume in kokler)},
        {"adim": "K ne yapmalıyım", "sonuc": "RAR + Q: " + ("net " + net_durumu + "; " if net_durumu else "") + str(
            len(hafiza)) + " tümce hafızada, " + str(len(bulunan)) + " tümceye konu bağlanıyor, " + str(
            len(yazilan)) + " tümce parçalarından kuruldu"},
        {"adim": "V nasıl sıralanacak", "sonuc": "Q + K = çıktı: " + (
            "bütün " + str(butun["deger"]) + " (" + str(butun["parca_sayisi"]) + " parça, hafızadaki sırayla)"
            if butun else "çıktı yok")}]
    sonuc.update(bulunan=len(bulunan), kurulan=len(yazilan), yazilan=len(yazilan),
                 neden=None if yazilan else ("kurulamadi" if bulunan else "konu-hafizada-yok"))
    if yazilan:
        sonuc.update(durum="tamam", anlam=" ".join(x["parca"] for x in butun["parcalar"]))
    return sonuc


def _yapili(metin):
    """Sonuç bir becerinin yapılı sonucu mu (JSON nesnesi ya da listesi)?"""
    try:
        return isinstance(json.loads(metin), (dict, list))
    except ValueError:
        return False


def ulak(tur):
    """Ulak satırı ve cevabı. Dayanak ustanın sözleri (arayuz/persona/ulak.md, olduğu gibi):
      "yeni persona yaz=>bu persona hepsinden öncelikli=>ulak=>görevi komuta uygun cevap vermek.metin veya çıktı"
      "ulak metni yazar" / "ulak cevabı kendi kursun."
    Ulak cevabı kendi kurar: modelin düz yazı sonucunun sözleri parçalarına ayrılır, tr-soz-kur ile yeniden kurulur ve
    RAR ile tümceye bütünlenir (kur). Cevap "metin"dir ve Ulak'ın kurduğu tümcedir; modelin yazısı kopyalanmaz.
    Bir söz kurulamıyorsa (seçim yok, birden çok yazılış, bilinmeyen kök) Ulak yazmaz: "bilmiyorum" ve nedeni.
    Bir becerinin yapılı sonucu (JSON) söz değildir, kurulmaz; "çıktı" olarak olduğu gibi verilir.
    Model sonuç vermediyse Ulak içerik uydurmaz. Dönüş: {"tur": "metin" | "çıktı" | None, "cevap", "satir"}."""
    model = tur["model"]
    u = tur.get("uretilen")
    if u:      # model sonuç vermedi; Ulak datadan tümce üretti ya da üretemedi
        if u["durum"] == "tamam":
            return {"tur": "metin", "cevap": u["anlam"], "satir": "metin: " + u["anlam"] + " (" + ("net: " + u["net"] + "; " if u.get("net") else "") + "hafıza: " + str(
                u["bulunan"]) + " tümce konuyu taşıyor, " + str(u["kurulan"]) + " kuruldu)"}
        return {"tur": None, "cevap": None, "satir": "bilmiyorum (" + (
            "net: " + u["net"] + "; " if u.get("net") else "") + u["neden"] + (
            ": " + str(u["bulunan"]) + " tümce konuyu taşıyor, hiçbiri kurulamadı" if u["neden"] == "kurulamadi" else "") + ")"}
    if not model or model["durum"] != "gecti" or not model["metin"]:
        neden = model["neden"] if model and model["neden"] else None
        return {"tur": None, "cevap": None, "satir": "bilmiyorum" + (" (" + neden + ")" if neden else "")}
    if _yapili(model["metin"]):
        return {"tur": "çıktı", "cevap": model["metin"], "satir": "çıktı: " + model["metin"]}
    k = tur.get("ulak_kurulan")
    if not k or k["durum"] != "tamam":
        neden = (k["neden"] + (": " + k["kaynak_sozler"][k["sira"] - 1] if k["sira"] else "") + (
            "; " + " | ".join(k["bicimler"]) if k["bicimler"] else "")) if k else "kurulamadi"
        return {"tur": None, "cevap": None, "satir": "bilmiyorum (" + neden + ")"}
    return {"tur": "metin", "cevap": k["anlam"], "satir": "metin: " + k["anlam"]}


def loki(tur):
    """Loki satırı. Dayanak ustanın metni (dil_adim/loki.SKILL.md, olduğu gibi):
      "Her zaman en zor ve en basit çözümü önerir" / "Basitligi sever."
      "…modeli kullanan kullanıcıyı eksik bıraktıgı güvenilir secenegi aktarmaktır.eylem yapmaz.secenek sunar."
      "Ögrenene kadar bekler." / "Ögrendiginde görevini yapar"
    Okuma (Claude'un): seçenekler, komutun anlamı için arşivdeki yöntemlerdir. En basit = en az adımlı, en zor = en
    çok adımlı (adım sayısı eşitse hepsi yazılır). Eksik = kullanıcının vermediği data ve bulunmayan araç; seçenek
    bunlar tamamlanınca uygulanabilir. Anlam ya da yöntem yoksa Loki bekler. Loki seçmez, uygulamaz, arşive yazmaz."""
    sec = tur.get("secenekler") or []
    if not sec:
        return "bekliyor"
    en_az, en_cok = min(s["adim"] for s in sec), max(s["adim"] for s in sec)
    basit = " | ".join(s["yol"] for s in sec if s["adim"] == en_az)
    zor = " | ".join(s["yol"] for s in sec if s["adim"] == en_cok)
    eksik = []   # her seçeneğin kendi eksiği: kullanıcı neyi verirse o seçenek uygulanabilir
    for s in sec:
        parca = ["data " + ad for ad in s["eksik_data"]] + ["araç " + ad for ad in s["eksik_arac"]]
        if parca:
            eksik.append((s["yol"] + ": " if len(sec) > 1 else "") + ", ".join(parca))
    return "en basit: " + basit + "; en zor: " + zor + "; eksik: " + ("; ".join(eksik) or "yok")


def erdem(tur):
    """Erdem satırı. Dayanak ustanın metni (dil_adim/erdem.SKILL.md, olduğu gibi):
      "İş yapar ve ayırt eder.en temel refleks" / "Ve en turarlı seçeneği uygular"
    ve ustanın ölçüsü: en mantıklı seçenek = gerekliliği tam karşılanan yöntem; birden çoksa en az adımlısı;
    hiçbiri karşılamıyorsa "bilmiyorum". Okuma (Claude'un): ayırt etmek = modelin seçimi (mlm-esle); uygulamak =
    seçilen yöntemin adımlarının yürümesi ve çıktının sınamayı geçmesi. Satır modelin yaptığının yazısıdır; Erdem
    ayrıca bir şey seçmez ya da çalıştırmaz."""
    model = tur["model"]
    if not model:
        return "bilmiyorum"
    iz = {i["beceri"]: i["sonuc"] for i in model["iz"]}
    esle = iz.get("mlm-esle")
    if not esle:
        return "bilmiyorum"
    if esle["durum"] == "tamam":
        yol = next((s["yol"] for s in tur.get("secenekler") or [] if s["ad"] == esle["yontem"]), esle["yontem"])
        return "en mantıklı seçenek: " + yol + "; " + ("uyguladı" if model["durum"] == "gecti" else
                                                      "uygulayamadı (" + str(model["neden"]) + ")")
    if esle["neden"] == "gereklilik-karsilanmadi":
        return "gereklilik karşılanmadı, iş yok"
    if esle["neden"] == "esit-adimli-yontemler":
        yollar = [s["yol"] for s in tur.get("secenekler") or [] if s["ad"] in esle["yontemler"]]
        return "eşit adımlı seçenekler, seçim yok: " + " | ".join(yollar)
    return "bilmiyorum"


def model_durumu(model):
    """MLM turundan: {"anladi", "tanimladi", "uyguladi", "eksik_arac", "eksik_data", "neden"}.
    anladi: komut parçalandı ve bir anlama bağlandı; tanimladi: o anlam için yöntem bulundu;
    uyguladi: gereklilik tam karşılandı ve çıktı sınamayı geçti."""
    d = {"anladi": False, "tanimladi": False, "uyguladi": False, "eksik_arac": [], "eksik_data": [], "neden": None}
    if not model:
        return d
    iz = {i["beceri"]: i["sonuc"] for i in model["iz"]}
    d["neden"] = model["neden"]
    d["anladi"] = iz.get("mlm-iliskilendir", {}).get("durum") == "tamam"
    esle = iz.get("mlm-esle", {})
    d["tanimladi"] = d["anladi"] and (esle.get("durum") == "tamam" or esle.get("neden") != "yontem-yok")
    d["uyguladi"] = model["durum"] == "gecti"
    if esle.get("neden") == "gereklilik-karsilanmadi":
        for y in iz["mlm-gereklilik"]["yontemler"]:
            if y["ad"] in esle["yontemler"]:
                d["eksik_arac"] += [a for a in y["eksik_arac"] if a not in d["eksik_arac"]]
                d["eksik_data"] += [a for a in y["eksik_data"] if a not in d["eksik_data"]]
    return d


def bilge(model):
    """Bilge satırı. Dayanak ustanın metni (dil_adim/bilge.SKILL.md, olduğu gibi):
      "Bilge eşittir görevi anlamak tanımlamak ve dogru ise uygulamaktır."
      "Dogruluk eşit değildir.yanlıs komutu uygulamak."
      "Dogruluk bildiğin işi yapmak ve ögrenmektir."
    Okuma (Claude'un; eski arayüzdeki satırın yeni modele karşılığı): anlamak = komut bir anlama bağlandı;
    tanımlamak = o anlam için arşivde yöntem var; doğru ise uygulamak = gereklilik tam karşılandıysa model çıktıyı
    verir, karşılanmadıysa uygulamaz. Bilge işi kendisi yapmaz ve arşive yazmaz; satır modelin durumunun yazısıdır."""
    d = model_durumu(model)
    son = ("bildiği iş, uygular" if d["uyguladi"] else
           "bildiği iş, gereklilik karşılanmadı, uygulamaz" if d["tanimladi"] else "bilmediği iş, uygulamaz")
    return ("görevi anladı" if d["anladi"] else "görevi anlamadı") + "; " + (
        "tanımladı" if d["tanimladi"] else "tanımlayamadı") + "; " + son


def _soz_yazisi(s):
    if s["durum"] == "tek":
        return s["soz"] + " = " + " + ".join(s["parcalar"]) + " (" + s["kok"] + (
            "; " + ", ".join(s["ekler"]) if s["ekler"] else "") + ")"
    if s["durum"] == "kok-belli":
        return s["soz"] + " = " + s["kok"] + " (ek belirsiz)"
    if s["durum"] == "kok-belirsiz":
        return s["soz"] + " = bilmiyorum (" + " | ".join(s["adaylar"]) + ")"
    return s["soz"] + " = bilmiyorum"


def goster(tur, ayar=None):
    """Arayüzün gösterdiği cevap: {"baslik", "metin", "satirlar", "tumce", "yuvalar": etiket -> {"durum", "deger"}}.
    tumce: modelin çıktı metni ya da None."""
    ayar = ayar or json.loads(AYAR.read_text(encoding="utf-8"))
    degerler = {}
    if any(s["durum"] != "bilmiyorum" for s in tur["sozler"]):
        degerler["kök ve ek"] = "; ".join(_soz_yazisi(s) for s in tur["sozler"])
    if any(k["durum"] == "tek" for k in tur["kararli"]):
        degerler["kararlı kök"] = " + ".join(
            k["kararli_kok"] if k["durum"] == "tek" else "bilmiyorum" for k in tur["kararli"])
    if tur["butun"]:
        degerler["bütün"] = str(tur["butun"]["deger"]) + " (" + str(tur["butun"]["parca_sayisi"]) + " parça" + (
            "; değil" if tur["butun"]["degil"] else "") + ")"
    kurulan = tur.get("kurulan")
    if kurulan and kurulan["durum"] == "tamam":
        degerler["kurulan"] = kurulan["anlam"]
    model = tur["model"]
    haber = ulak(tur)
    tumce = haber["cevap"]      # arayüzün cevabı Ulak'ın verdiği cevaptır
    if model and model["durum"] == "gecti" and model["metin"]:
        degerler["model"] = model["metin"]
    metinler = [tur["metin"]]
    if degerler:
        for y in ayar["yuvalar"]:
            deger = degerler.get(y["ad"])
            if deger is None and y["ad"] == "model" and model and model["neden"]:
                d = model_durumu(model)
                eksik = (["araç yok: " + ", ".join(d["eksik_arac"])] if d["eksik_arac"] else []) + (
                    ["data yok: " + ", ".join(d["eksik_data"])] if d["eksik_data"] else [])
                deger = "bilmiyorum (" + ("; ".join(eksik) if eksik else model["neden"]) + ")"
            if deger is None and y["ad"] == "kurulan" and kurulan:
                deger = "bilmiyorum (" + kurulan["neden"] + (
                    ": " + tur["sozler"][kurulan["sira"] - 1]["soz"] if kurulan["sira"] else "") + (
                    "; " + " | ".join(kurulan["bicimler"]) if kurulan["bicimler"] else "") + ")"
            metinler.append(y["ad"] + ": " + (deger if deger is not None else "bilmiyorum"))
        metinler.append("ulak: " + haber["satir"])      # Ulak bütün personalardan önce gelir
        if tur.get("uretilen") and tur["uretilen"].get("adimlar"):      # kural dizilimi: neden ⇒ sonuç
            metinler.append("ulak adımları: " + " ⇒ ".join(
                a["adim"] + " (" + a["sonuc"] + ")" for a in tur["uretilen"]["adimlar"]))
        metinler.append("bilge: " + bilge(model))
        metinler.append("loki: " + loki(tur))
        metinler.append("erdem: " + erdem(tur))
    else:
        metinler.append("bilmiyorum")
    satirlar, sinir = [], ayar["satir_sinir"]
    for metin in metinler:
        satirlar += [metin[i:i + sinir] for i in range(0, len(metin), sinir)]
    return {"baslik": ayar["baslik"], "metin": tur["metin"], "satirlar": satirlar, "tumce": tumce,
            "ulak": haber["satir"] if degerler else None, "cevap_turu": haber["tur"],
            "bilge": bilge(model) if degerler else None, "loki": loki(tur) if degerler else None,
            "erdem": erdem(tur) if degerler else None,
            "yuvalar": {y["etiket"]: {"durum": "gecti" if y["ad"] in degerler else "bilmiyorum",
                                      "deger": degerler.get(y["ad"])} for y in ayar["yuvalar"]}}


if __name__ == "__main__":
    data = dict(a.split("=", 1) for a in sys.argv[2:] if a != "--net")
    for satir in goster(yuvalar(sys.argv[1], data, net="--net" in sys.argv))["satirlar"]:
        print(satir)
