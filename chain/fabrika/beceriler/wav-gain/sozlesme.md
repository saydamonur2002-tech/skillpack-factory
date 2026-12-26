# wav-gain 0.1.0
SP03 atomic function. {"samples":[integer,...],"gain_percent":integer} <=2000 PCM16 samples -32768..32767, gain 0..400. Multiply sample*gain/100, round half away from zero then clamp PCM16; return {"samples":[integer,...]}.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
