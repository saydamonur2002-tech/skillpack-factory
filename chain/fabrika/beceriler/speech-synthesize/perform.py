import base64
import binascii
import re


def _fields(value, names):
    if not isinstance(value, dict) or set(value) != set(names):
        raise ValueError("unexpected fields")


def _integer(value, minimum, maximum):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not minimum <= value <= maximum or value != int(value)):
        raise ValueError("invalid integer")
    return int(value)


def _word(value):
    if not isinstance(value, str) or not 1 <= len(value) <= 32:
        raise ValueError("invalid word")
    if any(not part or not part.isalpha() for part in re.split(r"['-]", value)):
        raise ValueError("invalid word")
    return value.casefold()


def _decode(value):
    if not isinstance(value, str) or len(value) > 42668:
        raise ValueError("invalid Base64")
    try:
        pcm = base64.b64decode(value, validate=True)
    except (ValueError, binascii.Error) as error:
        raise ValueError("invalid Base64") from error
    if not 2 <= len(pcm) <= 32000 or len(pcm) % 2 or base64.b64encode(pcm).decode("ascii") != value:
        raise ValueError("invalid PCM length or noncanonical Base64")
    return pcm


def perform(request):
    _fields(request, ("text", "sample_rate", "gap_ms", "units"))
    text = request["text"]
    if not isinstance(text, str) or len(text) > 256:
        raise ValueError("invalid text")
    words = [_word(value) for value in text.split()]
    if len(words) > 32:
        raise ValueError("too many tokens")
    rate = _integer(request["sample_rate"], 8000, 16000)
    if rate not in (8000, 16000):
        raise ValueError("unsupported sample rate")
    gap = _integer(request["gap_ms"], 0, 250)
    units = request["units"]
    if not isinstance(units, list) or not 1 <= len(units) <= 32:
        raise ValueError("invalid voice bank")
    bank = {}
    for unit in units:
        _fields(unit, ("word", "pcm_base64"))
        word = _word(unit["word"])
        if word in bank:
            raise ValueError("duplicate voice unit")
        bank[word] = _decode(unit["pcm_base64"])

    clips = []
    for word in words:
        if word not in bank:
            raise ValueError("unknown word")
        clips.append(bank[word])
    silence = b"\x00\x00" * (rate * gap // 1000)
    length = sum(map(len, clips)) + max(0, len(clips) - 1) * len(silence)
    if length > 192000:
        raise ValueError("synthesized PCM exceeds size limit")
    pcm = silence.join(clips)
    return {"sample_rate": rate, "sample_count": len(pcm) // 2,
            "pcm_base64": base64.b64encode(pcm).decode("ascii")}
