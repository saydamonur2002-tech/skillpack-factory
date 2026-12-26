# numerical-root 0.1.0
SP03 atomic function. {"a":integer,"b":integer} -100000..100000, a nonzero. Linear root ax+b=0; return {"root":string} -b/a fixed 6 decimals half-even, normalize negative zero.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
