# image-sharpen 0.1.0
SP03 atomic function. {"width":integer,"height":integer,"rgb_hex":string} dimensions 1..32 exact lowercase RGB hex. Per-channel five-point kernel 5*center - left - right - up - down with edge replication, clamp 0..255. Return same width/height and lower rgb_hex.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
