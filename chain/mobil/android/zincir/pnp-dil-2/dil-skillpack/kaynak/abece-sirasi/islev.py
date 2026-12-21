# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 6): "Abece sırası: sözcükleri o dilin abece sırasına dizer."
# KURAL: tr abecesi a b c ç d e f g ğ h ı i j k l m n o ö p r s ş t u ü v y z; en abecesi a-z.
#   Sözcükler harf harf, abecedeki yerlerine göre karşılaştırılır; biri ötekinin başıysa kısa
#   olan önce gelir. Büyük ve küçük harf eşit sayılır (tr: Türkçe küçültme, I -> ı, İ -> i).
# SEÇİM (benim): eşit anahtarlı sözcükler özgün dizedeki sıralarını korur. Abecede olmayan
#   her karakter (boşluk, kesme, tire, rakam, düzeltme işaretli â î û, öteki dillerin harfleri)
#   bulunursa sıralama yapılmaz: bilmiyorum, ve abece dışı karakter içeren ilk sözcük bildirilir.

ABECE = {"tr": "abcçdefgğhıijklmnoöprsştuüvyz", "en": "abcdefghijklmnopqrstuvwxyz"}


def kucult(s, dil):
    if dil == "tr":
        s = s.replace("I", "ı").replace("İ", "i")
    return s.lower()


def islev_cagri(girdi):
    dil = girdi["dil"]
    abece = ABECE[dil]
    anahtarlar = []
    for s in girdi["sozcukler"]:
        k = kucult(s, dil)
        if any(c not in abece for c in k):
            return {"durum": "bilmiyorum", "neden": "abece-disi", "sozcuk": s}
        anahtarlar.append(tuple(abece.index(c) for c in k))
    sira = sorted(range(len(anahtarlar)), key=lambda i: (anahtarlar[i], i))
    return {"durum": "kesin", "sirali": [girdi["sozcukler"][i] for i in sira]}
