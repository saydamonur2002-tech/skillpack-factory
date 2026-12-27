"""leibniz-ayir: Türkçe sözü kök ve eklerine ayırır.

Girdi : {"soz": tek söz (boşluksuz)}
Sonuç : {"durum": "tamam", "ayrisimlar": [{"kok": kök, "tur": kök türü, "ekler": [ek etiketi, ...],
                                           "parcalar": [kökün ve her ek öbeğinin sözdeki yazılışı]}]}
        {"durum": "bilmiyorum", "neden": "ayrisim-yok"}
Kural : kök sözlüğü, eklerin sırası ve ek biçimleri TRmorph'tan (MIT) alınmış veridir (veri/KAYNAK.md); bu dosya
        o veriyi yürütür: sözlükte kökten başlayıp izinli ek sırasıyla ilerler, ses kurallarını uygular ve
        yazılışı söze tam eşit çıkan bütün ayrışımları verir. Birden çok ayrışım varsa hepsi verilir, sıralanmaz
        (çıktı sırası alfabetiktir), biri seçilmez. Sözlükte olmayan kök tahmin edilmez.
        Ses kuralları TRmorph morph-phon.xfst kurallarının elle aktarımıdır; aktarılmayanlar LEIBNIZ.md'de yazılıdır.
"""
import json
from pathlib import Path

_VERI = Path(__file__).resolve().parent.parent.parent / "veri"

S = frozenset
Vfr, Vfu = S("öüÖÜ") | {"^sFRV"}, S("eiEİîÎ") | {"^sFUV"}
Vbr, Vbu = S("ouOUûÛ") | {"^sBRV"}, S("aıAIâÂ") | {"^sBUV"}
Vf, Vb = Vfr | Vfu, Vbr | Vbu
VOWEL = Vf | Vb
VXX = S(["^A", "^I"])
VPAL = S(["^pA", "^pI", "^pO", "^pU", "^pÂ", "^pÎ", "^pÔ", "^pÛ"])
VSIL = S(["^sFRV", "^sFUV", "^sBRV", "^sBUV"])
VALL = VOWEL | VXX | VPAL | VSIL
CONSV = S("bdcgvzjfğlmnrwyBDCGVZJFĞLMNRWY") | {"^sVC"}
CONSUV = S("ptçkfsşhPTÇKFSŞH") | {"^sUC"}
CONS = CONSV | CONSUV
CONSXX = S(["^c", "^p", "^t", "^k", "^g", "^K", "^D", "^C", "@LN"])
CONSALL = CONS | CONSXX
CBUF = {"^(y)": "y", "^(s)": "s", "^(ş)": "ş", "^(n)": "n"}
B = S(["@MB", "@RB", "@dB"])
INT = B | S(["@M", "@MREDUP", "@NCOMP", "@opt3", "@APOS", "^NS", "^NNS"])
APOS = S("'’")
INTA = INT | APOS


def E(*s):
    return S(s)


def _ileri(d, i, kalip, k=0):
    """Kalıbın d[i:] başında eşleştiği bitiş konumları. Öge: küme (tek simge), ("*"|"+"|"?", küme), "#" (uç)."""
    if k == len(kalip):
        yield i
        return
    o = kalip[k]
    if o == "#":
        if i == len(d):
            yield from _ileri(d, i, kalip, k + 1)
    elif isinstance(o, tuple):
        j = i
        if o[0] in "*?":
            yield from _ileri(d, i, kalip, k + 1)
        while j < len(d) and d[j] in o[1]:
            j += 1
            yield from _ileri(d, j, kalip, k + 1)
            if o[0] == "?":
                break
    elif i < len(d) and d[i] in o:
        yield from _ileri(d, i + 1, kalip, k + 1)


def _var(d, i, kaliplar):
    return any(True for kalip in kaliplar for _ in _ileri(d, i, kalip))


def _sol(d, i, kaliplar):
    ters = d[:i][::-1]
    return any(True for kalip in kaliplar for _ in _ileri(ters, 0, kalip[::-1]))


