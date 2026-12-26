# image-denoise 0.1.0
SP03 atomic function. {"width":integer,"height":integer,"rgb_hex":string} dims 1..32 exact lowercase RGB hex. 3x3 box blur with clipped in-bounds neighbors, per-channel arithmetic mean floor, return same dimensions packed RGB lower hex.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
