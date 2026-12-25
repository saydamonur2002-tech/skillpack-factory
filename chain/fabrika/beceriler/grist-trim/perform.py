# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0,
# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir.
import re


# ---- sandbox/grist/functions/text.py, satır 678-678
_trim_re = re.compile(r'  +')


# ---- sandbox/grist/functions/text.py, satır 680-690
def TRIM(text):
  """
  Removes all spaces from text except for single spaces between words. Note that TRIM does not
  remove other whitespace such as tab or newline characters.

  >>> TRIM(" First Quarter\\n    Earnings     ")
  'First Quarter\\n Earnings'
  >>> TRIM("")
  ''
  """
  return _trim_re.sub(' ', text.strip())


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: TRIM(text).
    return {"value": TRIM(request['text'])}
