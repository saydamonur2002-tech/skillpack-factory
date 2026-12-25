from grist_ortak import CONCAT


def perform(girdi):
  islev = CONCAT
  return islev(*(girdi[a] for a in ('string',)), *girdi.get('more_strings', ()))
