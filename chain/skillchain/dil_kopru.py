"""Dil arayüzü: ileti önce genel katmandan geçer, sonra dört yuvanın etiketi eşleştiriciye sorulur; sonucu arayüz gösterir."""
import json
import os
import threading
import time
from pathlib import Path

from . import kod_dil, yurutucu
from .dil_adim import baglam_surekliligi, bildirme_karsilik, cekim_plani_tr, rol_atama, soru_cevap, tumce_dizme

SECIM = ["esle", "a", ["adaylar"], ["al", ["ad", "a"], "sira"]]
YONERGE = ["degil", ["esit", ["deger"], None]]
KATALOG = Path(__file__).resolve().parent.parent / "dil" / "katalog"


def _kayit(k):
    """Yürütücünün örnek kaydından arayüzün kaydı: durum, çalışan son paket, geçen değer, paketin çıktısı."""
    denemeler = k.get("denemeler") or []
    adimlar = denemeler[-1]["adimlar"] if denemeler else []
    yanit = k.get("son_paket_yaniti") or {}
    return {"cikis": 0 if k["durum"] == "gecti" else 1, "durum": k["durum"] if denemeler or k["durum"] == "gecti"
            else "hata" if k.get("neden") else "bilmiyorum",
            "paket": adimlar[-1]["paket"] if adimlar else None,
            "deger": k.get("deger") if k["durum"] == "gecti" else None,
            "paket_ciktisi": yanit.get("result") if isinstance(yanit.get("result"), dict) else None,
            "neden": k.get("neden"), "kosu": k}


AKTARMA = Path(__file__).resolve().parent.parent / "sunucu" / "dil-aktarma.json"
KOD_BAG = Path(__file__).resolve().parent.parent / "sunucu" / "kod-bag.json"


def baglar(adimlar, dil="tr", tablo=None):
    """Kod sembolü -> bağlaç (skillpack-dil-soylem-bag 0.2.0 islev.py'den aktarıldı; tablo sunucu/kod-bag.json, veri).
    Bağlacı seçmek karardır, karar verici dil arayüzüdür; o yüzden burada durur, yuva paketlerinde değil.
    İlişki yalnız kayıttan: kanit "nedensel" ise nedensel, "cikarim" ise cikarim; değilse kaynaklar doluysa veri,
    boşsa zamansal. nedensel ve cikarim bağı tablonun "kanit" bölümünden, ötekiler "kayit_sembol"ün gösterdiği
    sembolden okunur. Kayıtta olmayan yapının (if, while, return ...) sembolü seçilmez. İlk adımın bağı yoktur."""
    tablo = tablo or json.loads(KOD_BAG.read_text(encoding="utf-8"))
    r = []
    for i, a in enumerate(adimlar):
        k = a.get("kanit")
        il = "nedensel" if k == "nedensel" else "cikarim" if k == "cikarim" else "veri" if a.get("kaynaklar") else "zamansal"
        sembol = tablo["kayit_sembol"].get(il)
        bag = tablo["kanit"][il][dil] if il in tablo["kanit"] else tablo["semboller"][sembol][dil]
        r.append({"sira": a["sira"], "ad": a.get("ad"), "iliski": il, "sembol": sembol, "bag": bag if i else None,
                  "kaynaklar": a.get("kaynaklar") or []})
    return r


class IletiCokBuyuk(Exception):
    """İleti bayt sınırını aşıyor. İleti kesilmez; tur hiç başlamaz."""


