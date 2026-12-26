# svg-transform 0.1.0
SP03 atomic function. {"x":integer,"y":integer,"scale":integer,"dx":integer,"dy":integer} coords and offsets -10000..10000 scale -100..100, return {"x":integer,"y":integer} x*scale+dx,y*scale+dy.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
