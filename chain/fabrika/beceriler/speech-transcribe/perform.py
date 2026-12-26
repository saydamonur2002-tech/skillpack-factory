import base64
import binascii

from pocketsphinx import Decoder


def perform(request):
    if not isinstance(request, dict) or set(request) != {"language", "sample_rate", "pcm_base64"}:
        raise ValueError("unexpected fields")
    rate = request["sample_rate"]
    if request["language"] != "en-US" or not isinstance(rate, (int, float)) or rate != 16000:
        raise ValueError("unsupported language or sample rate")
    encoded = request["pcm_base64"]
    if not isinstance(encoded, str) or len(encoded) > 64000:
        raise ValueError("invalid Base64 PCM")
    try:
        pcm = base64.b64decode(encoded, validate=True)
    except (ValueError, binascii.Error) as error:
        raise ValueError("invalid Base64 PCM") from error
    if (not 2 <= len(pcm) <= 48000 or len(pcm) % 2
            or base64.b64encode(pcm).decode("ascii") != encoded):
        raise ValueError("noncanonical Base64 or invalid PCM length")

    if not any(pcm):
        return {"text": "", "segments": []}

    decoder = Decoder(samprate=16000, loglevel="ERROR")
    decoder.start_utt()
    decoder.process_raw(pcm, False, True)
    decoder.end_utt()
    hypothesis = decoder.hyp()
    segments = []
    for segment in decoder.seg() or ():
        word = segment.word
        if (word.startswith("<") and word.endswith(">")) or (word.startswith("[") and word.endswith("]")):
            continue
        segments.append({"word": word, "start_ms": segment.start_frame * 10,
                         "end_ms": (segment.end_frame + 1) * 10})
    return {"text": hypothesis.hypstr if hypothesis is not None else "", "segments": segments}
