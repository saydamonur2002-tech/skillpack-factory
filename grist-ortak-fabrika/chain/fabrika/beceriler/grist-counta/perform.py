from grist_ortak import COUNTA


def perform(girdi):
  islev = COUNTA
  return islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))
