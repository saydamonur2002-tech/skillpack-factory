# mesh-transform 0.1.0
SP03 atomic function. {"vertices":[[integer,integer,integer],...],"offset":[integer,integer,integer]} 0..100 vertices, each coords and offset -10000..10000. Return {"vertices":[[integer,integer,integer],...]} exact vector addition.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
