from grist_ortak import AND


def perform(girdi):
  islev = AND
  return islev(*(girdi[a] for a in ('logical_expression',)), *girdi.get('logical_expressions', ()))
