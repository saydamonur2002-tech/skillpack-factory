from grist_ortak import STDEVPA


def perform(girdi):
  islev = STDEVPA
  return islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))
