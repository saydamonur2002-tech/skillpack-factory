# text-patch-apply 0.1.0
SP03 atomic function. {"text":string,"edits":[{"start":integer,"end":integer,"replacement":string},...]} text<=4096 edits<=100 offsets original Unicode codepoint0..len start<=end, sorted increasing start and nonoverlap, duplicate start invalid; replacement<=1024. Return {"text":string} apply original offsets.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
