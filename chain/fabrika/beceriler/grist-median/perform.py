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


# ---- sandbox/grist/functions/math.py, satır 28-31
def _chain_numeric(*values_or_iterables):
  for v in _chain(*values_or_iterables):
    if ISNUMBER(v) and not ISLOGICAL(v):
      yield v


# ---- sandbox/grist/functions/stats.py, satır 323-356
def MEDIAN(value, *more_values):
  """
  Returns the median value in a numeric dataset, ignoring non-numerical values.

  Each argument may be a value or an array. Values that are not numbers, including logical
  and blank values, and text representations of numbers, are ignored.

  Produces an error if the arguments contain no numbers.

  The median is the middle number when all values are sorted. So half of the values in the dataset
  are less than the median, and half of the values are greater. If there is an even number of
  values in the dataset, returns the average of the two numbers in the middle.

  >>> MEDIAN(1, 2, 3, 4, 5)
  3
  >>> MEDIAN(3, 5, 1, 4, 2)
  3
  >>> MEDIAN(range(10))
  4.5
  >>> MEDIAN("Hello", "123", DATE(2015, 1, 1), 12.3)
  12.3
  >>> MEDIAN("Hello", "123", DATE(2015, 1, 1))
  Traceback (most recent call last):
    ...
  ValueError: MEDIAN requires at least one number
  """
  values = sorted(_chain_numeric(value, *more_values))
  if not values:
    raise ValueError("MEDIAN requires at least one number")
  count = len(values)
  if count % 2 == 0:
    return (values[count // 2 - 1] + values[count // 2]) / 2.0
  else:
    return values[(count - 1) // 2]


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: MEDIAN(value, *more_values).
    return {"value": MEDIAN(request['value'], *request.get('more_values', []))}
