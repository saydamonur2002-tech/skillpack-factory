# measurement-unit-normalize 0.1.0
SP03 atomic function. {"value":number,"unit":string} finite value [-1000000,1000000], unit mm,cm,m,km only. Multiply by 0.001,0.01,1,1000 respectively exactly decimal; return {"meters":string} fixed 6 decimals half-even; normalize negative zero.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
