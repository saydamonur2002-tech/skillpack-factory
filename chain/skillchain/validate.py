"""Plan doğrulaması: şema (PAT-37) ve çalıştırma öncesi bağlantı/tür denetimi (PAT-38).

Hiçbir beceri işçisi başlatılmaz. Paketler katalogdan özetle bulunur, künye ve
şemaları kod yüklenmeden okunur. Her sorun bir kod ve okunabilir nedenle döner.
"""

import json
from dataclasses import dataclass
from pathlib import Path

from .runner import Catalog, RunnerError
from .sozlesme import Dogrulayici

PLAN_SCHEMA = json.loads((Path(__file__).resolve().parent.parent / "schema" / "plan.schema.json")
                         .read_text(encoding="utf-8"))


@dataclass(frozen=True)
class Problem:
    code: str
    where: str
    reason: str

    def __str__(self):
        return f"[{self.code}] {self.where}: {self.reason}"


def schema_problems(plan):
    validator = Dogrulayici(PLAN_SCHEMA)
    out = []
    for err in sorted(validator.iter_errors(plan), key=lambda e: list(e.absolute_path)):
        where = "/".join(str(p) for p in err.absolute_path) or "(kök)"
        out.append(Problem("PLAN_SCHEMA", where, err.message))
    return out


# --- tür uyumu -------------------------------------------------------------

def _types(schema):
    t = schema.get("type")
    if t is None:
        if "const" in schema:
            return {_json_type(schema["const"])}
        if "enum" in schema:
            return {_json_type(v) for v in schema["enum"]}
        return None
    return {t} if isinstance(t, str) else set(t)


def _json_type(value):
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    return "null"


def compatible(producer, consumer, path="$"):
    """Üreticinin izin verdiği her değeri tüketici kabul ediyor mu? Sorun listesi döner.

    Kapsam: type, const/enum, pattern, uzunluk ve sayı sınırları, dizi öğeleri,
    nesne alanları (required, additionalProperties false). Desteklenmeyen anahtar
    kelimelerde ihtiyatlı davranılır: tüketici bir kısıt koyup üretici aynısını
    koymuyorsa uyumsuz sayılır.
    """
    problems = []

    def bad(reason):
        problems.append(f"{path}: {reason}")

    if consumer is True or consumer == {} or producer == consumer:
        return problems  # birebir aynı şema: üreticinin her değeri tüketicide de geçerlidir
    if producer is False:
        return problems
    if "oneOf" in producer or "anyOf" in producer:
        branches = producer.get("oneOf", producer.get("anyOf"))
        for i, branch in enumerate(branches):
            problems += compatible(branch, consumer, f"{path}|{i}")
        return problems
    if any(k in consumer for k in ("oneOf", "anyOf", "allOf", "not", "$ref", "if")):
        if producer != consumer:
            bad("tüketici şeması bileşik; üretici şemasıyla birebir aynı değil")
        return problems

    p_types, c_types = _types(producer), _types(consumer)
    if c_types is not None:
        if p_types is None:
            return [f"{path}: üretici türü belirsiz, tüketici {sorted(c_types)} bekliyor"]
        widened = set(c_types) | ({"integer"} if "number" in c_types else set())
        if not p_types <= widened:
            return [f"{path}: tür uyuşmuyor, üretici {sorted(p_types)}, tüketici {sorted(c_types)}"]

    p_values = [producer["const"]] if "const" in producer else producer.get("enum")
    if "const" in consumer or "enum" in consumer:
        allowed = [consumer["const"]] if "const" in consumer else consumer["enum"]
        if p_values is None or any(v not in allowed for v in p_values):
            bad("tüketici sabit değer kümesi bekliyor, üretici daha geniş")
    if p_values is not None:  # sabit değerler doğrudan tüketiciye karşı sınanır
        for v in p_values:
            if not Dogrulayici(consumer).is_valid(v):
                bad(f"üreticinin sabit değeri tüketici şemasına uymuyor: {v!r}")
        return problems

    if "pattern" in consumer and producer.get("pattern") != consumer["pattern"]:
        bad(f"metin deseni uyuşmuyor: üretici {producer.get('pattern')!r}, tüketici {consumer['pattern']!r}")
    for key, default, cmp in (("minLength", 0, lambda p, c: p >= c), ("maxLength", None, lambda p, c: p <= c),
                              ("minItems", 0, lambda p, c: p >= c), ("maxItems", None, lambda p, c: p <= c),
                              ("minimum", None, lambda p, c: p >= c), ("maximum", None, lambda p, c: p <= c),
                              ("minProperties", 0, lambda p, c: p >= c),
                              ("maxProperties", None, lambda p, c: p <= c)):
        if key in consumer:
            p = producer.get(key, default)
            if p is None or not cmp(p, consumer[key]):
                bad(f"{key} sınırı daha dar: tüketici {consumer[key]}, üretici {p}")
    if "format" in consumer and producer.get("format") != consumer["format"]:
        bad("format uyuşmuyor")

    if "items" in consumer:
        if "items" not in producer:
            bad("üretici dizi öğelerini tanımlamıyor")
        else:
            problems += compatible(producer["items"], consumer["items"], f"{path}[]")

    if c_types and "object" in c_types:
        p_req = set(producer.get("required", []))
        for name in consumer.get("required", []):
            if name not in p_req:
                bad(f"tüketicinin zorunlu alanı '{name}' üreticide zorunlu değil")
        c_props = consumer.get("properties", {})
        p_props = producer.get("properties", {})
        if consumer.get("additionalProperties") is False:
            if producer.get("additionalProperties") is not False:
                bad("tüketici ek alan kabul etmiyor, üretici ek alana açık")
            for name in p_props:
                if name not in c_props:
                    bad(f"üreticinin '{name}' alanını tüketici tanımıyor")
        for name, c_sub in c_props.items():
            if name in p_props:
                problems += compatible(p_props[name], c_sub, f"{path}.{name}")
    return problems


