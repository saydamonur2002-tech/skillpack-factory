# test-report-parse 0.1.0
SP03 atomic function. {"text":string} <=4096, exact lines "PASS <id>" or "FAIL <id>", id ASCII [A-Za-z0-9_-]{1,64}. LF/CRLF, ignore nonmatching lines; duplicate id invalid. Return {"passed":integer,"failed":integer,"failed_ids":[string,...]} order.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
