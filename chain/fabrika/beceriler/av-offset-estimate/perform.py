def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("audio_ms", "video_ms"))
    audio = _integer(request["audio_ms"], 0, 1000000000)
    video = _integer(request["video_ms"], 0, 1000000000)
    return {"offset_ms": video - audio}
