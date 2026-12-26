# package-manifest-build 0.1.0
SP03 atomic function. {"name":string,"version":string,"dependencies":[{"name":string,"version":string},...]} names lowercase ASCII [a-z0-9-]{1,64}, strict x.y.z no leading zeros each 0..999999, deps<=100 unique and no self. Return {"manifest":{"name":string,"version":string,"dependencies":{name:version,...}}}.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
