"""Dil arayüzünün adımı: persona. Bu satırdan ve aşağıdaki içe aktarma satırlarından sonrası
origin/claude/android-tarifname-apk dalındaki chain/mobil/android/zincir/pnp-dil-2/dil-skillpack/kaynak/persona/islev.py
dosyasının bayt bayt kopyasıdır (23 Ara 2026). KOK: betiğin dil kümesini okuduğu klasör (sunucu/assets/diller)."""
import json
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent / "sunucu"

# ---------------------------------------------------------------- işlev
# Usta (21 Ara 2026): "Eksik olan şey persona <jung>"; "Arayüze => arketiplere göre informal dil referansı verecez? gündelik informal kalıplar?"; "12 arketip"; "Ve en önemlisi? informal dil? sohbet buyruğu olması gerek?"; "İnformal kalıpları? deterministik? şemaya <personaya> çevir => gerisi sende".
# KAYNAK: 12 arketip ve temel istekleri: Margaret Mark, Carol S. Pearson, "The Hero and the Outlaw" (McGraw-Hill, 2001).
#   Söylem işaretleri: UD Turkish-BOUN (CC BY-SA 4.0), deprel=discourse sözcükleri; sayı = derlemdeki geçiş sayısı:
#   tabii 25, işte 22, yani 21, peki 14, evet 13, aman 9, hadi 7, tamam 5, haydi 5, valla 4, neyse 3.
#   Selam sözcükleri: Amazon MASSIVE 1.1 (CC BY 4.0) tr-TR general_greet ifadelerinin ilk sözcükleri (bkz. skillpack-dil-selamlama).
# SEÇİM (Claude'un, usta kuralı değil; onay bekliyor): hangi arketipe hangi hitabın ve hangi işaretin düştüğü.
#   Şema hazır tümce değildir: yalnız tümcenin başına gelen tek sözcük (isaret, selam) ve hitap (sen/siz) verir.
#   Bildirme yuvasındaki işaret tek başına tümce olabilen işaretlerden seçildi (peki, tamam, neyse).
ISTEK = {"masum": "mutlu ve güvende olmak", "kasif": "özgürce keşfetmek", "bilge": "gerçeği anlamak",
         "kahraman": "cesaretle ustalık göstermek", "asi": "kuralı yıkmak", "buyucu": "dönüştürmek",
         "siradan": "ait olmak", "sevgili": "yakınlık kurmak", "soytari": "eğlenmek", "bakici": "başkasını korumak",
         "yaratici": "kalıcı bir şey yaratmak", "yonetici": "düzen kurmak"}
SEMA = {  # arketip: (hitap, emir, soru, bildirme, selam)
    "masum": ("siz", "tamam", "evet", "peki", "merhaba"),
    "kasif": ("sen", "hadi", "evet", "peki", "selam"),
    "bilge": ("siz", "peki", "evet", "peki", "merhaba"),
    "kahraman": ("sen", "tamam", "tabii", "tamam", "selam"),
    "asi": ("sen", "hadi", "valla", "neyse", "naber"),
    "buyucu": ("siz", "işte", "evet", "peki", "merhaba"),
    "siradan": ("sen", "tamam", "valla", "tamam", "selam"),
    "sevgili": ("sen", "tabii", "tabii", "peki", "merhaba"),
    "soytari": ("sen", "haydi", "tabii", "neyse", "hey"),
    "bakici": ("siz", "tabii", "evet", "peki", "merhaba"),
    "yaratici": ("sen", "hadi", "evet", "peki", "selam"),
    "yonetici": ("siz", "tamam", "evet", "tamam", "merhaba"),
}
YUVA = ["emir", "soru", "bildirme", "selam"]


def islev_cagri(girdi):
    if girdi["dil"] != "tr":
        return {"durum": "bilmiyorum", "neden": "dil-kapsam-disi"}
    s = SEMA[girdi["arketip"]]
    return {"durum": "kesin", "arketip": girdi["arketip"], "istek": ISTEK[girdi["arketip"]], "hitap": s[0],
            "isaret": s[1 + YUVA.index(girdi["yuva"])]}
