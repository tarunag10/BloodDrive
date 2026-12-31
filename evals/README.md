# BloodDrive evals

Held-out evaluation harness for the BloodDrive admission kernel. Cases are
scored by comparing the full `Response` produced by `process_json` against the
expected response, field by field (`ok`, `error`, `total`, `duplicates`,
`duplicate_pairs`, `unique_files`, `unique_bytes`, `remaining_budget`,
`budget_used_pct`, `over_budget`).

## Layout

- `cases.json` — held-out cases: `{"id", "input", "expected"}` where `input`
  is the request JSON *as a string* and `expected` is the full response object.
- `eval.blood` — scorer helpers, `eval_main()` and the `blood_drive.eval_app`
  binary entry point. `eval_main` prints a JSON report
  `{total, passed, failed, pass_rate_bps, failed_ids}` and exits 0 only when
  `pass_rate_bps >= 9000`.
- `eval_tests.blood` — unit tests for the scorer helpers.
- `run.py` — builds `evals/eval_app` via `blood build blood_drive.eval_app.main`
  and runs it on `cases.json` (or a path passed as the first argument).

## Run

```sh
python3 evals/run.py
blood test -k "score bps"
```

Exit code is 0 only when at least 90% of cases pass exact response equality.
