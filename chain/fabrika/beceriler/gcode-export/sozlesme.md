# gcode-export 0.1.0
SP03 atomic function. {"points":[[integer,integer,integer],...],"feed":integer} 1..100, coords -100000..100000, feed 1..100000. Return {"gcode":string} exact "G21\nG90\n" then for each point "G1 Xx Yy Zz Ffeed\n" canonical integers. No device control.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