def yuvalar(katalog, mesaj, python, hafiza, dil="tr", kural=None):
    """Bir tur. İleti önce genel katmana gider (dil-aktarma.json "genel": text-normalize, beceri çalıştırıcısından);
    çıkan metin dört yuvaya verilir. Arayüz eşleştiriciye dört yuvanın etiketini sorar; her etiket için yürütücü
    S1-S9'u işletir. Dört yuva aynı anda başlar, her biri kendi kolunda, aynı hafıza klasörüyle.
    katalog: arşivlerin ve dizin.json'un klasörü; python: işçi yorumlayıcısı; hafiza: küme hafızalarının kalıcı
    klasörü (küme başına bir dosya; turlar arasında silinmez, sonraki turun sıra çağrısı buradan okur).
    Dönüş: {"genel": kayıt, "metin": genel katmandan çıkan metin ya da None, "yuvalar": etiket -> kayıt,
    "dil", "adimlar", "konusma"}. konusma: tur başındaki konuşma kaydı (konusma_oku); tur sonunda doğrulanmış
    buyruk varsa kayda eklenir (konusma_yaz). adimlar turun kaydıdır: genel katman (sira 1, kaynağı yok) ve çalışan her yuva
    (kaynağı genel katman, çünkü girdisi genel katmandan çıkan metindir). Kayıtta kanit alanı yoktur.
    Yuva kaydında basladi_ms, bitti_ms turun başından itibarendir. Sınırı aşan ileti IletiCokBuyuk verir."""
    kural = kural or json.loads(AKTARMA.read_text(encoding="utf-8"))
    if len(mesaj.encode("utf-8")) > kural["ileti_sinir_bayt"]:
        raise IletiCokBuyuk()
    e, g = kural["eslestirme"], kural["genel"]
    y = yurutucu.Yurutucu(katalog or KATALOG, hafiza, python)
    t0 = time.monotonic()
    try:
        paket = next((k for k in y.dizin.values() if k["ad"] == g["paket"] and k["surum"] == g["surum"]), None)
        kod, yanit = y.cagir(paket, dict(g["girdi"], text=mesaj), "genel") if paket else (4, {})
        metin = (yanit.get("result") or {}).get(g["alan"]) if kod == 0 and yanit.get("ok") is True else None
        genel = {"durum": "gecti" if isinstance(metin, str) else "hata", "paket": g["paket"], "cikis": kod,
                 "basladi_ms": 0, "bitti_ms": round((time.monotonic() - t0) * 1000), "cagrilar": list(y.cagrilar)}
        konusma = konusma_oku(y.hafiza_klasoru)
        if not isinstance(metin, str):   # genel katmandan geçmeyen ileti yuvalara verilmez
            return {"genel": genel, "metin": None, "yuvalar": {}, "dil": dil, "adimlar": [], "konusma": konusma}
        # Sembolik dil (C): ileti kod_dil dilbilgisine uyuyorsa yuvalara kodun adları verilir (argümanlar, sonra işlevler);
        # rolü sözdizimi verir, sözcükleri yuvalar.
        kod = kod_dil.ayristir(metin)
        yuva_metni = " ".join(kod_dil.adlar(kod)) if kod else metin
        girdi = {alan: (dil if kaynak == "dil" else yuva_metni) for alan, kaynak in e["girdi"].items()}
        sonuc, isler = {}, []

        def kos(yv):
            # Usta: "her yuvaya bir işlev tanımla, eş zamanlı işlet, hafıza aynı".
            kol = y.kol(y.hafiza_klasoru)
            ornek = {"kume": e["kume"], "sorgu": dict(e["sorgu"], cikti=yv["cikti"]),
                     "ornek": {"girdi": girdi, "vektor": {"secim": SECIM, "yonerge": YONERGE}}}
            basla = time.monotonic()
            try:
                k = _kayit(kol.ornek_kos("yuva-" + yv["cikti"], ornek))
            except Exception as hata:   # bir yuvanın hatası ötekileri durdurmaz
                k = {"cikis": 1, "durum": "hata", "paket": None, "deger": None, "paket_ciktisi": None,
                     "neden": type(hata).__name__, "kosu": {"cagrilar": [], "denemeler": []}}
            k["basladi_ms"], k["bitti_ms"] = round((basla - t0) * 1000), round((time.monotonic() - t0) * 1000)
            sonuc[yv["cikti"]] = k
        for yv in e["yuvalar"]:
            isler.append(threading.Thread(target=kos, args=(yv,)))
        for i in isler:
            i.start()
        for i in isler:
            i.join()
        adimlar = [{"sira": 1, "ad": "genel", "kaynaklar": []}]
        adimlar += [{"sira": n, "ad": yv["ad"], "kaynaklar": ["genel"]} for n, yv in enumerate(e["yuvalar"], 2)]
        tur = {"genel": genel, "metin": metin, "yuvalar": {yv["cikti"]: sonuc[yv["cikti"]] for yv in e["yuvalar"]},
               "dil": dil, "adimlar": adimlar, "konusma": konusma, "kod": kod}
        if kod:   # kod çevirisi konuşma kaydına buyruk yazmaz
            return tur
        konusma_yaz(y.hafiza_klasoru, konusma, _kur(tur, kural)[1])
        return tur
    finally:
        y.kapat()


