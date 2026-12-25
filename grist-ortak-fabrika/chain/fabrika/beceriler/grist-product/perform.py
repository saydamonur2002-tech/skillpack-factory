from grist_ortak import PRODUCT


def perform(girdi):
  islev = PRODUCT
  return islev(*(girdi[a] for a in ('factor1',)), *girdi.get('more_factors', ()))
