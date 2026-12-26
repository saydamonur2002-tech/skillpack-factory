# html-to-text 0.1.0
SP03 atomic function. {"html":string} <=8192. Python HTMLParser convert_charrefs True; concatenate data chunks in document order skipping inside script/style tags (case-insensitive, close nesting), no inserted whitespace/newlines. Comments and tags ignored; return {"text":string}.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
