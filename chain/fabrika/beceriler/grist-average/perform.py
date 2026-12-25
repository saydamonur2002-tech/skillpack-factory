# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0,
# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir.
import numbers


# ---- sandbox/grist/functions/stats.py, satır 9-14
def _average(iterable):
  total, count = 0.0, 0
  for value in iterable:
    total += value
    count += 1
  return total / count


# ---- sandbox/grist/functions/info.py, satır 108-123
def ISLOGICAL(value):
  """
  Checks whether a value is `True` or `False`.

  >>> ISLOGICAL(True)
  True
  >>> ISLOGICAL(False)
  True
  >>> ISLOGICAL(0)
  False
  >>> ISLOGICAL(None)
  False
  >>> ISLOGICAL("Test")
  False
  """
  return isinstance(value, bool)


# ---- sandbox/grist/functions/info.py, satır 162-189
def ISNUMBER(value):
  """
  Checks whether a value is a number.

  >>> ISNUMBER(17)
  True
  >>> ISNUMBER(-123.123423)
  True
  >>> ISNUMBER(False)
  True
  >>> ISNUMBER(float('nan'))
  True
  >>> ISNUMBER(float('inf'))
  True
  >>> ISNUMBER('17')
  False
  >>> ISNUMBER(None)
  False
  >>> ISNUMBER(datetime.date(2011, 1, 1))
  False

  More tests:
  >>> ISNUMBER(AltText("text"))
  False
  >>> ISNUMBER('')
  False
  """
  return isinstance(value, numbers.Number)


# ---- sandbox/grist/functions/math.py, satır 16-24
def _chain(*values_or_iterables):
  for v in values_or_iterables:
    try:
      v = iter(v)
    except TypeError:
      yield v
    else:
      for x in v:
        yield x


# ---- sandbox/grist/functions/math.py, satır 28-31
def _chain_numeric(*values_or_iterables):
  for v in _chain(*values_or_iterables):
    if ISNUMBER(v) and not ISLOGICAL(v):
      yield v


# ---- sandbox/grist/functions/stats.py, satır 34-52
def AVERAGE(value, *more_values):
  """
  Returns the numerical average value in a dataset, ignoring non-numerical values.

  Each argument may be a value or an array. Values that are not numbers, including logical
  and blank values, and text representations of numbers, are ignored.

  >>> AVERAGE([2, -1.0, 11])
  4.0
  >>> AVERAGE([2, -1, 11, "Hello"])
  4.0
  >>> AVERAGE([2, -1, "Hello", DATE(2015,1,1)], True, [False, "123", "", 11])
  4.0
  >>> AVERAGE(False, True)
  Traceback (most recent call last):
    ...
  ZeroDivisionError: float division by zero
  """
  return _average(_chain_numeric(value, *more_values))


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: AVERAGE(value, *more_values).
    return {"value": AVERAGE(request['value'], *request.get('more_values', []))}