def kural(d, hedefler, yeni, sol=None, sag=None):
    """Eş zamanlı yeniden yazma (bağlam girdiye bakar). hedefler: kalıp listesi (boş kalıp = araya ekleme)."""
    ilk = None
    for h in hedefler:
        if not h or not isinstance(h[0], frozenset):
            break
        ilk = h[0] if ilk is None else ilk | h[0]
    else:
        if ilk.isdisjoint(d):   # hedefin ilk simgesi dizide yok: kural uygulanamaz
            return d
    c, i, n = [], 0, len(d)
    while i <= n:
        bitis = None
        for h in hedefler:
            for j in _ileri(d, i, h):
                if (h or i <= n) and (sol is None or _sol(d, i, sol)) and (sag is None or _var(d, j, sag)):
                    bitis = j if bitis is None else max(bitis, j)
        if bitis is not None and (bitis > i or hedefler == [[]]):
            c += yeni(d[i:bitis]) if callable(yeni) else yeni
            if bitis > i:
                i = bitis
                continue
        if i < n:
            c.append(d[i])
        i += 1
    return c


_B, _Bp, _I = ("*", B), ("+", B), ("*", INT)
_sI, _lAr = [E("^(s)"), E("^I")], [E("l"), E("^A"), E("r")]


def _abbr(d):
    if "@ABBR" not in d:
        return [d]
    k = d.index("@ABBR")
    if k and all(x in CONS - {"^sVC", "^sUC"} for x in d[:k]):
        d = d[:k] + ["^sFUV"] + d[k:]
        k += 1
    d = d[:k] + d[k + 1:]
    return [d] if k and d[k - 1] == "." else [d, d[:k] + ["."] + d[k:]]


def _apos(d):
    d = kural(d, [[E("@APOS")]], [], sag=[[_Bp, "#"]])
    if "@APOS" not in d:
        return [d]
    return [[(im if x == "@APOS" else x) for x in d] for im in ("'", "’")]


def _compnoun(d):
    d = kural(d, [_sI], [], sag=[[E("@NCOMP"), B, E("l"), ("?", INT), E("^A"), E("r")]])
    d = kural(d, [_lAr], ["l", "^A", "r", "@MB", "^(s)", "^I"], sol=[[E("@NCOMP"), B]], sag=[[E("@MB")]])
    d = kural(d, [_sI + [E("@MB")] + _lAr], ["l", "^A", "r", "@MB", "^(s)", "^I"],
              sol=[[("?", E("@NCOMP")), B, ("?", APOS)]], sag=[[E("@MB")]])
    return [[x for x in d if x != "@NCOMP"]]


def _delete_si(d):
    sag = [[_Bp] + _sI + [B], [_Bp] + _lAr + [E("^I"), B], [_Bp, E("l"), E("^I")], [_Bp, E("s"), E("^I"), E("z")],
           [_Bp, E("^C"), E("^I")]]
    c, i = [], 0
    while i < len(d):
        if d[i:i + 2] == ["^(s)", "^I"] and (
                _var(d, i + 2, sag)
                or (_sol(d, i, [[E("^(y)"), E("^A"), E("s"), E("^I"), _Bp]]) and _var(d, i + 2, [[B]]))
                or (_sol(d, i, [_sI + [E("@RB"), APOS]]) and _var(d, i + 2, [[E("@MB")]]))):
            i += 2
            continue
        c.append(d[i])
        i += 1
    return [c]


def _delete_lar(d):
    d = kural(d, [_lAr], [], sol=[[B]], sag=[[_Bp] + _lAr])
    d = kural(d, [_lAr], [], sol=[[B] + _lAr + [("?", E("^I")), _Bp]])
    return [kural(d, [_lAr], [], sol=[[B] + _lAr + [E("@MB"), E("^(s)"), ("?", E("^I")), ("+", E("@MB"))]])]


