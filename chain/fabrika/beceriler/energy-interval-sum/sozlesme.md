# energy-interval-sum 0.1.0
SP03 atomic function. {"intervals":[{"watts":integer,"seconds":integer},...]} 0..1000 each watts 0..1000000 seconds 0..86400, return {"watt_seconds":integer} sum of products, no bool.
All fields required, no additional fields (including nested records). Inputs must follow stated constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, external dependency.
