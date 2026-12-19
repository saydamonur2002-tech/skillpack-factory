from fractions import Fraction

_AM_ALANLAR = ("table", "path_column", "value_column", "separator", "decay_ratio", "decimals", "channel_column",
               "first_touch_column", "last_touch_column", "linear_column", "time_decay_column")
_AM_CIKIS = ("channel_column", "first_touch_column", "last_touch_column", "linear_column", "time_decay_column")
_AM_OLCEK = 10 ** 8  # değer hücreleri en çok 8 kesir basamaklı: v = V / 10^8, V tam sayı


def _am_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_AM_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _am_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("ad")
    return deger


def _am_topla(parcalar):
    """{payda: pay} → tek (pay, payda); gcd yok, paydalar çarpılır (yalnız ayrı yol uzunlukları kadar terim)."""
    pay, payda = 0, 1
    for d in sorted(parcalar):
        pay, payda = pay * d + parcalar[d] * payda, payda * d
    return pay, payda


def _am_yaz(birim, basamak):
    """Yuvarlanmış tam sayı (birim = 10^-basamak) → metin; her zaman `basamak` kesir basamağı, 32 tam basamak sınırı."""
    olcek = 10 ** basamak
    metin = str(birim) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _am_yuvarla(pay, payda, basamak):
    """pay/payda ≥ 0 → 10^-basamak birimine half_up (≥ 0 için tam yarıda yukarı): taban(x·10^d + 1/2)."""
    return (2 * pay * 10 ** basamak + payda) // (2 * payda)


def _am_kuvvet_toplami(ks, a, b, n):
    """Σ_{k∈ks} a^k·b^(n−k), kesin; ks artan. Böl ve birleştir: (F, lo, hi), F = Σ a^(k−lo)·b^(hi−k)."""
    parcalar = [(1, k, k) for k in ks]
    while len(parcalar) > 1:
        yeni = []
        for i in range(0, len(parcalar) - 1, 2):
            (fl, lol, hil), (fr, lor, hir) = parcalar[i], parcalar[i + 1]
            yeni.append((fl * b ** (hir - hil) + fr * a ** (lor - lol), lol, hir))
        if len(parcalar) % 2:
            yeni.append(parcalar[-1])
        parcalar = yeni
    f, lo, hi = parcalar[0]
    return a ** lo * f * b ** (n - hi)


def _am_agirliklar(m, a, b, h):
    """m temaslı yol: (T, g, e). T = Σ_k a^k·b^(m−1−k) (= Σw·b^(m−1)); g[k] = 2^h·a^k·b^(m−1−k)/T'nin alt yaklaşığı.

    g[0] tek kesin bölmenin tabanı, g[k] = taban(g[k−1]·a/b). e[k] tam sayı sınırdır: 0 ≤ gerçek − g[k] ≤ e[k]
    (kesin adımda hata ρ ≤ 1 ile çarpılır, kesirli adımda en çok 1 artar).
    """
    t = m if a == b else (b ** m - a ** m) // (b - a)
    g0, kalan = divmod(b ** (m - 1) << h, t)
    g, e = [g0], [1 if kalan else 0]
    for _ in range(m - 1):
        sonraki, kalan = divmod(g[-1] * a, b)
        g.append(sonraki)
        e.append(e[-1] + (1 if kalan else 0))
    return t, g, e


