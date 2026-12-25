# Aşağıdaki tanımlar https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (v0.13.0)
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- khal/utils.py satır 28
import re
# ---- khal/utils.py satır 55
ansi_reset = re.compile(r'\x1b\[0m')
# ---- khal/utils.py satır 62-68
def find_last_reset(string: str) -> tuple[int, int, str]:
    for match in re.finditer(ansi_reset, string):  # noqa B007: this is actually used below.
        pass
    try:
        return match.start(), match.end(), match.group(0)
    except UnboundLocalError:
        return -2, -1, ''


def perform(girdi):
    islev = find_last_reset
    return list(islev(**girdi))
