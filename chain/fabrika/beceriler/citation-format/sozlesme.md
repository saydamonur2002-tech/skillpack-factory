# citation-format 0.1.0
SP03 atomic function. {"author":string,"year":integer,"title":string} nonempty author <=256 and title <=512, year 1..9999. Return {"citation":string} exact "author (year). title." preserving author/title.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
