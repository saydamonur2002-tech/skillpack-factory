# order-status-transition 0.1.0
SP03 atomic function. {"current":string,"next":string} statuses new,paid,shipped,delivered,cancelled. Allowed new->paid/cancelled, paid->shipped/cancelled, shipped->delivered; same state valid; all other transitions false. Return {"allowed":boolean}.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic original Python standard library implementation, no filesystem/network/clock or third-party dependencies.
