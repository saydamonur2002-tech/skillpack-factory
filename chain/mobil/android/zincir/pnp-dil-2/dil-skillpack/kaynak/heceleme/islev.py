# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 1): "Heceleme: sözcüğü hecelerine böler."
# KURAL (Türkçe hece yapısı): her hecede bir ünlü vardır. İki ünlü arasındaki ünsüzlerden
# yalnız sonuncusu sonraki heceye geçer (V-CV, VC-CV, VCC-CV). İlk ünlüden önceki ünsüzler
# ilk heceye, son ünlüden sonrakiler son heceye girer.
# SEÇİM (benim): yalnız "tr"; harf dışı karakter, ünlüsüz sözcük -> bilmiyorum (tahmin yok).

TR_UNLU = set("aeıioöuüâîû")
TR_HARF = set("abcçdefgğhıijklmnoöprsştuüvyzâîû")


def tr_kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def hecele(sozcuk):
    yer = [i for i, c in enumerate(sozcuk) if c in TR_UNLU]
    if not yer:
        return None
    kesim = []
    for a, b in zip(yer, yer[1:]):
        arada = b - a - 1          # iki ünlü arasındaki ünsüz sayısı
        kesim.append(b if arada == 0 else b - 1)
    heceler, bas = [], 0
    for k in kesim:
        heceler.append(sozcuk[bas:k])
        bas = k
    heceler.append(sozcuk[bas:])
    return heceler


def islev_cagri(girdi):
    sozcuk = tr_kucuk(girdi["sozcuk"])
    if not sozcuk or any(c not in TR_HARF for c in sozcuk):
        return {"durum": "bilmiyorum", "neden": "harf-disi"}
    heceler = hecele(sozcuk)
    if heceler is None:
        return {"durum": "bilmiyorum", "neden": "unlu-yok"}
    return {"durum": "kesin", "heceler": heceler}
