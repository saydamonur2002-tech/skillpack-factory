# Aşağıdaki tanımlar https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (v0.13.0)
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- khal/calendar_display.py satır 23
import datetime as dt
# ---- khal/calendar_display.py satır 46-51
def getweeknumber(date: dt.date) -> int:
    """return iso week number for datetime.date object
    :param date: date
    :return: weeknumber
    """
    return dt.date.isocalendar(date)[1]


def perform(girdi):
    islev = getweeknumber
    return islev(dt.date.fromisoformat(girdi["date"]))
