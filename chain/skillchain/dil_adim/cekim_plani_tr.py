"""Dil arayüzünün adımı: cekim-plani-tr. Bu satırdan ve aşağıdaki içe aktarma satırlarından sonrası
origin/claude/android-tarifname-apk dalındaki chain/mobil/android/zincir/pnp-dil-2/dil-skillpack/kaynak/cekim-plani-tr/islev.py
dosyasının bayt bayt kopyasıdır (23 Ara 2026). KOK: betiğin dil kümesini okuduğu klasör (sunucu/assets/diller)."""
import json
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent / "sunucu"

# ---------------------------------------------------------------- işlev
# 0.2.0 (21 Ara, usta "informal dil ... sohbet"): nesne null olabilir (nesnesiz tümce, ör. "bilmiyorum"); kip olumsuz taşıyabilir.
# Usta (21 Ara 2026): "C ye bak <kod diline> ... 50 dil de aynı şeyi yapamaz mıyız? mekanizma bu çünkü."
#   "Her dilin kendine özgü gramer ve anlam ilişkileri korunacak."
# KOD (Claude'un yazdığı, ustanın kuralı değil; onay bekliyor): dilden bağımsız cevap ağacını Türkçeye çevirir
#   (C'deki derleyicinin arka ucu gibi): hangi kökün hangi ekle, hangi fiilin hangi kişi ve zamanla çekileceğini
#   ve tümcedeki rolünü bir çağrı listesi olarak verir. Kendisi çekim yapmaz, paket çağırmaz.
#   Türkçe kuralı: ilgi -> tamlayan eki (ad-cekimi, tamlayan); ilgi varsa nesne iyelik 3. tekil + belirtme
#   (belirtili ad tamlaması), yoksa yalnız belirtme; eylem -> fiil-cekimi (kip kişisi ve zamanı, olumlu).
#   Rol adları tümce dizmenin rolleridir: tamlayan, nesne, yuklem.


def islev_cagri(girdi):
    a = girdi["agac"]
    cagrilar = [{"rol": "tamlayan", "paket": "skillpack-dil-ad-cekimi",
                 "girdi": {"dil": "tr", "kok": i["kok"], "ekler": ["tamlayan"]}, "alan": "sozcuk"}
                for i in a["ilgi"]]
    ekler = ["iyelik_3t", "belirtme"] if a["ilgi"] else ["belirtme"]
    if a["nesne"] is not None:
        cagrilar.append({"rol": "nesne", "paket": "skillpack-dil-ad-cekimi",
                         "girdi": {"dil": "tr", "kok": a["nesne"]["kok"], "ekler": ekler}, "alan": "sozcuk"})
    for e in a["eylemler"]:
        cagrilar.append({"rol": "yuklem", "paket": "skillpack-dil-fiil-cekimi",
                         "girdi": {"dil": "tr", "fiil": e["kavram"], "kisi": a["kip"]["kisi"],
                                   "zaman": a["kip"]["zaman"], "olumsuz": a["kip"].get("olumsuz", False)}, "alan": "cekim"})
    return {"durum": "kesin", "dil": "tr", "cagrilar": cagrilar, "dizme": "skillpack-dil-tumce-dizme"}
