# Kaynak kıyası

Kaynak: https://github.com/dgenio/ChainWeaver commit 08be8da9eff11875c78bf0c238f1098f251edffb, chainweaver/analyzer.py, ChainAnalyzer.compatibility_matrix ve ChainAnalyzer.find_chains. Ortam: Python 3.13, pydantic 2.14.4, chainweaver 0.14.1 (commit'ten kurulu).

## Girdi eşlemesi

Her paket bir Tool olur: name = ad; input_schema ve output_schema, JSON Schema'dan pydantic.create_model ile kurulur. Tür eşlemesi: string -> str, integer -> int, number -> float, boolean -> bool, array -> list, object -> dict. required listesindeki alan zorunlu, öteki alan varsayılanı None olan alandır. azami_derinlik -> max_depth, baslangic -> start, bitis -> end.

## Betik

```python
import json, sys
from pydantic import create_model
from chainweaver.tools import Tool
from chainweaver.analyzer import ChainAnalyzer
TUR = {"string": str, "integer": int, "number": float, "boolean": bool, "array": list, "object": dict}
def model(ad, sema):
    zorunlu = set(sema.get("required", []))
    return create_model(ad, **{a: ((TUR[t["type"]], ...) if a in zorunlu else (TUR[t["type"]], None)) for a, t in sema["properties"].items()})
for v in json.load(sys.stdin):
    g = v["input"]
    araclar = [Tool(name=p["ad"], description=p["ad"], input_schema=model("G", p["girdi_semasi"]),
                    output_schema=model("C", p["cikti_semasi"]), fn=lambda x: {}) for p in g["paketler"]]
    a = ChainAnalyzer(araclar)
    m = a.compatibility_matrix()
    z = a.find_chains(max_depth=g.get("azami_derinlik", 3), start=g.get("baslangic"), end=g.get("bitis"))
    print(json.dumps({"id": v["id"], "result": {"uyumluluk": [{"ad": k, "ardillar": m[k]} for k in a.tool_names], "zincirler": [list(c) for c in z]}}, sort_keys=True))
```

## Yeniden çalıştırma

Girdi: tests/vectors.json içinde oracle.kind değeri upstream olan vektörlerin id ve input alanlarından oluşan JSON dizisi (stdin).

```sh
python -m venv ortam && ortam/bin/pip install git+https://github.com/dgenio/ChainWeaver@08be8da9eff11875c78bf0c238f1098f251edffb
ortam/bin/python betik.py < girdiler.json
```

## Ham çıktı (23 Ara 2026)

```
{"id": "kaynak-ornegi", "result": {"uyumluluk": [{"ad": "double", "ardillar": ["add_ten", "format_result"]}, {"ad": "add_ten", "ardillar": ["format_result"]}, {"ad": "format_result", "ardillar": []}], "zincirler": [["double"], ["double", "add_ten"], ["double", "format_result"], ["add_ten"], ["add_ten", "format_result"], ["format_result"]]}}
{"id": "bagsiz", "result": {"uyumluluk": [{"ad": "a", "ardillar": []}, {"ad": "b", "ardillar": []}], "zincirler": [["a"], ["b"]]}}
{"id": "uc-filtreli", "result": {"uyumluluk": [{"ad": "double", "ardillar": ["add_ten", "format_result"]}, {"ad": "add_ten", "ardillar": ["format_result"]}, {"ad": "format_result", "ardillar": []}], "zincirler": [["double", "add_ten", "format_result"], ["double", "format_result"]]}}
{"id": "derinlik-1", "result": {"uyumluluk": [{"ad": "double", "ardillar": ["add_ten", "format_result"]}, {"ad": "add_ten", "ardillar": ["format_result"]}, {"ad": "format_result", "ardillar": []}], "zincirler": [["double"], ["add_ten"], ["format_result"]]}}
{"id": "tur-farki", "result": {"uyumluluk": [{"ad": "a", "ardillar": []}, {"ad": "b", "ardillar": []}], "zincirler": [["a"], ["b"]]}}
{"id": "istege-bagli-eksik", "result": {"uyumluluk": [{"ad": "a", "ardillar": ["b"]}, {"ad": "b", "ardillar": []}], "zincirler": [["a"], ["a", "b"], ["b"]]}}
{"id": "dongu", "result": {"uyumluluk": [{"ad": "a", "ardillar": ["b"]}, {"ad": "b", "ardillar": ["a"]}], "zincirler": [["a"], ["a", "b"], ["b"], ["b", "a"]]}}
```
