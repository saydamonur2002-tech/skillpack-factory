"""Dil arayüzü: tek işi eşleştirmek. Dört yuvanın etiketini eşleştiriciye sorar, geçen değerleri karta aktarır."""
import json
from concurrent.futures import ThreadPoolExecutor
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

SECIM = ["esle", "a", ["adaylar"], ["al", ["ad", "a"], "sira"]]
YONERGE = ["degil", ["esit", ["deger"], None]]
_ADAY = re.compile(r"^aday (\d+): (\S+) çıktı \(çıkış (\d+)\): (.*)$")
_SONUC = re.compile(r"^sonuç: \S+ (gecti|bilmiyorum)$")


def _calistir(dil_dizini, ornekler, python_dizini, sure):
    """Örnekleri (ad -> örnek) dil katmanının bir geçici kopyasında tek bagla.sh çağrısıyla koşturur; ad -> kayıt."""
    with tempfile.TemporaryDirectory(prefix="dil-") as t:
        kopya = Path(t) / "dil-skillpack"
        shutil.copytree(dil_dizini, kopya, symlinks=True)
        for ad, ornek in ornekler.items():
            (kopya / "bag" / "ornekler" / (ad + ".json")).write_text(json.dumps(ornek, ensure_ascii=False),
                                                                     encoding="utf-8")
        ortam = dict(os.environ, PATH=str(python_dizini) + os.pathsep + os.environ.get("PATH", ""))
        r = subprocess.run(["sh", "bag/bagla.sh", *ornekler], cwd=kopya, env=ortam, capture_output=True,
                           text=True, encoding="utf-8", timeout=sure)
    bolum, ad = {a: [] for a in ornekler}, None
    for s in r.stdout.splitlines():
        if s.startswith("=== "):
            ad = s[4:]
        elif ad in bolum:
            bolum[ad].append(s)
    return {a: _ayristir(bolum[a], r.returncode) for a in ornekler}


def _ayristir(satirlar, cikis):
    adaylar, cikti_alani, son = [], {}, None
    for s in satirlar:
        if s.startswith("eşleştirici çıktı: "):
            try:
                for a in json.loads(s[len("eşleştirici çıktı: "):])["result"]["adaylar"]:
                    cikti_alani[a["plan"]["adim"]["paket"]] = a["plan"]["adim"]["cikti_alani"]
            except (ValueError, KeyError, TypeError):
                pass
        m = _ADAY.match(s)
        if m:
            adaylar.append((m.group(2), int(m.group(3)), m.group(4)))
        m = _SONUC.match(s)
        if m:
            son = m.group(1)
    kayit = {"cikis": cikis, "durum": son or "hata", "paket": None, "deger": None, "paket_ciktisi": None}
    if son == "gecti" and adaylar:
        paket, _, ham = adaylar[-1]
        cikti = json.loads(ham)
        kayit.update(paket=paket, paket_ciktisi=cikti.get("result"), deger=cikti["result"][cikti_alani[paket]])
    elif adaylar:
        paket, _, ham = adaylar[-1]
        kayit.update(paket=paket, paket_ciktisi=json.loads(ham).get("result"))
    return kayit


def divkit_girdileri(kayit):
    """Dil katmanının cevabını divkit-cevap işinin girdisine koyar: geçen en çok Z, geçmeyen B."""
    if kayit["durum"] == "gecti" and isinstance(kayit["deger"], str):
        return {"sablon": "kart", "baslik": kayit["paket"], "metin": kayit["deger"], "satirlar": None, "guven": "Z"}
    return {"sablon": "kart", "baslik": kayit["paket"] or "dil katmanı", "metin": "Bilmiyorum", "satirlar": None,
            "guven": "B"}


AKTARMA = Path(__file__).resolve().parent.parent / "sunucu" / "dil-aktarma.json"


def yuvalar(dil_dizini, mesaj, python_dizini, dil="tr", kural=None, sure=120):
    """Arayüz eşleştiriciye dört yuvanın vektör etiketini sorar (usta 20 Ara 13:24: "4 beceriye 4 vektör ver ...
    eşleştirici eşleştirsin"). Etiketler ve sorgu dil-aktarma.json'daki "eslestirme"dedir; her etiket için eşleştirici
    aday zincirleri verir, doğrulayıcı sırayla dener, geçen ilk zincirin değeri o yuvanın vektörüdür.
    Dönüş: etiket -> kayıt."""
    kural = kural or json.loads(AKTARMA.read_text(encoding="utf-8"))
    e = kural.get("eslestirme")
    if not e:
        return {}
    girdi = {alan: (dil if kaynak == "dil" else mesaj) for alan, kaynak in e["girdi"].items()}
    ornekler = {"yuva-" + y["cikti"]: {"kume": e["kume"],
                                         "sorgu": dict(e["sorgu"], cikti=y["cikti"]),
                                         "ornek": {"girdi": girdi, "vektor": {"secim": SECIM, "yonerge": YONERGE}}}
                for y in e["yuvalar"]}
    # Usta 20 Ara 19:34: "hepsi aynı anda". Her yuva kendi kopyasında, kendi bagla.sh sürecinde, aynı anda başlar.
    with ThreadPoolExecutor(max_workers=len(ornekler)) as havuz:
        isler = {ad: havuz.submit(_calistir, dil_dizini, {ad: o}, python_dizini, sure) for ad, o in ornekler.items()}
        sonuc = {ad: i.result()[ad] for ad, i in isler.items()}
    return {y["cikti"]: sonuc["yuva-" + y["cikti"]] for y in e["yuvalar"]}


