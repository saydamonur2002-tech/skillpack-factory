from grist_ortak import MULTINOMIAL


def perform(girdi):
  islev = MULTINOMIAL
  return islev(*(girdi[a] for a in ('value1',)), *girdi.get('more_values', ()))
