# Aşağıdaki tanımlar https://github.com/gristlabs/grist-core commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- sandbox/grist/functions/text.py satır 15-25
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


def perform(girdi):
  islev = CHAR
  return islev(**girdi)
