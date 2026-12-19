from fractions import Fraction as _exev_Fraction

_EXEV_SINIR = 10 ** 100          # ara değer payı/paydası mutlak değerce bunu aşamaz
_EXEV_SINIR_BIT = 333            # 2^333 > 10^100: bu kadar bitlik alt sınır aşılmış demektir
_EXEV_EN_UZUN = 256
_EXEV_EN_DERIN = 32
_EXEV_ISLECLER = "+-*/^()"


def _exev_istek_denetle(request, alanlar):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(alanlar):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _exev_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("gecersiz sutun adi")
    return deger


def _exev_denetle(deger):
    if abs(deger.numerator) > _EXEV_SINIR or deger.denominator > _EXEV_SINIR:
        raise ValueError("ara deger siniri")
    return deger


def _exev_belirtecler(metin):
    """Belirteç listesi: ("s", Fraction) ya da ("o", işleç). Tek geçiş, doğrusal."""
    if len(metin) < 1 or len(metin) > _EXEV_EN_UZUN:
        raise ValueError("ifade uzunlugu")
    belirtecler, i, n = [], 0, len(metin)
    while i < n:
        c = metin[i]
        if c == " ":
            i += 1
        elif c in _EXEV_ISLECLER:
            belirtecler.append(("o", c))
            i += 1
        elif "0" <= c <= "9":
            j = i
            while j < n and "0" <= metin[j] <= "9":
                j += 1
            tam = metin[i:j]
            if len(tam) > 32:
                raise ValueError("sayi uzunlugu")
            kesir = ""
            if j < n and metin[j] == ".":
                k = j + 1
                while k < n and "0" <= metin[k] <= "9":
                    k += 1
                kesir = metin[j + 1:k]
                if not 1 <= len(kesir) <= 8:
                    raise ValueError("sayi kesri")
                j = k
            belirtecler.append(("s", _exev_Fraction(int(tam + kesir), 10 ** len(kesir))))
            i = j
        else:
            raise ValueError("gecersiz karakter")
    if not belirtecler:
        raise ValueError("bos ifade")
    return belirtecler


def _exev_us(taban, us):
    """taban ^ us; üs tam sayı ve -64..64; sonuç sınırı hesaplamadan önce bit uzunluğuyla tahmin edilir."""
    if us.denominator != 1 or not -64 <= us.numerator <= 64:
        raise ValueError("gecersiz us")
    e = us.numerator
    if e == 0:
        return _exev_Fraction(1)
    pay, payda = taban.numerator, taban.denominator
    if pay == 0:
        if e < 0:
            raise ValueError("sifir negatif us")
        return _exev_Fraction(0)
    if e < 0:
        pay, payda, e = payda, pay, -e
        if payda < 0:
            pay, payda = -pay, -payda
    for k in (abs(pay), payda):
        if k > 1 and (k.bit_length() - 1) * e > _EXEV_SINIR_BIT:
            raise ValueError("ara deger siniri")
    # pay ile payda aralarında asal kaldığından kuvvetleri de sadeleşmiş kesirdir
    return _exev_denetle(_exev_Fraction(pay ** e, payda ** e))


class _exev_Ayristirici:
    def __init__(self, belirtecler):
        self.b, self.i, self.derinlik = belirtecler, 0, 0

    def _bak(self):
        return self.b[self.i] if self.i < len(self.b) else None

    def _islec_mi(self, *islecler):
        b = self._bak()
        return b is not None and b[0] == "o" and b[1] in islecler

    def ifade(self):
        deger = self.terim()
        while self._islec_mi("+", "-"):
            islec = self.b[self.i][1]
            self.i += 1
            sag = self.terim()
            deger = _exev_denetle(deger + sag if islec == "+" else deger - sag)
        return deger

    def terim(self):
        deger = self.tekli()
        while self._islec_mi("*", "/"):
            islec = self.b[self.i][1]
            self.i += 1
            sag = self.tekli()
            if islec == "*":
                deger = deger * sag
            else:
                if sag == 0:
                    raise ValueError("sifira bolme")
                deger = deger / sag
            deger = _exev_denetle(deger)
        return deger

    def _isaretler(self):
        eksi = False
        while self._islec_mi("+", "-"):
            if self.b[self.i][1] == "-":
                eksi = not eksi
            self.i += 1
        return eksi

    def tekli(self):
        eksi = self._isaretler()
        deger = self.kuvvet()
        return -deger if eksi else deger

    def kuvvet(self):
        # a ^ s1 b ^ s2 c ... = a ^ (s1 (b ^ (s2 c ...))) : sağdan birleşir, üs tekli işaret alabilir
        tabanlar, isaretler = [self.birincil()], []
        while self._islec_mi("^"):
            self.i += 1
            isaretler.append(self._isaretler())
            tabanlar.append(self.birincil())
        deger = tabanlar[-1]
        for k in range(len(tabanlar) - 1, 0, -1):
            if isaretler[k - 1]:
                deger = -deger
            deger = _exev_us(tabanlar[k - 1], deger)
        return deger

    def birincil(self):
        b = self._bak()
        if b is None:
            raise ValueError("eksik islenen")
        if b[0] == "s":
            self.i += 1
            return _exev_denetle(b[1])
        if b[1] != "(":
            raise ValueError("beklenmeyen islec")
        self.derinlik += 1
        if self.derinlik > _EXEV_EN_DERIN:
            raise ValueError("ayrac derinligi")
        self.i += 1
        deger = self.ifade()
        if not self._islec_mi(")"):
            raise ValueError("kapanmayan ayrac")
        self.i += 1
        self.derinlik -= 1
        return deger


def _exev_hesapla(metin):
    ayristirici = _exev_Ayristirici(_exev_belirtecler(metin))
    deger = ayristirici.ifade()
    if ayristirici.i != len(ayristirici.b):
        raise ValueError("fazla belirtec")
    return deger


def _exev_yaz(deger, basamak, kural):
    """Kesin kesri tam sayı aritmetiğiyle tek adımda yuvarlar; yazımı ve 32 basamak sınırını ondalik_yaz denetler."""
    olcek = 10 ** basamak
    bolum, kalan = divmod(abs(deger.numerator) * olcek, deger.denominator)
    iki_kalan = 2 * kalan
    if iki_kalan > deger.denominator or (iki_kalan == deger.denominator and (kural == "half_up" or bolum % 2 == 1)):
        bolum += 1
    isaret = "-" if deger.numerator < 0 and bolum != 0 else ""
    return ondalik_yaz(Decimal(f"{isaret}{bolum}E-{basamak}"))


def perform(request):
    _exev_istek_denetle(request, ("table", "expression_column", "result_column", "decimals", "rounding"))
    basamak, kural = request["decimals"], request["rounding"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    if not isinstance(kural, str) or kural not in KURALLAR:
        raise ValueError("gecersiz yuvarlama")
    ifade_adi, sonuc_adi = _exev_ad(request["expression_column"]), _exev_ad(request["result_column"])
    sutunlar, satirlar = tablo_ac(request["table"])
    yer = sutun_yeri(sutunlar, ifade_adi)
    yeni_sutun(sutunlar, sonuc_adi)
    yeni = [satir + [_exev_yaz(_exev_hesapla(satir[yer]), basamak, kural)] for satir in satirlar]
    return {"table": {"columns": sutunlar + [sonuc_adi], "rows": yeni}}
