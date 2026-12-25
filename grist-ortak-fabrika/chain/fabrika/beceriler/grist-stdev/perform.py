from grist_ortak import STDEV


def perform(girdi):
  islev = STDEV
  return islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))
