from grist_ortak import CONCATENATE


def perform(girdi):
  islev = CONCATENATE
  return islev(*(girdi[a] for a in ('string',)), *girdi.get('more_strings', ()))
