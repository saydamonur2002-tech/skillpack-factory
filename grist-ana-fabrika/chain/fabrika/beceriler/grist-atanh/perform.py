# Aşağıdaki tanımlar https://github.com/gristlabs/grist-core commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- sandbox/grist/functions/math.py satır 6-6
import math as _math


# ---- sandbox/grist/functions/math.py satır 154-163
def ATANH(value):
  """
  Returns the inverse hyperbolic tangent of a number.

  >>> round(ATANH(0.76159416), 9)
  1.00000001
  >>> round(ATANH(-0.1), 9)
  -0.100335348
  """
  return _math.atanh(value)


def perform(girdi):
  islev = ATANH
  return islev(**girdi)