def perform(request):
    _am_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    yol_adi, deger_adi = _am_ad(request["path_column"]), _am_ad(request["value_column"])
    if yol_adi == deger_adi:
        raise ValueError("ayni sutun")
    y_yer = sutun_yeri(sutunlar, yol_adi)
    d_yer = sutun_yeri(sutunlar, deger_adi)
    ayirici = request["separator"]
    if not isinstance(ayirici, str) or not ayirici:
        raise ValueError("ayirici")
    oran = Fraction(ondalik(request["decay_ratio"]))
    if not 0 < oran <= 1:
        raise ValueError("oran aralik disi")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")
    cikis = [_am_ad(request[alan]) for alan in _AM_CIKIS]
    if len(set(cikis)) != len(cikis):
        raise ValueError("cikis adlari ayni")

    yollar = []              # (kanallar, V); değer v = V / 10^8
    gectigi = {}             # kanal → geçtiği yolların sırası (kesin hesap yedeği için)
    ilk, son = {}, {}        # kanal → Σ V
    dogrusal = {}            # kanal → {m: Σ V·sayı}; pay = Σ_m (Σ V·sayı)/m / 10^8
    for satir in satirlar:
        kanallar = satir[y_yer].split(ayirici)
        if any(not kanal for kanal in kanallar):
            raise ValueError("bos temas")
        deger = Fraction(ondalik(satir[d_yer]))
        if deger < 0:
            raise ValueError("negatif deger")
        v = int(deger * _AM_OLCEK)  # kesin: en çok 8 kesir basamağı
        m = len(kanallar)
        for kanal in kanallar:
            yerler = gectigi.setdefault(kanal, [])
            if not yerler or yerler[-1] != len(yollar):
                yerler.append(len(yollar))
            ilk.setdefault(kanal, 0)
            son.setdefault(kanal, 0)
            parca = dogrusal.setdefault(kanal, {})
            parca[m] = parca.get(m, 0) + v
        ilk[kanallar[0]] += v
        son[kanallar[-1]] += v
        yollar.append((kanallar, v))

    # Zamanla azalan: kesin değer E_c = Σ V·2^h·w/Σw; önce sabit noktalı alt yaklaşık A_c ve hata sınırı B_c
    # (A_c ≤ E_c ≤ A_c + B_c). Yuvarlama tekdüze olduğundan iki uç aynı sonucu veriyorsa sonuç kesindir;
    # vermiyorsa (tam yarıya çok yakın) o kanal büyük tam sayılarla kesin hesaplanır.
    a, b = oran.numerator, oran.denominator  # ρ = a/b en sade; a ≤ b
    toplam_v = sum(v for _, v in yollar)
    toplam_m = sum(len(k) for k, _ in yollar)
    h = (toplam_v * toplam_m * toplam_m).bit_length() + 70
    diziler = {}             # m → (T, g, e)
    yaklasik, sinir = {}, {}
    for kanallar, v in yollar:
        m = len(kanallar)
        if m not in diziler:
            diziler[m] = _am_agirliklar(m, a, b, h)
        _, g, e = diziler[m]
        for j, kanal in enumerate(kanallar):
            k = m - 1 - j
            yaklasik[kanal] = yaklasik.get(kanal, 0) + v * g[k]
            sinir[kanal] = sinir.get(kanal, 0) + v * e[k]
    payda_h = _AM_OLCEK << h

    yeni = []
    for kanal in sorted(ilk):  # kod noktası sırası
        pay, payda = _am_topla(dogrusal[kanal])
        alt = _am_yuvarla(yaklasik[kanal], payda_h, basamak)
        if alt != _am_yuvarla(yaklasik[kanal] + sinir[kanal], payda_h, basamak):
            parcalar = {}    # T → Σ V·Σ_{k} a^k·b^(m−1−k); kanal payı = Σ_T (·)/T / 10^8
            for sira in gectigi[kanal]:
                kanallar, v = yollar[sira]
                ks = sorted(len(kanallar) - 1 - j for j, c in enumerate(kanallar) if c == kanal)
                if ks and v:
                    t = diziler[len(kanallar)][0]
                    parcalar[t] = parcalar.get(t, 0) + v * _am_kuvvet_toplami(ks, a, b, len(kanallar) - 1)
            kpay, kpayda = _am_topla(parcalar)
            alt = _am_yuvarla(kpay, kpayda * _AM_OLCEK, basamak)
        yeni.append([kanal, _am_yaz(_am_yuvarla(ilk[kanal], _AM_OLCEK, basamak), basamak),
                     _am_yaz(_am_yuvarla(son[kanal], _AM_OLCEK, basamak), basamak),
                     _am_yaz(_am_yuvarla(pay, payda * _AM_OLCEK, basamak), basamak), _am_yaz(alt, basamak)])
    return {"table": {"columns": cikis, "rows": yeni}}
