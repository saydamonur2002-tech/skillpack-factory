# message-payload-format 0.1.0
SP03 atomic function. {"sender":string,"recipient":string,"message":string} sender/recipient nonempty <=128, message <=2048 incl empty. Return {"payload":{"from":sender,"to":recipient,"text":message}} exact. No IO.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic original Python standard library implementation, no filesystem/network/clock or third-party dependencies.