def _insert_n(d):
    hedef = [[E("^D"), E("^A"), E("n")], [E("^D"), E("^A")], [E("^(y)"), E("^A")], [E("^(y)"), E("^I")],
             [E("^C"), E("^A")]]
    son = ("+", B | APOS)
    sol = [[B, E("^(s)", "s"), E("^I"), son], [B, _Bp] + _lAr + [E("^I"), son], [B, _Bp, E("k"), E("i", "ü"), son],
           [B] + _lAr + [E("^I"), son], [B, E("k"), E("i", "ü"), son]]
    return [kural(d, hedef, lambda m: ["n"] + [x for x in m if x != "^(y)"], sol=sol, sag=[[E("@MB")]])]


def _dels(d):
    if "@DELS@" not in d:
        return [d]
    sil = kural(d, [[E("^(s)")]], [], sol=[[E("@DELS@"), _I]])
    return [[x for x in f if x != "@DELS@"] for f in (d, sil)]


def _baslar(d, sozler):
    """Dizi, verilen sözlerden biri + @RB ile mi başlıyor; (söz, @RB konumu) ya da None. @PRN atlanır."""
    k = d.index("@RB") if "@RB" in d else -1
    bas = "".join(x for x in d[:k] if x != "@PRN") if k > 0 else None
    return (bas, k) if bas in sozler else None


def _pronoun(d):
    cikti = [d]
    b = _baslar(d, ("ben", "sen"))
    if b and "@PRN" in d and d[b[1] + 1:b[1] + 4] == ["^(y)", "^A", "@MB"]:
        d = [d[0], "a"] + d[2:]
    hal = [[E("^(y)"), E("^I"), E("@MB")], [E("^(y)"), E("^A"), E("@MB")], [E("^D"), E("^A"), E("n"), E("@MB")],
           [E("^C"), E("^A"), E("@MB")], [E("^D"), E("^A"), E("@MB")]]
    cog = [[E("l"), E("^A"), ("?", E("r")), E("@MB")], [E("^(y)"), E("l"), E("^A"), E("@MB")],
           [E("s"), E("^I"), E("z"), E("@MB")]]
    for sozler, kaliplar in ((("o", "bu", "şu", "kendi", "kendisi", "biri", "birisi", "birileri", "üzeri", "kendileri"), hal),
                             (("o", "bu", "şu"), cog)):
        b = _baslar(d, sozler)
        if b:
            j = b[1] + 1
            while j < len(d) and (d[j] in B or d[j] in APOS):
                j += 1
            if _var(d, j, kaliplar):
                d = d[:j] + ["n"] + d[j:]
    b = _baslar(d, ("o", "bu", "şu"))
    if b:
        j = b[1] + 1
        while j < len(d) and (d[j] in B or d[j] in APOS):
            j += 1
        if _var(d, j, [[E("^(I)"), E("m", "n"), E("@MB")], [E("^(I)"), E("m", "n"), E("^I"), E("z"), E("@MB")]]):
            d = d[:b[1]] + ["y"] + d[b[1]:]
    cikti = [d]
    b = _baslar(d, ("ben", "sen", "biz", "o", "siz", "bu", "şu", "kim"))
    if b and (d[:b[1]].count("@PRN") or b[0] not in ("ben", "sen", "biz")):
        j = b[1] + 1
        while j < len(d) and (d[j] in B or d[j] in APOS):
            j += 1
        if j < len(d) and d[j] == "n":
            j += 1
        if d[j:j + 4] == ["^(y)", "l", "^A", "@MB"]:
            cikti.append(d[:j] + ["^(n)", "^I", "n"] + d[j:])
    son = []
    for f in cikti:
        b = _baslar(f, ("ben", "biz"))
        if b and "@PRN" in f[:b[1]]:
            f = kural(f, [[E("n")]], ["m"], sol=[["#", E("b"), E("e", "i"), E("n", "z"), E("@PRN"), _Bp, E("^(n)"), E("^I")]])
        son.append([x for x in f if x != "@PRN"])
    return son


