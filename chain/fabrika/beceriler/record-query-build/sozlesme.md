# record-query-build 0.1.0
SP03 atomic function. {"field":string,"value":string} field ASCII full [A-Za-z_][A-Za-z0-9_]{0,63}; value <=1024. Return {"sql":string,"parameters":[string]} fixed SQL "SELECT * FROM records WHERE "+field+" = ?" and parameter list [value]. Never execute SQL.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic original Python standard library implementation, no filesystem/network/clock or third-party dependencies.
