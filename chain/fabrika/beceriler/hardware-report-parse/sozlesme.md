# hardware-report-parse 0.1.0
SP03 atomic function. {"text":string} <=4096. LF/CRLF lines split one trailing CR; parse exact key=value where key ASCII [A-Za-z0-9_]{1,64}, value <=256 chars, may be empty or contain "="; ignore other lines. Duplicate key last wins. Return {"fields":object} exact values.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
