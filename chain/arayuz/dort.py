"""Dört vektör-beceri (ustanın dosyası S8: "Q ⇒ Ne istiyor? ⇒ 4 vektör-beceri"; S6: "Katmanda 4 beceri = 4 vektör
eşlenir. Her parça kendi işini yapar."; usta, 23 Aralık 2026: "eski arayüzde 4 beceri var=>4 vektorle eş güdümlü
çalısan=>filozof isimleri ila tanımladıgım=>al onları").

Dört beceri eski arayüzün dalından (claude/adoring-babbage-t5q5z7, chain/dil/katalog/) DEĞİŞTİRİLMEDEN alındı;
arşivleri chain/dil/katalog/ altındadır ve özetleri aşağıda sabittir. Kuralları ustanın kendi sözleridir (her paketin
SKILL.md dosyasında). Burada yalnız çağrılırlar; sonuçları yorumlanmaz, değiştirilmez.

    vektorler(mesaj) -> {"oyun": sonuç, "anlam": sonuç, "nesne": sonuç, "öznel": sonuç}

Her beceri kendi sürecinde, kendi klasöründe çalışır (tool/main.py, stdin JSON -> stdout JSON); dördü aynı anda
başlatılır (S2 "Eşzamanlılık ⇒ Aynı anda"). Çalışmayan ya da özeti tutmayan beceri {"durum": "bilmiyorum"} verir.
"""
import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

KATALOG = Path(__file__).resolve().parent.parent / "dil" / "katalog"
YUVALAR = [      # eski arayüzün dil-aktarma.json dosyasındaki ad ve etiketler
    {"ad": "oyun", "etiket": "Wittgenstein (yapı, dil oyunu)", "paket": "skillpack-dil-oyun", "surum": "0.4.3",
     "alan": "tumce", "sha256": "a5844fe21b5687e0e93e5f0656ddba07c405216a8cd510d98330cae77135fd23"},
    {"ad": "anlam", "etiket": "Weisgerber (anlam, yön)", "paket": "skillpack-dil-anlam", "surum": "0.4.1",
     "alan": "metin", "sha256": "4cd2b412c58f0963f1c5805fc7b3f1deb2b7fe165d6699502eb4450f3eb8f9a1"},
    {"ad": "nesne", "etiket": "Heidegger (istenen nesne)", "paket": "skillpack-dil-nesne", "surum": "0.4.2",
     "alan": "tumce", "sha256": "79c798481bcaf6cc59e94520e2197bc97176af31f5e13ce16aff82a819759042"},
    {"ad": "öznel", "etiket": "Ponty (öznel durum, öneri)", "paket": "skillpack-dil-oznel", "surum": "0.4.2",
     "alan": "metin", "sha256": "171c668bec629aa49931fbfea65cca091414c040f4315c46285d5f3e68512dc0"},
]
_ACIK = {}


def _klasor(y):
    """Paketin açıldığı klasör (süreç boyunca bir kez açılır); arşiv yoksa ya da özeti tutmuyorsa None."""
    if y["ad"] not in _ACIK:
        yol = KATALOG / (y["paket"] + "-" + y["surum"] + ".zip")
        _ACIK[y["ad"]] = None
        if yol.is_file() and hashlib.sha256(yol.read_bytes()).hexdigest() == y["sha256"]:
            hedef = tempfile.mkdtemp(prefix="dort-")
            zipfile.ZipFile(yol).extractall(hedef)
            _ACIK[y["ad"]] = Path(hedef) / y["paket"]
    return _ACIK[y["ad"]]


def vektorler(mesaj, yalniz=None):
    surecler = {}
    for y in YUVALAR:      # dördü aynı anda başlar
        if yalniz and y["ad"] not in yalniz:
            continue
        klasor = _klasor(y)
        if klasor is None:
            continue
        s = subprocess.Popen([sys.executable, "-I", "-B", "tool/main.py"], cwd=str(klasor), stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        s.stdin.write(json.dumps({"dil": "tr", y["alan"]: mesaj}, ensure_ascii=False).encode("utf-8"))
        s.stdin.close()
        surecler[y["ad"]] = s
    sonuc = {}
    for y in YUVALAR:
        if yalniz and y["ad"] not in yalniz:
            continue
        s = surecler.get(y["ad"])
        try:
            yanit = json.loads(s.stdout.read().decode("utf-8")) if s else None
            s and s.wait(timeout=20)
        except (ValueError, subprocess.TimeoutExpired):
            yanit = None
        sonuc[y["ad"]] = yanit["result"] if yanit and yanit.get("ok") is True else {"durum": "bilmiyorum", "neden": "calismadi"}
    return sonuc


def _paket(ad):
    """Paketin kural sabitleri ve tabloları (değiştirilmeden okunur): tool/main.py modülü ve assets/ klasörü."""
    if ("modul", ad) not in _ACIK:
        y = next(y for y in YUVALAR if y["ad"] == ad)
        klasor = _klasor(y)
        modul = None
        if klasor is not None:
            spec = importlib.util.spec_from_file_location("dort_" + y["paket"].replace("-", "_"), klasor / "tool" / "main.py")
            modul = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modul)
        _ACIK[("modul", ad)] = (modul, klasor)
    return _ACIK[("modul", ad)]


