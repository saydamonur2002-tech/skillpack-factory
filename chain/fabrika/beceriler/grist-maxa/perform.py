# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0,
# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir.
import numbers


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


# ---- sandbox/grist/functions/math.py, satır 35-37
def _chain_numeric_a(*values_or_iterables):
  for v in _chain(*values_or_iterables):
    yield int(v) if ISLOGICAL(v) else v if ISNUMBER(v) else 0


# ---- sandbox/grist/functions/stats.py, satır 16-25
def _default_if_empty(iterable, default):
  """
  Yields all values from iterable, except when it is empty, yields just the single default value.
  """
  empty = True
  for value in iterable:
    empty = False
    yield value
  if empty:
    yield default


# ---- sandbox/grist/functions/stats.py, satır 301-320
def MAXA(value, *more_values):
  """
  Returns the maximum numeric value in a dataset.

  Each argument may be a value of an array. Values that are not numbers, including dates and text
  representations of numbers, are counted as 0 (zero). Logical value of True is counted as 1, and
  False as 0. Returns 0 if the arguments contain no numbers.

  >>> MAXA([2, -1.5, 11.5])
  11.5
  >>> MAXA([2, -1.5, "Hello", DATE(2015, 1, 1)], True, [False, "123", "", 11.5])
  11.5
  >>> MAXA(True, -123)
  1
  >>> MAXA("123", -123)
  0
  >>> MAXA("Hello", "123", DATE(2015, 1, 1))
  0
  """
  return max(_default_if_empty(_chain_numeric_a(value, *more_values), 0))


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: MAXA(value, *more_values).
    return {"value": MAXA(request['value'], *request.get('more_values', []))}
