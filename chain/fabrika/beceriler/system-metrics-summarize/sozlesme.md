# system-metrics-summarize 0.1.0
SP03 atomic function. {"samples":[{"cpu_percent":number,"memory_bytes":integer},...]} 1..1000 CPU finite0..100 memory0..9007199254740991. Return {"cpu_mean":string,"cpu_max":string,"memory_peak_bytes":integer} CPU mean/max fixed3 exact decimal half-even, memory max.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
