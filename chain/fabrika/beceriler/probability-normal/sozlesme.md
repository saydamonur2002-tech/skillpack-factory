# probability-normal 0.1.0
SP03 atomic function. {"x":number,"mean":number,"stddev":number} finite x/mean [-1000,1000], stddev [0.01,1000]. Return {"cdf":string} normal CDF 0.5*(1+erf((x-mean)/(stddev*sqrt(2)))), fixed6 decimals nearest ties even.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