SINIF = {"V": "tur_fiil", "N": "tur_ad", "Prn": "tur_ad", "Adj": "tur_sifat"}      # dil kümesindeki tür -> kavram türü


def dil_kumesi_vektorleri(mesaj, sozler):
    """Dört vektör, bu dalın dil kümesiyle (usta: "Dört vektöre bağla=>dil kümesinede bsğla=>eskiyi boşver").

    Kurallar ve tablolar paketlerdendir (değişmedi): tümce türü sırası ve soru sözcükleri (dil-oyun), tümce türü x
    kavram türü -> işlev tablosu (dil-oyun assets/oyun.json), belirtme ekli ad = istenen nesne ve olumsuz emir =
    karşıt (dil-nesne), sözcük -> alanlar ve yön (dil-anlam assets/alanlar.json), durak sözcükler.
    Değişen yalnız sözcük bilgisidir: paketlerin 72 kavramlık eski kümesi yerine bu dalın dil kümesi (kök sözlüğü ve
    ek çözümlemesi; sozler = arayüzün söz kayıtları, her sözün en az ekli aday ayrışımları). Seçim yapılmaz: bir
    sözün adayları farklı kavram türü veriyorsa türü "belirsiz"dir.
    Ponty (öznel) paketi sözcük kümesine değil kendi ifade tablosuna bakar; olduğu gibi çağrılır."""
    oyun_m, oyun_k = _paket("oyun")
    anlam_m, anlam_k = _paket("anlam")
    if oyun_m is None or anlam_m is None:
        return None
    tablo = json.loads((oyun_k / "assets" / "oyun.json").read_text("utf-8"))["islevler"]
    alanlar = json.loads((anlam_k / "assets" / "alanlar.json").read_text("utf-8")).get("tr", {})
    durak = set(json.loads((oyun_k / "assets" / "diller" / "tr.json").read_text("utf-8"))["durak_sozcukler"]["tr"])
    kucuk = lambda s: s.replace("I", "ı").replace("İ", "i").lower()
    kayitlar = []
    for s in sozler:
        adaylar = s["aday_ayrisimlar"]
        kayitlar.append({"sozcuk": s["soz"], "kucuk": kucuk(s["soz"]), "adaylar": adaylar,
                         "kokler": sorted({kucuk(a["kok"]) for a in adaylar}),
                         "turler": sorted({SINIF[a["tur"].split(":")[0]] for a in adaylar if a["tur"].split(":")[0] in SINIF}),
                         "sinifsiz": any(a["tur"].split(":")[0] not in SINIF for a in adaylar)})
    if not kayitlar:
        return None
    # Wittgenstein: tümce türü (paketin sırası: soru işareti, emir, ünlem, soru eki, soru sözcüğü, bildirme)
    son_isaret = oyun_m._son_isaret(mesaj)
    son = kayitlar[-1]
    emir = bool(son["adaylar"]) and all(a["tur"].split(":")[0] == "V" and "imp" in a["ekler"] for a in son["adaylar"])
    if son_isaret == "?":
        tur, isaret = "soru", "soru-isareti"
    elif emir:
        tur, isaret = "emir", "emir-eki"
    elif son_isaret == "!":
        tur, isaret = "unlem", "unlem-isareti"
    elif any(oyun_m.TR_SORU_EKI.fullmatch(k["kucuk"]) for k in kayitlar):
        tur, isaret = "soru", "soru-eki"
    elif any(k["kucuk"] in oyun_m.TR_SORU_SOZCUK for k in kayitlar):
        tur, isaret = "soru", "soru-sozcugu"
    else:
        tur, isaret = "bildirme", "varsayilan"
    oyun, bilinmeyen, belirsiz = [], [], []
    for k in kayitlar:
        if k["kucuk"] in durak:
            continue
        if not k["adaylar"] or not k["turler"]:
            bilinmeyen.append(k["sozcuk"])
        elif len(k["turler"]) > 1 or k["sinifsiz"]:
            belirsiz.append(k["sozcuk"])
        else:
            oyun.append({"sozcuk": k["sozcuk"], "kavram": "/".join(k["kokler"]), "islev": tablo[tur][k["turler"][0]]})
    w = {"durum": "kesin", "tur": tur, "isaret": isaret, "oyun": oyun}
    if bilinmeyen:
        w["bilinmeyen"] = bilinmeyen
    if belirsiz:
        w["belirsiz"] = belirsiz
    # Heidegger: belirtme ekli ad istenen nesnedir (son söz dışında); olumsuz emir karşıtını yansıtır
    h = {}
    for k in (kayitlar[:-1] if len(kayitlar) > 1 else kayitlar):
        if any(a["tur"].split(":")[0] in ("N", "Prn") and "acc" in a["ekler"] for a in k["adaylar"]):
            h["nesne"] = {"kavram": "/".join(k["kokler"]), "sozcuk": k["sozcuk"], "kaynak": "belirtme-eki"}
            break
    if son["adaylar"] and all(a["tur"].split(":")[0] == "V" and "neg" in a["ekler"] and "imp" in a["ekler"]
                              for a in son["adaylar"]):
        h["karsit"] = {"komut": son["sozcuk"], "yansima": "/".join(son["kokler"])}
    h = dict(durum="kesin", **h) if h else {"durum": "bilmiyorum", "neden": "nesne-yok"}
    # Weisgerber: sözcük -> alanlar (sözcük alan tablosunda yoksa kökü); yön = en çok sözcüğün paylaştığı alanlar
    anlam, a_bilinmeyen, sayac = [], [], {}
    for k in kayitlar:
        if k["kucuk"] in durak:
            continue
        alan = alanlar.get(k["kucuk"]) or next((alanlar[kok] for kok in k["kokler"] if kok in alanlar), [])
        if not k["kokler"] and not alan:
            a_bilinmeyen.append(k["sozcuk"])
            continue
        anlam.append({"sozcuk": k["sozcuk"], "kavram": "/".join(k["kokler"]) or None, "alanlar": alan})
        for a in alan:
            sayac[a] = sayac.get(a, 0) + 1
    if anlam:
        ws = {"durum": "kesin", "anlam": anlam}
        if sayac:
            enc = max(sayac.values())
            ws["yon"] = {"alanlar": sorted(a for a, n in sayac.items() if n == enc), "sozcuk_sayisi": enc}
        if a_bilinmeyen:
            ws["bilinmeyen"] = a_bilinmeyen
    else:
        ws = {"durum": "bilmiyorum", "neden": "anlam-yok", "bilinmeyen": a_bilinmeyen}
    return {"oyun": w, "anlam": ws, "nesne": h, "öznel": vektorler(mesaj, yalniz=("öznel",))["öznel"]}


