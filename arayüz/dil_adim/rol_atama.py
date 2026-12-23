"""Dil arayüzünün adımı: rol-atama. Bu satırdan ve aşağıdaki içe aktarma satırlarından sonrası
origin/claude/android-tarifname-apk dalındaki chain/mobil/android/zincir/pnp-dil-2/dil-skillpack/kaynak/rol-atama/islev.py
dosyasının bayt bayt kopyasıdır (23 Ara 2026). KOK: betiğin dil kümesini okuduğu klasör (sunucu/assets/diller)."""
import json
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent / "sunucu"

# ---------------------------------------------------------------- işlev
# 0.2.0 (21 Ara, usta "informal dil ... sohbet buyruğu olması gerek"): ağaç her tümce türünde kurulur; kip yalnız
#   KIP'teki tür (emir) için verilir, öteki türlerde null: kipi o türün kendi paketi (ör. soru-cevap) koyar.
# Usta (21 Ara 2026): "C ye bak <kod diline> ... dil burada işlevsel bir mekanizma ... 50 dil de aynı şeyi
#   yapamaz mıyız? mekanizma bu çünkü." "Aksiyon+mekanizma+bağlam => hepsi işlevdir <dinamik değişken dönüşen>.
#   Kökü aynı kalan." "Dil, bir programlama dilinin grameri gibi bileştirilebilir işlevlerden oluşturulacak."
# KOD (Claude'un yazdığı, ustanın kuralı değil; onay bekliyor): dört yuvanın çıktısından dilden bağımsız bir
#   cevap ağacı kurar (C'deki sözdizimi ağacı gibi): eylemler (fonksiyon), nesne ve nesnenin ilgisi (argümanlar),
#   kip (kişi, zaman). Kavramlar ve kökler değiştirilmez. Kip: buyruğa (emir) konuşan, şimdiki zamanda yaptığını
#   bildirerek cevap verir (1. tekil, şimdiki). Başka tümce türü ve eylemsiz ileti için açıklama istenir.
#   Hangi dilde yazılacağına karışmaz; o iş dilin kendi arka uç paketinindir.

SORU = {"tr": {"eylem-yok": "Ne yapılsın?", "nesne-yok": "Neyi kastediyorsun?",
               "tur-kapsam-disi": "Bu tümce türüne henüz cevap kuramıyorum. Ne istediğini buyruk olarak yazar mısın?"},
        "en": {"eylem-yok": "What should be done?", "nesne-yok": "What do you mean?",
               "tur-kapsam-disi": "I can't answer this sentence type yet. Could you write it as a request?"}}
KIP = {"emir": {"kisi": "1t", "zaman": "simdiki"}}


def _kume_oku(dil):
    return json.loads((KOK / "assets" / "diller" / (dil + ".json")).read_text("utf-8"))


def _acikla(dil, neden):
    return {"durum": "aciklama-gerekli", "neden": neden, "soru": SORU[dil][neden]}


def islev_cagri(girdi):
    dil, oyun, nesne, kokler = girdi["dil"], girdi["oyun"], girdi["nesne"], girdi["kokler"]
    if nesne is None:
        return _acikla(dil, "nesne-yok")
    etiket = _kume_oku(dil).get("etiketler", {})
    eylemler = [{"kavram": o["kavram"]} for o in oyun if o["islev"].endswith("-is")]
    if not eylemler:
        return _acikla(dil, "eylem-yok")
    ilgi = []
    for o in oyun:
        e = etiket.get(o["kavram"], [])
        if "konu" in o["islev"] and o["kavram"] != nesne["kavram"] and not ("zamir" in e and "kisi_3" in e):
            if o["sozcuk"] not in kokler:
                return {"durum": "bilmiyorum", "neden": "kok-yok", "sozcuk": o["sozcuk"]}
            ilgi.append({"kavram": o["kavram"], "kok": kokler[o["sozcuk"]]})
    if nesne["sozcuk"] not in kokler:
        return {"durum": "bilmiyorum", "neden": "kok-yok", "sozcuk": nesne["sozcuk"]}
    agac = {"eylemler": eylemler, "nesne": {"kavram": nesne["kavram"], "kok": kokler[nesne["sozcuk"]]},
            "ilgi": ilgi, "kip": KIP.get(girdi["tur"])}
    return {"durum": "kesin", "agac": agac}
