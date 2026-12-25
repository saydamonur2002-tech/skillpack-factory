# Bu dosyadaki işlevler gristlabs/grist-core deposundan (commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0,
# Copyright 2014-2022 Grist Labs Inc.) satır satır, değiştirilmeden alınmıştır. Yalnız perform bu paketindir.


# ---- sandbox/grist/functions/text.py, satır 15-25
def CHAR(table_number):
  """
  Convert a number into a character according to the current Unicode table.
  Same as `chr(number)`.

  >>> CHAR(65)
  u'A'
  >>> CHAR(33)
  u'!'
  """
  return chr(table_number)


def perform(request):
    # Komut kaynakta yazdığı gibi çağrılır: CHAR(table_number).
    return {"value": CHAR(request['table_number'])}
