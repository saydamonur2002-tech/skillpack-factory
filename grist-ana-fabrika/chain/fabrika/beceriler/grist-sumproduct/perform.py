# Aşağıdaki tanımlar https://github.com/gristlabs/grist-core commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- sandbox/grist/functions/math.py satır 7-7
import operator


# ---- sandbox/grist/functions/math.py satır 10-10
from functools import reduce  # pylint: disable=redefined-builtin


# ---- sandbox/grist/functions/math.py satır 819-833
def SUMPRODUCT(array1, *more_arrays):
  """
  Multiplies corresponding components in two equally-sized arrays,
  and returns the sum of those products.

  >>> SUMPRODUCT([3,8,1,4,6,9], [2,6,5,7,7,3])
  156
  >>> SUMPRODUCT([], [], [])
  0
  >>> SUMPRODUCT([-0.25], [-2], [-3])
  -1.5
  >>> SUMPRODUCT([-0.25, -0.25], [-2, -2], [-3, -3])
  -3.0
  """
  return sum(reduce(operator.mul, values) for values in zip(array1, *more_arrays))


def perform(girdi):
  islev = SUMPRODUCT
  return islev(*(girdi[a] for a in ('array1',)), *girdi.get('more_arrays', ()))
