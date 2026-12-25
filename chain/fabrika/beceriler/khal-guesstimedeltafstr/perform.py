# Aşağıdaki tanımlar https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (v0.13.0)
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- khal/exceptions.py satır 23-26
class Error(Exception):

    """base class for all of khal's Exceptions"""
    pass
# ---- khal/exceptions.py satır 29-32
class FatalError(Error):

    """execution cannot continue"""
    pass
# ---- khal/exceptions.py satır 35-36
class DateTimeParseError(FatalError):
    pass
# ---- khal/parse_datetime.py satır 25
import datetime as dt
# ---- khal/parse_datetime.py satır 27
import re
# ---- khal/parse_datetime.py satır 286-321
def guesstimedeltafstr(delta_string: str) -> dt.timedelta:
    """parses a timedelta from a string

    :param delta_string: string encoding time-delta, e.g. '1h 15m'
    """

    tups = re.split(r'(-?\+?\d+)', delta_string)
    if not re.match(r'^\s*$', tups[0]):
        raise ValueError(f'Invalid beginning of timedelta string "{delta_string}": "{tups[0]}"')
    tups = tups[1:]
    res = dt.timedelta()

    for num, unit in zip(tups[0::2], tups[1::2]):
        try:
            if num[0] == '+':
                num = num[1:]
            numint = int(num)
        except ValueError:
            raise DateTimeParseError(
                f'Invalid number in timedelta string "{delta_string}": "{num}"')

        ulower = unit.lower().strip()
        if ulower == 'd' or ulower == 'day' or ulower == 'days':
            res += dt.timedelta(days=numint)
        elif ulower == 'h' or ulower == 'hour' or ulower == 'hours':
            res += dt.timedelta(hours=numint)
        elif (ulower == 'm' or ulower == 'minute' or ulower == 'minutes' or
              ulower == 'min'):
            res += dt.timedelta(minutes=numint)
        elif (ulower == 's' or ulower == 'second' or ulower == 'seconds' or
              ulower == 'sec'):
            res += dt.timedelta(seconds=numint)
        else:
            raise ValueError(f'Invalid unit in timedelta string "{delta_string}": "{unit}"')

    return res


def perform(girdi):
    islev = guesstimedeltafstr
    return islev(**girdi).total_seconds()
