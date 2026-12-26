# measurement-record-validate 0.1.0
SP03 atomic function. {"value":number,"min":number,"max":number} finite -1000000000..1000000000; min<=max. Return {"within":boolean} inclusive range. No bool.
All fields required, no additional fields (including nested records). Inputs must follow stated constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, external dependency.
