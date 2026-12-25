from grist_ortak import MINA


def perform(girdi):
  islev = MINA
  return islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))
