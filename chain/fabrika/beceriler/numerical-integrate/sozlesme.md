# numerical-integrate 0.1.0
SP03 atomic function. {"xs":[integer,...],"ys":[integer,...]} same length 2..100, xs strictly increasing, both values -10000..10000. Trapezoid sum (x2-x1)*(y1+y2)/2 exactly, return {"integral":string} fixed 1 decimal (negative zero normalized).
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
