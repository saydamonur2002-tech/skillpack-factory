"""İkinci hat testleri; gerçek katalog arşivleri kod çalıştırmadan incelenir."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

from skillchain.runner import Catalog, Environment, Runner
from skillchain.execute import run_plan
from fabrika.otomasyon.uret import HERE, CHAIN, build, compile_recipe, read, routes, stable, main


class FactoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = read(HERE / "linear-index.json")
        cls.sp03 = read(CHAIN / "fabrika/sp03-katalog.json")
        cls.recipes = read(HERE / "recipes.json")
        cls.catalog = Catalog(CHAIN / "catalog")
        cls.mapping = routes(cls.index, cls.sp03)

    def test_all_tasks(self):
        self.assertEqual(241, len(self.mapping))
        self.assertEqual(9, len({x["coordinator_issue"] for x in self.mapping.values()}))
        self.assertEqual(17, len({x["category"] for x in self.mapping.values()}))

    def test_missing_task_rejected(self):
        index = copy.deepcopy(self.index)
        index["categories"][0]["task_ids"].pop()
        with self.assertRaises(ValueError):
            routes(index, self.sp03)

    def test_reordered_inputs_deterministic(self):
        report, plans = build(self.index, self.sp03, self.recipes, self.catalog)
        index = copy.deepcopy(self.index)
        index["categories"].reverse()
        sp03 = copy.deepcopy(self.sp03)
        sp03["tasks"].reverse()
        other, other_plans = build(index, sp03, dict(reversed(list(self.recipes.items()))), self.catalog)
        self.assertEqual(stable(report), stable(other))
        self.assertEqual(plans, other_plans)
        self.assertEqual({"plan_validated": 241}, report["status_counts"])

    def test_identical_composite_schema_binds(self):
        from skillchain.validate import compatible
        schema = self.recipes["16.2"]["inputs"]["geometry"]["schema"]
        self.assertIn("oneOf", schema)
        self.assertEqual([], compatible(schema, copy.deepcopy(schema)))
        other = copy.deepcopy(schema)
        other["oneOf"].pop()
        self.assertTrue(compatible(schema, other))

    def test_unknown_task_rejected(self):
        with self.assertRaises(ValueError):
            build(self.index, self.sp03, {"99.99": {}}, self.catalog)

    def test_unrelated_skill_rejected(self):
        recipe = copy.deepcopy(self.recipes["1.10"])
        recipe["steps"][0]["operation"] = "table-group-sum"
        with self.assertRaises(ValueError):
            compile_recipe("1.10", self.mapping["1.10"], recipe, self.catalog)

    def test_environment_not_a_function(self):
        tid = "2.1"
        recipe = copy.deepcopy(self.recipes["1.10"])
        recipe["steps"][0]["operation"] = "filesystem-search"
        with self.assertRaises(ValueError):
            compile_recipe(tid, self.mapping[tid], recipe, self.catalog)

    def test_wrong_digest_blocked(self):
        recipes = copy.deepcopy(self.recipes)
        recipes["1.10"]["steps"][0]["archive_sha256"] = "0" * 64
        report, plans = build(self.index, self.sp03, recipes, self.catalog)
        self.assertEqual(1, report["status_counts"]["blocked"])
        self.assertNotIn("1.10", plans)

    def test_forward_reference_rejected(self):
        recipe = copy.deepcopy(self.recipes["1.10"])
        recipe["steps"][0]["bind"]["table"] = "steps.sort.result.table"
        with self.assertRaises(ValueError):
            compile_recipe("1.10", self.mapping["1.10"], recipe, self.catalog)

    def test_missing_binding_rejected(self):
        recipe = copy.deepcopy(self.recipes["1.10"])
        del recipe["steps"][0]["bind"]["value"]
        with self.assertRaises(ValueError):
            compile_recipe("1.10", self.mapping["1.10"], recipe, self.catalog)

    def test_type_mismatch_rejected(self):
        recipe = copy.deepcopy(self.recipes["1.10"])
        recipe["steps"][1]["bind"]["table"] = "inputs.value"
        with self.assertRaises(ValueError):
            compile_recipe("1.10", self.mapping["1.10"], recipe, self.catalog)

    def test_cli_repeat_and_strict(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a", Path(tmp) / "b"
            self.assertEqual(0, main(["--output", str(a)]))
            self.assertEqual(0, main(["--output", str(b), "--strict"]))
            self.assertEqual({p.name: p.read_bytes() for p in a.iterdir()},
                             {p.name: p.read_bytes() for p in b.iterdir()})
            recipes = {k: v for k, v in self.recipes.items() if k != "16.3"}
            missing = Path(tmp) / "recipes.json"
            missing.write_bytes(stable(recipes))
            args = ["--recipes", str(missing), "--output"]
            self.assertEqual(0, main([*args, str(Path(tmp) / "c")]))
            self.assertEqual(1, main([*args, str(Path(tmp) / "d"), "--strict"]))
            with self.assertRaises(FileExistsError):
                main(["--output", str(a)])

    def test_failure_stops_second_step(self):
        # Yürütücü hata davranışı; bu çift, gerçek beceri/yalıtım testi değildir.
        plan = compile_recipe("1.10", self.mapping["1.10"], self.recipes["1.10"], self.catalog)
        class FailingRunner:
            last_call = {}
            def __init__(self, catalog):
                self.catalog = catalog
                self.calls = []
            def call(self, name, version, digest, raw, **kwargs):
                self.calls.append(name)
                return 2, b'{"ok":false,"error":{"code":"INVALID_INPUT","message":"invalid"}}\n'
        runner = FailingRunner(self.catalog)
        with tempfile.TemporaryDirectory() as out:
            log = run_plan(plan, stable(plan), sample_input(), runner, Path(out))
            self.assertEqual("stopped", log["status"])
            self.assertEqual(["sort"], log["not_run"])
            self.assertEqual(["table-filter-rows"], runner.calls)
            self.assertEqual([], list(Path(out).iterdir()))


def sample_input():
    return {"table": {"columns": ["city", "qty"], "rows": [["a", "9"], ["b", "2"], ["a", "3"]]},
            "column": "city", "operator": "eq", "type": "text", "value": "a",
            "sort_keys": [{"column": "qty", "order": "asc", "type": "decimal"}]}


def real_runner_test():
    """Gerçek Runner için ayrı, başarısız ortamda kapalı kalan kabul deneyi."""
    import sys
    environment = Environment(sys.executable)
    environment.check_isolation()
    catalog = Catalog(CHAIN / "catalog")
    mapping = routes(read(HERE / "linear-index.json"), read(CHAIN / "fabrika/sp03-katalog.json"))
    plan = compile_recipe("1.10", mapping["1.10"], read(HERE / "recipes.json")["1.10"], catalog)
    with Runner(catalog, environment) as runner, tempfile.TemporaryDirectory() as tmp:
        output = Path(tmp)
        for attempt in ("a", "b"):
            log = run_plan(plan, stable(plan), sample_input(), runner, output / attempt)
            if log["status"] != "completed":
                raise RuntimeError("actual runner did not complete: " + log["status"])
        expected = {"columns": ["city", "qty"], "rows": [["a", "3"], ["a", "9"]]}
        assert json.loads((output / "a/table.json").read_bytes()) == expected
        assert (output / "a/table.json").read_bytes() == (output / "b/table.json").read_bytes()
        invalid = sample_input()
        invalid["column"] = "unknown"
        log = run_plan(plan, stable(plan), invalid, runner, output / "invalid")
        assert log["status"] == "stopped" and log["not_run"] == ["sort"]
        assert not (output / "invalid/table.json").exists()


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--real-runner"]:
        real_runner_test()
    else:
        unittest.main()
