# musicxml-note-edit 0.1.0
SP03 atomic function. {"notes":[{"step":string,"octave":integer,"duration":integer},...],"index":integer,"duration":integer} 1..100 supplied notes A..G octave0..9 duration1..1000, index valid, new duration1..1000. Return {"notes":[same records]} change selected duration only.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
