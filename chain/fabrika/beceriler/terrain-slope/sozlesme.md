# terrain-slope 0.1.0
SP03 atomic function. {"rise":number,"run":number} finite rise [-10000,10000], run [0.001,10000]. Return {"slope_percent":string} rise/run*100 fixed 3 decimals half-even exact decimal, normalize negative zero.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
