# spaced-review-next 0.1.0
SP03 atomic function. {"interval_days":integer,"grade":integer} interval 0..3650, grade 0..5. Grade 0..2 ->1; grade3 ->max(1,interval); grade4 ->max(1,interval*2) capped 3650; grade5 ->max(1,interval*3) capped 3650. Return {"next_interval_days":integer}.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic original Python standard library implementation, no filesystem/network/clock or third-party dependencies.
