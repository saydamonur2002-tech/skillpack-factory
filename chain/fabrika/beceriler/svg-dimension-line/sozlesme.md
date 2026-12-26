# svg-dimension-line 0.1.0
SP03 atomic function. {"x1":integer,"y1":integer,"x2":integer,"y2":integer} coords -10000..10000. Return {"svg":string} exact '<line x1="X1" y1="Y1" x2="X2" y2="Y2" stroke="black"/>' using canonical integers.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
