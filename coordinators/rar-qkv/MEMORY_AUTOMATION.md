# Memory → workflow-topological-order → Factory Task

Additive integration, based on `integration/rar-qkv-coordinator` at `7324630b0a8dfe27c387de51bd72e84b5f0314bb`. Existing 221 accepted route and archive references remain unchanged; the 20 excluded tasks remain closed. It does not add a language set, a matcher, a new skill, or modify Runner, application code, the Skillpack standard, existing catalog or QKV coordinator. A task ID is explicit, never inferred from text.

`MemoryAutomation` loads the existing SHA-verified Factory Task catalog into read-only internal routing memory. It accepts either a known task ID or an explicitly authored workflow stored in a local configuration file with a pinned SHA-256. Each graph node refers to an accepted task; each binding is an explicit initial input or a direct predecessor output. It uses existing task `8.17` (`workflow-topological-order`) to calculate the vector, checks coverage and dependency ordering, and caches only the order of the immutable graph (not business results). Independent ready nodes run concurrently, up to the supplied `maxParallel`; a dependent begins only after its predecessor group completes. On failure, no later batch starts and no combined partial result is returned. Already-started independent jobs may complete; this does not imply transaction rollback. The existing control rules and loopback Runner security gates remain mandatory.

## Use

As in the current README, restore the data, verify the original production runtime and start the authorized loopback server. `SKILLPACK_TOKEN` and `SKILLPACK_URL` are supplied by the existing setup. An example single-job memory request (JSON schema fields must match its existing plan):

```sh
printf '%s\n' '{"workflow_id":"8.18","inputs":{"template":"Hello {{x}}","values":{"x":"world"},"missing":"keep"}}' | node memory-cli.mjs
```

`node memory-cli.mjs --stream` reads one JSON request per line and keeps the validated graph order cache in that process. To add explicitly defined composite workflows, use `node memory-cli.mjs --stream --memory examples/memory-workflows.json <reviewed-file-sha256>`. Do not treat a digest calculated from unreviewed files as authorization. The supplied example is a test workflow, not a new production approval.

## Verification

`node --test test/memory.test.mjs` tests all 221 existing routes using fixture results, rejection of excluded tasks, graph ordering, parallel readiness, input/binding checks, control and failure handling. `test/memory-local.py` and `test/memory-local.mjs` are **test-only** bridges to original archive CLIs, not alternative production runners; use trusted fixture inputs only. They verify each archive digest and compiled plan digest; they do not bypass or replace the production isolation gate. `test/benchmark-memory.mjs` measures local worker CPU and wall time for the same fixtures on the original and additive entry points. `test/memory-composite.mjs` uses real local archive CLIs to check a graph spanning three assigned coordinator IDs. To reproduce those local tests, compile plans using the original `chain/fabrika/otomasyon/uret.py` and set `SKILLPACK_TEST_PLANS` to the resulting directory. Use the original package runtime dependencies, including SHA-verified vendor wheels, outside source tracking. These tests do not provide SP09 or production release acceptance.

## Simple automation entry: Multi + Data + CODER

The existing `cli.mjs` now recognizes an explicit `task_id` or `workflow_id` before
the old RAR writer route. `AUTOMATION_REQUEST.schema.json` is the deterministic
input grammar: the user or model identifies an approved goal and provides data.
It does not infer goals from prose, generate executable recipes, or introduce
a language cluster. Unknown goals and fields stop.

```text
Structured goal + input <-> Workflow 8.17
                              |
                     Memory + automation-script
                              |
                         Factory Task
                              |
             Existing coordinators / plans / Runner
                              |
                   Ordered combined output (vector)
```

- **Multi:** independently ready parts execute together, with explicit dependencies
  and bounded concurrency.
- **Data:** use existing accepted data jobs (e.g. 1.10 table filter/sort, 10.5
  localized date, 5.15 configured rules).
- **CODER:** use existing accepted text/template/patch jobs (8.18 and 8.1).
  These are not a general source-code generator or arbitrary code execution.
- **Vector:** the ordered sequence of combined part outputs, in the order returned by
  the topology skill. It is not an embedding or mathematical vector; actual execution
  concurrency is independent of the final output order.

```sh
# A single known goal, without a custom recipe: unchanged Factory Task result.
printf '%s\n' '{"task_id":"10.5","inputs":{"date":"2026-12-29","language":"tr","style":"long"}}' | node cli.mjs

# A single goal with a vector-shaped response.
printf '%s\n' '{"workflow_id":"10.5","inputs":{"date":"2026-12-29","language":"tr","style":"long"}}' | node cli.mjs
# => {"ok":true,"workflow_id":"10.5","vector":[{"part":"job","output":{"text":"29 Aralık 2026 Salı"}}]}
```

The date is an explicit test input, not a clock source. A client asking about
today must supply its actual date in the intended timezone.

For a reviewed multi-part workflow, pass `--workflow --memory <file> <sha256>`
and a request with a known `workflow_id`. The example JSON is a demonstration,
not production approval. The ordered vector combines the parts without inventing
a common text or file format. The standalone `memory-cli.mjs` remains compatible
with its earlier result contract. Old writer requests remain on their old route.
The unmodified Factory Task still retains its internal Q/K validation states
and unmodified adaptive control still imports the old writer; the automation
entry does not execute the old RAR writer Q/K. Existing Runner and plan safety
validation remain in force. This is a functional entry-route substitution,
not deletion of the existing coordinator.

Verification: `node --test test/memory.test.mjs test/workflow-entry.test.mjs`.
For the additional trusted-original-package test, run `node test/workflow-real.mjs`
with the same `SKILLPACK_TEST_PLANS` and Python runtime as above.
