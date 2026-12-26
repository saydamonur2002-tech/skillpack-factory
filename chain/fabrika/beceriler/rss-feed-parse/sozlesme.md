# rss-feed-parse 0.1.0
SP03 atomic function. {"xml":string} <=4096, reject any case-insensitive <!DOCTYPE or <!ENTITY; XML RSS2 root rss single channel, extract each channel/item child title and link (no nested), absent -> ""; ignore other tags. Return {"items":[{"title":string,"link":string},...]} order. Invalid xml/root invalid.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
