# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0,
# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir.


# ---- sandbox/grist/functions/text.py, satır 125-136
def EXACT(string1, string2):
  """
  Tests whether two strings are identical. Same as `string2 == string2`.

  >>> EXACT("word", "word")
  True
  >>> EXACT("Word", "word")
  False
  >>> EXACT("w ord", "word")
  False
  """
  return string1 == string2


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: EXACT(string1, string2).
    return {"value": EXACT(request['string1'], request['string2'])}
