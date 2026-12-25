from grist_ortak import OR


def perform(girdi):
  islev = OR
  return islev(*(girdi[a] for a in ('logical_expression',)), *girdi.get('logical_expressions', ()))
