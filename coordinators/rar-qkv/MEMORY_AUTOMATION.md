# Memory → workflow-topological-order → Factory Task

Additive integration, based on `integration/rar-qkv-coordinator` at `7324630b0a8dfe27c387de51bd72e84b5f0314bb`. Existing 221 accepted route and archive references remain unchanged; the 20 excluded tasks remain closed. It does not add a language set, a matcher, a new skill, or modify Runner, application code, the Skillpack standard, existing catalog or QKV coordinator. A task ID is explicit, never inferred from text.

`MemoryAutomation` loads the existing SHA-verified Factory Task catalog into read-only internal routing memory. It accepts either a known task ID or an explicitly authored workflow stored in a local configuration file with a pinned SHA-256. Each graph node refers to an accepted task; each binding is an explicit initial input or a direct predecessor output. It uses existing task `5.15` (`rule-forward-chain`) to expand the explicit goal into the part identifiers recorded in memory (V1), existing task `8.17` (`workflow-topological-order`) to order those parts and derive independent groups (V2), and `runVector` to assemble the ordered results (V3). It checks exact part coverage and dependency ordering, and caches only the validated immutable graph plan (not business results). Independent ready nodes run concurrently, up to the supplied `maxParallel`; a dependent begins only after its predecessor group completes. On failure, no later batch starts and no combined partial result is returned. Already-started independent jobs may complete; this does not imply transaction rollback. The existing control rules and loopback Runner security gates remain mandatory.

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
Structured goal + input <-> Memory
                              |
                   V1: rule-forward-chain 5.15
                              |
                 V2: workflow-topological-order 8.17
                              |
                     Existing automation-script
                              |
                         Factory Task
                              |
             Existing coordinators / plans / Runner
                              |
                   V3: ordered combined output (vector)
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
with its earlier result contract. Use `node memory-cli.mjs --stream --vector`
to keep the same routing memory and return the V3 vector for every JSON line. Old writer requests remain on their old route.
The unmodified Factory Task still retains its internal Q/K validation states
and unmodified adaptive control still imports the old writer; the automation
entry does not execute the old RAR writer Q/K. Existing Runner and plan safety
validation remain in force. This is a functional entry-route substitution,
not deletion of the existing coordinator.

Verification: `node --test test/memory.test.mjs test/workflow-entry.test.mjs`.
For the additional trusted-original-package test, run `node test/workflow-real.mjs`
with the same `SKILLPACK_TEST_PLANS` and Python runtime as above.

## Three-part connection

V1 calls the original accepted task 5.15 with a synthetic explicit goal fact
and one declared rule per approved memory part. It verifies the exact returned
facts and rule traces before calling V2. This is recipe expansion, not discovery
of unknown tasks. V2 uses the original accepted task 8.17 with the resulting
part IDs and the declared causal edges. V3 is the existing `runVector` function:
an ordered list of part outputs, preserving JSON and binary output envelopes.
The archive `data-to-text` is text-only and is not an accepted generic Factory
Task route in this pinned catalogue; it is not interposed on heterogeneous data.
The existing automation script and the nine coordinator assignments remain
unchanged. For a fixed graph both planning calls are cached once per process;
each business job still runs every time. No new Skillpack, semantic matcher,
language cluster, automatic rule learning or numeric vector is introduced.

Load measurement: use `test/benchmark-memory.mjs original` for the unchanged
Factory Task and `test/benchmark-memory.mjs vector` for all three stages, using
the same fixtures and local package bridge. `vector-cold` creates fresh routing
memory per task, without restarting Node; `SKILLPACK_TEST_IDS` selects a fixed
subset. CPU is Node plus child workers; parent peak RSS and maximum single
worker peak RSS are separate, not summed machine-wide RSS. See the measured
test results for environment and limits.
