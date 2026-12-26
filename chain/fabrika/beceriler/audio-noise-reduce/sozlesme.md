# audio-noise-reduce 0.1.0
SP03 atomic function. {"samples":[integer,...],"threshold":integer} 0..2000 signed PCM samples -32768..32767 threshold 0..32767. Noise gate set samples with abs< threshold to 0, otherwise unchanged. Return {"samples":[integer,...]}.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
