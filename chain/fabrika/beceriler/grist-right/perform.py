# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0,
# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir.


# ---- sandbox/grist/functions/text.py, satır 499-519
def RIGHT(string, num_chars=1):
  """
  Returns a substring of length num_chars from the end of a specified string. If num_chars is
  omitted, it is assumed to be 1. Same as `string[-num_chars:]` for positive num_chars.

  >>> RIGHT("Sale Price", 5)
  'Price'
  >>> RIGHT('Stock Number')
  'r'
  >>> RIGHT('Text', 100)
  'Text'
  >>> RIGHT('Text', 0)
  ''
  >>> RIGHT('Text', -1)
  Traceback (most recent call last):
  ...
  ValueError: num_chars invalid
  """
  if num_chars < 0:
    raise ValueError("num_chars invalid")
  return string[max(0, len(string) - num_chars):]


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: RIGHT(string, num_chars=1).
    return {"value": RIGHT(request['string'], **{k: request[k] for k in ['num_chars'] if k in request})}
