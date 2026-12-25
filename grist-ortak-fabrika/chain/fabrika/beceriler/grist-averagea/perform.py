from grist_ortak import AVERAGEA


def perform(girdi):
  islev = AVERAGEA
  return islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))
