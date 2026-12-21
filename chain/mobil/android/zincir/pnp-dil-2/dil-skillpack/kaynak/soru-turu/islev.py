# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 27): "Soru türü: sorunun kim, ne, nerede, ne zaman ya da nasıl diye sorduğunu söyler."
# KURAL (tr): tümcedeki ilk soru sözcüğü türü belirler (çekimli biçimleriyle):
#   kim (kimi, kime, kimin, kimde, kimden, kimle ...), ne (neyi, neye, neyin, neyle, neler, nedir),
#   nerede (nere- ile başlayan her biçim: nerede, nereye, nereden, neresi ...), ne_zaman ("ne zaman"),
#   nasil (nasıl-), neden (neden, niçin, niye), kac (kaç, kaçta, kaçıncı ...; "ne kadar"),
#   hangi (hangi- ile başlayan her biçim). Soru sözcüğü yok ama soru eki mi/mı/mu/mü (misin, mıydı,
#   midir ...) ayrı yazılmış -> evet_hayir.
# KURAL (en): ilk sözcük: who/whom/whose -> kim, what -> ne, where -> nerede, when -> ne_zaman,
#   why -> neden, which -> hangi, how many/how much -> kac, öteki how -> nasil; yardımcı fiille
#   (is, are, do, did, can, will ...) başlıyorsa evet_hayir.
# SEÇİM (benim): tür yalnız soru sözcüğünden ve soru ekinden çıkar (kapalı sözcük kümesi, kodda);
#   tümcenin öteki sözcükleri türü değiştirmediği için dil hafızasında aranmaz. Hiçbir ipucu yoksa
#   tahmin yok: bilmiyorum. ipucu alanı türü belirleyen sözcük(ler)dir (küçük harfle).

NOKTALAMA = ".,;:!?…\"“”«»()"
TR_KIM = {"kim", "kimi", "kime", "kimin", "kimde", "kimden", "kimle", "kiminle", "kimler", "kimleri",
          "kimlere", "kimlerin", "kimlerden", "kimdir", "kimsin", "kimsiniz"}
TR_NE = {"ne", "neyi", "neye", "neyin", "neyle", "neler", "neleri", "nelere", "nelerin", "nedir", "neyden"}
TR_NEDEN = {"neden", "niçin", "niye"}
TR_KAC = {"kaç", "kaçta", "kaçı", "kaçını", "kaçına", "kaçıncı", "kaçar", "kaçtır", "kaçtan"}
TR_MI = re.compile("^m[ıiuü](y[ıiuü]m|s[ıiuü]n|y[ıiuü]z|s[ıiuü]n[ıiuü]z|d[ıiuü]r|yd[ıiuü]|yd[ıiuü][mnk]"
                   "|yd[ıiuü]n[ıiuü]z|yd[ıiuü]lar|yd[ıiuü]ler|ym[ıiuü]ş|ler|lar)?$")
EN_SORU = {"who": "kim", "whom": "kim", "whose": "kim", "what": "ne", "where": "nerede", "when": "ne_zaman",
           "why": "neden", "which": "hangi"}
EN_YARDIMCI = {"am", "is", "are", "was", "were", "do", "does", "did", "have", "has", "had", "can",
               "could", "will", "would", "shall", "should", "may", "might", "must", "isn't", "aren't",
               "wasn't", "weren't", "don't", "doesn't", "didn't", "haven't", "hasn't", "hadn't", "can't",
               "couldn't", "won't", "wouldn't", "shouldn't", "mustn't"}


def sozcukler(dil, soru):
    out = []
    for h in soru.split():
        s = h.replace("’", "'").strip(NOKTALAMA)
        if s:
            out.append(s.replace("I", "ı").replace("İ", "i").lower() if dil == "tr" else s.lower())
    return out


def tr_tur(soz):
    for i, s in enumerate(soz):
        sonraki = soz[i + 1] if i + 1 < len(soz) else None
        if s == "ne" and sonraki == "zaman":
            return "ne_zaman", "ne zaman"
        if s == "ne" and sonraki == "kadar":
            return "kac", "ne kadar"
        if s in TR_KIM:
            return "kim", s
        if s in TR_NEDEN:
            return "neden", s
        if s in TR_NE:
            return "ne", s
        if s.startswith("nere"):
            return "nerede", s
        if s.startswith("nasıl"):
            return "nasil", s
        if s in TR_KAC:
            return "kac", s
        if s.startswith("hangi"):
            return "hangi", s
    for s in soz:
        if TR_MI.match(s):
            return "evet_hayir", s
    return None


def en_tur(soz):
    if not soz:
        return None
    ilk = soz[0]
    if ilk == "how":
        if len(soz) > 1 and soz[1] in ("many", "much"):
            return "kac", "how " + soz[1]
        return "nasil", "how"
    if ilk in EN_SORU:
        return EN_SORU[ilk], ilk
    if ilk in EN_YARDIMCI:
        return "evet_hayir", ilk
    return None


def islev_cagri(girdi):
    soz = sozcukler(girdi["dil"], girdi["soru"])
    r = tr_tur(soz) if girdi["dil"] == "tr" else en_tur(soz)
    if r is None:
        return {"durum": "bilmiyorum", "neden": "ipucu-yok"}
    return {"durum": "kesin", "tur": r[0], "ipucu": r[1]}
