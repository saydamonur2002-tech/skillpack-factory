# source-claims-extract 0.1.0
SP03 atomic function. {"text":string} <=8192 LF/CRLF. Extract exact lines "CLAIM <id>: <value>" id ASCII [A-Za-z0-9_-]{1,64}, value nonempty <=1024, duplicate id invalid, ignore other lines. Return {"claims":[{"id":string,"value":string},...]} order, no truth judgment.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
