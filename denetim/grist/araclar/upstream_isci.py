"""Upstream referans koşusu: sabit commit'teki GERÇEK sembolü ayrı süreçte çağırır (paket kodu yüklenmez).

Kullanım: python -I upstream_isci.py <grist-core/sandbox/grist> <modül dosyası (functions/x.py)> <SEMBOL>
stdin: girdi nesneleri listesi (JSON). İstek alanları kaynaktaki argüman adlarıdır: zorunlu argümanlar konumla,
varsayılanı olanlar yalnız istekte varsa adla, *değişken argüman liste olarak açılarak verilir.
stdout: her girdi için {"ok":true,"deger":...} ya da {"ok":false,"hata":"<istisna türü>"}.
"""
import importlib, inspect, json, sys

sys.path.insert(0, sys.argv[1])
mod = importlib.import_module(sys.argv[2][:-3].replace("/", "."))
fn = getattr(mod, sys.argv[3])
sig = inspect.signature(fn)
out = []
for req in json.load(sys.stdin):
    try:
        a, k = [], {}
        kalan = dict(req)
        for p in sig.parameters.values():
            if p.kind == p.VAR_POSITIONAL:
                a.extend(kalan.pop(p.name, []))
            elif p.default is p.empty:
                a.append(kalan.pop(p.name))
            elif p.name in kalan:
                k[p.name] = kalan.pop(p.name)
        if kalan:
            raise KeyError("fazla alan")
        deger = fn(*a, **k)
        out.append({"ok": True, "deger": json.loads(json.dumps(deger, allow_nan=False)), "tur": type(deger).__name__})
    except Exception as e:  # noqa: BLE001
        out.append({"ok": False, "hata": type(e).__name__})
json.dump(out, sys.stdout)
