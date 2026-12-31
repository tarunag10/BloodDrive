# BloodDrive

Status: **complete v1.0.0**. Native Blood JSON CLI and desktop app that act as a
read-only indexing admission kernel: they bound the cumulative bytes queued for
scanning, reject malformed or duplicate-path inventories, and report duplicate
digest pairs. BloodDrive never deletes, renames, moves or modifies files.

## Capabilities

- Parses a JSON request `{ "budget": u64, "files": [ { "path", "size", "digest" } ] }`
  from stdin (CLI) or the desktop input field, and emits one JSON response.
- Overflow-safe cumulative byte accounting (`processed + queued + next <= budget`
  via the `bloodworks` dependency), so requests near `u64::MAX` never wrap.
- Deterministic duplicate detection: two files are duplicate candidates when
  both `size` and `digest` match; `duplicate_pairs` lists every pair in input
  order as `{ "first", "second" }`.
- Summary metrics: `total`, `unique_files`, `unique_bytes`, `remaining_budget`,
  `budget_used_pct` (integer percent, rounded down) and `over_budget`.
- Stable, exact error strings: `inventory limit`, `invalid file`,
  `byte budget`, `duplicate path`, `duplicate output limit`.
- Read-only directory inventory mode (`inventory <dir>`) that lists regular
  files, skips symlinks, and bounds the result.
- Native desktop app (Blood UI) with editable inventory input, Analyze /
  Load sample / Clear actions, and a live summary panel.
- Held-out evaluation harness, unit tests, integration fixtures and benchmarks.

## JSON contract

Input (stdin for the CLI):

```json
{
  "budget": 100,
  "files": [
    { "path": "a", "size": 10, "digest": "0123456789abcdef" },
    { "path": "b", "size": 10, "digest": "0123456789abcdef" },
    { "path": "c", "size": 20, "digest": "0123456789abcdef" }
  ]
}
```

Output (stdout):

```json
{
  "ok": true,
  "error": "",
  "total": 40,
  "duplicates": 1,
  "duplicate_pairs": [{ "first": "a", "second": "b" }],
  "unique_files": 2,
  "unique_bytes": 30,
  "remaining_budget": 60,
  "budget_used_pct": 40,
  "over_budget": false
}
```

A rejected request keeps the same shape with zeroed metrics; budget rejections
set `"error": "byte budget"` and `"over_budget": true`. Exit codes: `0` success,
`1` I/O failure, `2` malformed input (invalid JSON or bad inventory arguments).

### Rules and limits

| Rule | Value |
| --- | --- |
| Max files per request | 4096 |
| Max duplicate pairs emitted | 4096 |
| Paths | non-blank after trim, unique within the request |
| Digests | hex, length 16, 32 or 64 (upper or lower case) |
| Sizes | u64; cumulative sum must stay within `budget` (overflow-safe) |
| Max CLI stdin | 1 MiB |
| `unique_files` / `unique_bytes` | first occurrence of each distinct `(size, digest)` pair |
| `budget_used_pct` | `floor(total * 100 / budget)`, 0 when budget and total are 0 |

## Commands

```sh
blood pkg lock
blood check
blood lint
blood test
blood test --engine native
blood build blood_drive.main -o app
printf '%s\n' '2 3 4 9' | ./app | grep -x accept
./app < examples/valid.json
python3 tests/integration.py
python3 tests/host_integration.py
python3 evals/run.py
blood bench
```

## Desktop

```sh
cd desktop
blood pkg lock
blood check
blood lint
blood test
blood build drive_desktop.main -o desktop-app
./desktop-app
```

The desktop kernel mirrors the CLI domain (`desktop/kernel.blood`, checked in CI
against the root `workflow.blood`), and the app adds a header, description,
editable input, Analyze / Load sample / Clear buttons and a summary panel with
total bytes, unique files, duplicates, budget percentage, remaining budget and
a status line.

## Architecture

