# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 18): "Sözcüklere bölme: tümceyi sözcüklerine ve noktalama işaretlerine ayırır."
# KURAL: metin soldan sağa okunur; boşluklar ögeleri ayırır ve öge olmaz.
#   sozcuk: harfle (Unicode L) başlar; harf, birleşik işaret (M) ve rakamla (Nd) sürer. Kesme
#     işaretinden (' ya da ’) hemen sonra harf geliyorsa kesme ve ardından gelen ek aynı ögededir
#     (İstanbul'a, Ali'nin, don't).
#   sayi: rakamla başlar; rakamla sürer. İki rakam arasındaki tek nokta ya da virgül sayının
#     içindedir (3,5 ; 1.000 ; 1.000.000,25). Ardından kesme ve harf gelirse ek de aynı ögededir (3'te).
#   noktalama: geri kalan her karakter tek başına bir ögedir (. , ; : ! ? ( ) " ' - — … ve
#     simgeler % $ + vb.).
# SEÇİM (benim): tire sözcüğü böler (Türk-Yunan -> Türk, -, Yunan). Kısaltmanın noktası ayrı
#   ögedir (Dr. -> Dr, .); sayının sonundaki nokta ayrı ögedir (5. -> 5, .). Hiç öge yoksa
#   (yalnız boşluk) bilmiyorum.
import unicodedata

KESME = "'\u2019"


def harf(c):
    return unicodedata.category(c).startswith("L")


def isaret(c):
    return unicodedata.category(c).startswith("M")


def rakam(c):
    return unicodedata.category(c) == "Nd"


def ek_al(m, j):
    """m[j] kesme ve ardından harf varsa ekin sonunu, yoksa j'yi döndürür."""
    while j + 1 < len(m) and m[j] in KESME and harf(m[j + 1]):
        j += 1
        while j < len(m) and (harf(m[j]) or isaret(m[j]) or rakam(m[j])):
            j += 1
    return j


def islev_cagri(girdi):
    m = girdi["metin"]
    ogeler, i = [], 0
    while i < len(m):
        c = m[i]
        if c.isspace():
            i += 1
            continue
        j = i + 1
        if harf(c):
            while j < len(m) and (harf(m[j]) or isaret(m[j]) or rakam(m[j])):
                j += 1
            j = ek_al(m, j)
            tur = "sozcuk"
        elif rakam(c):
            while j < len(m) and rakam(m[j]):
                j += 1
            while j + 1 < len(m) and m[j] in ".," and rakam(m[j + 1]):
                j += 1
                while j < len(m) and rakam(m[j]):
                    j += 1
            j = ek_al(m, j)
            tur = "sayi"
        else:
            tur = "noktalama"
        ogeler.append({"metin": m[i:j], "tur": tur})
        i = j
    if not ogeler:
        return {"durum": "bilmiyorum", "neden": "oge-yok"}
    return {"durum": "kesin", "ogeler": ogeler}
