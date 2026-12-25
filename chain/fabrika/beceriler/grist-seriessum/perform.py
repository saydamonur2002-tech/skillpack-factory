# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0,
# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir.


# ---- sandbox/grist/functions/math.py, satır 16-24
def _chain(*values_or_iterables):
  for v in values_or_iterables:
    try:
      v = iter(v)
    except TypeError:
      yield v
    else:
      for x in v:
        yield x


# ---- sandbox/grist/functions/math.py, satır 696-710
def SERIESSUM(x, n, m, a):
  """
  Given parameters x, n, m, and a, returns the power series sum a_1*x^n + a_2*x^(n+m)
  + ... + a_i*x^(n+(i-1)m), where i is the number of entries in range `a`.

  >>> SERIESSUM(1,0,1,1)
  1
  >>> SERIESSUM(2,1,0,[1,2,3])
  12
  >>> SERIESSUM(-3,1,1,[2,4,6])
  -132
  >>> round(SERIESSUM(PI()/4,0,2,[1,-1./FACT(2),1./FACT(4),-1./FACT(6)]), 6)
  0.707103
  """
  return sum(coef*pow(x, n+i*m) for i, coef in enumerate(_chain(a)))


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: SERIESSUM(x, n, m, a).
    return {"value": SERIESSUM(request['x'], request['n'], request['m'], request['a'])}
