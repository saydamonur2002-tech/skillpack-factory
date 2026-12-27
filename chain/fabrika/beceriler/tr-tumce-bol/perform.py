# tr-tumce-bol: düz yazıyı tümcelere böler.
import re

_TTB_SON = ".?!:;"
_TTB_AYIR = re.compile(r"(?<![0-9]\.)(?<=[.!?])\s+")


def perform(request):
    if not isinstance(request, dict) or set(request) != {"metin"} or not isinstance(request["metin"], str):
        raise ValueError("istek")
    satirlar = []
    for satir in (s.strip() for s in request["metin"].splitlines()):
        if not satir:
            satirlar.append("")
        elif satirlar and satirlar[-1] and satirlar[-1][-1] not in _TTB_SON and satir[0].islower():
            satirlar[-1] += " " + satir      # satır sonu tümce bitirmez: küçük harfle süren satır aynı tümcedir
        else:
            satirlar.append(satir)
    return {"tumceler": [t.strip() for satir in satirlar for t in _TTB_AYIR.split(satir) if t.strip()]}