def _insert_y(d):
    b = _baslar(d, ("su", "özsu", "karasu"))
    if b and b[1] + 1 < len(d) and d[b[1] + 1] in ("^(I)", "^(n)", "^(s)"):
        d = d[:b[1] + 1] + ["y"] + d[b[1] + 1:]
    if d[:2] == ["i", "@RB"] and len(d) > 2 and d[2] == "^(y)":
        d = d[:2] + d[3:]
    b = _baslar(d, ("ne", "akarsu", "Akarsu"))
    if b and b[1] + 1 < len(d) and d[b[1] + 1] in ("^(I)", "^(n)", "^(s)"):
        return [d, d[:b[1] + 1] + ["y"] + d[b[1] + 1:]]
    return [d]


def _passive(d):
    cikti = [d]
    b = _baslar(d, ("de", "ye", "yaşa", "kapa", "boya", "söyle", "iste"))
    if b and d[b[1] + 1:b[1] + 4] == ["^(I)", "@LN", "@MB"]:
        cikti.append(d[:b[1] + 1] + ["n"] + d[b[1] + 1:])
    son = []
    for f in cikti:
        b = _baslar(f, ("kapa", "anla"))
        if b and f[b[1] + 1:b[1] + 4] == ["^(I)", "@LN", "@MB"]:
            f = f[:b[1] + 1] + ["t" if b[0] == "kapa" else "ş"] + f[b[1] + 1:]
        for ln in ("@LN", "@LN2"):
            f = kural(f, [[E(ln)]], ["n"], sol=[[VALL | E("l"), _I, E("^(I)")]], sag=[[E("@MB")]])
            f = [("l" if x == ln else x) for x in f]
        son.append(f)
    return son


def _causative(d):
    d = kural(d, [[E("@CAUS")]], ["t"], sol=[[VALL | E("l", "r"), _I]], sag=[[E("@MB")]])
    c = []
    for x in d:
        c += ["^D", "^I", "r"] if x == "@CAUS" else [x]
    return [c]


def _optative(d):
    d = kural(d, [[E("^(y)"), E("^A")]], [], sol=[[B]], sag=[[E("@MB"), E("@opt3")]])
    return [[x for x in d if x not in ("@opt3", "@miSPC")]]


_MA = [B, E("m"), E("^A"), E("@MB")]


def _neg_aorist(d):
    d = kural(d, [[E("^(I)"), E("r")]], ["z"], sol=[_MA], sag=[[E("@MB")]])
    d = kural(d, [[E("z")]], [], sol=[_MA], sag=[[E("@MB"), E("^(y)"), E("^I"), E("m", "z"), E("@MB")]])
    return [kural(d, [[E("^(y)"), E("^I")]], [], sol=[_MA + [E("@MB")]], sag=[[E("m"), E("@MB")]])]


def _buffer(d):
    d = kural(d, [[S(CBUF)]], [], sol=[[CONS | CONSXX, ("*", INTA)]])
    d = [CBUF.get(x, x) for x in d]
    d = kural(d, [[E("^(I)", "^(A)")]], [], sol=[[VOWEL | VXX, ("*", INTA)]])
    return [[{"^(I)": "^I", "^(A)": "^A"}.get(x, x) for x in d]]


def _deye_yor(d):
    d = kural(d, [[E("e")]], ["i"], sol=[["#", E("d", "y")]], sag=[[E("@RB"), _B, E("y")]])
    return [kural(d, [[E("a", "e", "^A")]], ["^I"], sag=[[B, ("?", E("^I")), E("y"), _I, E("o"), E("r"), E("@MB")]])]


_PV = {"^pA": "a", "^pI": "ı", "^pO": "o", "^pU": "u", "^pÂ": "â", "^pÎ": "î", "^pÔ": "ô", "^pÛ": "û"}


def _harmony(d):
    c, son = [], None
    for x in d:
        if x == "^I":
            x = ("ı" if son in Vbu else "u" if son in Vbr else "ü" if son in Vfr or son in ("^pO", "^pU")
                 else "i")
        elif x == "^A":
            x = "a" if son in Vb else "e"
        if x in VALL:
            son = x
        c.append(x)
    return [[_PV.get(x, x) for x in c]]


def _epenthesis(d):
    d = kural(d, [[VOWEL]], [], sag=[[E("@DEL@"), CONSALL, _I, VALL]])
    return [[x for x in d if x != "@DEL@"]]


