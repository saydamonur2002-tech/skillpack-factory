from grist_ortak import STDEVA


def perform(girdi):
  islev = STDEVA
  return islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))
