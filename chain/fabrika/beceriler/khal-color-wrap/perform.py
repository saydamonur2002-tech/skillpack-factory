# Aşağıdaki tanımlar https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (v0.13.0)
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- khal/utils.py satır 28
import re
# ---- khal/utils.py satır 32-33
from textwrap import wrap
from typing import Optional
# ---- khal/utils.py satır 53
RESET = '\x1b[0m'
# ---- khal/utils.py satır 55-59
ansi_reset = re.compile(r'\x1b\[0m')
ansi_sgr = re.compile(r'\x1b\['
                      '(?!0m)'  # negative lookahead, don't match 0m
                      '([0-9]+;?)+'
                      'm')
# ---- khal/utils.py satır 62-68
def find_last_reset(string: str) -> tuple[int, int, str]:
    for match in re.finditer(ansi_reset, string):  # noqa B007: this is actually used below.
        pass
    try:
        return match.start(), match.end(), match.group(0)
    except UnboundLocalError:
        return -2, -1, ''
# ---- khal/utils.py satır 71-77
def find_last_sgr(string: str) -> tuple[int, int, str]:
    for match in re.finditer(ansi_sgr, string):  # noqa B007: this is actually used below.
        pass
    try:
        return match.start(), match.end(), match.group(0)
    except UnboundLocalError:
        return -2, -1, ''
# ---- khal/utils.py satır 80-86
def find_unmatched_sgr(string: str) -> Optional[str]:
    reset_pos, _, _ = find_last_reset(string)
    sgr_pos, _, sgr = find_last_sgr(string)
    if sgr_pos > reset_pos:
        return sgr
    else:
        return None
# ---- khal/utils.py satır 89-104
def color_wrap(text: str, width: int = 70) -> list[str]:
    """A variant of wrap that takes SGR codes (somewhat) into account.

    This doesn't actually adjust the length, but makes sure that
    lines that enable some attribues also contain a RESET, and also adds
    that code to the next line
    """
    # TODO we really want to ignore all SGR codes when measuring the width
    lines = wrap(text, width)
    for num, _ in enumerate(lines):
        sgr = find_unmatched_sgr(lines[num])
        if sgr is not None:
            lines[num] += RESET
            if (num + 1) < len(lines):
                lines[num + 1] = sgr + lines[num + 1]
    return lines


def perform(girdi):
    islev = color_wrap
    return islev(**girdi)
