# image-create 0.1.0
SP03 atomic function. {"width":integer,"height":integer,"rgb":[integer,integer,integer]} width,height 1..64, channels 0..255; return {"width":integer,"height":integer,"rgb_hex":string} packed row-major RGB bytes lowercase hex repeating rgb width*height times.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
