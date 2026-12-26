# partition-layout-validate 0.1.0
SP03 atomic function. {"disk_sectors":integer,"partitions":[{"start":integer,"length":integer},...]} disk1..1000000000 <=100 partitions start>=0 length>=1 end<=disk, overlap invalid adjacent okay. Return {"used_sectors":integer,"free_sectors":integer}. No disk access.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
