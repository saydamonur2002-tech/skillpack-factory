# svg-text-layout 0.1.0
SP03 atomic function. {"x":integer,"y":integer,"text":string} coords -10000..10000 text <=512 and valid XML characters (no forbidden control except tab/LF/CR). Return {"svg":string} '<text x="X" y="Y">escaped_text</text>' escape &,<,> as &amp;,&lt;,&gt;, quotes unchanged.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
