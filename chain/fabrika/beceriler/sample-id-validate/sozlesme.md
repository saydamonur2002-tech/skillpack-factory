# sample-id-validate 0.1.0
SP03 atomic function. {"id":string} <=128 chars. Return {"valid":boolean} full ASCII regex [A-Z]{2}-[0-9]{6} exact, no newline.
All fields required, no additional fields (including nested records). Inputs must follow stated constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, external dependency.
