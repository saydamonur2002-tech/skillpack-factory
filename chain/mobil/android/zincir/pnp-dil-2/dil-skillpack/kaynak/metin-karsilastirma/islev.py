# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 35): "Metin karşılaştırma: iki metnin farkını sözcük düzeyinde gösterir."
# KURAL: iki metin boşluğa göre sözcüklere ayrılır (büyük/küçük harf ve noktalama sözcüğün parçasıdır).
#   En uzun ortak altdizi (LCS) dinamik programlamayla bulunur: U[i][j] = a[i:] ile b[j:] sonlarının
#   LCS uzunluğu. Baştan yürünür: a[i] == b[j] ise "ayni" (i, j ilerler); değilse U[i+1][j] >= U[i][j+1]
#   ise "silinen" a[i], yoksa "eklenen" b[j]. Biri bitince kalanlar silinen ya da eklenen olur.
# SEÇİM (benim): eşitlikte silinen önce gelir (belirlenimli seçim). Her metin en çok 400 sözcük ve
#   3.000 karakter: en kötü durumda yanıt 65.536 bayt sınırına sığsın diye (400 + 400 işlem). Sınır
#   aşımı INVALID_INPUT. Metinlerden birinde hiç sözcük yoksa sözcük düzeyinde karşılaştırma yapılamaz:
#   bilmiyorum.

AZAMI_SOZCUK = 400


def islev_cagri(girdi):
    a = girdi["metin_a"].split()
    b = girdi["metin_b"].split()
    if len(a) > AZAMI_SOZCUK or len(b) > AZAMI_SOZCUK:
        raise GirdiHatasi("sözcük sayısı sınırı aşıldı")
    if not a or not b:
        return {"durum": "bilmiyorum", "neden": "sozcuk-yok"}
    na, nb = len(a), len(b)
    U = [[0] * (nb + 1) for _ in range(na + 1)]
    for i in range(na - 1, -1, -1):
        satir, alt = U[i], U[i + 1]
        for j in range(nb - 1, -1, -1):
            satir[j] = alt[j + 1] + 1 if a[i] == b[j] else max(alt[j], satir[j + 1])
    islemler, i, j = [], 0, 0
    while i < na and j < nb:
        if a[i] == b[j]:
            islemler.append({"tur": "ayni", "sozcuk": a[i]})
            i += 1
            j += 1
        elif U[i + 1][j] >= U[i][j + 1]:
            islemler.append({"tur": "silinen", "sozcuk": a[i]})
            i += 1
        else:
            islemler.append({"tur": "eklenen", "sozcuk": b[j]})
            j += 1
    islemler += [{"tur": "silinen", "sozcuk": s} for s in a[i:]]
    islemler += [{"tur": "eklenen", "sozcuk": s} for s in b[j:]]
    sayilar = {t: sum(1 for x in islemler if x["tur"] == t) for t in ("ayni", "silinen", "eklenen")}
    return {"durum": "kesin", "islemler": islemler, "sayilar": sayilar}
