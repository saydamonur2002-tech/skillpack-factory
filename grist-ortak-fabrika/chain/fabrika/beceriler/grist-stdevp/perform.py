from grist_ortak import STDEVP


def perform(girdi):
  islev = STDEVP
  return islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))
