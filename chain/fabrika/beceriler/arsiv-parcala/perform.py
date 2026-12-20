import base64

_APA_EN_FAZLA_PARCA = 1000


def _apa_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def perform(request):
    if not isinstance(request, dict) or set(request) != {"content_base64", "part_size"}:
        raise ValueError("istek alanlari")
    boy = request["part_size"]
    if isinstance(boy, bool) or not isinstance(boy, int) or not 1 <= boy <= 65536:
        raise ValueError("gecersiz part_size")
    veri = _apa_b64_coz(request["content_base64"])
    if not veri:
        raise ValueError("bos icerik")
    if -(-len(veri) // boy) > _APA_EN_FAZLA_PARCA:
        raise ValueError("parca sayisi siniri")
    return {"parts": [base64.b64encode(veri[i:i + boy]).decode("ascii") for i in range(0, len(veri), boy)]}
