# image-rotate 0.1.0
SP03 atomic function. {"width":integer,"height":integer,"rgb_hex":string,"degrees":integer} dimensions 1..32, lowercase hex exact width*height*6, degrees 90,180,270 clockwise. Return rotated {"width":integer,"height":integer,"rgb_hex":string}.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
