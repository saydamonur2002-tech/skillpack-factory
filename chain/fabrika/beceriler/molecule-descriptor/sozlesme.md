# molecule-descriptor 0.1.0
SP03 atomic function. {"atoms":[{"element":string,"x":number,"y":number,"z":number},...]} 1..100 atoms element ASCII [A-Z][a-z]?, finite coords [-10000,10000]. Return {"atom_count":integer,"element_counts":object} count per element.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