PERSONA = "bilge"   # eski akışın planındaki varsayılan arketip (sohbet-plani.json "varsayilan_persona"); usta onayı yok


KONUSMA = "dil-konusma.kayit"   # kalıcı hafıza klasöründe; küme hafızası (*.json) doğrulayıcıya gittiği için ayrı dosya


def konusma_oku(hafiza):
    """Konuşmanın kaydı: {"kayit": [{"eylem", "nesne"}], "baglam": None ya da {"nesne", "dogrulandi", "kok",
    "ad_cekimi"}}. Dosya yoksa boş kayıt. Hafıza klasörü başına tek konuşma vardır."""
    dosya = Path(hafiza) / KONUSMA
    return json.loads(dosya.read_text(encoding="utf-8")) if dosya.exists() else {"kayit": [], "baglam": None}


def konusma_yaz(hafiza, konusma, buyruk):
    """Turun doğrulanmış buyruğunu (varsa) kayda ekler ve bağlamı o buyruğun nesnesi yapar. buyruk None ise yazmaz.
    "Doğrulanmış" burada şudur: tümce kuruldu ve oyun, anlam, nesne yuvalarının üçü de doğrulayıcıdan geçti.
    Kayıt buyruğun verildiğini gösterir, işin yapıldığını göstermez: arayüz işi yapmaz."""
    if buyruk is None:
        return
    kayit = list(konusma["kayit"])
    for e in buyruk["eylemler"]:
        k = {"eylem": e, "nesne": buyruk["nesne"]["kavram"]}
        if k not in kayit:
            kayit.append(k)
    yeni = {"kayit": kayit, "baglam": {"nesne": {a: buyruk["nesne"][a] for a in ("kavram", "sozcuk")}, "dogrulandi": True,
                                       "kok": buyruk["kok"], "ad_cekimi": buyruk["ad_cekimi"]}}
    hedef = Path(hafiza) / KONUSMA
    gecici = hedef.with_suffix(".yeni")
    gecici.write_text(json.dumps(yeni, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    os.chmod(gecici, 0o400)
    os.replace(gecici, hedef)


def tumce(tur, kural=None):
    """Cevap tümcesi ya da None (bkz. _kur)."""
    return _kur(tur, kural)[0]


def _kur(tur, kural=None):
    """Cevap tümcesini kurar. Dönüş: (tümce ya da None, kayda geçecek doğrulanmış buyruk ya da None).
    Karar ve birleştirme arayüzdedir (dil_adim: baglam_surekliligi, rol_atama, soru_cevap, bildirme_karsilik,
    cekim_plani_tr, tumce_dizme; betikler olduğu gibi). Sözcükler dört yuvanın aynı turdaki çıktısından seçilir:
    oyun (selam, fiil_cekimi, ek_cozumleme), anlam (kokler), nesne (nesne, ad_cekimi), öznel (persona). Paket
    yeniden çağrılmaz. Betiklerin sabit soru tümceleri kullanılmaz; adım "kesin" değilse tümce yoktur (None).
    Önceki turun bağlamı ve soru_cevap'ın kaydı konuşma kaydından gelir (tur["konusma"]). Nesne önceki turdan
    geliyorsa kökü ve çekim tablosu da kayıttan alınır (bu turun yuvaları o sözcüğü görmedi).
    Bildirme ve ünlemde karşılık bildirme_karsilik adımındandır: öznel yuvanın önerisi varsa tümce odur.
    Soruda ağaç soru_cevap adımından geçer; soru ekleri oyun yuvasının ilk iş sözcüğünün ek çözümlemesidir.
    Persona işareti yalnız selamda kullanılır: buyruk, soru ve bildirmedeki işaret (ör. "peki", "evet")
    iletide geçmeyen sabit sözcüktür, cevaba yazılmaz (kural 2 ve 28).
    Arayüz işi yapmaz: kurulan tümce yalnız yazıdır."""
    kural = kural or json.loads(AKTARMA.read_text(encoding="utf-8"))
    dil = tur.get("dil", "tr")
    if dil != "tr":
        return None, None
    if tur.get("kod"):   # sembolik dil -> gündelik dil (kod_dil); semboller kod-bag.json tablosundan
        pc = {y["ad"]: ((tur["yuvalar"].get(y["cikti"]) or {}).get("paket_ciktisi") or {}) for y in kural["eslestirme"]["yuvalar"]}
        return kod_dil.cevir(tur["kod"], json.loads(KOD_BAG.read_text(encoding="utf-8")), pc.get("oyun", {}),
                             pc.get("anlam", {}), pc.get("nesne", {}), dil), None
    c, gecti = {}, {}
    for y in kural["eslestirme"]["yuvalar"]:
        k = tur["yuvalar"].get(y["cikti"]) or {}
        c[y["ad"]] = (k.get("paket_ciktisi") or {}) if k.get("durum") in ("gecti", "bilmiyorum") else {}
        gecti[y["ad"]] = k.get("durum") == "gecti"
    oyun, anlam, nesne = c.get("oyun", {}), c.get("anlam", {}), c.get("nesne", {})
    persona = (c.get("öznel", {}).get("persona") or {}).get(PERSONA) or {}
    konusma = tur.get("konusma") or {"kayit": [], "baglam": None}
    if (oyun.get("selam") or {}).get("selam"):
        isaret = (persona.get("selam") or {}).get("isaret")
        if not isaret:
            return None, None
        return tumce_dizme.islev_cagri({"dil": dil, "ogeler": [{"rol": "selam", "sozcuk": isaret}]}).get("tumce"), None
    if oyun.get("tur") in ("bildirme", "unlem"):
        return bildirme_karsilik.islev_cagri({"oznel": c.get("öznel", {})})["tumce"], None
    n, onceki = nesne.get("nesne"), konusma["baglam"]
    if "oyun" not in oyun or (n is not None and "kavram" not in n):   # ilişki türü nesnede kavram yok (betik satır 21)
        return None, None
    sure = baglam_surekliligi.islev_cagri({"dil": dil, "nesne": n, "baglam": onceki and {
        "nesne": onceki["nesne"], "dogrulandi": onceki["dogrulandi"]}})
    if sure["durum"] != "kesin":
        return None, None
    kokler, ad_tablo = dict(anlam.get("kokler") or {}), dict(nesne.get("ad_cekimi") or {})
    if sure["kaynak"] == "onceki-tur":
        kokler[sure["nesne"]["sozcuk"]] = onceki["kok"]
        ad_tablo[onceki["kok"]] = onceki["ad_cekimi"]
    rol = rol_atama.islev_cagri({"dil": dil, "oyun": oyun["oyun"], "tur": oyun.get("tur"), "nesne": sure["nesne"],
                                 "kokler": kokler})
    if rol["durum"] != "kesin":
        return None, None
    agac = rol["agac"]
    if oyun.get("tur") == "soru":
        isler = [o["sozcuk"] for o in oyun["oyun"] if o["islev"].endswith("-is")]
        ek = ((oyun.get("ek_cozumleme") or {}).get(isler[0]) or {}).get("ekler") or [] if isler else []
        agac = soru_cevap.islev_cagri({"agac": agac, "soru_ekleri": [{"ad": x["ad"], "ek": x["ek"]} for x in ek],
                                       "kayit": konusma["kayit"]})["agac"]
    if agac["kip"] is None:
        return None, None
    ogeler = []
    for cagri in cekim_plani_tr.islev_cagri({"agac": agac})["cagrilar"]:
        g = cagri["girdi"]
        if cagri["alan"] == "cekim":
            s = (((oyun.get("fiil_cekimi") or {}).get(g["fiil"]) or {}).get(g["zaman"]) or {}).get(g["kisi"], {}) \
                .get("olumsuz" if g["olumsuz"] else "olumlu")
        else:
            s = (ad_tablo.get(g["kok"]) or {}).get("+".join(g["ekler"]) or "yalin")
        if not s:
            return None, None
        ogeler.append({"rol": cagri["rol"], "sozcuk": s})
    kurulan = tumce_dizme.islev_cagri({"dil": dil, "ogeler": ogeler}).get("tumce")
    buyruk = None
    if kurulan and oyun.get("tur") == "emir" and gecti.get("oyun") and gecti.get("anlam") and gecti.get("nesne"):
        kok = rol["agac"]["nesne"]["kok"]
        buyruk = {"eylemler": [e["kavram"] for e in rol["agac"]["eylemler"]], "nesne": sure["nesne"], "kok": kok,
                  "ad_cekimi": ad_tablo.get(kok) or {}}
    return kurulan, buyruk


def goster(tur, kural=None):
    """Dil arayüzünün gösterdiği cevap. Cevapta yalnız iletinin sözcükleri, yuva adları ve yuvaların değerleri vardır;
    sabit tümce yoktur. dil-aktarma.json'daki 29 cevap kuralı ("kurallar") cevaba yazılmaz; cevap onlara uyar
    (kural numaraları parantez içinde). İlk satır iletidir (3). Sonra her yuva için bir satır: "<yuva adı>: <yerleri>";
    bağlaç seçimi (baglar; tablo sunucu/kod-bag.json) dönüşte "baglar" alanında durur, satıra yazılmaz
    (yuvalar aynı anda koşar; "Ardından" yanıltıyordu). Yuva satırlarından sonra "tümce: <kurulan tümce>" satırı
    gelir (tumce); kurulamadıysa yeri "bilmiyorum"dur;
    boş kalan her yere "bilmiyorum" yazılır (26; öznel durum yoksa öneri verilmez, yeri "bilmiyorum"dur: 22).
    Hiçbir yuva hiçbir yeri doldurmadıysa iletiden sonra yalnız "bilmiyorum" yazılır ve cevap biter (29).
    Uzun satır sınırda bölünür, kısaltılmaz.
    Dönüş: {"baslik", "metin", "satirlar", "baglar", "tumce", "yuvalar": etiket -> durum, paket, değer}."""
    kural = kural or json.loads(AKTARMA.read_text(encoding="utf-8"))
    esles, yv = tur["yuvalar"], kural["eslestirme"]["yuvalar"]
    degerler = {y["ad"]: [_yer(kural["yerler"][a], esles) for a in y["yerler"]] for y in yv}
    metinler = [tur["metin"]] if tur["metin"] else []
    secilen = baglar(tur.get("adimlar") or [], tur.get("dil", "tr"))
    kurulan = tumce(tur, kural)
    if kurulan or any(d is not None for parca in degerler.values() for d in parca):
        metinler += [ad + ": " + "; ".join(d if d is not None else "bilmiyorum" for d in parca)
                     for ad, parca in degerler.items()]
        metinler.append("tümce: " + (kurulan or "bilmiyorum"))
    else:
        metinler.append("bilmiyorum")
    satirlar, sinir = [], kural["satir_sinir"]
    for metin in metinler:
        satirlar += [metin[i:i + sinir] for i in range(0, len(metin), sinir)]
    return {"baslik": kural["baslik"], "metin": tur["metin"], "satirlar": satirlar, "baglar": secilen, "tumce": kurulan,
            "yuvalar": {y["etiket"]: {a: (esles.get(y["cikti"]) or {}).get(a) for a in ("durum", "paket", "deger")}
                        for y in yv}}


def _yer(y, esles):
    """Bir yerin değeri: yuvanın geçen değerinden, yerin tanımındaki yol ve süzgeçle. Değer yoksa None."""
    k = esles.get(y["cikti"]) or {}
    if k.get("durum") != "gecti":
        return None
    v = k["deger"]
    if isinstance(v, list):
        v = [x for x in v if isinstance(x, dict) and ("islev_icerir" not in y or y["islev_icerir"] in x.get("islev", ""))
             and ("islev_biter" not in y or x.get("islev", "").endswith(y["islev_biter"]))]
        v = [x.get(y["yol"]) for x in v] if "yol" in y else v
    elif "yol" in y:
        v = v.get(y["yol"]) if isinstance(v, dict) else None
    if isinstance(v, list):
        v = ", ".join(str(x) for x in v if x is not None)
    return str(v) if v not in (None, "") else None
