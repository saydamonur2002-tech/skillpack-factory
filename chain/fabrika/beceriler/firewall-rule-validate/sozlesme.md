# firewall-rule-validate 0.1.0
SP03 atomic function. {"direction":string,"protocol":string,"port":integer,"action":string} direction in/out, protocol tcp/udp, port 1..65535, action allow/deny. Return {"rule":string} "direction protocol port action". Pure validation, no firewall access.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
