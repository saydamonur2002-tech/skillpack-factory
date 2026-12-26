# backup-manifest 0.1.0
SP03 atomic function. {"files":[{"path":string,"sha256":string},...]} 0..200 unique safe relative POSIX paths <=128 (no empty, ".", "..", backslash, colon, controls), sha256 64 lowercase hex. Return {"files":[same records sorted by Unicode path],"count":integer}.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic original Python standard library implementation, no filesystem/network/clock or third-party dependencies.
