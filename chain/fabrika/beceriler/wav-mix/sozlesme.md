# wav-mix 0.1.0
SP03 atomic function. {"left":[integer,...],"right":[integer,...]} equal length 0..2000 PCM16, return {"samples":[integer,...]} sum samples with clamp [-32768,32767].
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