def _jcs(v):
    return json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def aktar(kayit, vektor, kural=None, esles=None):
    """Dil arayüzü metni aktarır (usta 20 Ara 13:01: "arayüz metni taşıyacak ... metni taşı", "hatta aktar").

    Genel LLM katmanının metni ve dört yuvanın parçaları dil-aktarma.json'daki sırayla, değiştirilmeden tablo kartına
    satır satır taşınır. esles verilirse yuva parçaları eşleştiricinin dört vektör sonucundan gelir (eşleştiricinin
    bulduğu paket ve geçen değer); verilmezse dil-katmani vektöründen. Uzun parça satır sınırında bölünür, kısaltılmaz.
    Başlık ve güven etiketi arayüzün kararından (kayit) gelir; bu modül karar vermez."""
    kural = kural or json.loads(AKTARMA.read_text(encoding="utf-8"))
    durum = "gecti" if kayit["durum"] == "gecti" and isinstance(kayit["deger"], str) else "bilmiyorum"
    baslik = kural["baslik"][durum].format(deger=kayit["deger"], paket=kayit["paket"])
    metinler = []
    for s in kural["satirlar"]:
        if esles is not None and "adim" in s and s["adim"] != "genel":
            continue
        parca = vektor.get(s["adim"])
        if parca is None:
            continue
        deger = parca[s["alan"]] if "alan" in s else _jcs(parca)
        metinler.append(s["etiket"] + ": " + deger)
    for y in (kural.get("eslestirme") or {}).get("yuvalar", []) if esles is not None else []:
        k = esles.get(y["cikti"]) or {}
        if k.get("durum") == "gecti":
            metinler.append(y["etiket"] + " [eşleştirici: " + k["paket"] + "]: " + _jcs(k["deger"]))
        else:
            neden = (k.get("paket_ciktisi") or {}).get("neden") if isinstance(k.get("paket_ciktisi"), dict) else None
            metinler.append(y["etiket"] + " [eşleştirici]: bilmiyorum" + (" (" + neden + ")" if neden else
                                                                          ("" if k.get("paket") else " (aday yok)")))
    if esles is not None and "paragraf_sablonu" in kural:
        metinler = _paragraf(kural["paragraf_sablonu"], vektor, esles)
    satirlar, sinir = [], kural["satir_sinir"]
    for metin in metinler:
        satirlar += [metin[i:i + sinir] for i in range(0, len(metin), sinir)] or [""]
    return {"sablon": kural["sablon"], "baslik": baslik, "metin": None, "satirlar": satirlar,
            "guven": kural["guven"][durum]}


def _paragraf(sablon, vektor, esles):
    """Paragraf şablonunun yerlerini eşleştiricinin geçen değerleriyle doldurur; değer yoksa bilmiyorum.
    Dönüş: tümceler (her biri karta bir satır)."""
    def deger(y):
        if y.get("kaynak") == "metin":
            return (vektor.get("genel") or {}).get("text") or "bilmiyorum"
        k = esles.get(y["cikti"]) or {}
        if k.get("durum") != "gecti":
            return "bilmiyorum"
        v = k["deger"]
        if isinstance(v, list):
            v = [x for x in v if isinstance(x, dict) and ("islev_icerir" not in y or y["islev_icerir"] in x.get("islev", ""))
                 and ("islev_biter" not in y or x.get("islev", "").endswith(y["islev_biter"]))]
            v = [x.get(y["yol"]) for x in v] if "yol" in y else v
        elif "yol" in y:
            v = v.get(y["yol"]) if isinstance(v, dict) else None
        if isinstance(v, list):
            v = ", ".join(str(x) for x in v if x is not None)
        return str(v) if v not in (None, "") else "bilmiyorum"
    metin = sablon["metin"]
    for ad, y in sablon["yerler"].items():
        metin = metin.replace("{" + ad + "}", deger(y))
    return [t for t in re.split(r"(?<=[.?!])\s+", metin) if t]
