# package-lock-validate 0.1.0
SP03 atomic function. {"packages":[{"name":string,"version":string,"sha256":string},...]} <=100 unique lowercase ASCII names [a-z0-9-]{1,64}; strict three-part semver decimal no leading zeros, each 0..999999; sha lower64 hex. Return {"valid":true,"count":integer}, invalid input ValueError.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