def _devoicing(d):
    unlu = [[_I, VOWEL | VXX]]
    yumusak = {"^c": "c", "^g": "ğ", "^p": "b", "^t": "d"}
    d = kural(d, [[S(yumusak)]], lambda m: [yumusak[m[0]]], sag=unlu)
    d = kural(d, [[E("^k")]], ["g"], sol=[[E("n")]], sag=unlu)
    d = kural(d, [[E("^k")]], ["ğ"], sag=unlu)
    sert = {"^c": "ç", "^g": "g", "^K": "k", "^p": "p", "^t": "t", "^k": "k"}
    cikti = []
    for ksecim in ("y", "ğ"):
        f = kural(d, [[E("^K")]], [ksecim], sag=unlu)
        f = [sert.get(x, x) for x in f]
        if f not in cikti:
            cikti.append(f)
    return cikti


def _assimilation(d):
    sert = {"^D": "t", "^C": "ç", "^G": "k"}
    d = kural(d, [[S(sert)]], lambda m: [sert[m[0]]], sol=[[CONSUV, ("*", INTA)]])
    return [[{"^D": "d", "^C": "c", "^G": "g"}.get(x, x) for x in d]]


def _redup_silent(d):
    c = []
    for i, x in enumerate(d):
        if x == "@DUP@":
            if i + 1 < len(d) and d[i + 1] in CONS and _var(d, i + 2, [[_I, VALL]]):
                c.append(d[i + 1])
            continue
        c.append(x)
    return [[x for x in c if x not in VSIL and x not in ("^sVC", "^sUC")]]


def _kiku(d):
    f = kural(d, [[E("i")]], ["ü"], sol=[[E("ü"), ("*", S(set(d)) - VALL), B, E("k")]], sag=[[E("@MB")]])
    return [d] if f == d else [d, f]


def _mredup(d):
    if "@MREDUP" not in d:
        return [d]
    d = [x for x in d if x != "@MREDUP"]
    return [["m"] + (d if d[0] in VALL else d[1:])]


_DUZ = {"î": "i", "Î": "İ", "û": "u", "Û": "U", "â": "a", "Â": "A"}
_BUYUK = dict(zip("abcçdefgğhıijklmnoöprsştuüvyzîûâ", "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZÎÛÂ"))


def _yazim(d):
    cikti = [d]
    duz = [_DUZ.get(x, x) for x in d]
    if duz != d:
        cikti.append(duz)
    for f in list(cikti):
        k = next((i for i, x in enumerate(f) if x not in B), None)
        if k is not None and f[k] in _BUYUK:
            cikti.append(f[:k] + [_BUYUK[f[k]]] + f[k + 1:])
    return cikti


_SIRA = [lambda d: [[x for x in d if x not in ("^NS", "^NNS", "ˈ")]], _abbr, _apos,
         lambda d: [[x for x in d if x != "@dB"]], _compnoun, _delete_si, _delete_lar,
         lambda d: [kural(d, [[E("^(I)"), E("n"), E("^c")]], ["^c"], sol=[[E("n"), _Bp]], sag=[[E("@MB")]])],
         _insert_n, _dels, _pronoun, _insert_y, _passive, _causative, _optative, _neg_aorist, _buffer, _deye_yor,
         _harmony, _epenthesis, _devoicing, _assimilation, _redup_silent, _kiku, _mredup, _yazim]
_ALINMAYAN = ("@tSep", "@dSep", "@RomNum", "@MREDUP")   # aktarılmayan kurallar: bu simgeyi taşıyan yol yürümez


_ONBELLEK = {}


def yuzey(simgeler):
    """Alt dizgi (simge dizisi) -> yazılış listesi; her yazılış, @MB ve @RB sınırları duran simge listesidir."""
    anahtar = tuple(simgeler)
    if anahtar not in _ONBELLEK:
        if len(_ONBELLEK) > 200000:
            _ONBELLEK.clear()
        _ONBELLEK[anahtar] = _yuzey(simgeler)
    return _ONBELLEK[anahtar]