# --- bağlantı denetimi -----------------------------------------------------

def _result_subschema(result_schema, fields):
    schema = result_schema
    for name in fields:
        props = schema.get("properties", {}) if isinstance(schema, dict) else {}
        if name not in props:
            return None
        schema = props[name]
    return schema


def _find_cycle(graph):
    state, stack = {}, []

    def visit(node):
        state[node] = 1
        stack.append(node)
        for nxt in sorted(graph.get(node, ())):
            if state.get(nxt) == 1:
                return stack[stack.index(nxt):] + [nxt]
            if state.get(nxt) is None and nxt in graph:
                found = visit(nxt)
                if found:
                    return found
        stack.pop()
        state[node] = 2
        return None

    for node in graph:
        if state.get(node) is None:
            found = visit(node)
            if found:
                return found
    return None


def link_problems(plan, catalog):
    problems = []
    steps = plan["steps"]
    ids = [s["id"] for s in steps]
    position = {}
    for i, sid in enumerate(ids):
        if sid in position:
            problems.append(Problem("DUPLICATE_STEP", f"steps[{i}]", f"'{sid}' kimliği daha önce kullanıldı"))
        else:
            position[sid] = i

    # bağımlılık grafiği: döngü ve sıra
    graph = {sid: set() for sid in ids}
    for step in steps:
        for target, ref in step.get("bind", {}).items():
            parts = ref.split(".")
            if parts[0] == "steps":
                graph[step["id"]].add(parts[1])
    cycle = None if len(position) != len(ids) else _find_cycle(graph)
    if cycle:
        problems.append(Problem("CYCLE", "steps", "döngü: " + " -> ".join(cycle)))

    packages = {}
    for i, step in enumerate(steps):
        ref = step["skill"]
        where = f"steps[{i}] ({step['id']})"
        try:
            packages[i] = catalog.resolve(ref["name"], ref["version"], ref["archive_sha256"])
        except RunnerError as exc:
            reason = {"PACKAGE_NOT_FOUND": "katalogda bu ad, sürüm ve özetle paket yok",
                      "PACKAGE_REJECTED": "paket bütünlük veya künye denetiminden geçmedi",
                      "RUNNER_USAGE": "paket kimliği geçersiz"}.get(exc.code, exc.code)
            problems.append(Problem(exc.code, where, reason))

    def source_schema(ref, consumer_index, where):
        parts = ref.split(".")
        if parts[0] == "inputs":
            decl = plan["inputs"].get(parts[1])
            if decl is None:
                problems.append(Problem("UNKNOWN_INPUT", where, f"'{ref}' başlangıç girdisi bildirilmemiş"))
                return None
            return decl["schema"]
        sid, fields = parts[1], parts[3:]
        if sid not in position:
            problems.append(Problem("UNKNOWN_STEP", where, f"'{sid}' adlı adım yok"))
            return None
        if consumer_index is not None and position[sid] >= consumer_index:
            if not cycle and len(position) == len(ids):
                problems.append(Problem("STEP_ORDER", where,
                                        f"'{sid}' adımı bu adımdan sonra geliyor; sonucu henüz yok"))
            return None
        producer = packages.get(position[sid])
        if producer is None:
            return None
        sub = _result_subschema(producer.success_result_schema(), fields)
        if sub is None:
            problems.append(Problem("UNKNOWN_FIELD", where,
                                    f"'{sid}' adımının ({producer.name}) sonucunda '{'.'.join(fields) or 'result'}' yok"))
        return sub

    for i, step in enumerate(steps):
        where = f"steps[{i}] ({step['id']})"
        params, bind = step.get("params", {}), step.get("bind", {})
        for name in sorted(set(params) & set(bind)):
            problems.append(Problem("PARAM_BIND_CONFLICT", where, f"'{name}' hem sabit hem bağlantı olarak verilmiş"))
        package = packages.get(i)
        if package is None:
            continue
        if "retry" in step and package.manifest.get("profile") != "function":
            problems.append(Problem("RETRY_NOT_ALLOWED", where,
                                    f"{package.name} yan etkisiz işlev profili değil; yeniden deneme kapalı kalmalı"))
        in_schema = package.input_schema
        props = in_schema.get("properties", {})
        for name in in_schema.get("required", []):
            if name not in params and name not in bind:
                problems.append(Problem("MISSING_FIELD", where, f"{package.name} için zorunlu '{name}' alanı verilmemiş"))
        for name in sorted(set(params) | set(bind)):
            if name not in props:
                problems.append(Problem("UNKNOWN_TARGET", where, f"{package.name} girdisinde '{name}' alanı yok"))
        for name, value in params.items():
            if name in props and not Dogrulayici(props[name]).is_valid(value):
                problems.append(Problem("PARAM_INVALID", where,
                                        f"'{name}' sabit değeri {package.name} girdi şemasına uymuyor"))
        for name, ref in bind.items():
            src = source_schema(ref, i, where)
            if src is None or name not in props:
                continue
            for issue in compatible(src, props[name], f"{name} <- {ref}"):
                problems.append(Problem("TYPE_MISMATCH", where, issue))

    for name, out in plan["outputs"].items():
        where = f"outputs.{name}"
        src = source_schema(out["from"], None, where)
        if src is not None and out["encoding"] == "base64" and "string" not in (_types(src) or set()):
            problems.append(Problem("TYPE_MISMATCH", where, "base64 çıktı metin olmalı"))
    return problems


