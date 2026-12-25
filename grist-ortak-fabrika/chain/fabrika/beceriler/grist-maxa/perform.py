from grist_ortak import MAXA


def perform(girdi):
  islev = MAXA
  return islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))
