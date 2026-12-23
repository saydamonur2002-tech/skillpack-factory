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


def vektorler(mesaj):
    surecler = {}
    for y in YUVALAR:      # dördü aynı anda başlar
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
        s = surecler.get(y["ad"])
        try:
            yanit = json.loads(s.stdout.read().decode("utf-8")) if s else None
            s and s.wait(timeout=20)
        except (ValueError, subprocess.TimeoutExpired):
            yanit = None
        sonuc[y["ad"]] = yanit["result"] if yanit and yanit.get("ok") is True else {"durum": "bilmiyorum", "neden": "calismadi"}
    return sonuc


def yazi(ad, r):
    """Bir vektörün arayüz satırındaki yazısı; becerinin verdiği alanlar olduğu gibi yazılır. Beklenen alan yoksa
    (beceri o ileti için vermediyse) yalnız becerinin durumu yazılır; alan uydurulmaz."""
    if r.get("durum") == "bilmiyorum":
        return "bilmiyorum (" + str(r.get("neden", "")) + ")"
    bilinmeyen = ("; bilinmeyen: " + ", ".join(r["bilinmeyen"])) if r.get("bilinmeyen") else ""
    try:
        if ad == "oyun":
            return "tümce türü " + r["tur"] + "; " + (", ".join(o["sozcuk"] + " = " + o["islev"] for o in r["oyun"]) or
                                                      "işlev yok") + bilinmeyen
        if ad == "anlam":
            return "yön: " + ", ".join(r["yon"]["alanlar"]) + " (" + str(r["yon"]["sozcuk_sayisi"]) + " sözcük)" + bilinmeyen
        if ad == "nesne":
            n = r["nesne"]
            return "istenen nesne: " + str(n["sozcuk"]) + " (kavram: " + str(n["kavram"]) + "; " + str(n["kaynak"]) + ")"
        return r["oneri_turu"] + ": " + r["oneri"] + " (ifade: " + r["ifade"] + "; yön: " + r["yon"] + ")"
    except (KeyError, TypeError):
        return "durum " + str(r.get("durum")) + bilinmeyen
