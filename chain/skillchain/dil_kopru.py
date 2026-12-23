"""Dil arayüzü: ileti önce genel katmandan geçer, sonra dört yuvanın etiketi eşleştiriciye sorulur; sonucu arayüz gösterir."""
import datetime
import json
import threading
import time
from pathlib import Path

from . import kod_dil, leibniz, yurutucu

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


def yuvalar(katalog, mesaj, python, hafiza, dil="tr", kural=None, _ic=False):
    """Bir tur. İleti önce genel katmana gider (dil-aktarma.json "genel": text-normalize, beceri çalıştırıcısından);
    çıkan metin dört yuvaya verilir. Arayüz eşleştiriciye dört yuvanın etiketini sorar; her etiket için yürütücü
    S1-S9'u işletir. Dört yuva aynı anda başlar, her biri kendi kolunda, aynı hafıza klasörüyle.
    katalog: arşivlerin ve dizin.json'un klasörü; python: işçi yorumlayıcısı; hafiza: küme hafızalarının kalıcı
    klasörü (küme başına bir dosya; turlar arasında silinmez, sonraki turun sıra çağrısı buradan okur).
    Dönüş: {"genel": kayıt, "metin": genel katmandan çıkan metin ya da None, "yuvalar": etiket -> kayıt,
    "dil", "adimlar", "kod"}. kod: ileti sembolik dilse (C) ayrıştırılmış deyimler, değilse None. adimlar turun kaydıdır: genel katman (sira 1, kaynağı yok) ve çalışan her yuva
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
        if not isinstance(metin, str):   # genel katmandan geçmeyen ileti yuvalara verilmez
            return {"genel": genel, "metin": None, "yuvalar": {}, "dil": dil, "adimlar": [], "kod": None}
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
        # Gündelik tümce -> C (deney; usta: "kelimerleri ve sembolleri kod diline eşlestirelim"): ileti sembolik dil
        # değilse ve tanımı ya da data cevabı yoksa, kelimeler Leibniz sayılarıyla kod parçalarına eşlenir
        # (skillchain/leibniz.py). C çıkarsa tur o C ile baştan yürür (Bilge, Loki, Erdem yolu); çıkmazsa eşleşmeyen
        # kelimenin adı kayda girer. Üretilen C derlenmez, çalıştırılmaz.
        gundelik = None
        if not kod and not _ic:
            on = {"genel": genel, "metin": metin, "yuvalar": sonuc, "dil": dil, "kod": None, "data": {"tarih": datetime.date.today().isoformat()}}
            if not tumce(on, kural):
                pc0 = {yv["ad"]: ((sonuc.get(yv["cikti"]) or {}).get("paket_ciktisi") or {}) for yv in e["yuvalar"]}
                gundelik = leibniz.gundelik_c(metin, pc0.get("oyun", {}), pc0.get("anlam", {}), dil)
                if gundelik["c"] and kod_dil.ayristir(gundelik["c"]):
                    ic = yuvalar(katalog, gundelik["c"], python, hafiza, dil, kural, _ic=True)
                    ic["gundelik"] = dict(gundelik, ileti=metin)
                    return ic
        tur = {"genel": genel, "metin": metin, "yuvalar": {yv["cikti"]: sonuc[yv["cikti"]] for yv in e["yuvalar"]},
               "dil": dil, "adimlar": adimlar, "kod": kod, "ogrenilen": ogrenilen_oku(y.hafiza_klasoru),
               "ogrenilen_adim": adimlar_oku(y.hafiza_klasoru),
               "data": {"tarih": datetime.date.today().isoformat()},   # data: cihazın tarihi, turun kaydında
               "gundelik": gundelik}
        _pc = {yv["ad"]: ((tur["yuvalar"].get(yv["cikti"]) or {}).get("paket_ciktisi") or {}) for yv in e["yuvalar"]}
        if not kod and data_cevap(tur, _pc) and tumce(tur, kural) == data_cevap(tur, _pc):   # kullanılan data hafıza klasörüne de yazılır (dil-data.kayit)
            with open(Path(y.hafiza_klasoru) / DATA_KAYIT, "a", encoding="utf-8") as f:
                f.write(json.dumps({"ileti": metin, "data": tur["data"], "cevap": tumce(tur, kural)}, ensure_ascii=False) + "\n")
        # Öğrenme (usta, 23 Ara 2026: "Öğrenmeyi ekle"): iletinin paragrafı kurulduysa işleri kayda girer; bu turun
        # cevabı tur başındaki kayda (tur["ogrenilen"]) göre verilir, yani iş ikinci görüşte bilinir.
        if kod and tumce(tur, kural):
            ogren(y.hafiza_klasoru, tur["ogrenilen"], kod_dil.isler(kod))
        # Erdem uygular (usta, 23 Ara 2026: "Erdem uygular"): seçilen yoldaki her iş, onu karşılayan paket katalogda
        # varsa Runner üzerinden çalıştırılır ve gerçek çıktısı kayda girer; yoksa "bilmiyorum" (uygulanmış sayılmaz).
        # Karşılama: Leibniz (istenen | sağlanan; sayılar dil-leibniz.json "paketler", deney verisi). Yalnız genel katmanın
        # paketi (dil-aktarma.json "genel": metni okur, hesaplar; dosya yazmaz, silmez, ağa çıkmaz) çalıştırılır; girdisi
        # o kayıttaki girdi ve işin argümanlarıdır. Başka paket çalıştırılmaz.
        # Puanda Erdem'in "bilmiyorum"u (seçemedi ya da uygulayamadı) da bilmiyorum sayılır.
        tur["erdem"] = None
        yol = kod_dil.erdem_yol(kod) if kod else None
        if yol:
            tur["erdem"] = []
            for d in yol:
                if d["tur"] != "cagri":
                    continue
                # Leibniz'e bağlı: işin istediği sayı (eylemin özelliği) paketin sağladığı sayıyı bölüyorsa paket seçilir.
                lz = leibniz.veri()
                ister = leibniz.sayi([d["islev"]], lz) if d["islev"] in lz["ozellikler"] else None
                pk = paket if paket and ister and leibniz.karsilar(ister, leibniz.sayi(lz["paketler"].get(g["paket"], []), lz)) else None
                if pk is None:
                    tur["erdem"].append({"is": [d["islev"]] + list(d["arg"]), "durum": "bilmiyorum", "cikti": None})
                    continue
                ek, ey = y.cagir(pk, dict(g["girdi"], text=" ".join(d["arg"])), "erdem")
                tamam = ek == 0 and ey.get("ok") is True
                tur["erdem"].append({"is": [d["islev"]] + list(d["arg"]), "durum": "uygulandi" if tamam else "hata", "paket": pk["ad"],
                                     "cikti": (ey.get("result") or {}).get(g["alan"]) if tamam else None})
        erdem_bilmiyor = bool(kod) and (yol is None or any(i["durum"] == "bilmiyorum" for i in tur["erdem"] or []))
        tur["puan"] = puanla(y.hafiza_klasoru, tur, tumce(tur, kural) and not erdem_bilmiyor)
        return tur
    finally:
        y.kapat()


OGRENME = "dil-ogrenme.kayit"
DATA = Path(__file__).resolve().parent.parent / "sunucu" / "dil-data.json"
DATA_KAYIT = "dil-data.kayit"
PUAN = "dil-puan.kayit"


def puanla(hafiza, tur, kurulan):
    """Yapılan işin puanı (usta, isleyis.SKILL.md sayfa 3: "Dil yerine yapılan işi puanla"; "hata / iş").
    Her tur bir iştir. hata: genel katmanın ya da bir yuvanın "hata" durumu. bilmiyorum: cevap kurulamadı; hatadan
    ayrı sayılır. Sayılar hafıza klasöründeki dil-puan.kayit dosyasında birikir. Metindeki "98,9" sınırı uygulanmaz."""
    p = Path(hafiza) / PUAN
    k = json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {"is": 0, "hata": 0, "bilmiyorum": 0}
    hata = tur["genel"]["durum"] == "hata" or any(v.get("durum") == "hata" for v in tur["yuvalar"].values())
    k = {"is": k["is"] + 1, "hata": k["hata"] + int(hata), "bilmiyorum": k["bilmiyorum"] + int(not hata and not kurulan)}
    p.write_text(json.dumps(k, sort_keys=True) + "\n", encoding="utf-8")
    return k


def data_cevap(tur, pc):
    """Soruya data ile cevap (usta, isleyis.SKILL.md sayfa 2: "Soru ⇒ Gramer. Cevap şekli ⇒ Data aktarılır").
    Soruyu yuvalar tanır, söyleniş değil: oyun yuvası tur "soru" ve sorulan konunun kavramını, anlam yuvası yönün
    alanını verir; üçü sunucu/dil-data.json'daki bir kalıba uyarsa kalıbın X yeri datayla dolar. Data turun
    kaydındadır (tur["data"], yuvalar() cihazın tarihini oraya yazar); kayıtta data yoksa cevap yoktur (None)."""
    oyun, anlam = pc.get("oyun", {}), pc.get("anlam", {})
    konu = [o.get("kavram") for o in oyun.get("oyun", []) if o.get("islev") == "sorulan-konu"]
    tablo = json.loads(DATA.read_text(encoding="utf-8"))
    # Leibniz'e bağlı: turun sağladığı sayı (soru türü, sorulan konular, yön alanları) kalıbın istediği sayıya
    # tam bölünüyorsa kalıp seçilir (leibniz.karsilar; sayılar sunucu/dil-leibniz.json).
    lz = leibniz.veri()
    var = [o for o in ([oyun.get("tur")] + konu + list((anlam.get("yon") or {}).get("alanlar", []))) if o in lz["ozellikler"]]
    saglanan = leibniz.sayi(list(dict.fromkeys(var)), lz)
    for k in tablo["kaliplar"]:
        if leibniz.karsilar(leibniz.sayi(lz["kaliplar"][k["leibniz"]], lz), saglanan):
            tarih = (tur.get("data") or {}).get("tarih")
            if k["data"] == "cihaz-tarihi-gun" and tarih:
                return k["kalip"].replace("{x}", tablo["gunler"][datetime.date.fromisoformat(tarih).weekday()])
    return None


def ogrenilen_oku(hafiza):
    """Öğrenme kaydı: hafıza klasöründeki dil-ogrenme.kayit; öğrenilmiş işlerin listesi ([eylem, nesne...]). Yoksa []."""
    p = Path(hafiza) / OGRENME
    return json.loads(p.read_text(encoding="utf-8"))["isler"] if p.is_file() else []


def adimlar_oku(hafiza):
    """Öğrenilmiş adımlar: [eylem, girdi sayısı]. Adım işin girdisinden ayrılmış parçasıdır (eğitim.SKILL.md sayfa 1:
    "Yapılan işin nasıl yapılacağı basit parçalar ile ayrıştırılıp ADIMA dönüştürülür ... Girdi farklı olsa bile
    çıktı o adımla işler"). Kayıt yoksa ya da eski biçimdeyse (yalnız "isler") işlerden türetilir."""
    p = Path(hafiza) / OGRENME
    if not p.is_file():
        return []
    k = json.loads(p.read_text(encoding="utf-8"))
    return k.get("adimlar") or [list(a) for a in dict.fromkeys((i[0], len(i) - 1) for i in k["isler"])]


def ogren(hafiza, onceki, yeni):
    """Tanımlanmış (paragrafı kurulmuş) iletinin işlerini ve adımlarını kayda ekler. Küme hafızasına dokunmaz."""
    hepsi = onceki + [i for i in yeni if i not in onceki]
    eski = adimlar_oku(hafiza)
    adim = eski + [a for a in dict.fromkeys((i[0], len(i) - 1) for i in yeni) if list(a) not in eski]
    adim = [list(a) for a in adim]
    if hepsi != onceki or adim != eski:
        (Path(hafiza) / OGRENME).write_text(json.dumps({"isler": hepsi, "adimlar": adim}, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def tumce(tur, kural=None):
    """Cevap tümcesi ya da None. Arayüzün tek tümce işi sembolik dili (C) gündelik dile çevirmektir (kod_dil):
    semboller sunucu/kod-bag.json tablosundan, sözcükler oyun, anlam ve nesne yuvalarının aynı turdaki çıktısından.
    İleti sembolik dil değilse tümce yoktur (None). Arayüz işi yapmaz: kurulan tümce yalnız yazıdır."""
    kural = kural or json.loads(AKTARMA.read_text(encoding="utf-8"))
    if tur.get("dil", "tr") != "tr":
        return None
    # Ustanın tanımı (kod-bag.json "tanimlar"): sembolik ileti tabloda varsa karşılığı ustanın sözüdür, olduğu gibi.
    tanim = json.loads(KOD_BAG.read_text(encoding="utf-8")).get("tanimlar", {})
    anahtar = "".join((tur.get("metin") or "").split()).rstrip(";").lower()
    if anahtar and not anahtar.startswith("_") and anahtar in tanim:
        return tanim[anahtar]
    pc = {y["ad"]: ((tur["yuvalar"].get(y["cikti"]) or {}).get("paket_ciktisi") or {}) for y in kural["eslestirme"]["yuvalar"]}
    if not tur.get("kod"):
        return data_cevap(tur, pc)
    return kod_dil.cevir(tur["kod"], json.loads(KOD_BAG.read_text(encoding="utf-8")), pc.get("oyun", {}),
                         pc.get("anlam", {}), pc.get("nesne", {}), tur.get("dil", "tr"))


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
    gd = tur.get("gundelik")
    if gd:   # gündelik tümce -> C: her eşleşmede iki sayı (istenen | sağlanan)
        metinler = ([gd["ileti"]] if gd.get("ileti") else metinler[:1])
        metinler += ["leibniz: " + z["kelime"] + " -> " + z["parca"] + " (sayı " + str(z["istenen"]) + "; " + z["kaynak"] + ")"
                     for z in gd["eslesmeler"]]
        if gd.get("anlam") and gd["anlam"]["sira"]:   # anlam: sıra ve küme başına çarpım
            metinler.append("anlam: sıra " + " ".join(str(n) for _, n in gd["anlam"]["sira"]) + "; çarpım "
                            + ", ".join(k + " " + str(n) for k, n in gd["anlam"]["carpim"].items()))
        metinler.append("kod: " + (gd["c"] if gd["c"] else "çelişki: " + gd["celiski"] if gd.get("celiski") else "bilmiyorum: " + str(gd["bilinmeyen"])))
    secilen = baglar(tur.get("adimlar") or [], tur.get("dil", "tr"))
    kurulan = tumce(tur, kural)
    if kurulan or any(d is not None for parca in degerler.values() for d in parca):
        metinler += [ad + ": " + "; ".join(d if d is not None else "bilmiyorum" for d in parca)
                     for ad, parca in degerler.items()]
        # Sembolik dilin çevirisi paragraf metnidir (deyimler sırayla, tablonun bağlarıyla bağlı tümceler).
        tanimli = "".join((tur.get("metin") or "").split()).rstrip(";").lower() in json.loads(KOD_BAG.read_text(encoding="utf-8")).get("tanimlar", {})
        metinler.append(("paragraf: " if tur.get("kod") or tanimli else "tümce: ") + (kurulan or "bilmiyorum"))
        # Metinlerin uygulaması (usta, 23 Ara 2026: "Metni uygulat"). Hangi tümcenin neye bağlandığı Claude'un okumasıdır.
        # Bilge (dil_adim/bilge.SKILL.md): "görevi anlamak tanımlamak ve dogru ise uygulamaktır"; "Dogruluk bildiğin işi
        # yapmak ve ögrenmektir". anlamak: ileti sembolik dil olarak ayrıştı; tanımlamak: paragraf kuruldu; doğru: bilinen
        # iş (paragrafın her sözcüğü yuvalardan geldi). Arayüz işi yapmaz: "uygular" yalnız hükümdür, yazıdır.
        # öğrendi / bildiği iş: iletideki her iş tur başındaki öğrenme kaydında var (daha önce tanımlanmış görüldü).
        anladi = bool(tur.get("kod"))
        isler = kod_dil.isler(tur["kod"]) if anladi else []
        # Adım: işin girdisinden ayrılmış parçası [eylem, girdi sayısı]. Adım öğrenildiyse girdi farklı olsa da bilinir.
        ayni = bool(isler) and all(i in tur.get("ogrenilen", []) for i in isler)
        bildi = bool(isler) and bool(kurulan) and all([i[0], len(i) - 1] in tur.get("ogrenilen_adim", []) for i in isler)
        metinler.append("bilge: " + ("görevi anladı" if anladi else "görevi anlamadı") + "; "
                        + ("tanımladı" if kurulan else "tanımlayamadı") + "; "
                        + (("bildiği iş, uygular" if ayni else "bildiği adım, yeni girdi, uygular") if bildi else "ilk kez gördü, öğrendi, uygulamaz" if anladi and kurulan and isler
                           else "bilmediği iş, uygulamaz, öğrenemedi"))
        lk = None
        if bildi:
            pc = {y["ad"]: ((esles.get(y["cikti"]) or {}).get("paket_ciktisi") or {}) for y in yv}
            lk = kod_dil.loki(tur["kod"], json.loads(KOD_BAG.read_text(encoding="utf-8")), pc.get("oyun", {}),
                              pc.get("anlam", {}), pc.get("nesne", {}), tur.get("dil", "tr"))
        metinler.append(("loki: bekliyor, şimdi öğrendi" if anladi and kurulan and isler else "loki: bekliyor, öğrenemedi") if not lk else

                        "loki: en basit: " + (lk["basit"] or "bilmiyorum") + "; en zor: " + (lk["zor"] or "bilmiyorum")
                        + "; eksik: " + (" | ".join(lk["eksik"]) or "yok"))
        # Erdem (dil_adim/erdem.SKILL.md; usta: "erdem personası ekle uygulayıcı o"): Loki seçenek sunar, Erdem
        # gerekliliği tam karşılanan yolu seçer (kod_dil.erdem_yol); yoksa "bilmiyorum". Arayüz işi yapmaz:
        # seçilen yol yazıdır, mastarla yazılır.
        if anladi and kurulan:
            yol = kod_dil.erdem_yol(tur["kod"])
            pc = {y["ad"]: ((esles.get(y["cikti"]) or {}).get("paket_ciktisi") or {}) for y in yv}
            # Bilge'nin çıkarımı: koşulu iletinin verisi kesinleştirdiyse öncüller ve sonuç, tablonun "cikarim" sözüyle
            # (kod-bag.json kanit.cikarim) bağlanır. Koşul yoksa yalnız sıra vardır, çıkarım sözü yazılmaz.
            ck, tb = kod_dil.cikarim(tur["kod"]), json.loads(KOD_BAG.read_text(encoding="utf-8"))
            cev = lambda ds: kod_dil.cevir(ds, tb, pc.get("oyun", {}), pc.get("anlam", {}), pc.get("nesne", {}), tur.get("dil", "tr"))
            if ck is None:
                metinler.append("bilge çıkarım: bilmiyorum")
            elif ck["kosul"] and ck["yol"] and cev(ck["onculler"]) and cev(ck["yol"]):
                s = cev(ck["yol"])
                metinler.append("bilge çıkarım: " + cev(ck["onculler"]) + " " + tb["kanit"]["cikarim"][tur.get("dil", "tr")] + " " + s[0].lower() + s[1:])
            sec = None if yol is None else kod_dil.cevir(yol, json.loads(KOD_BAG.read_text(encoding="utf-8")), pc.get("oyun", {}),
                                                         pc.get("anlam", {}), pc.get("nesne", {}), tur.get("dil", "tr"), secenek=True) if yol else ""
            metinler.append("erdem: " + ("bilmiyorum" if sec is None else "en mantıklı seçenek: " + sec if sec else "gereklilik karşılanmadı, iş yok"))
    else:
        metinler.append("bilmiyorum")
    satirlar, sinir = [], kural["satir_sinir"]
    # Okutma (usta, 23 Ara 2026: "Okut"): iletide adı geçen metin dosyası (dil_adim/<ad>.SKILL.md) okunur ve
    # olduğu gibi yazılır. Arayüz metni yorumlamaz, ondan kural çıkarmaz.
    # Loki'nin iki seçeneği (usta: "lokiye iki seçenek sor"): okunan metinde "Basit=>" ve "Zor=>" ile başlayan
    # satırlar varsa Loki onları seçenek olarak sunar; seçeneğin sözü ustanın satırıdır, arayüz değiştirmez.
    for ad in dict.fromkeys((tur["metin"] or "").lower().split()):
        dosya = Path(__file__).parent / "dil_adim" / (ad + ".SKILL.md")
        if ad.isalpha() and dosya.is_file():
            satir = [s for s in dosya.read_text(encoding="utf-8").splitlines() if s.strip()]
            metinler += [ad + " metni: " + s for s in satir]
            sec = {k: s[len(k) + 2:].strip() for s in satir for k in ("Basit", "Zor") if s.startswith(k + "=>")}
            if len(sec) == 2:
                metinler.append("loki: en basit: " + sec["Basit"] + "; en zor: " + sec["Zor"])
    for i in tur.get("erdem") or []:   # Erdem'in uyguladığı işler: gerçek çıktı ya da "bilmiyorum"
        metinler.append("erdem uygular: " + i["is"][0] + "(" + ", ".join(i["is"][1:]) + ") -> "
                        + (repr(i["cikti"]) + " (paket: " + i["paket"] + ")" if i["durum"] == "uygulandi" else
                           "bilmiyorum, karşılayan paket yok" if i["durum"] == "bilmiyorum" else "hata"))
    if tur.get("puan"):   # yapılan işin puanı: dil değil iş sayılır
        metinler.append("puan: iş " + str(tur["puan"]["is"]) + "; hata " + str(tur["puan"]["hata"])
                        + "; bilmiyorum " + str(tur["puan"]["bilmiyorum"]))
    for metin in metinler:
        satirlar += [metin[i:i + sinir] for i in range(0, len(metin), sinir)]
    return {"baslik": kural["baslik"], "metin": tur["metin"], "satirlar": satirlar, "baglar": secilen, "tumce": kurulan,
            "paragraf": kurulan if tur.get("kod") else None,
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
