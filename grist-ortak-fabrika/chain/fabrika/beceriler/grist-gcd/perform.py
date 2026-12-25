from grist_ortak import GCD


def perform(girdi):
  islev = GCD
  return islev(*(girdi[a] for a in ('value1',)), *girdi.get('more_values', ()))
