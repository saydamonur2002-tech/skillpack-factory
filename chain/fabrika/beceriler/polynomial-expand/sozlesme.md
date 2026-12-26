# polynomial-expand 0.1.0
SP03 atomic function. {"left":[integer,...],"right":[integer,...]} 1..20 coefficients ascending powers, each -1000..1000. Return {"coefficients":[integer,...]} convolution including trailing zeros, length len(left)+len(right)-1.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
