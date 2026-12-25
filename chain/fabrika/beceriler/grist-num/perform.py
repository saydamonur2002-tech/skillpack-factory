# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0,
# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir.


# ---- sandbox/grist/functions/math.py, satır 489-506
def NUM(value):
  """
  For a Python floating-point value that's actually an integer, returns a Python integer type.
  Otherwise, returns the value unchanged. This is helpful sometimes when a value comes from a
  Numeric Grist column (represented as floats), but when int values are actually expected.

  >>> NUM(-17.0)
  -17
  >>> NUM(1.5)
  1.5
  >>> NUM(4)
  4
  >>> NUM("NA")
  'NA'
  """
  if isinstance(value, float) and value.is_integer():
    return int(value)
  return value


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: NUM(value).
    return {"value": NUM(request['value'])}
