_LEV_METIN_EN_COK = 200
_LEV_ADAY_EN_COK = 1000
_LEV_SINIR_EN_COK = 100


def _lev_tam_sayi(deger):
    """bool int sayılmaz."""
    return isinstance(deger, int) and not isinstance(deger, bool)


def _lev_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"query", "candidates", "max_distance"}:
        raise ValueError("istek alanlari")
    sorgu = request["query"]
    if not isinstance(sorgu, str) or len(sorgu) > _LEV_METIN_EN_COK:
        raise ValueError("query gecersiz")
    adaylar = request["candidates"]
    if not isinstance(adaylar, list) or len(adaylar) > _LEV_ADAY_EN_COK:
        raise ValueError("candidates gecersiz")
    for aday in adaylar:
        if not isinstance(aday, str) or len(aday) > _LEV_METIN_EN_COK:
            raise ValueError("aday gecersiz")
    sinir = request["max_distance"]
    if not _lev_tam_sayi(sinir) or not 0 <= sinir <= _LEV_SINIR_EN_COK:
        raise ValueError("max_distance gecersiz")


def _lev_uzaklik(a, b, sinir):
    """Wagner–Fischer, iki satırlık DP (kod noktası düzeyi, birim maliyet).

    Uzaklık sınırı aşmıyorsa tam değeri, aşıyorsa sinir + 1 döndürür. Kısaltmalar sonucu değiştirmez:
    ortak ön ek ve son ek atılır (Levenshtein uzaklığını korur); |len(a) − len(b)| alt sınırdır; satırda en
    küçük değer sınırı aşarsa sonraki satırlar küçülemez (DP satır minimumu azalmaz), hesap kesilir.
    """
    bas = 0
    en_kisa = min(len(a), len(b))
    while bas < en_kisa and a[bas] == b[bas]:
        bas += 1
    son_a = len(a)
    son_b = len(b)
    while son_a > bas and son_b > bas and a[son_a - 1] == b[son_b - 1]:
        son_a -= 1
        son_b -= 1
    a = a[bas:son_a]
    b = b[bas:son_b]
    if len(a) < len(b):
        a, b = b, a
    if len(a) - len(b) > sinir:
        return sinir + 1
    if not b:
        return len(a)
    # Şerit: |i − j| > sinir olan hücrenin gerçek değeri en az |i − j| > sinir'dir; şerit dışı hücreler
    # sinir + 1 sayılır. Hesaplanan değer gerçek değerden küçük olamaz; gerçek değer sinir'i aşmıyorsa en iyi
    # yol bütünüyle şerit içindedir ve hesaplanan değer gerçek değere eşittir.
    tavan = sinir + 1
    m = len(b)
    onceki = [j if j <= sinir else tavan for j in range(m + 1)]
    for i, ca in enumerate(a, 1):
        alt = i - sinir if i - sinir > 1 else 1
        ust_j = i + sinir if i + sinir < m else m
        simdiki = [tavan] * (m + 1)
        if i <= sinir:
            simdiki[0] = i
        sol = simdiki[alt - 1]
        for j in range(alt, ust_j + 1):
            ust_sol = onceki[j - 1]
            deger = ust_sol if ca == b[j - 1] else ust_sol + 1
            ust = onceki[j] + 1
            if ust < deger:
                deger = ust
            if sol + 1 < deger:
                deger = sol + 1
            simdiki[j] = deger
            sol = deger
        if min(simdiki) > sinir:
            return tavan
        onceki = simdiki
    return onceki[m] if onceki[m] <= sinir else tavan


def perform(request):
    _lev_istek_denetle(request)
    sorgu = request["query"]
    sinir = request["max_distance"]
    bulunan = []
    for i, aday in enumerate(request["candidates"]):
        d = _lev_uzaklik(sorgu, aday, sinir)
        if d <= sinir:
            bulunan.append((d, i, aday))
    bulunan.sort(key=lambda s: (s[0], s[1]))
    return {"matches": [{"candidate": aday, "distance": d, "index": i} for d, i, aday in bulunan]}
