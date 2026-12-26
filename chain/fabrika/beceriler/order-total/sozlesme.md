# order-total 0.1.0
SP03 atomic function. {"lines":[{"unit_cents":integer,"quantity":integer},...]} 0..1000; unit 0..1000000 quantity 0..10000; return {"total_cents":integer} exact sum product, no bool.
All fields required, no additional fields (including nested records). Inputs must follow stated constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, external dependency.
