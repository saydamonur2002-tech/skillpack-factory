"""Dil arayüzü: ileti önce genel katmandan geçer, sonra dört yuvanın etiketi eşleştiriciye sorulur; sonucu arayüz gösterir."""
import json
import re
import threading
import time
from pathlib import Path

from . import yurutucu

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


class IletiCokBuyuk(Exception):
    """İleti bayt sınırını aşıyor. İleti kesilmez; tur hiç başlamaz."""


def yuvalar(katalog, mesaj, python, hafiza, dil="tr", kural=None):
    """Bir tur. İleti önce genel katmana gider (dil-aktarma.json "genel": text-normalize, beceri çalıştırıcısından);
    çıkan metin dört yuvaya verilir. Arayüz eşleştiriciye dört yuvanın etiketini sorar; her etiket için yürütücü
    S1-S9'u işletir. Dört yuva aynı anda başlar, her biri kendi kolunda, aynı hafıza klasörüyle.
    katalog: arşivlerin ve dizin.json'un klasörü; python: işçi yorumlayıcısı; hafiza: küme hafızalarının kalıcı
    klasörü (küme başına bir dosya; turlar arasında silinmez, sonraki turun sıra çağrısı buradan okur).
    Dönüş: {"genel": kayıt, "metin": genel katmandan çıkan metin ya da None, "yuvalar": etiket -> kayıt}.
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
            return {"genel": genel, "metin": None, "yuvalar": {}}
        girdi = {alan: (dil if kaynak == "dil" else metin) for alan, kaynak in e["girdi"].items()}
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
        return {"genel": genel, "metin": metin, "yuvalar": {yv["cikti"]: sonuc[yv["cikti"]] for yv in e["yuvalar"]}}
    finally:
        y.kapat()


def goster(tur, kural=None):
    """Dil arayüzünün gösterdiği cevap. Cevap yalnız iletinin sözcüklerinden ve dört yuvanın sonucundan kurulur:
    dil-aktarma.json'daki paragraf şablonunun yer taşıyan tümceleri doldurulur. Aynı dosyadaki 29 cevap kuralı
    ("kurallar") cevaba yazılmaz; cevap onlara uyar. Kural numaraları aşağıda parantez içindedir.
    Hiçbir yuva bir yer doldurmadıysa cevap yalnız "bilmiyorum"dur ve orada biter (26, 29).
    Uzun satır sınırda bölünür, kısaltılmaz.
    Dönüş: {"baslik", "metin", "satirlar", "yuvalar": etiket -> durum, paket, değer}."""
    kural = kural or json.loads(AKTARMA.read_text(encoding="utf-8"))
    esles, yv = tur["yuvalar"], kural["eslestirme"]["yuvalar"]
    metinler = _paragraf(kural["paragraf_sablonu"], tur["metin"], esles) if tur["metin"] is not None else []
    satirlar, sinir = [], kural["satir_sinir"]
    for metin in metinler or ["bilmiyorum"]:
        satirlar += [metin[i:i + sinir] for i in range(0, len(metin), sinir)]
    return {"baslik": kural["baslik"], "metin": tur["metin"], "satirlar": satirlar,
            "yuvalar": {y["etiket"]: {a: (esles.get(y["cikti"]) or {}).get(a) for a in ("durum", "paket", "deger")}
                        for y in yv}}


def _paragraf(sablon, metin_degeri, esles):
    """Şablonun yerlerini yuvaların geçen değerleriyle doldurur. Değeri olmayan yer: "yoksa": "yazma" ise o yeri
    taşıyan tümce yazılmaz (nesne bulunmadıysa nesneden söz edilmez: 4, 24, 27; öznel durum yoksa öneri sunulmaz: 22);
    değilse yere "bilmiyorum" yazılır (26). Yuvalardan hiçbir yer dolmadıysa boş liste döner. Dönüş: tümceler."""
    def deger(y):
        if y.get("kaynak") == "metin":
            return metin_degeri or None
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
    yerler = sablon["yerler"]
    degerler = {ad: deger(y) for ad, y in yerler.items()}
    if all(degerler[ad] is None for ad, y in yerler.items() if "cikti" in y):
        return []
    tumceler = []
    for tumce in re.split(r"(?<=[.?!])\s+", sablon["metin"]):
        adlar = re.findall(r"\{(\w+)\}", tumce)
        if not tumce or any(degerler[ad] is None and yerler[ad].get("yoksa") == "yazma" for ad in adlar):
            continue
        for ad in adlar:
            tumce = tumce.replace("{" + ad + "}", degerler[ad] if degerler[ad] is not None else "bilmiyorum")
        tumceler.append(tumce)
    return tumceler
