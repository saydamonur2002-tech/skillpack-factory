# Aşağıdaki tanımlar https://github.com/gristlabs/grist-core commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- sandbox/grist/functions/math.py satır 6-6
import math as _math


# ---- sandbox/grist/functions/math.py satır 253-262
def EXP(exponent):
  """
  Returns Euler's number, e (~2.718) raised to a power.

  >>> round(EXP(1), 8)
  2.71828183
  >>> round(EXP(2), 7)
  7.3890561
  """
  return _math.exp(exponent)


def perform(girdi):
  islev = EXP
  return islev(**girdi)