def validate_plan(plan, catalog):
    """Önce şema; şema geçerse bağlantılar. Sorun listesi döner (boşsa plan çalıştırılabilir)."""
    problems = schema_problems(plan)
    if problems:
        return problems
    return link_problems(plan, catalog)


class PlanOkunamadi(ValueError):
    """F10 (PAT-53): plan dosyası okunamadı veya JSON olarak bozuk; `code` makinece okunur neden."""

    def __init__(self, code):
        super().__init__(code)
        self.code = code


PLAN_LIMIT = 1 << 20  # plan dosyası için üst sınır (1 MiB)


def load_plan(path):
    """Plan dosyasını §5.2 ayrıştırıcısıyla okur: UTF-8, BOM yok, yinelenen anahtar yok, sonlu sayılar.

    `json.loads` yinelenen anahtarda sonuncuyu sessizce seçerdi; bozuk plan artık açık hatayla durur.
    """
    from .runner import parse_json_bytes
    try:
        with open(path, "rb") as fh:
            raw = fh.read(PLAN_LIMIT + 1)
    except FileNotFoundError:
        raise PlanOkunamadi("PLAN_NOT_FOUND") from None
    except OSError:
        raise PlanOkunamadi("PLAN_UNREADABLE") from None
    if len(raw) > PLAN_LIMIT:
        raise PlanOkunamadi("PLAN_TOO_LARGE")
    try:
        plan = parse_json_bytes(raw)
    except (ValueError, UnicodeDecodeError, OverflowError, RecursionError):
        raise PlanOkunamadi("PLAN_INVALID_JSON") from None
    if not isinstance(plan, dict):
        raise PlanOkunamadi("PLAN_INVALID_JSON")
    return plan


def main(argv=None):
    import sys
    argv = sys.argv[1:] if argv is None else argv
    deneysel = None
    if argv[:1] == ["--deneysel-katalog"]:  # F7: standart dışı yerel ELF kataloğu
        deneysel, argv = argv[1], argv[2:]
    catalog = Catalog(deneysel=deneysel)
    worst = 0
    for path in argv:
        try:
            problems = validate_plan(load_plan(path), catalog)
        except PlanOkunamadi as exc:
            problems = [Problem(exc.code, "plan", "plan dosyası okunamadı veya bozuk JSON")]
        print(f"{path}: {'GEÇERLİ' if not problems else 'REDDEDİLDİ'}")
        for p in problems:
            print(f"  {p}")
        worst = max(worst, 1 if problems else 0)
    return worst


if __name__ == "__main__":
    raise SystemExit(main())
