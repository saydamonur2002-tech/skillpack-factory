# cashflow-balance 0.1.0
SP03 atomic function. {"opening":integer,"flows":[integer,...]} each -1000000000..1000000000, 0..1000 flows, return {"closing":integer} opening+sum(flows). No bool.
All fields required, no additional fields (including nested records). Inputs must follow stated constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, external dependency.
