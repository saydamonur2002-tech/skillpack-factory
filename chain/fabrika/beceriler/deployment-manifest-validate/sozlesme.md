# deployment-manifest-validate 0.1.0
SP03 atomic function. {"name":string,"replicas":integer,"image":string} name lowercase DNS-style ASCII 1..63, alnum start/end and hyphens inside; replicas 0..1000, image nonempty ASCII <=128 [A-Za-z0-9][A-Za-z0-9._/:@-]*. Return same fields. No deployment.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
