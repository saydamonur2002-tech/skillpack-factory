# Aşağıdaki tanımlar https://github.com/gristlabs/grist-core commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- sandbox/grist/functions/math.py satır 10-10
from functools import reduce  # pylint: disable=redefined-builtin


# ---- sandbox/grist/functions/math.py satır 319-324
def _gcd(a, b):
  while a != 0:
    if a > b:
      a, b = b, a
    a, b = b % a, a
  return b


# ---- sandbox/grist/functions/math.py satır 365-366
def _lcm(a, b):
  return a * b // _gcd(a, b)


# ---- sandbox/grist/functions/math.py satır 368-392
def LCM(value1, *more_values):
  """
  Returns the least common multiple of one or more integers.

  >>> LCM(5, 2)
  10
  >>> LCM(24, 36)
  72
  >>> LCM(0, 5)
  0
  >>> LCM(5)
  5
  >>> LCM(10, 100)
  100
  >>> LCM(12, 18)
  36
  >>> LCM(12, 18, 24)
  72
  """
  values = (value1,) + more_values
  if any(v < 0 for v in values):
    raise ValueError("gcd requires non-negative values")
  if any(v == 0 for v in values):
    return 0
  return reduce(_lcm, map(int, values))


def perform(girdi):
  islev = LCM
  return islev(*(girdi[a] for a in ('value1',)), *girdi.get('more_values', ()))
