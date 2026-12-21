# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 2): "Ünlü uyumu denetimi: sözcük büyük ve küçük ünlü uyumuna uyuyor mu, söyler."
# KURAL (Türkçe):
#   Büyük ünlü uyumu: sözcüğün ünlüleri ya hep kalın (a ı o u) ya hep ince (e i ö ü) olur.
#   Küçük ünlü uyumu: düz ünlüden (a e ı i) sonra düz ünlü gelir; yuvarlak ünlüden (o ö u ü)
#   sonra ya dar-yuvarlak (u ü) ya düz-geniş (a e) gelir. Ardışık her ünlü çifti denetlenir.
# SEÇİM (benim): yalnız "tr"; sözcük Türkçe küçük harf kuralıyla küçültülür (I -> ı, İ -> i).
#   Düzeltme işaretli â, î, û sırasıyla a, i, u özellikleriyle sayılır. Tek ünlülü sözcük iki
#   uyuma da uyar. Harf dışı karakter ya da ünlüsüz sözcük -> bilmiyorum (tahmin yok).

TR_HARF = set("abcçdefgğhıijklmnoöprsştuüvyzâîû")
# ünlü -> (kalın mı, yuvarlak mı, dar mı)
TR_UNLU = {
    "a": (True, False, False), "ı": (True, False, True), "o": (True, True, False),
    "u": (True, True, True), "e": (False, False, False), "i": (False, False, True),
    "ö": (False, True, False), "ü": (False, True, True),
    "â": (True, False, False), "î": (False, False, True), "û": (True, True, True),
}


def tr_kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def islev_cagri(girdi):
    sozcuk = tr_kucuk(girdi["sozcuk"])
    if any(c not in TR_HARF for c in sozcuk):
        return {"durum": "bilmiyorum", "neden": "harf-disi"}
    unluler = [c for c in sozcuk if c in TR_UNLU]
    if not unluler:
        return {"durum": "bilmiyorum", "neden": "unlu-yok"}
    ozellik = [TR_UNLU[c] for c in unluler]
    kalin_ince = ["kalın" if o[0] else "ince" for o in ozellik]
    buyuk = len(set(kalin_ince)) == 1
    kucuk = True
    for (_, yuv1, _), (_, yuv2, dar2) in zip(ozellik, ozellik[1:]):
        if not yuv1 and yuv2:              # düzden sonra yuvarlak
            kucuk = False
        if yuv1 and not (dar2 and yuv2) and not (not dar2 and not yuv2):
            kucuk = False                  # yuvarlaktan sonra ne dar-yuvarlak ne düz-geniş
    return {"durum": "kesin", "unluler": unluler, "kalin_ince": kalin_ince,
            "buyuk_uyum": buyuk, "kucuk_uyum": kucuk}
