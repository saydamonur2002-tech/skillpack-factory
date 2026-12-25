from grist_ortak import MEDIAN


def perform(girdi):
  islev = MEDIAN
  return islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))
