from grist_ortak import SUMPRODUCT


def perform(girdi):
  islev = SUMPRODUCT
  return islev(*(girdi[a] for a in ('array1',)), *girdi.get('more_arrays', ()))
