# activity-duration-sum 0.1.0
SP03 atomic function. {"durations":[integer,...]} 0..1000 entries each 0..86400, return {"seconds":integer} sum. Empty=0. No bool.
All fields required, no additional fields (including nested records). Inputs must follow stated constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, external dependency.
