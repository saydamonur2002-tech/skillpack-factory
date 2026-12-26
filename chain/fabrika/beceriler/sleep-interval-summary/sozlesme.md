# sleep-interval-summary 0.1.0
SP03 atomic function. {"intervals":[{"start":integer,"end":integer},...]} 0..100 integer UTC seconds 0..4102444800 start<=end; merge overlapping and touching half-open ranges, ignore zero length, return {"seconds":integer} union total.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
