"""Dil arayüzünün adımı: baglam-surekliligi. Bu satırdan ve aşağıdaki içe aktarma satırlarından sonrası
origin/claude/android-tarifname-apk dalındaki chain/mobil/android/zincir/pnp-dil-2/dil-skillpack/kaynak/baglam-surekliligi/islev.py
dosyasının bayt bayt kopyasıdır (23 Ara 2026). KOK: betiğin dil kümesini okuduğu klasör (sunucu/assets/diller)."""
import json
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent / "sunucu"

# ---------------------------------------------------------------- işlev
# Usta (21 Ara 2026, "Görev: Deterministik Dil Arayüzü"): "6. Konuşma sürekliliğini doğrulanmış bağlam üzerinden
#   sağla." "Belirsizlik durumunda açıklama istenecek." "Arayüz yeni bilgi uydurmayacak."
# KOD (Claude'un yazdığı, ustanın kuralı değil; onay bekliyor): bu turun istenen nesnesi (Heidegger yuvasının
#   çıktısı) bir 3. kişi zamiriyse (hafızada etiketi zamir ve kisi_3: o, onlar), nesne önceki turun bağlamından
#   alınır; ama yalnız bağlam doğrulanmışsa (dogrulandi true). Doğrulanmamış ya da yoksa açıklama istenir.
#   Nesne başka bir kavramsa o kullanılır ve yeni bağlam olur (doğrulanmamış; doğrulamayı dört yuvadan yeniden
#   geçiş verir). Nesne hiç yoksa önceki bağlam tahminle eklenmez, açıklama istenir.

SORU = {"tr": "Neyi kastediyorsun?", "en": "What do you mean?"}


def _kume_oku(dil):
    return json.loads((KOK / "assets" / "diller" / (dil + ".json")).read_text("utf-8"))


def islev_cagri(girdi):
    dil, nesne, baglam = girdi["dil"], girdi["nesne"], girdi["baglam"]
    if nesne is None:
        return {"durum": "aciklama-gerekli", "neden": "nesne-yok", "soru": SORU[dil]}
    etiket = _kume_oku(dil).get("etiketler", {}).get(nesne["kavram"], [])
    if "zamir" in etiket and "kisi_3" in etiket:
        if baglam is None:
            return {"durum": "aciklama-gerekli", "neden": "baglam-yok", "soru": SORU[dil]}
        if not baglam["dogrulandi"]:
            return {"durum": "aciklama-gerekli", "neden": "baglam-dogrulanmadi", "soru": SORU[dil]}
        return {"durum": "kesin", "kaynak": "onceki-tur", "nesne": baglam["nesne"], "zamir": nesne["sozcuk"],
                "baglam": {"nesne": baglam["nesne"], "dogrulandi": True}}
    return {"durum": "kesin", "kaynak": "bu-tur", "nesne": nesne,
            "baglam": {"nesne": nesne, "dogrulandi": False}}
