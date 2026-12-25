# Aşağıdaki tanımlar https://github.com/gristlabs/grist-core commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- sandbox/grist/functions/math.py satır 7-7
import operator


# ---- sandbox/grist/functions/math.py satır 10-10
from functools import reduce  # pylint: disable=redefined-builtin


# ---- sandbox/grist/functions/math.py satır 283-296
def FACTDOUBLE(value):
  """
  Returns the "double factorial" of a number.

  >>> FACTDOUBLE(6)
  48
  >>> FACTDOUBLE(7)
  105
  >>> FACTDOUBLE(3)
  3
  >>> FACTDOUBLE(4)
  8
  """
  return reduce(operator.mul, range(value, 1, -2))


def perform(girdi):
  islev = FACTDOUBLE
  return islev(**girdi)
