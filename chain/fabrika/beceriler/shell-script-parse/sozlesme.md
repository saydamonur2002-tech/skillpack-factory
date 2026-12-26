# shell-script-parse 0.1.0
SP03 atomic function. {"text":string} <=4096, one POSIX shell-style command line without LF/CR/NUL. Python shlex.split(posix=True,comments=False), no expansion/execute; malformed quote invalid. Return {"tokens":[string,...]}, empty valid.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
