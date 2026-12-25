from grist_ortak import COUNT


def perform(girdi):
  islev = COUNT
  return islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))
