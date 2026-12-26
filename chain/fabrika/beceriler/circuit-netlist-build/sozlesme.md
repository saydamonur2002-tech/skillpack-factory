# circuit-netlist-build 0.1.0
SP03 atomic function. {"resistors":[{"id":string,"from":string,"to":string,"ohms":integer},...]} 0..100 unique id ASCII R[0-9]{1,5}, nodes ASCII [A-Za-z0-9_]{1,16} distinct from/to, ohms 1..1000000000. Return {"netlist":string} lines in order "id from to ohms\n"; empty "".
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
