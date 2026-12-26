# wav-trim 0.1.0
SP03 atomic function. {"samples":[integer,...],"start":integer,"end":integer} 0..2000 PCM16, start/end 0..len samples, start<=end. Return {"samples":[integer,...]} slice [start:end].
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
