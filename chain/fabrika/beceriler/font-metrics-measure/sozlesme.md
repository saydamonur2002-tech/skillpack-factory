# font-metrics-measure 0.1.0
SP03 atomic function. {"text":string,"advances":object,"default_advance":integer} text <=1024 Unicode codepoints, mapping <=100 keys exactly one Unicode codepoint to integer 0..10000, default 0..10000. Return {"advance":integer} sum given widths or default.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
