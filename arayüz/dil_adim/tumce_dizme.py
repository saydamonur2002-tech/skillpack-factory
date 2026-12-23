"""Dil arayüzünün adımı: tumce-dizme. Bu satırdan ve aşağıdaki içe aktarma satırlarından sonrası
origin/claude/android-tarifname-apk dalındaki chain/mobil/android/zincir/pnp-dil-2/dil-skillpack/kaynak/tumce-dizme/islev.py
dosyasının bayt bayt kopyasıdır (23 Ara 2026). KOK: betiğin dil kümesini okuduğu klasör (sunucu/assets/diller)."""
import json
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent / "sunucu"

# ---------------------------------------------------------------- işlev
# Usta (21 Ara 2026, "Görev: Deterministik Dil Arayüzü"): "5. Şemaları birleştirerek yeni tümceler üret."
#   "Dil, bir programlama dilinin grameri gibi bileştirilebilir işlevlerden oluşturulacak." "Belirsizlik durumunda
#   açıklama istenecek." "Arayüz yeni bilgi uydurmayacak."
# KOD (Claude'un yazdığı, ustanın kuralı değil; onay bekliyor): verilen öğeler değiştirilmeden dilin temel öğe
#   sırasına dizilir. tr: özne, belirteç (zarf tümleci), tamlayan, nesne, yüklem (Türkçenin kurallı tümcesi:
#   yüklem sonda). en: subject, verb, object, adverb. Aynı rolden birden çok öğe sırasıyla "ve"/"and" ile bağlanır.
#   İlk harf büyütülür (tr: i -> İ), sonda bitirme işareti yoksa nokta konur. Yüklem yoksa ya da tamlayanın
#   tamlananı (nesne) yoksa tümce kurulmaz, açıklama istenir. Sözcük eklenmez, çekim yapılmaz.

SIRA = {"tr": ["ozne", "belirtec", "tamlayan", "nesne", "yuklem"], "en": ["ozne", "yuklem", "nesne", "belirtec"]}
# 0.2.0 (21 Ara, usta "informal dil ... sohbet"; "İnformal kalıpları deterministik şemaya <personaya> çevir"): tümcenin
#   başına gelen iki rol. selam (selamlaşma sözcüğü) ve isaret (söylem işareti: tamam, peki, evet...). İkisi tümceden
#   virgülle ayrılır; yalnız bu iki rolden kurulan tümcede yüklem aranmaz ("Merhaba.", "Peki.").
BAS = ["selam", "isaret"]
BAG = {"tr": " ve ", "en": " and "}
SORU = {"tr": {"yuklem-yok": "Ne yapılsın? Tümcenin yüklemi yok.",
               "tamlanan-yok": "Tamlayan neyi niteliyor? Tümcede nesne yok."},
        "en": {"yuklem-yok": "What should be done? The sentence has no verb.",
               "tamlanan-yok": "What does the modifier belong to? The sentence has no object."}}


def _buyut(s, dil):
    ilk = s[0]
    if dil == "tr" and ilk == "i":
        ilk = "İ"
    elif dil == "tr" and ilk == "ı":
        ilk = "I"
    else:
        ilk = ilk.upper()
    return ilk + s[1:]


def islev_cagri(girdi):
    dil = girdi["dil"]
    gruplar = {}
    for o in girdi["ogeler"]:
        if o["rol"] not in SIRA[dil] + BAS:
            return {"durum": "bilmiyorum", "neden": "rol-bu-dilde-yok", "rol": o["rol"]}
        s = o["sozcuk"].strip()
        if s:
            gruplar.setdefault(o["rol"], []).append(s)
    govde = [r for r in gruplar if r not in BAS]
    for neden, kosul in (("yuklem-yok", bool(govde) and "yuklem" not in gruplar),
                         ("tamlanan-yok", "tamlayan" in gruplar and "nesne" not in gruplar)):
        if kosul:
            return {"durum": "aciklama-gerekli", "neden": neden, "soru": SORU[dil][neden]}
    if not gruplar:
        return {"durum": "aciklama-gerekli", "neden": "yuklem-yok", "soru": SORU[dil]["yuklem-yok"]}
    bas = [r for r in BAS if r in gruplar]
    sira = bas + [r for r in SIRA[dil] if r in gruplar]
    parca = [", ".join(gruplar[r]) for r in bas]
    g = " ".join(BAG[dil].join(gruplar[r]) for r in SIRA[dil] if r in gruplar)
    tumce = ", ".join(parca + ([g] if g else []))
    tumce = _buyut(tumce, dil)
    if tumce[-1] not in ".?!":
        tumce += "."
    return {"durum": "kesin", "tumce": tumce, "sira": sira}
