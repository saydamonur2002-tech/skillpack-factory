# Aşağıdaki tanımlar https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (v0.13.0)
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- khal/utils.py satır 25
import datetime as dt
# ---- khal/utils.py satır 107-113
def get_weekday_occurrence(day: dt.date) -> tuple[int, int]:
    """Calculate how often this weekday has already occurred in a given month.

    :returns: weekday (0=Monday, ..., 6=Sunday), occurrence
    """
    xthday = 1 + (day.day - 1) // 7
    return day.weekday(), xthday


def perform(girdi):
    islev = get_weekday_occurrence
    return list(islev(dt.date.fromisoformat(girdi["day"])))
