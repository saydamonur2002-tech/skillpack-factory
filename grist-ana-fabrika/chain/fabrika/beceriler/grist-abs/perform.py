# Aşağıdaki tanımlar https://github.com/gristlabs/grist-core commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- sandbox/grist/functions/math.py satır 53-64
def ABS(value):
  """
  Returns the absolute value of a number.

  >>> ABS(2)
  2
  >>> ABS(-2)
  2
  >>> ABS(-4)
  4
  """
  return abs(value)


def perform(girdi):
  islev = ABS
  return islev(**girdi)
