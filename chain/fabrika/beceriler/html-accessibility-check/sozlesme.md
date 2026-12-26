# html-accessibility-check 0.1.0
SP03 atomic function. {"html":string} <=8192. Count img opening or self-closing tags case-insensitive where no alt attribute or alt attribute has no value (empty alt valid). Return {"images":integer,"missing_alt":integer}. Python HTMLParser, no full WCAG claim.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
