_FWI_K = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                 traps=[InvalidOperation, DivisionByZero, Overflow])
_FWI_ALANLAR = ("table", "temperature_column", "rh_column", "wind_column", "rain_column",
                "dmc_day_length_column", "dc_day_length_column", "ffmc0", "dmc0", "dc0", "decimals")
_FWI_SUTUN_ALANLARI = ("temperature_column", "rh_column", "wind_column", "rain_column",
                       "dmc_day_length_column", "dc_day_length_column")
_FWI_CIKTI = ("ffmc", "dmc", "dc", "isi", "bui", "fwi")


def _fwi_s(metin):
    """Sözleşmedeki sabit, kesin Decimal metni."""
    return Decimal(metin)


_FWI_0 = _fwi_s("0")
_FWI_1 = _fwi_s("1")


def _fwi_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != set(_FWI_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    for alan in _FWI_SUTUN_ALANLARI:
        if not isinstance(request[alan], str) or not request[alan]:
            raise ValueError("sutun adi")
    if len({request[alan] for alan in _FWI_SUTUN_ALANLARI}) != len(_FWI_SUTUN_ALANLARI):
        raise ValueError("ayni sutun iki parametrede")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")


def _fwi_sayi(metin):
    """Ondalık metin → kesin Decimal; -0 sıfıra çevrilir (değer aynıdır)."""
    deger = ondalik(metin)
    return deger.copy_abs() if deger.is_zero() else deger


def _fwi_us(x, p, ln):
    k = _FWI_K
    if x == 0:
        return _FWI_0
    if x == 1:
        return _FWI_1
    return k.exp(k.multiply(p, ln(x)))


class _FwiHesap:
    def __init__(self):
        k = _FWI_K
        self.k = k
        self.l10 = k.ln(_fwi_s("10"))

    def us(self, x, p):
        return _fwi_us(x, _fwi_s(p), self.k.ln)

    def on(self, kk):
        k = self.k
        g = k.multiply(kk, self.l10)
        return k.exp(k.minus(g))

    def kok(self, x):
        return self.k.sqrt(x)

    def sekiz(self, x):
        k = self.k
        x2 = k.multiply(x, x)
        x4 = k.multiply(x2, x2)
        return k.multiply(x4, x4)

    def nem(self, f):
        k, s = self.k, _fwi_s
        return k.divide(k.multiply(s("147.2"), k.subtract(s("101"), f)), k.add(s("59.5"), f))

    def hiz(self, h, sw):
        k, s = self.k, _fwi_s
        h17 = self.us(h, "1.7")
        h8 = self.sekiz(h)
        k1 = k.multiply(s("0.424"), k.subtract(s("1"), h17))
        k2 = k.multiply(k.multiply(s("0.0694"), sw), k.subtract(s("1"), h8))
        return k.add(k1, k2)

    def ffmc(self, fo, t, rh, w, r):
        k, s = self.k, _fwi_s
        mo = self.nem(fo)
        if r > s("0.5"):
            rf = k.subtract(r, s("0.5"))
            a1 = k.subtract(s("251"), mo)
            a2 = k.divide(s("100"), a1)
            a3 = k.exp(k.minus(a2))
            a4 = k.divide(s("6.93"), rf)
            a5 = k.exp(k.minus(a4))
            a6 = k.subtract(s("1"), a5)
            a7 = k.multiply(s("42.5"), rf)
            a8 = k.multiply(a7, a3)
            a9 = k.multiply(a8, a6)
            if mo <= s("150"):
                mr = k.add(mo, a9)
            else:
                s1 = k.subtract(mo, s("150"))
                s2 = k.multiply(s1, s1)
                s3 = k.multiply(s("0.0015"), s2)
                s4 = k.multiply(s3, self.kok(rf))
                mr = k.add(k.add(mo, a9), s4)
            if mr > s("250"):
                mr = s("250")
            mo = mr
        e1 = self.us(rh, "0.679")
        e2 = k.multiply(s("0.942"), e1)
        e3 = k.subtract(rh, s("100"))
        e4 = k.divide(e3, s("10"))
        e5 = k.exp(e4)
        e6 = k.multiply(s("11"), e5)
        e7 = k.subtract(s("21.1"), t)
        e8 = k.multiply(s("0.18"), e7)
        e9 = k.multiply(s("0.115"), rh)
        e10 = k.exp(k.minus(e9))
        e11 = k.subtract(s("1"), e10)
        c = k.multiply(e8, e11)
        ed = k.add(k.add(e2, e6), c)
        t1 = k.multiply(s("0.0365"), t)
        t2 = k.exp(t1)
        t3 = k.multiply(s("0.581"), t2)
        sw = self.kok(w)
        if mo > ed:
            h = k.divide(rh, s("100"))
            ko = self.hiz(h, sw)
            kd = k.multiply(ko, t3)
            x1 = k.subtract(mo, ed)
            x2 = self.on(kd)
            x3 = k.multiply(x1, x2)
            m = k.add(ed, x3)
        elif mo < ed:
            w1 = self.us(rh, "0.753")
            w2 = k.multiply(s("0.618"), w1)
            w3 = k.multiply(s("10"), e5)
            ew = k.add(k.add(w2, w3), c)
            if mo < ew:
                hh = k.divide(k.subtract(s("100"), rh), s("100"))
                kl = self.hiz(hh, sw)
                kw = k.multiply(kl, t3)
                y1 = k.subtract(ew, mo)
                y2 = self.on(kw)
                y3 = k.multiply(y1, y2)
                m = k.subtract(ew, y3)
            else:
                m = mo
        else:
            m = mo
        f1 = k.subtract(s("250"), m)
        f2 = k.multiply(s("59.5"), f1)
        f3 = k.add(s("147.2"), m)
        f = k.divide(f2, f3)
        if f > s("101"):
            f = s("101")
        elif f < 0:
            f = s("0")
        return f

    def dmc(self, po, t, rh, r, le):
        k, s = self.k, _fwi_s
        if r > s("1.5"):
            re_ = k.subtract(k.multiply(s("0.92"), r), s("1.27"))
            q1 = k.divide(po, s("43.43"))
            q2 = k.subtract(s("5.6348"), q1)
            q3 = k.exp(q2)
            mo = k.add(s("20"), q3)
            if po <= s("33"):
                b = k.divide(s("100"), k.add(s("0.5"), k.multiply(s("0.3"), po)))
            elif po <= s("65"):
                b = k.subtract(s("14"), k.multiply(s("1.3"), k.ln(po)))
            else:
                b = k.subtract(k.multiply(s("6.2"), k.ln(po)), s("17.2"))
            u1 = k.multiply(s("1000"), re_)
            u2 = k.multiply(b, re_)
            u3 = k.add(s("48.77"), u2)
            u4 = k.divide(u1, u3)
            mr = k.add(mo, u4)
            v1 = k.subtract(mr, s("20"))
            v2 = k.ln(v1)
            v3 = k.multiply(s("43.43"), v2)
            pr = k.subtract(s("244.72"), v3)
            if pr < 0:
                pr = s("0")
            po = pr
        tk = s("-1.1") if t < s("-1.1") else t
        k1 = k.add(tk, s("1.1"))
        k2 = k.subtract(s("100"), rh)
        k3 = k.multiply(s("1.894"), k1)
        k4 = k.multiply(k3, k2)
        k5 = k.multiply(k4, le)
        kd = k.multiply(k5, s("0.000001"))
        return k.add(po, k.multiply(s("100"), kd))

    def dc(self, do, t, r, lf):
        k, s = self.k, _fwi_s
        if r > s("2.8"):
            rd = k.subtract(k.multiply(s("0.83"), r), s("1.27"))
            o1 = k.divide(do, s("400"))
            o2 = k.exp(k.minus(o1))
            qo = k.multiply(s("800"), o2)
            qr = k.add(qo, k.multiply(s("3.937"), rd))
            z1 = k.divide(s("800"), qr)
            z2 = k.ln(z1)
            dr = k.multiply(s("400"), z2)
            if dr < 0:
                dr = s("0")
            do = dr
        tc = s("-2.8") if t < s("-2.8") else t
        v = k.add(k.multiply(s("0.36"), k.add(tc, s("2.8"))), lf)
        if v < 0:
            v = s("0")
        return k.add(do, k.multiply(s("0.5"), v))

    def isi(self, f, w):
        k, s = self.k, _fwi_s
        mf = self.nem(f)
        fw = k.exp(k.multiply(s("0.05039"), w))
        g1 = k.exp(k.minus(k.multiply(s("0.1386"), mf)))
        g2 = k.multiply(s("91.9"), g1)
        g3 = self.us(mf, "5.31")
        g4 = k.divide(g3, s("49300000"))
        g5 = k.add(s("1"), g4)
        ff = k.multiply(g2, g5)
        return k.multiply(k.multiply(s("0.208"), fw), ff)

    def bui(self, p, d):
        k, s = self.k, _fwi_s
        if p == 0:
            u = s("0")
        else:
            c = k.multiply(s("0.4"), d)
            if p <= c:
                u = k.divide(k.multiply(k.multiply(s("0.8"), p), d), k.add(p, c))
            else:
                y1 = k.multiply(s("0.8"), d)
                y2 = k.add(p, c)
                y3 = k.divide(y1, y2)
                y4 = k.subtract(s("1"), y3)
                y5 = k.multiply(s("0.0114"), p)
                y6 = self.us(y5, "1.7")
                y7 = k.add(s("0.92"), y6)
                y8 = k.multiply(y4, y7)
                u = k.subtract(p, y8)
        if u < 0:
            u = s("0")
        return u

    def fwi(self, r, u):
        k, s = self.k, _fwi_s
        if u <= s("80"):
            fd = k.add(k.multiply(s("0.626"), self.us(u, "0.809")), s("2"))
        else:
            fd = k.divide(s("1000"), k.add(s("25"), k.multiply(
                s("108.64"), k.exp(k.minus(k.multiply(s("0.023"), u))))))
        b = k.multiply(k.multiply(s("0.1"), r), fd)
        if b > s("1"):
            j1 = k.ln(b)
            j2 = k.multiply(s("0.434"), j1)
            j3 = self.us(j2, "0.647")
            j4 = k.multiply(s("2.72"), j3)
            return k.exp(j4)
        return b


def perform(request):
    _fwi_istek_denetle(request)
    s = _fwi_s
    ffmc0 = _fwi_sayi(request["ffmc0"])
    dmc0 = _fwi_sayi(request["dmc0"])
    dc0 = _fwi_sayi(request["dc0"])
    if not s("0") <= ffmc0 <= s("101") or dmc0 < 0 or dc0 < 0:
        raise ValueError("baslangic kodu araligi")
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    yerler = [sutun_yeri(sutunlar, request[alan]) for alan in _FWI_SUTUN_ALANLARI]
    for ad in _FWI_CIKTI:
        yeni_sutun(sutunlar, ad)

    gunler = []
    for satir in satirlar:
        t, rh, w, r, le, lf = (_fwi_sayi(satir[yer]) for yer in yerler)
        if not s("-60") <= t <= s("60") or not s("0") <= rh <= s("100") or w < 0 or r < 0 or le < 0:
            raise ValueError("hucre araligi")
        gunler.append((t, rh, w, r, le, lf))

    yeni = []
    try:
        hesap = _FwiHesap()
        fo, po, do = ffmc0, dmc0, dc0
        for satir, (t, rh, w, r, le, lf) in zip(satirlar, gunler):
            f = hesap.ffmc(fo, t, rh, w, r)
            p = hesap.dmc(po, t, rh, r, le)
            d = hesap.dc(do, t, r, lf)
            isi = hesap.isi(f, w)
            u = hesap.bui(p, d)
            fwi = hesap.fwi(isi, u)
            yeni.append(satir + [ondalik_yaz(yuvarla(deger, basamak, "half_up"))
                                 for deger in (f, p, d, isi, u, fwi)])
            fo, po, do = f, p, d
    except (InvalidOperation, Overflow):
        raise ValueError("hesap tasmasi")
    return {"table": {"columns": sutunlar + list(_FWI_CIKTI), "rows": yeni}}
