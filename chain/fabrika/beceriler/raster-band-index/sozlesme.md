# raster-band-index 0.1.0
SP03 atomic function. {"nir":[integer,...],"red":[integer,...]} equal length 0..1000, each 0..10000. NDVI=(nir-red)/(nir+red), both zero -> null; return {"ndvi":[string|null,...]} fixed 6 decimals half-even, normalize negative zero.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure deterministic original Python standard library, no external dependency/clock/files/network.
