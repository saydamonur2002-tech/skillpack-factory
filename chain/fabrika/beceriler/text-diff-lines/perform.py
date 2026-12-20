from array import array as _tdl_array

_TDL_SINIR = 2000  # taraf başına en çok satır


def _tdl_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"old", "new"}:
        raise ValueError("istek alanlari")
    if not isinstance(request["old"], str) or not isinstance(request["new"], str):
        raise ValueError("metin degil")


def _tdl_satirlar(metin):
    """LF, CRLF, CR satır sonu (CRLF tek); satır sonu satıra dahil değil; sondaki satır sonundan sonra boş satır yok."""
    satirlar = []
    bas = 0
    i = 0
    uzunluk = len(metin)
    while i < uzunluk:
        c = metin[i]
        if c == "\n" or c == "\r":
            satirlar.append(metin[bas:i])
            if c == "\r" and i + 1 < uzunluk and metin[i + 1] == "\n":
                i += 1
            bas = i + 1
            if len(satirlar) > _TDL_SINIR:
                raise ValueError("satir siniri")
        i += 1
    if bas < uzunluk:
        satirlar.append(metin[bas:])
    if len(satirlar) > _TDL_SINIR:
        raise ValueError("satir siniri")
    return satirlar


def perform(request):
    _tdl_istek_denetle(request)
    o = _tdl_satirlar(request["old"])
    y = _tdl_satirlar(request["new"])
    m, n = len(o), len(y)
    # Satırları tam sayı kimliklere çevir (birebir metin eşitliği).
    kimlik = {}
    ok = [kimlik.setdefault(s, len(kimlik)) for s in o]
    yk = [kimlik.setdefault(s, len(kimlik)) for s in y]
    # L[i][j] = LCS(o[i:], y[j:]); L[m][*] = L[*][n] = 0. Satırlar alttan yukarı.
    L = [None] * (m + 1)
    alt = _tdl_array("H", bytes(2 * (n + 1)))
    L[m] = alt
    for i in range(m - 1, -1, -1):
        satir = _tdl_array("H", bytes(2 * (n + 1)))
        oi = ok[i]
        sag = 0  # satir[j + 1]
        for j in range(n - 1, -1, -1):
            if oi == yk[j]:
                deger = alt[j + 1] + 1
            else:
                asagi = alt[j]
                deger = asagi if asagi >= sag else sag
            satir[j] = deger
            sag = deger
        L[i] = satir
        alt = satir
    # Yürüyüş
    ops = []
    i = j = 0
    while i < m and j < n:
        if ok[i] == yk[j]:
            ops.append({"op": "equal", "line": o[i]})
            i += 1
            j += 1
        elif L[i + 1][j] >= L[i][j + 1]:
            ops.append({"op": "delete", "line": o[i]})
            i += 1
        else:
            ops.append({"op": "insert", "line": y[j]})
            j += 1
    while j < n:
        ops.append({"op": "insert", "line": y[j]})
        j += 1
    while i < m:
        ops.append({"op": "delete", "line": o[i]})
        i += 1
    sayim = {"equal": 0, "delete": 0, "insert": 0}
    for op in ops:
        sayim[op["op"]] += 1
    return {"ops": ops, "unchanged": sayim["equal"], "removed": sayim["delete"], "added": sayim["insert"]}