def _yuzey(simgeler):
    if any(x in _ALINMAYAN for x in simgeler):
        return []
    bicimler = [list(simgeler)]
    for adim in _SIRA:
        yeni = []
        for b in bicimler:
            for f in adim(b):
                if f not in yeni:
                    yeni.append(f)
        bicimler = yeni
    return [f for f in bicimler if all(len(x) == 1 or x in B or x == "@M" for x in f)]


def _duz(f):
    return "".join(x for x in f if len(x) == 1)


_VERILER = {}


def _yukle():
    if not _VERILER:
        ek = json.loads((_VERI / "ekler.json").read_text(encoding="utf-8"))
        cok = ek["cok_karakterli"]

        def simgele(metin):
            c, i = [], 0
            while i < len(metin):
                for s in cok:
                    if metin.startswith(s, i):
                        break
                else:
                    s = metin[i]
                c.append(s)
                i += len(s)
            return tuple(c)

        _VERILER["simgele"] = simgele
        _VERILER["sozlukler"] = {ad: [(u, simgele(a), s) for u, a, s in kayitlar]
                                 for ad, kayitlar in ek["sozlukler"].items()}
        kokler = {}
        for satir in (_VERI / "kokler.tsv").read_text(encoding="utf-8").splitlines():
            ust, alt, sonraki = satir.split("\t")
            kokler.setdefault(alt.lstrip("ˈ")[:1], []).append((ust, alt, sonraki))
        _VERILER["kokler"] = kokler
    return _VERILER


_KUCUK = {v: k for k, v in _BUYUK.items()}
_TEMIZ = {"^c": "ç", "^g": "g", "^K": "k", "^p": "p", "^t": "t", "^k": "k", "^pA": "a", "^pI": "ı", "^pO": "o",
          "^pU": "u", "^pÂ": "â", "^pÎ": "î", "^pÔ": "ô", "^pÛ": "û"}
_DARALT = [("<p3p:0>", "<p3p>"), ("<3p:sInlAr>", "<3p>"), ("<3p:sIn>", "<3p>"), ("<3p:0>", "<3p>"), ("<3s:0>", "<3s>"),
           ("<2s:sAnA>", "<2s>"), ("<2s:yIn>", "<2s>"), ("<2p:yInIz>", "<2p>"), ("<2p:yIn>", "<2p>"),
           ("<2p:sAnIz>", "<2p>"), ("<vn:infmAK>", "<vn:inf>"), ("<vn:infmA>", "<vn:inf>"), ("<cv:den:z>", "<cv:den>"),
           ("<dim:cIk>", "<dim>"), ("<dim:cAk>", "<dim>"), ("<dim:IcAk>", "<dim>"), ("<dim:AcAk>", "<dim>"),
           ("<dim:cAgIz>", "<dim>")]


_DAR, _GENIS = ("ı", "i", "u", "ü"), ("a", "e", "ı", "i", "u", "ü")
_ELE = {"^(I)": _DAR + ("",), "^(A)": _GENIS + ("",), "^(y)": ("y", "n", ""),
        "^(s)": ("s", ""), "^(n)": ("n", ""), "^(ş)": ("ş", ""), "^D": ("d", "t"), "^C": ("c", "ç"), "^G": ("g", "k"),
        "^k": ("k", "ğ", "g"), "^p": ("p", "b"), "^t": ("t", "d"), "^c": ("ç", "c"), "^g": ("g", "ğ"),
        "^K": ("k", "y", "ğ"), "@LN": ("l", "n"), "@LN2": ("l", "n"), "@APOS": ("'", "’", ""), "@ABBR": ("", "."),
        "@CAUS": ("t", "dır", "dir", "dur", "dür", "tır", "tir", "tur", "tür"),
        "@MB": ("", "n", "y", "s", "t", "ş", "nın", "nin", "nun", "nün", "ın", "in", "un", "ün", "ım", "im", "um", "üm"),
        "@DUP@": tuple("bcçdfgğhjklmnprsştvyz") + ("",)}
