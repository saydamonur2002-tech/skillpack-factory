# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0,
# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir.
import math as _math


# ---- sandbox/grist/functions/math.py, satır 622-657
def ROUND(value, places=0):
  """
  Rounds a number to a certain number of decimal places,
  by default to the nearest whole number if the number of places is not given.

  Rounds away from zero ('up' for positive numbers)
  in the case of a tie, i.e. when the last digit is 5.

  >>> ROUND(1.4)
  1.0
  >>> ROUND(1.5)
  2.0
  >>> ROUND(2.5)
  3.0
  >>> ROUND(-2.5)
  -3.0
  >>> ROUND(2.15, 1)
  2.2
  >>> ROUND(-1.475, 2)
  -1.48
  >>> ROUND(21.5, -1)
  20.0
  >>> ROUND(626.3,-3)
  1000.0
  >>> ROUND(1.98,-1)
  0.0
  >>> ROUND(-50.55,-2)
  -100.0
  >>> ROUND(0)
  0.0
  """
  p = 10 ** places
  if value >= 0:
    return float(_math.floor((value * p) + 0.5)) / p
  else:
    return float(_math.ceil((value * p) - 0.5)) / p


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: ROUND(value, places=0).
    return {"value": ROUND(request['value'], **{k: request[k] for k in ['places'] if k in request})}
