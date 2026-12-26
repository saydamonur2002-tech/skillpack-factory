# av-offset-apply 0.1.0
SP03 atomic function. {"timestamps_ms":[integer,...],"offset_ms":integer} up to 1000 timestamps 0..1000000000, offset -1000000000..1000000000; reject if any result negative or >1000000000. Return {"timestamps_ms":[integer,...]} offset applied in original order.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
