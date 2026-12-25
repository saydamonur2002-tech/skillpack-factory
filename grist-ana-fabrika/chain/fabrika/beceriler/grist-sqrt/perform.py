# Aşağıdaki tanımlar https://github.com/gristlabs/grist-core commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- sandbox/grist/functions/math.py satır 6-6
import math as _math


# ---- sandbox/grist/functions/math.py satır 749-762
def SQRT(value):
  """
  Returns the positive square root of a positive number.

  >>> SQRT(16)
  4.0
  >>> SQRT(-16)
  Traceback (most recent call last):
    ...
  ValueError: math domain error
  >>> SQRT(ABS(-16))
  4.0
  """
  return _math.sqrt(value)


def perform(girdi):
  islev = SQRT
  return islev(**girdi)
