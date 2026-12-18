_SPDX_ALANLAR = ("table", "expression_column", "allowed_licenses", "allowed_exceptions", "labels", "output_column",
                 "normalized_column")
_SPDX_ZORUNLU = ("table", "expression_column", "allowed_licenses", "labels", "output_column")
_SPDX_ETIKETLER = ("allowed", "denied", "invalid")
_SPDX_ISLECLER = ("AND", "OR", "WITH")
_SPDX_BOSLUKLAR = " \t\n\r"
_SPDX_KARAKTER = _re.compile(r"[A-Za-z0-9.+:() -]*")
_SPDX_SOZCUK = _re.compile(r"[()]|[A-Za-z0-9.+:-]+")
_SPDX_IDSTRING = _re.compile(r"[A-Za-z0-9.-]+")
_SPDX_KIMLIK = _re.compile(r"[A-Za-z0-9.-]+\+?")
_SPDX_KATLAMA = {k: k + 32 for k in range(0x41, 0x5B)}  # yalnız ASCII A-Z → a-z
_SPDX_EN_DERIN = 64


class _SpdxBozuk(Exception):
    """Satır ifadesi sözdizimce geçersiz (satır etiketi; bütün girdiyi bozmaz)."""


def _spdx_katla(metin):
    return metin.translate(_SPDX_KATLAMA)


def _spdx_terim_mi(sozcuk):
    """Üç lisans terimi biçiminden birine uyuyor mu (önekler ASCII harf duyarsız)."""
    kucuk = _spdx_katla(sozcuk)
    if kucuk.startswith("licenseref-"):
        return _SPDX_IDSTRING.fullmatch(sozcuk[len("licenseref-"):]) is not None
    if kucuk.startswith("documentref-"):
        kalan = sozcuk[len("documentref-"):]
        if kalan.count(":") != 1:
            return False
        sol, sag = kalan.split(":")
        return (_SPDX_IDSTRING.fullmatch(sol) is not None and _spdx_katla(sag).startswith("licenseref-")
                and _SPDX_IDSTRING.fullmatch(sag[len("licenseref-"):]) is not None)
    return _SPDX_KIMLIK.fullmatch(sozcuk) is not None


def _spdx_istisna_mi(sozcuk):
    return _SPDX_IDSTRING.fullmatch(sozcuk) is not None


class _SpdxAyristirici:
    """ifade := ve ("OR" ve)* ; ve := öğe ("AND" öğe)* ; öğe := terim ["WITH" istisna] | "(" ifade ")"."""

    def __init__(self, sozcukler):
        self.sozcukler, self.yer = sozcukler, 0

    def _bak(self):
        return self.sozcukler[self.yer] if self.yer < len(self.sozcukler) else None

    def tamami(self):
        dugum = self._ifade(0)
        if self.yer != len(self.sozcukler):
            raise _SpdxBozuk()
        return dugum

    def _ifade(self, derinlik):
        kollar = [self._ve(derinlik)]
        while self._bak() == "OR":
            self.yer += 1
            kollar.append(self._ve(derinlik))
        return ("OR", kollar)

    def _ve(self, derinlik):
        kollar = [self._oge(derinlik)]
        while self._bak() == "AND":
            self.yer += 1
            kollar.append(self._oge(derinlik))
        return ("AND", kollar)

    def _oge(self, derinlik):
        sozcuk = self._bak()
        if sozcuk == "(":
            if derinlik + 1 > _SPDX_EN_DERIN:
                raise _SpdxBozuk()
            self.yer += 1
            ic = self._ifade(derinlik + 1)
            if self._bak() != ")":
                raise _SpdxBozuk()
            self.yer += 1
            return ic
        if sozcuk is None or sozcuk == ")" or sozcuk in _SPDX_ISLECLER or not _spdx_terim_mi(sozcuk):
            raise _SpdxBozuk()
        self.yer += 1
        if self._bak() != "WITH":
            return ("T", sozcuk, None)
        self.yer += 1
        istisna = self._bak()
        if istisna is None or istisna in ("(", ")") or istisna in _SPDX_ISLECLER or not _spdx_istisna_mi(istisna):
            raise _SpdxBozuk()
        self.yer += 1
        return ("T", sozcuk, istisna)


