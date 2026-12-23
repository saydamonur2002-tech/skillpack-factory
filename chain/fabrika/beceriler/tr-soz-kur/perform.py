# tr-soz-kur: parçalarından (değinge, kökses, kökün kalanı, tür, ek etiketleri) bir Türkçe söz kurar.
# Bu dosyadan önce gömülen dosya (leibniz/beceriler/leibniz-ayir/perform.py) ses kurallarını getirir: _SIRA,
# _ALINMAYAN, _DARALT, B. Buradaki perform onun perform'unun yerini alır. Veri paketin assets/ dizinindedir.

_TK_VERI = Path(__file__).resolve().parent.parent / "assets"
_TK_UNLU, _TK_UNSUZ = "aeıioöuüâîû", "bcçdfgğhjklmnprsştvyzqwx"
_TK_BELLEK = {}


def _tk_yukle():
    if not _TK_BELLEK:
        ek = json.loads((_TK_VERI / "ekler.json").read_text(encoding="utf-8"))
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

        _TK_BELLEK["simgele"] = simgele
        _TK_BELLEK["sozlukler"] = {ad: [(u, simgele(a), s) for u, a, s in kayitlar]
                                   for ad, kayitlar in ek["sozlukler"].items()}
        kokler = {}
        for satir in (_TK_VERI / "kok-dizini.tsv").read_text(encoding="utf-8").splitlines():
            kok, ust, alt, sonraki = satir.split("\t")
            if kok:
                kokler.setdefault(kok, []).append((ust, alt, sonraki))
        _TK_BELLEK["kokler"] = kokler
    return _TK_BELLEK


def _tk_taban(simgeler):
    """Alt dizgi -> taban yazılışlar (büyük harf ve düzeltme imi seçenekleri uygulanmadan); sınır simgeleri durur."""
    if any(x in _ALINMAYAN for x in simgeler):
        return []
    bicimler = [list(simgeler)]
    for adim in _SIRA[:-1]:
        yeni = []
        for b in bicimler:
            for f in adim(b):
                if f not in yeni:
                    yeni.append(f)
        bicimler = yeni
    return [f for f in bicimler if all(len(x) == 1 or x in B or x == "@M" for x in f)]


def _tk_soz_kur(kok, tur, ekler):
    """(kök, tür, ek etiketleri) -> ("tamam", yazılış, parçalar) | ("kok-yok",) | ("ek-dizisi-yok",) | ("cok-bicim", [..])."""
    v = _tk_yukle()
    sozlukler, simgele = v["sozlukler"], v["simgele"]
    hedef = "<" + tur + ">" + "".join("<" + e + ">" for e in ekler)

    def daralt(ust):
        for eski, yeni in _DARALT:
            ust = ust.replace(eski, yeni)
        return ust

    bulunan, yolda = {}, set()

    def yuru(sozluk, alt, ust):
        if not hedef.startswith(daralt(ust)) or len(alt) > 12 * len(hedef) + 64 or (sozluk, alt, ust) in yolda:
            return
        yolda.add((sozluk, alt, ust))
        for u, a, sonraki in sozlukler.get(sozluk, ()):
            if sonraki == "#":
                if daralt(ust + u) == hedef:
                    for f in _tk_taban(alt + a):
                        parcalar, simdi = [], ""
                        for x in f:
                            if x in B:
                                parcalar.append(simdi)
                                simdi = ""
                            elif len(x) == 1:
                                simdi += x
                        parcalar = [p for p in parcalar + [simdi] if p]
                        bulunan.setdefault("".join(parcalar), parcalar)
            else:
                yuru(sonraki, alt + a, ust + u)
        yolda.discard((sozluk, alt, ust))

    kayitlar = v["kokler"].get(kok)
    if not kayitlar:
        return ("kok-yok",)
    for ust, alt, sonraki in kayitlar:
        k = ust.find("<")
        if sonraki != "#":
            yuru(sonraki, simgele(alt), "" if k < 0 else ust[k:])
    if not bulunan:
        return ("ek-dizisi-yok",)
    # Kesme imi yazım seçeneğidir (kaynak ikisini de üretir). Türkçe yazım: özel ada gelen ek kesme imiyle ayrılır,
    # cins ada gelen ek ve özel ada gelen yapım eki ayrılmaz. Kıvrık kesme imli biçim düz kesme imlisinin eşidir, atılır.
    kesmeli = {s: p for s, p in bulunan.items() if "'" in s}
    kesmesiz = {s: p for s, p in bulunan.items() if "'" not in s and "’" not in s}
    ozel = tur.split(":")[:2] == ["N", "prop"]
    # Yapım eki: ilk ekten hemen sonra yeni bir tür etiketi (büyük harfle başlar: N, Adj, V, Adv) geliyorsa ilk ek
    # söz türetmiştir (Kant + çı -> Kantçı); türemiş söz kesme imi almaz. "0" eki (ek-eylem) türetme sayılmaz.
    turemis = len(ekler) >= 2 and ekler[0] != "0" and ekler[1][:1].isupper()
    if ozel and kesmeli and not turemis:
        bulunan = kesmeli
    elif kesmesiz:
        bulunan = kesmesiz
    if len(bulunan) > 1:
        return ("cok-bicim", sorted(bulunan))
    (soz, parcalar), = bulunan.items()
    return ("tamam", soz, parcalar)


def perform(request):
    if not isinstance(request, dict) or set(request) != {"deginge", "kokses", "kalan", "tur", "ekler"}:
        raise ValueError("istek alanlari")
    d, k, kalan, tur, ekler = (request[a] for a in ("deginge", "kokses", "kalan", "tur", "ekler"))
    harf = lambda s: isinstance(s, str) and all(c in _TK_UNLU or c in _TK_UNSUZ for c in s)
    if not (harf(d) and harf(k) and harf(kalan) and len(kalan) <= 40 and isinstance(tur, str) and tur
            and "<" not in tur and ">" not in tur and isinstance(ekler, list) and len(ekler) <= 16
            and all(isinstance(e, str) and e and "<" not in e and ">" not in e for e in ekler)):
        raise ValueError("alan bicimi")
    if k:      # kararlı kök: değinge (yok ya da tek ünsüz) + kökses (ünlü + ünsüz)
        if not ((d == "" or (len(d) == 1 and d in _TK_UNSUZ)) and len(k) == 2 and k[0] in _TK_UNLU and k[1] in _TK_UNSUZ):
            raise ValueError("kararli kok")
        kok, kararli = d + k + kalan, d + k
    else:      # kökses boş: kök kararlı kök yapısına uymuyor olmalı ve bütünüyle "kalan"da verilir
        yapili = (len(kalan) >= 2 and kalan[0] in _TK_UNLU and kalan[1] in _TK_UNSUZ) or \
                 (len(kalan) >= 3 and kalan[0] in _TK_UNSUZ and kalan[1] in _TK_UNLU and kalan[2] in _TK_UNSUZ)
        if d or not kalan or yapili:
            raise ValueError("yapisiz kok")
        kok, kararli = kalan, ""
    r = _tk_soz_kur(kok, tur, ekler)
    if r[0] != "tamam":
        return {"durum": "bilmiyorum", "neden": r[0], "bicimler": r[1] if r[0] == "cok-bicim" else []}
    return {"durum": "tamam", "soz": r[1], "kok": kok, "kararli_kok": kararli, "parcalar": r[2]}
