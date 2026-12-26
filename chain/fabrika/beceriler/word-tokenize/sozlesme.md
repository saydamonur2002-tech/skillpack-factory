# word-tokenize 0.1.0
SP03 atomic function. {"text":string} <=8192. Tokenize consecutive Unicode alphabetic or decimal digit codepoints (str.isalpha or str.isdecimal), all others delimiters, no normalization, output {"tokens":[string,...]} order. Empty valid.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic original Python standard library implementation, no filesystem/network/clock or third-party dependencies.
