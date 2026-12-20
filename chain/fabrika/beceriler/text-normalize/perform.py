import re as _tnm_re
import unicodedata as _tnm_ud

_TNM_ALANLAR = {"text", "unicode", "line_endings", "tabs_to_spaces", "collapse_spaces", "trim_trailing",
                "final_newline"}
_TNM_UNICODE = ("none", "NFC", "NFKC")
_TNM_SATIR_SONU = ("keep", "lf", "crlf")
_TNM_SON = ("keep", "ensure", "strip")
_TNM_COKLU_BOSLUK = _tnm_re.compile("\u0020{2,}")


def _tnm_istek_denetle(request):
    """Şemanın da denetlediği koşullar; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != _TNM_ALANLAR:
        raise ValueError("istek alanlari")
    if not isinstance(request["text"], str):
        raise ValueError("text metin degil")
    for alan, secenekler in (("unicode", _TNM_UNICODE), ("line_endings", _TNM_SATIR_SONU),
                             ("final_newline", _TNM_SON)):
        if not isinstance(request[alan], str) or request[alan] not in secenekler:
            raise ValueError("gecersiz secenek")
    sekme = request["tabs_to_spaces"]
    if isinstance(sekme, bool) or not isinstance(sekme, int) or not 0 <= sekme <= 16:
        raise ValueError("gecersiz tabs_to_spaces")
    for alan in ("collapse_spaces", "trim_trailing"):
        if not isinstance(request[alan], bool):
            raise ValueError("mantiksal degil")


def _tnm_satirlar(metin):
    """[(satır, satır sonu)]; satır sonu "\\n", "\\r\\n", "\\r" ya da "" (yalnız son satırda)."""
    satirlar = []
    bas = 0
    i = 0
    uzunluk = len(metin)
    while i < uzunluk:
        c = metin[i]
        if c == "\n" or c == "\r":
            if c == "\r" and i + 1 < uzunluk and metin[i + 1] == "\n":
                satirlar.append((metin[bas:i], "\r\n"))
                i += 1
            else:
                satirlar.append((metin[bas:i], c))
            bas = i + 1
        i += 1
    if bas < uzunluk:
        satirlar.append((metin[bas:], ""))
    return satirlar


def perform(request):
    _tnm_istek_denetle(request)
    metin = request["text"]
    # 1. Unicode normalleştirme
    if request["unicode"] != "none":
        metin = _tnm_ud.normalize(request["unicode"], metin)
    # 2. Satırlara bölme
    satirlar = _tnm_satirlar(metin)
    sekme = request["tabs_to_spaces"]
    kipi = request["line_endings"]
    yeni_son = {"keep": None, "lf": "\n", "crlf": "\r\n"}[kipi]
    parca = []
    for satir, son in satirlar:
        # 3. Sekmeler
        if sekme > 0:
            satir = satir.expandtabs(sekme)
        # 4. Ardışık U+0020
        if request["collapse_spaces"]:
            satir = _TNM_COKLU_BOSLUK.sub("\u0020", satir)
        # 5. Sondaki U+0020 ve U+0009
        if request["trim_trailing"]:
            satir = satir.rstrip("\u0020\u0009")
        # 6. Birleştirme
        if son and yeni_son is not None:
            son = yeni_son
        parca.append(satir + son)
    sonuc = "".join(parca)
    # 7. Son satır sonu
    son_kipi = request["final_newline"]
    if son_kipi == "ensure":
        if sonuc and sonuc[-1] not in "\r\n":
            if yeni_son is not None:
                sonuc += yeni_son
            else:
                ilk = next((s for _, s in satirlar if s), "\n")
                sonuc += ilk
    elif son_kipi == "strip":
        sonuc = sonuc.rstrip("\r\n")
    return {"text": sonuc}
