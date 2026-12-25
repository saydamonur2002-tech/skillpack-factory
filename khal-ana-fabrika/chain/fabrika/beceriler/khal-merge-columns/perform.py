# Aşağıdaki tanımlar https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (v0.13.0)
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- khal/terminal.py satır 24
from itertools import zip_longest
# ---- khal/terminal.py satır 140-153
def merge_columns(lcolumn: list[str], rcolumn: list[str], width: int=25) -> list[str]:
    """merge two lists elementwise together

    Wrap right columns to terminal width.
    If the right list(column) is longer, first lengthen the left one.
    We assume that the left column has width `width`, we cannot find
    out its (real) width automatically since it might contain ANSI
    escape sequences.
    """
    missing = len(rcolumn) - len(lcolumn)
    if missing > 0:
        lcolumn = lcolumn + missing * [width * ' ']

    return ['    '.join(one) for one in zip_longest(lcolumn, rcolumn, fillvalue='')]


def perform(girdi):
    islev = merge_columns
    return islev(**girdi)
