# source-lint 0.1.0
SP03 atomic function. {"source":string} <=8192 Python source no NUL. ast.parse mode exec. SyntaxError -> {"valid":false,"line":integer,"message":"syntax-error"} lineno or0, success {"valid":true,"line":0,"message":""}. No execution.
All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python stdlib, no filesystem/network/clock.
