# probability-binomial 0.1.0
SP03 atomic function. {"n":integer,"k":integer,"p_basis_points":integer} n 0..100, k 0..n, p 0..10000. Exact C(n,k)*(p/10000)^k*(1-p/10000)^(n-k), 0^0=1. Return {"probability":string} fixed 8 decimals half-even.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
