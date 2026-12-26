import re


def _luminance(value):
    if not isinstance(value, str) or re.fullmatch(r"#[0-9A-Fa-f]{6}", value) is None:
        raise ValueError("expected #RRGGBB")
    channels = [int(value[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [channel / 12.92 if channel <= 0.04045
              else ((channel + 0.055) / 1.055) ** 2.4 for channel in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def perform(request):
    if not isinstance(request, dict) or set(request) != {"foreground", "background"}:
        raise ValueError("expected foreground and background")
    foreground = _luminance(request["foreground"])
    background = _luminance(request["background"])
    ratio = (max(foreground, background) + 0.05) / (min(foreground, background) + 0.05)
    return {"ratio": format(ratio, ".2f")}
