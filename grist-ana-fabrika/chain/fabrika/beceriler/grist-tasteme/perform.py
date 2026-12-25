# Aşağıdaki tanımlar https://github.com/gristlabs/grist-core commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- sandbox/grist/functions/text.py satır 5-5
import re


# ---- sandbox/grist/functions/text.py satır 648-665
def TASTEME(food):
  """
  For any given piece of text, decides if it is tasty or not.

  This is not serious. It appeared as an Easter egg, and is kept as such. It is in fact a puzzle
  to figure out the underlying simple rule. It has been surprisingly rarely cracked, even after
  reading the source code, which is freely available and may entertain Python fans.

  >>> TASTEME('Banana')
  True
  >>> TASTEME('Garlic')
  False
  """
  chews = re.findall(r'\b[A-Z]+\b', food.upper())
  claw = slice(2, None)
  spit = lambda chow: chow[claw]
  return (chews or None) and not all(fang != snap
    for bite in chews for fang, snap in zip(bite, spit(bite)))


def perform(girdi):
  islev = TASTEME
  return islev(**girdi)
