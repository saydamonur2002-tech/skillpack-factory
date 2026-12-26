# symbolic-integrate 0.1.0
SP03 atomic function. {"coefficients":[integer,...],"constant":integer} ascending polynomial length1..20 coeff and constant -100000..100000. Return {"coefficients":[string,...]} exact reduced rational integral coefficients ascending incl constant; canonical n or n/d d>0.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
