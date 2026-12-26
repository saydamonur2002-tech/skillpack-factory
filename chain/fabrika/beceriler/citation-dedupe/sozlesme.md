# citation-dedupe 0.1.0
SP03 atomic function. {"citations":[{"id":string,"title":string},...]} 0..100 entries id nonempty <=64, title nonempty <=256. Deduplicate exact id first occurrence; output {"citations":[same records],"duplicates":[string,...]} duplicates IDs in input encounter order.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic original Python standard library implementation, no filesystem/network/clock or third-party dependencies.
