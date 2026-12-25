from grist_ortak import LCM


def perform(girdi):
  islev = LCM
  return islev(*(girdi[a] for a in ('value1',)), *girdi.get('more_values', ()))