def is_ve_konu(v):
    """Dört vektörden komutun işi ve konusu (S8 "Q ⇒ Ne istiyor? ⇒ 4 vektör-beceri"). İş: Wittgenstein'ın "…-is"
    işlevi verdiği sözler; konu: "…-konu" ve "…-nitelik" işlevi verdiği sözler (Heidegger'in istenen nesnesi
    bunların içindedir). Bilinmeyen ya da türü belirsiz söz varsa, iş ya da konu yoksa None: neyin istendiği belli
    değildir. Dönüş: ([iş sözcüğü], [konu sözcüğü]) | None."""
    w = v["oyun"] if v else None
    if not w or w.get("durum") != "kesin" or w.get("bilinmeyen") or w.get("belirsiz"):
        return None
    isler = [o["sozcuk"] for o in w["oyun"] if o["islev"].endswith("-is")]
    konu = [o["sozcuk"] for o in w["oyun"] if not o["islev"].endswith("-is")]
    return (isler, konu) if isler and konu else None


def yazi(ad, r):
    """Bir vektörün arayüz satırındaki yazısı; becerinin verdiği alanlar olduğu gibi yazılır. Beklenen alan yoksa
    (beceri o ileti için vermediyse) yalnız becerinin durumu yazılır; alan uydurulmaz."""
    if r.get("durum") == "bilmiyorum":
        return "bilmiyorum (" + str(r.get("neden", "")) + ")"
    bilinmeyen = ("; bilinmeyen: " + ", ".join(r["bilinmeyen"])) if r.get("bilinmeyen") else ""
    bilinmeyen += ("; türü belirsiz: " + ", ".join(r["belirsiz"])) if r.get("belirsiz") else ""
    try:
        if ad == "oyun":
            return "tümce türü " + r["tur"] + "; " + (", ".join(o["sozcuk"] + " = " + o["islev"] for o in r["oyun"]) or
                                                      "işlev yok") + bilinmeyen
        if ad == "anlam":
            return "yön: " + ", ".join(r["yon"]["alanlar"]) + " (" + str(r["yon"]["sozcuk_sayisi"]) + " sözcük)" + bilinmeyen
        if ad == "nesne":
            n, k = r.get("nesne"), r.get("karsit")
            return "; ".join(([("istenen nesne: " + str(n["sozcuk"]) + " (kavram: " + str(n["kavram"]) + "; " + str(
                n["kaynak"]) + ")")] if n else []) + (["karşıt: " + k["komut"] + " ⇒ " + k["yansima"]] if k else []))
        return r["oneri_turu"] + ": " + r["oneri"] + " (ifade: " + r["ifade"] + "; yön: " + r["yon"] + ")"
    except (KeyError, TypeError):
        return "durum " + str(r.get("durum")) + bilinmeyen
