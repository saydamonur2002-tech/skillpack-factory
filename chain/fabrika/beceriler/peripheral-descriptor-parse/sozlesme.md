# peripheral-descriptor-parse 0.1.0
SP03 atomic function. {"descriptor":string} <=256 exact "VID:PID:SERIAL", VID/PID exactly4 ASCII hex case-insensitive, serial ASCII [A-Za-z0-9_-]{1,64}. Return {"vendor_id":lowercase hex,"product_id":lowercase hex,"serial":string}.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
