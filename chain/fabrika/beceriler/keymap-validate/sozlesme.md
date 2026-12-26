# keymap-validate 0.1.0
SP03 atomic function. {"bindings":[{"key":string,"action":string},...]} 0..100, keys/action nonempty <=64, exact case. Return {"valid":boolean,"duplicate_keys":[string,...]} keys appearing >1 sorted codepoint.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic original Python standard library implementation, no filesystem/network/clock or third-party dependencies.
