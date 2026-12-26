# article-dedupe 0.1.0
SP03 atomic function. {"articles":[{"id":string,"text":string},...]} 0..100 unique nonempty id <=64, text <=2048. Return {"articles":[same records,...],"removed_ids":[string,...]} deduplicate exact text using first occurrence, maintain order. Empty text valid.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic original Python standard library implementation, no filesystem/network/clock or third-party dependencies.