def _spdx_sozcukle(metin):
    if not _SPDX_KARAKTER.fullmatch(metin):
        raise _SpdxBozuk()
    sozcukler = _SPDX_SOZCUK.findall(metin)
    if not sozcukler:
        raise _SpdxBozuk()
    return sozcukler


def _spdx_degerlendir(dugum, lisanslar, istisnalar):
    if dugum[0] == "T":
        _, terim, istisna = dugum
        if _spdx_katla(terim) not in lisanslar:
            return False
        return istisna is None or _spdx_katla(istisna) in istisnalar
    sonuclar = [_spdx_degerlendir(kol, lisanslar, istisnalar) for kol in dugum[1]]
    return all(sonuclar) if dugum[0] == "AND" else any(sonuclar)


def _spdx_normalize(sozcukler):
    parcalar = []
    for i, sozcuk in enumerate(sozcukler):
        if i and sozcukler[i - 1] != "(" and sozcuk != ")":
            parcalar.append(" ")
        parcalar.append(sozcuk)
    return "".join(parcalar)


def _spdx_ad(deger):
    if not isinstance(deger, str) or deger.strip(_SPDX_BOSLUKLAR) == "":
        raise ValueError("sutun adi")
    return deger


def _spdx_liste(deger, gecerli_mi):
    """Metin dizisi; her öğe kendi biçimine uyar; harf duyarsız yineleme yok. Katlanmış küme döner."""
    if not isinstance(deger, list) or not all(isinstance(oge, str) for oge in deger):
        raise ValueError("liste")
    katli = [_spdx_katla(oge) for oge in deger]
    if any(not gecerli_mi(oge) for oge in deger) or len(set(katli)) != len(katli):
        raise ValueError("liste ogesi")
    return frozenset(katli)


def _spdx_istek(request):
    if not isinstance(request, dict) or not set(request) <= set(_SPDX_ALANLAR) or \
            not set(_SPDX_ZORUNLU) <= set(request):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    etiketler = request["labels"]
    if not isinstance(etiketler, dict) or set(etiketler) != set(_SPDX_ETIKETLER):
        raise ValueError("etiket alanlari")
    degerler = [etiketler[ad] for ad in _SPDX_ETIKETLER]
    if not all(isinstance(d, str) and d.strip(_SPDX_BOSLUKLAR) != "" for d in degerler) or \
            len(set(degerler)) != len(degerler):
        raise ValueError("etiketler")


def perform(request):
    _spdx_istek(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    ifade_yer = sutun_yeri(sutunlar, _spdx_ad(request["expression_column"]))
    yeni_adlar = [_spdx_ad(request["output_column"])]
    if "normalized_column" in request:
        yeni_adlar.append(_spdx_ad(request["normalized_column"]))
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("yeni sutunlar ayni")
    lisanslar = _spdx_liste(request["allowed_licenses"], _spdx_terim_mi)
    istisnalar = _spdx_liste(request.get("allowed_exceptions", []), _spdx_istisna_mi)
    etiketler = request["labels"]
    normalize = len(yeni_adlar) == 2

    yeni = []
    for satir in satirlar:
        metin = satir[ifade_yer]
        try:
            sozcukler = _spdx_sozcukle(metin)
            dugum = _SpdxAyristirici(sozcukler).tamami()
        except _SpdxBozuk:
            ek = [etiketler["invalid"]] + ([""] if normalize else [])
        else:
            izinli = _spdx_degerlendir(dugum, lisanslar, istisnalar)
            ek = [etiketler["allowed"] if izinli else etiketler["denied"]]
            if normalize:
                ek.append(_spdx_normalize(sozcukler))
        yeni.append(satir + ek)
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
