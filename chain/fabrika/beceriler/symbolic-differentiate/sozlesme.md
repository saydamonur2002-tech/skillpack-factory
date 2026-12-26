# symbolic-differentiate 0.1.0
SP03 atomic function. {"coefficients":[integer,...]} ascending powers length1..20 coeff -100000..100000. Return {"coefficients":[integer,...]} exact derivative i*c_i; constant -> [0].
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
