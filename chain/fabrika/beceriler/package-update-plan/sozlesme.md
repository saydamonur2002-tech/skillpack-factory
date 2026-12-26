# package-update-plan 0.1.0
SP03 atomic function. {"installed":[{"name":string,"version":string},...],"available":[same]} each<=100 unique lowercase ASCII names [a-z0-9-]{1,64}, strict x.y.z each0..999999 no leading zeros. Return {"updates":[{"name":string,"from":string,"to":string},...]} common package strictly newer available, sorted name.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
