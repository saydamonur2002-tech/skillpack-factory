# graph-layout 0.1.0
SP03 atomic function. {"nodes":[string,...],"columns":integer,"spacing":integer} 0..100 unique nonempty <=64, columns 1..20 spacing 1..1000. Return {"positions":[{"id":string,"x":integer,"y":integer},...]} row-major x=(i%columns)*spacing, y=(i//columns)*spacing, order preserved.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
