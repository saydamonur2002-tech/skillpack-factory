# seeded-sample 0.1.0
SP03 atomic function. {"seed":integer,"count":integer} seed 0..4294967295 count 0..1000, return {"values":[integer,...]} LCG state=(1664525*state+1013904223)%2^32 from seed, emit each updated state. No bool.
All fields required, no additional fields (including nested records). Inputs must follow stated constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, external dependency.
