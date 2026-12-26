# svg-path-build 0.1.0
SP03 atomic function. {"points":[[integer,integer],...],"closed":boolean} 1..100, chars coords -10000..10000. Return {"d":string} "M x y" first, each remaining " L x y", append " Z" if closed. Exact spacing.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
