# purejq kaynağı pakette değiştirilmeden references/upstream/src altında durur ve oradan içe aktarılır.
sys.path.insert(0, str(KOK / "references" / "upstream" / "src"))
import purejq as _jas_purejq  # noqa: E402
from purejq.parser import parse as _jas_parse  # noqa: E402

# Sonucu çağrıdan çağrıya değişebilen ya da işlevin dışına dokunan jq adları (saat, ortam, girdi akışı, stderr, çıkış).
_JAS_KAPSAM_DISI = frozenset((
    "now", "localtime", "gmtime", "mktime", "strftime", "strflocaltime", "strptime", "todate", "fromdate", "date",
    "todateiso8601", "fromdateiso8601", "dateadd", "datesub", "env", "input", "inputs", "input_line_number",
    "input_filename", "debug", "stderr", "halt", "halt_error", "builtins"))


def _jas_duz(deger):
    """Ayrıştırıcının liste ve nesne türlerini düz list ve dict'e çevirir (purejq düz Python değerleri bekler)."""
    if isinstance(deger, dict):
        return {k: _jas_duz(v) for k, v in deger.items()}
    if isinstance(deger, list):
        return [_jas_duz(v) for v in deger]
    return deger


def _jas_kapsam_disi(dugum):
    """Sözdizim ağacında kapsam dışı bir ad (çağrı, tanım ya da $ENV) var mı."""
    if isinstance(dugum, tuple):
        if len(dugum) > 1 and dugum[0] in ("call", "funcdef") and dugum[1] in _JAS_KAPSAM_DISI:
            return True
        if dugum[:2] == ("var", "ENV"):
            return True
    if isinstance(dugum, (tuple, list)):
        return any(_jas_kapsam_disi(alt) for alt in dugum)
    return False


def _jas_sayi_sinirinda(deger):
    if isinstance(deger, bool):
        return True
    if isinstance(deger, int):
        return abs(deger) <= MAKS_TAM
    if isinstance(deger, dict):
        return all(_jas_sayi_sinirinda(v) for v in deger.values())
    if isinstance(deger, list):
        return all(_jas_sayi_sinirinda(v) for v in deger)
    return True


def _jas_hesapla(kaynak, veri):
    try:
        if _jas_kapsam_disi(_jas_parse(kaynak)):
            return {"durum": "hata", "neden": "kapsam-disi"}
        program = _jas_purejq.compile(kaynak)
    except (_jas_purejq.JqError, _jas_purejq.JqParseError, RecursionError):
        return {"durum": "hata", "neden": "jq-hatasi"}
    try:
        for cikti in program.run(veri):
            # jq'nun kendi yazımıyla JSON metnine çevrilir (nan -> null, sonsuz -> en büyük sayı), sonra geri okunur.
            deger = json.loads(_jas_purejq.encode(cikti))
            if not _jas_sayi_sinirinda(deger):
                return {"durum": "hata", "neden": "sayi-siniri"}
            return {"durum": "deger", "deger": deger}
        return {"durum": "bos"}
    except (_jas_purejq.JqError, _jas_purejq.Halt, RecursionError, ArithmeticError):
        return {"durum": "hata", "neden": "jq-hatasi"}


def islev_cagri(nesne):
    """Her jq ifadesini (varsa tanımlar önüne eklenerek) veri üzerinde hesaplar; ifadenin ilk çıktısını seçer."""
    tanimlar = nesne.get("tanimlar", "")
    veri = _jas_duz(nesne["veri"])
    return {"sonuclar": [_jas_hesapla(f"{tanimlar} {ifade}" if tanimlar else ifade, veri)
                         for ifade in nesne["ifadeler"]]}


def _jas_sayi(f):
    """Kayan sayıyı RFC 8785'in (ECMAScript Number::toString) yazımıyla verir; repr en kısa geri dönen rakamları verir."""
    if f != f or f in (float("inf"), float("-inf")):
        raise ValueError("sonlu olmayan sayı")
    if f == 0:
        return "0"
    m, _, us = repr(abs(f)).partition("e")
    tam, _, kesir = m.partition(".")
    rakam = (tam + kesir).lstrip("0")
    n = len(rakam) + int(us or 0) - len(kesir)   # değer = 0.<rakam> x 10^n
    rakam = rakam.rstrip("0")
    k = len(rakam)
    isaret = "-" if f < 0 else ""
    if k <= n <= 21:
        return isaret + rakam + "0" * (n - k)
    if 0 < n <= 21:
        return isaret + rakam[:n] + "." + rakam[n:]
    if -6 < n <= 0:
        return isaret + "0." + "0" * (-n) + rakam
    e = n - 1
    return isaret + rakam[0] + ("." + rakam[1:] if k > 1 else "") + "e" + ("+" if e >= 0 else "-") + str(abs(e))


_jas_sablon_jcs = jcs


def jcs(v):
    """Şablondaki JCS'nin aynısı; yalnız kayan sayılar RFC 8785 yazımıyla (şablon repr kullanır, üslü sayılarda ayrışır)."""
    if isinstance(v, float):
        return _jas_sayi(v)
    if isinstance(v, list):
        return "[" + ",".join(jcs(x) for x in v) + "]"
    if isinstance(v, dict):
        anahtarlar = sorted(v, key=lambda a: a.encode("utf-16-be"))
        return "{" + ",".join(json.dumps(a, ensure_ascii=False) + ":" + jcs(v[a]) for a in anahtarlar) + "}"
    return _jas_sablon_jcs(v)
