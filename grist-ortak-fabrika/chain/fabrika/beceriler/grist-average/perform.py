from grist_ortak import AVERAGE


def perform(girdi):
  islev = AVERAGE
  return islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))