- `workflow.blood` — domain structs (`File`, `Request`, `Pair`, `Response`) and
  `plan`, `process_json`, benchmarks.
- `engine.blood` — `scan_admission(processed, queued, next, limit)` built on
  `bloodworks.fits`.
- `inventory.blood` — bounded read-only directory inventory.
- `main.blood` — CLI entry: stdin JSON, `inventory <dir>` mode, exit codes.
- `desktop/` — native UI app over a mirrored kernel.
- `evals/` — held-out scorer and binary runner.
- `tests/` — exact-JSON integration fixtures and host inventory checks.
- `docs/ARCHITECTURE.md` — design notes and invariants.

## Honest limitations

- Read-only admission planning only: no scanning, hashing, deletion or rename.
- Duplicate detection compares declared `(size, digest)` metadata; it does not
  re-hash file contents, and duplicate pairs are O(n^2) in matching entries.
- The pair cap (4096) rejects inventories with more duplicate pairs than the
  output limit rather than truncating them.
- The desktop is a single-window prototype with one multi-line text field; it
  is not a full file manager and has no live session/GPU testing claimed.
- Benchmarks cover in-memory planning and formatting, not I/O or rendering.

## Blood fleet

Part of the [BloodWorks](https://github.com/tarunag10/BloodWorks) Blood fleet — hub README, [catalog](https://github.com/tarunag10/BloodWorks/blob/main/catalog.json) and the generated [verification ledger](https://github.com/tarunag10/BloodWorks/blob/main/docs/FLEET_VERIFICATION.md).

<details>
<summary>All 30 Blood repositories</summary>

- [BloodWorks](https://github.com/tarunag10/BloodWorks) — hub: catalog, ledger, shared packages
- [Blood-AI-Switchboard](https://github.com/tarunag10/Blood-AI-Switchboard)
- [BloodAPI](https://github.com/tarunag10/BloodAPI)
- [BloodAgentOS](https://github.com/tarunag10/BloodAgentOS)
- [BloodBenchmark](https://github.com/tarunag10/BloodBenchmark)
- [BloodBrowser](https://github.com/tarunag10/BloodBrowser)
- [BloodBuild](https://github.com/tarunag10/BloodBuild)
- [BloodCache](https://github.com/tarunag10/BloodCache)
- [BloodCode](https://github.com/tarunag10/BloodCode)
- [BloodContextForge](https://github.com/tarunag10/BloodContextForge)
- [BloodContract](https://github.com/tarunag10/BloodContract)
- [BloodDB](https://github.com/tarunag10/BloodDB)
- [BloodDeploy](https://github.com/tarunag10/BloodDeploy)
- [BloodDocument](https://github.com/tarunag10/BloodDocument)
- [BloodDrive](https://github.com/tarunag10/BloodDrive)
- [BloodEvidence](https://github.com/tarunag10/BloodEvidence)
- [BloodFlow](https://github.com/tarunag10/BloodFlow)
- [BloodGit](https://github.com/tarunag10/BloodGit)
- [BloodInference](https://github.com/tarunag10/BloodInference)
- [BloodLegalLint](https://github.com/tarunag10/BloodLegalLint)
- [BloodObserve](https://github.com/tarunag10/BloodObserve)
- [BloodQueue](https://github.com/tarunag10/BloodQueue)
- [BloodReason](https://github.com/tarunag10/BloodReason)
- [BloodRegulatory](https://github.com/tarunag10/BloodRegulatory)
- [BloodResearch](https://github.com/tarunag10/BloodResearch)
- [BloodStudio](https://github.com/tarunag10/BloodStudio)
- [BloodTerminal](https://github.com/tarunag10/BloodTerminal)
- [BloodTest](https://github.com/tarunag10/BloodTest)
- [BloodTransaction](https://github.com/tarunag10/BloodTransaction)
- [BloodVector](https://github.com/tarunag10/BloodVector)

</details>
