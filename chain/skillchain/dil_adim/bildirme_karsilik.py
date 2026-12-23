"""Dil arayüzünün adımı: bildirme-karsilik. Bu satırdan ve aşağıdaki içe aktarma satırlarından sonrası
origin/claude/android-tarifname-apk dalındaki chain/mobil/android/zincir/pnp-dil-2/dil-skillpack/kaynak/bildirme-karsilik/islev.py
dosyasının bayt bayt kopyasıdır (23 Ara 2026). KOK: betiğin dil kümesini okuduğu klasör (sunucu/assets/diller)."""
import json
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent / "sunucu"

# ---------------------------------------------------------------- işlev
# Usta (21 Ara 2026): "Eksik olan şey persona <jung>"; "Arayüze => arketiplere göre informal dil referansı verecez? gündelik informal kalıplar?"; "12 arketip"; "Ve en önemlisi? informal dil? sohbet buyruğu olması gerek?"; "İnformal kalıpları? deterministik? şemaya <personaya> çevir => gerisi sende".
# Usta (19 Ara, Ponty): öznel durum kavramları nedensellik dışı; olumsuza sağlık önerisi (kural), olumluya karşıt öneri (şüphe).
#   Öneri tümcesi skillpack-dil-oznel paketinin kendi çıktısıdır (hafızadaki usta kuralı), bu paket onu değiştirmez.
# KOD (Claude'un, onay bekliyor): öznel paket nedensellik dışı bir öneri verdiyse karşılık o öneridir; vermediyse karşılık
#   persona şemasının "bildirme" işaretidir (tek sözcük: peki, tamam, neyse). Bildirilen şey doğrulanmış sayılmaz.


def islev_cagri(girdi):
    o = girdi["oznel"]
    if o.get("durum") == "kesin" and o.get("nedensellik_disi") and o.get("oneri"):
        return {"durum": "kesin", "karsilik": "oznel-oneri", "tumce": o["oneri"], "yon": o.get("yon"), "persona_yuvasi": None}
    return {"durum": "kesin", "karsilik": "onay-isareti", "tumce": None, "persona_yuvasi": "bildirme"}