_ELE["@RB"] = _ELE["@MB"]
for _s, _h in _PV.items():
    _ELE[_s] = (_h, _DUZ.get(_h, _h))


def _secenek(x, onceki, sonraki, ilk):
    """Ön eleme: bir simgenin yazıda alabileceği biçimlerin üst kümesi. Silinme yalnız bir kuralın sildiği yerde
    seçenektir: tampon simgeler, @DEL@ önündeki ünlü, l^Ar öbeği, ^(I)r'nin r'si, ^(s)/^(y) ardındaki ^I/^A,
    ^c önündeki n."""
    if x in _ELE:
        return _ELE[x]
    if x == "ˈ":
        return ("",)
    if x == "^A":
        return _GENIS + ("",) if onceki in ("^(y)", "l") else _GENIS
    if x == "^I":
        return _DAR + ("",) if onceki in ("^(s)", "^(y)") else _DAR
    if len(x) != 1:
        return ("",)
    s = {x, _DUZ.get(x, x)}
    if ilk:
        s |= {_BUYUK.get(y, y) for y in list(s)}
    if x in "ae":
        s |= set(_GENIS)
    elif x == "i":
        s.add("ü")
    if x in VOWEL and sonraki == "@DEL@":
        s.add("")
    if x == "n":
        s.add("m")
        if sonraki == "^c":
            s.add("")
    elif x == "l" and sonraki == "^A":
        s.add("")
    elif x == "r" and onceki in ("^A", "^(I)"):
        s |= {"", "z"}
    return tuple(s)


def _kok_yaz(simgeler):
    """Kökün sözlük yazımı (TRmorph AFilter karşılığı): @NCOMP yerine ^(s)^I konur; tampon, ünlü uyumu ve sert
    ünsüz kuralları uygulanır; öteki iç simgeler atılır."""
    d = []
    for x in simgeler:
        d += ["^(s)", "^I"] if x == "@NCOMP" else [] if x[0] in "@ˈ" or x in VSIL or x in ("^sVC", "^sUC") else [x]
    d = _devoicing(_harmony(_buffer(d)[0])[0])[0]
    return "".join(_TEMIZ.get(x, x) for x in d if len(x) == 1 or x in _TEMIZ)


