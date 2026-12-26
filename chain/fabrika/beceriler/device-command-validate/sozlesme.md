# device-command-validate 0.1.0
SP03 atomic function. {"command":string,"allowed":[string,...]} command nonempty <=64, allowed 0..100 unique nonempty <=64. Exact membership, return {"allowed":boolean}.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
