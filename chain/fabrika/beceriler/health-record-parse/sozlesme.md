# health-record-parse 0.1.0
SP03 atomic function. {"text":string} <=2048, exact format "id=<id>;date=<date>;type=<type>" id/type ASCII [A-Za-z0-9_-]{1,64}, date exact valid Gregorian YYYY-MM-DD 0001..9999. Return {"id":string,"date":string,"type":string}. No clinical interpretation or actual patient data.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
