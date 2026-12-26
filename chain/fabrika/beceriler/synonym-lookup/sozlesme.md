# synonym-lookup 0.1.0
SP03 atomic function. {"entries":[{"word":string,"synonyms":[string,...]},...],"word":string} 0..100 unique exact nonempty keys <=128, synonyms up to 20 strings <=128; return {"synonyms":[string,...]} exact matching entry or empty; preserve input list and duplicates.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic original Python standard library implementation, no filesystem/network/clock or third-party dependencies.
