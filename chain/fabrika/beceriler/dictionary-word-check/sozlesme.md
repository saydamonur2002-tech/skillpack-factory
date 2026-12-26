# dictionary-word-check 0.1.0
SP03 atomic function. {"words":[string,...],"query":string} 0..1000 words <=128 chars, query <=128 chars. Exact case-sensitive membership. Return {"found":boolean}.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic original Python standard library implementation, no filesystem/network/clock or third-party dependencies.
