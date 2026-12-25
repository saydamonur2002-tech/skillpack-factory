# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0,
# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir.
import math as _math


# ---- sandbox/grist/functions/math.py, satır 50-51
def _round_away_from_zero(value):
  return _math.ceil(value) if value >= 0 else _math.floor(value)


# ---- sandbox/grist/functions/math.py, satır 678-694
def ROUNDUP(value, places=0):
  """
  Rounds a number to a certain number of decimal places, always rounding up away from zero.

  >>> ROUNDUP(3.2,0)
  4
  >>> ROUNDUP(76.9,0)
  77
  >>> ROUNDUP(3.14159, 3)
  3.142
  >>> ROUNDUP(-3.14159, 1)
  -3.2
  >>> ROUNDUP(31415.92654, -2)
  31500
  """
  factor = 10**-places
  return int(_round_away_from_zero(float(value) / factor)) * factor


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: ROUNDUP(value, places=0).
    return {"value": ROUNDUP(request['value'], **{k: request[k] for k in ['places'] if k in request})}
