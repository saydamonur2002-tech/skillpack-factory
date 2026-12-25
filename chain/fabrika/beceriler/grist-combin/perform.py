# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0,
# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir.
import operator
from functools import reduce  # pylint: disable=redefined-builtin


# ---- sandbox/grist/functions/math.py, satır 183-201
def COMBIN(n, k):
  """
  Returns the number of ways to choose some number of objects from a pool of a given size of
  objects.

  >>> COMBIN(8,2)
  28
  >>> COMBIN(4,2)
  6
  >>> COMBIN(10,7)
  120
  """
  # From http://stackoverflow.com/a/4941932/328565
  k = min(k, n-k)
  if k == 0:
    return 1
  numer = reduce(operator.mul, range(n, n-k, -1))
  denom = reduce(operator.mul, range(1, k+1))
  return numer//denom


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: COMBIN(n, k).
    return {"value": COMBIN(request['n'], request['k'])}
