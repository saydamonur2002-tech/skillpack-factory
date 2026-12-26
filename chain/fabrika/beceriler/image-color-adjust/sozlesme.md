# image-color-adjust 0.1.0
SP03 atomic function. {"width":integer,"height":integer,"rgb_hex":string,"offset":integer} dimensions 1..32, hex exact width*height*6 lowercase, offset -255..255. Add offset to all channels clamp 0..255, return {"width":integer,"height":integer,"rgb_hex":string}.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
