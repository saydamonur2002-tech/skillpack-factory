# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0,
# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir.
import math as _math


# ---- sandbox/grist/functions/math.py, satır 50-51
def _round_away_from_zero(value):
  return _math.ceil(value) if value >= 0 else _math.floor(value)


# ---- sandbox/grist/functions/math.py, satır 508-523
def ODD(value):
  """
  Rounds a number up to the nearest odd integer.

  >>> ODD(1.5)
  3
  >>> ODD(3)
  3
  >>> ODD(2)
  3
  >>> ODD(-1)
  -1
  >>> ODD(-2)
  -3
  """
  return int(_round_away_from_zero(float(value + 1) / 2)) * 2 - 1


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: ODD(value).
    return {"value": ODD(request['value'])}
