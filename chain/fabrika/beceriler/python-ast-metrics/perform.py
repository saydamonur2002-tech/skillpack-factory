import ast as _pam_ast
import io as _pam_io
import tokenize as _pam_tokenize
import warnings as _pam_warnings

_PAM_KOD_DISI = frozenset({_pam_tokenize.COMMENT, _pam_tokenize.NL, _pam_tokenize.NEWLINE, _pam_tokenize.INDENT,
                           _pam_tokenize.DEDENT, _pam_tokenize.ENCODING, _pam_tokenize.ENDMARKER})
_PAM_KARAR = (_pam_ast.If, _pam_ast.IfExp, _pam_ast.For, _pam_ast.AsyncFor, _pam_ast.While, _pam_ast.ExceptHandler,
              _pam_ast.match_case, _pam_ast.comprehension)
_PAM_GOVDELI = (_pam_ast.FunctionDef, _pam_ast.AsyncFunctionDef, _pam_ast.ClassDef, _pam_ast.If, _pam_ast.For,
                _pam_ast.AsyncFor, _pam_ast.While, _pam_ast.With, _pam_ast.AsyncWith, _pam_ast.Try, _pam_ast.TryStar,
                _pam_ast.Match)


def _pam_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"source"}:
        raise ValueError("istek alanlari")
    kaynak = request["source"]
    if not isinstance(kaynak, str) or not 1 <= len(kaynak) <= 50000:
        raise ValueError("source")
    if "\0" in kaynak:
        raise ValueError("NUL")


def _pam_satirlar(metin):
    """text-stats kuralı: LF, CRLF, CR satır sonu (CRLF tek); sondaki satır sonundan sonra boş satır yok."""
    sayi = 0
    bas = 0
    i = 0
    uzunluk = len(metin)
    while i < uzunluk:
        c = metin[i]
        if c == "\n" or c == "\r":
            sayi += 1
            if c == "\r" and i + 1 < uzunluk and metin[i + 1] == "\n":
                i += 1
            bas = i + 1
        i += 1
    if bas < uzunluk:
        sayi += 1
    return sayi


def _pam_belirtec_satirlari(kaynak):
    """(kod satırları, yorum satırları) kümeleri. Satır numaraları text-stats satırlarına denk gelsin diye
    CRLF ve CR, tokenize'a verilmeden önce LF yapılır (Python'un kaynağı okurken yaptığı çevirinin aynısı)."""
    duz = kaynak.replace("\r\n", "\n").replace("\r", "\n")
    kod = set()
    yorum = set()
    okuyucu = _pam_io.StringIO(duz).readline
    for belirtec in _pam_tokenize.generate_tokens(okuyucu):
        if belirtec.type == _pam_tokenize.COMMENT:
            yorum.add(belirtec.start[0])
        elif belirtec.type not in _PAM_KOD_DISI:
            kod.update(range(belirtec.start[0], belirtec.end[0] + 1))
    return kod, yorum


def _pam_agac_olc(agac):
    """Yinelemesiz gezinti: (functions, classes, imports, decision_points, max_depth)."""
    islev = sinif = ice = karar = en_derin = 0
    yigin = [(agac, 0)]
    while yigin:
        dugum, derinlik = yigin.pop()
        if isinstance(dugum, (_pam_ast.FunctionDef, _pam_ast.AsyncFunctionDef)):
            islev += 1
        elif isinstance(dugum, _pam_ast.ClassDef):
            sinif += 1
        elif isinstance(dugum, (_pam_ast.Import, _pam_ast.ImportFrom)):
            ice += 1
        if isinstance(dugum, _PAM_KARAR):
            karar += 1
            if isinstance(dugum, _pam_ast.comprehension):
                karar += len(dugum.ifs)
        elif isinstance(dugum, _pam_ast.BoolOp):
            karar += len(dugum.values) - 1
        if isinstance(dugum, _PAM_GOVDELI):
            derinlik += 1
            if derinlik > en_derin:
                en_derin = derinlik
        for cocuk in _pam_ast.iter_child_nodes(dugum):
            yigin.append((cocuk, derinlik))
    return islev, sinif, ice, karar, en_derin


def perform(request):
    _pam_istek_denetle(request)
    kaynak = request["source"]
    with _pam_warnings.catch_warnings():
        # SyntaxWarning gibi uyarılar stderr'e kaynak parçası yazmasın.
        _pam_warnings.simplefilter("ignore")
        try:
            agac = _pam_ast.parse(kaynak, mode="exec", feature_version=(3, 12))
        except SyntaxError:
            raise ValueError("sozdizimi") from None
        try:
            kod, yorum = _pam_belirtec_satirlari(kaynak)
        except (_pam_tokenize.TokenError, SyntaxError):
            raise ValueError("tokenize") from None
    islev, sinif, ice, karar, en_derin = _pam_agac_olc(agac)
    return {
        "lines": _pam_satirlar(kaynak),
        "code_lines": len(kod),
        "comment_lines": len(yorum),
        "functions": islev,
        "classes": sinif,
        "imports": ice,
        "decision_points": karar,
        "cyclomatic_complexity": 1 + karar,
        "max_depth": en_derin,
    }
