"""Dil arayüzünün adımı: soru-cevap. Bu satırdan ve aşağıdaki içe aktarma satırlarından sonrası
origin/claude/android-tarifname-apk dalındaki chain/mobil/android/zincir/pnp-dil-2/dil-skillpack/kaynak/soru-cevap/islev.py
dosyasının bayt bayt kopyasıdır (23 Ara 2026). KOK: betiğin dil kümesini okuduğu klasör (sunucu/assets/diller)."""
import json
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent / "sunucu"

# ---------------------------------------------------------------- işlev
# Usta (21 Ara 2026): "Eksik olan şey persona <jung>"; "Arayüze => arketiplere göre informal dil referansı verecez? gündelik informal kalıplar?"; "12 arketip"; "Ve en önemlisi? informal dil? sohbet buyruğu olması gerek?"; "İnformal kalıpları? deterministik? şemaya <personaya> çevir => gerisi sende".
# Usta (21 Ara, görev): "6. Doğrulanmış bağlam üzerinden konuşma sürekliliğini sürdür"; "Tahmin yürütülmeyecek";
#   "Belirsizlik durumunda açıklama istenecek." Koordinatörün notu: soru (evet/hayır ya da bilmiyorum, doğrulanmış bağlamdan).
# KOD (Claude'un, onay bekliyor): soru 2. kişiye (sana/size) soruluyorsa ve sorudaki eylem ile nesne konuşmanın doğrulanmış
#   kaydında (kayit: önceki turlarda tutarlı çıkan buyruklar) varsa cevap evet: ağaç sorunun kendisi, kip 1. tekil kişi
#   ve sorunun zamanı. Öteki her durumda cevap bilmiyorum: ağaç "bilmek" eylemi, nesnesiz, 1. tekil, şimdiki, olumsuz.
#   Hayır cevabı verilmez, çünkü kayıtta olmamak yapılmadığını kanıtlamaz.
ZAMAN = ["gecmis", "simdiki", "gelecek", "genis"]
BILMIYORUM = {"eylemler": [{"kavram": "bilmek"}], "nesne": None, "ilgi": [],
              "kip": {"kisi": "1t", "zaman": "simdiki", "olumsuz": True}}


def islev_cagri(girdi):
    a, ekler = girdi["agac"], [e["ad"] for e in girdi["soru_ekleri"]]
    kisi = next((e for e in ekler if e.startswith("kisi_")), None)
    zaman = next((e for e in ekler if e in ZAMAN), None)
    neden = None
    if kisi not in ("kisi_2t", "kisi_2c"):
        neden = "kisi-kapsam-disi"
    elif zaman is None:
        neden = "zaman-yok"
    else:
        n = a["nesne"]["kavram"] if a["nesne"] else None
        var = all(any(k["eylem"] == e["kavram"] and k["nesne"] == n for k in girdi["kayit"]) for e in a["eylemler"])
        if not var:
            neden = "kayitta-yok"
    if neden:
        return {"durum": "kesin", "cevap": "bilmiyorum", "neden": neden, "agac": BILMIYORUM, "persona_yuvasi": None}
    b = dict(a, kip={"kisi": "1t", "zaman": zaman})
    return {"durum": "kesin", "cevap": "evet", "agac": b, "persona_yuvasi": "soru"}
