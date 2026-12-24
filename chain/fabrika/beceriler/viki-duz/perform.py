# viki-duz: viki yazımını düz yazıya çevirir.
import re


def _vd_kapali(metin, ac, kapa):
    """İç içe olabilen ac…kapa bloklarını atar (şablon {{…}}, tablo {|…|})."""
    cikti, derinlik, i = [], 0, 0
    while i < len(metin):
        if metin.startswith(ac, i):
            derinlik += 1
            i += len(ac)
        elif metin.startswith(kapa, i) and derinlik:
            derinlik -= 1
            i += len(kapa)
        else:
            if not derinlik:
                cikti.append(metin[i])
            i += 1
    return "".join(cikti)


def perform(request):
    if not isinstance(request, dict) or set(request) != {"viki"} or not isinstance(request["viki"], str):
        raise ValueError("istek")
    m = re.sub(r"<!--.*?-->", "", request["viki"], flags=re.S)
    m = re.sub(r"<ref[^>]*/>", "", m)
    m = re.sub(r"<ref[^>]*>.*?</ref>", "", m, flags=re.S)
    m = _vd_kapali(_vd_kapali(m, "{{", "}}"), "{|", "|}")
    m = re.sub(r"\[\[(?:Dosya|File|Resim|Image|Kategori|Category):[^\[\]]*(?:\[\[[^\[\]]*\]\][^\[\]]*)*\]\]", "", m)
    m = re.sub(r"\[\[(?:[^\[\]|]*\|)?([^\[\]]*)\]\]", r"\1", m)
    m = re.sub(r"\[https?://\S+ ([^\]]*)\]", r"\1", m)
    m = re.sub(r"\[https?://\S+\]", "", m)
    m = re.sub(r"<[^>]+>", "", m)
    m = m.replace("'''", "").replace("''", "").replace("&nbsp;", " ")
    satirlar = []
    for s in m.splitlines():
        s = s.strip()
        if not s or s.startswith("=") or s.startswith("|") or s.startswith("!"):
            continue
        s = re.sub(r"\s+", " ", s.lstrip("*#:; "))
        if s:
            satirlar.append(s)
    return {"metin": "\n".join(satirlar)}
