# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0,
# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir.
import math as _math


# ---- sandbox/grist/functions/math.py, satır 50-51
def _round_away_from_zero(value):
  return _math.ceil(value) if value >= 0 else _math.floor(value)


# ---- sandbox/grist/functions/math.py, satır 238-251
def EVEN(value):
  """
  Rounds a number up to the nearest even integer, rounding away from zero.

  >>> EVEN(1.5)
  2
  >>> EVEN(3)
  4
  >>> EVEN(2)
  2
  >>> EVEN(-1)
  -2
  """
  return int(_round_away_from_zero(float(value) / 2)) * 2


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: EVEN(value).
    return {"value": EVEN(request['value'])}
