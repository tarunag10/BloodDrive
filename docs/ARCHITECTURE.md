# BloodDrive architecture

BloodDrive is a native Blood 0.0.28 package with one domain kernel and three
front ends: the JSON CLI, the desktop app, and the eval harness.

## Modules

| File | Namespace | Responsibility |
| --- | --- | --- |
| `workflow.blood` | `blood_drive` | Domain structs, `plan`, `process_json`, benchmarks |
| `engine.blood` | `blood_drive` | `scan_admission` overflow-safe admission check |
| `inventory.blood` | `blood_drive` | Bounded read-only directory inventory |
| `main.blood` | `blood_drive` | CLI: stdin JSON, `inventory <dir>`, exit codes |
| `workflow_tests.blood` | `blood_drive` | Domain unit tests |
| `desktop/kernel.blood` | `drive_desktop` | Mirror of the domain kernel |
| `desktop/engine.blood` | `drive_desktop` | Mirror of `scan_admission` |
| `desktop/main.blood` | `drive_desktop` | UI state, draw, message handler, benchmark |
| `desktop/desktop_tests.blood` | `drive_desktop` | Desktop interaction tests |
| `evals/eval.blood` | `blood_drive` / `blood_drive.eval_app` | Scorer, report, eval binary |
| `evals/eval_tests.blood` | `blood_drive` | Scorer helper tests |

## Data flow

```text
stdin JSON (or desktop input)
  -> std.json.decode<Request>
  -> plan(Request)
       -> per file: validate path + digest
       -> scan_admission(total, 0, size, budget)   // bloodworks.fits
       -> total += size
       -> compare against earlier files: duplicate path / duplicate pair
       -> unique counters for the first occurrence of each (size, digest)
  -> Response
  -> std.json.encode -> stdout (or desktop summary state)
```

## Invariants

1. **Read-only.** No module opens a file for writing; the only filesystem read
   is `inventory` listing directory entries and reading metadata.
2. **Overflow safety.** Every cumulative sum goes through `bloodworks.fits`
   before adding. `used_pct` avoids `total * 100` overflow by repeated
   subtraction on the remainder (100 iterations, accumulator always `< budget`).
3. **Determinism.** Duplicate pairs are emitted in input order: for each file
   `i`, every earlier `j < i` with equal `(size, digest)` yields `(j, i)`.
4. **Exact response shape.** Success and failure responses always contain the
   same ten fields; failures zero the metrics so JSON equality is unambiguous.
5. **Validation before admission.** Path and digest checks run before the budget
   check, so malformed entries always report `invalid file`.
6. **Kernel mirror.** `desktop/kernel.blood` is byte-identical to the root
   `workflow.blood` prefix up to the benchmarks, with the namespace rewritten;
   `.github/workflows/desktop.yml` enforces this.

## Validation rules

- `files.len() <= 4096` else `inventory limit`.
- Path must be non-blank after `trim()`; a repeated path yields `duplicate path`.
- Digest must be 16, 32 or 64 hex characters; otherwise `invalid file`.
- Cumulative bytes must fit within `budget`; otherwise `byte budget` with
  `over_budget = true`.
- Duplicate pairs are capped at 4096; exceeding it yields `duplicate output limit`.

## Metrics

- `total`: summed bytes of all accepted files.
- `duplicates`: number of duplicate pairs; `duplicate_pairs`: the pairs.
- `unique_files` / `unique_bytes`: first file of each distinct `(size, digest)`.
- `remaining_budget`: `budget - total`.
- `budget_used_pct`: `floor(total * 100 / budget)`; 0 for an empty zero budget,
  100 when total equals or exceeds the budget.
- `over_budget`: true only on the `byte budget` rejection.

## Evaluation

`evals/eval_main()` reads `evals/cases.json`, runs `process_json` on each
`input` string, decodes the result and compares every field of `Response`.
It prints `{total, passed, failed, pass_rate_bps, failed_ids}` and exits 0 iff
`pass_rate_bps >= 9000`. `evals/run.py` builds `blood_drive.eval_app.main` and
asserts the threshold.

## Desktop UI

`State` holds the input text, status line and the cached summary numbers.
`draw` renders a header, a description, a multi-line field, three buttons
(`Analyze`, `Load sample`, `Clear`) and a summary panel. `on` handles
`.Edit`, `.Analyze`, `.Clear` and `.LoadSample`; `analyze()` shares the same
JSON kernel as the CLI and never panics on malformed input.
