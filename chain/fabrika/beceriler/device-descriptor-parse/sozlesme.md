# device-descriptor-parse 0.1.0
SP03 atomic function. {"descriptor":string} <=2048, exact format "id=<id>;type=<type>;version=<version>" where id/type ASCII [A-Za-z0-9_-]{1,64}, version [0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}, no spaces. Return {"id":string,"type":string,"version":string}.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
