# vm-config-validate 0.1.0
SP03 atomic function. {"name":string,"memory_mib":integer,"vcpus":integer,"disk_gib":integer} name ASCII [A-Za-z0-9_-]{1,64}, memory128..1048576, vcpus1..256 disk1..10000. Return same fields, no VM launch.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