def cozumle(soz, sinir=400000):
    """Söz -> {çözümleme dizgisi (kök<Tür><ek>...): parçalar}. TRmorph çözümleme biçimi.
    Yürüyüş: kökten başlanır, ek sözlüklerinde ilerlenir. Her adımda ucuz bir ön eleme (simge başına olası yazılışlar)
    sözle bağdaşmayan dalı keser; söze varan dalda ses kuralları bütünüyle uygulanır ve yazılış söze tam eşitse
    ayrışım kabul edilir. Ön eleme yalnız dal keser, hiçbir ayrışımı kabul ettirmez."""
    v = _yukle()
    sozlukler, simgele = v["sozlukler"], v["simgele"]
    sonuc, sayac, n = {}, [0], len(soz)

    def ilerle(konumlar, simgeler, onceki, basta=False):
        for k, x in enumerate(simgeler):
            secenekler = _secenek(x, simgeler[k - 1] if k else onceki,
                                  simgeler[k + 1] if k + 1 < len(simgeler) else None, basta and k == 0)
            konumlar = {q + len(o) for q in konumlar for o in secenekler if soz.startswith(o, q)}
            if not konumlar:
                break
        return frozenset(konumlar)

    def tam(alt):
        return [f for f in yuzey(alt) if _duz(f) == soz]

    def bagdasir(alt):
        """İkinci eleme (ön elemeyi geçen dalda): ses kuralları uygulanmış yazılışın son iki harfi dışındaki bölümü
        (ya da son ek öbeği atılmış hali) sözün başı olmalıdır; sonraki ek en çok bu kadarını değiştirir ya da siler."""
        for f in yuzey(alt):
            y = _duz(f)
            if len(y) <= n + 2 and soz.startswith(y[:max(0, len(y) - 2)]):
                return True
            k = max((i for i, x in enumerate(f) if x in B), default=0)
            onceki = _duz(f[:k])
            if len(onceki) <= n + 1 and soz.startswith(onceki[:max(0, len(onceki) - 1)]):
                return True
        return False

    bellek, yolda = {}, set()

    def yuru(sozluk, alt, konumlar, derinlik=0):
        """(sözlük, alt dizgi) durumundan söze varan tamamlamalar: [(üst eki, yazılış)]. Harf eklemeyen ek zinciri
        en çok 4 simge sürer (sıfır ekle sonsuz türetme durur); aynı duruma yol üstünde yeniden girilmez."""
        anahtar = (sozluk, alt)
        if anahtar in bellek:
            return bellek[anahtar]
        if anahtar in yolda or derinlik > 4 * n + 24:   # sözün boyuna göre olabilecek en uzun ek zinciri
            return []
        yolda.add(anahtar)
        sayac[0] += 1
        if sayac[0] > sinir:
            raise OverflowError
        bulunan = []
        for u, a, sonraki in sozlukler.get(sozluk, ()):
            yeni_alt = alt + a
            yeni_konum = ilerle(konumlar, a, alt[-1] if alt else None) if a else konumlar
            if not yeni_konum:
                continue
            if sonraki == "#":
                if n in yeni_konum:
                    bulunan += [(u, f) for f in tam(yeni_alt)]
                continue
            harfsiz = 0
            for x in reversed(yeni_alt):
                if x[0] != "@":
                    break
                harfsiz += 1
            if harfsiz <= 4 and (not any(x[0] != "@" for x in a) or bagdasir(yeni_alt)):
                bulunan += [(u + u2, f) for u2, f in yuru(sonraki, yeni_alt, yeni_konum, derinlik + 1)]
        yolda.discard(anahtar)
        bellek[anahtar] = bulunan
        return bulunan

    for ilk in sorted({soz[0], _KUCUK.get(soz[0], soz[0]), _DUZ.get(soz[0], soz[0])} | {k for k, d in _DUZ.items() if d == soz[0]}):
        for ust, alt, sonraki in v["kokler"].get(ilk, ()):
            alt_s = simgele(alt)
            konumlar = ilerle({0}, alt_s, None, True) if alt_s[:1] != ("ˈ",) else \
                ilerle({0}, alt_s[1:], None, True)
            if not konumlar:
                continue
            kok = ust
            if sonraki == "#":
                if n in konumlar:
                    for f in tam(alt_s):
                        sonuc.setdefault(kok, f)
            else:
                for u2, f in yuru(sonraki, alt_s, konumlar):
                    sonuc.setdefault(kok + u2, f)
    temiz = {}
    for ust, f in sonuc.items():
        for eski, yeni in _DARALT:
            ust = ust.replace(eski, yeni)
        parcalar, simdi = [], ""
        for x in f:
            if x in B:
                parcalar.append(simdi)
                simdi = ""
            elif len(x) == 1:
                simdi += x
        k = ust.find("<")
        ust = _kok_yaz(simgele(ust if k < 0 else ust[:k])) + ("" if k < 0 else ust[k:])
        temiz.setdefault(ust, [p for p in parcalar + [simdi] if p])
    return temiz


def perform(request):
    if not isinstance(request, dict) or set(request) != {"soz"} or not isinstance(request["soz"], str) \
            or not request["soz"] or any(c.isspace() for c in request["soz"]) or len(request["soz"]) > 64:
        raise ValueError("soz")
    ayrisimlar = []
    for cozum, parcalar in sorted(cozumle(request["soz"]).items()):
        k = cozum.find("<")
        etiketler = cozum[k + 1:-1].split("><") if k >= 0 else []
        ayrisimlar.append({"kok": cozum[:k] if k >= 0 else cozum, "tur": etiketler[0] if etiketler else "",
                           "ekler": etiketler[1:], "parcalar": parcalar})
    if not ayrisimlar:
        return {"durum": "bilmiyorum", "neden": "ayrisim-yok"}
    return {"durum": "tamam", "ayrisimlar": ayrisimlar}
