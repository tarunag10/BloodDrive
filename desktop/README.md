# BloodDrive native desktop app

Status: **complete v1.0.0**. Single-window Blood UI app over the same
read-only admission kernel as the CLI.

## Layout

- `main.blood` — `State`, `Msg` (`Edit`, `Analyze`, `Clear`, `LoadSample`),
  `draw`, `on`, `main`, `bench_desktop_action`.
- `kernel.blood` — mirror of the root domain (`File`, `Request`, `Pair`,
  `Response`, `plan`, `process_json`, validators).
- `engine.blood` — mirror of `scan_admission`.
- `desktop_tests.blood` — initial state, edit, Analyze happy path, malformed
  input, budget/invalid errors, Clear, Load sample.

## UI

Header (`BloodDrive`), one-line description, editable inventory JSON field,
buttons **Analyze**, **Load sample**, **Clear**, and a summary panel showing
total bytes, unique files, duplicates, budget used percent, remaining budget
and a status line (`Ready`, `OK | ...`, or the exact error string).

The app keeps the same limits as the CLI: 4096 files, hex digests of length
16/32/64, non-blank unique paths and overflow-safe cumulative bytes. Malformed
JSON reports `Invalid JSON`; over-budget requests report `byte budget`.

## Verify

```sh
cd desktop
blood pkg lock
blood check
blood lint
blood test
blood test --engine native
blood build drive_desktop.main -o desktop-app
blood bench
./desktop-app
```

CI (`.github/workflows/desktop.yml`) also asserts that `kernel.blood` and
`engine.blood` match the root kernel prefix.

## Honest limitations

This is a prototype, not a finished product: no live GPU/session testing or
installer is claimed. The action benchmark measures only the in-memory
processing and status formatting path, not rendering latency.

Native UI host dependencies: https://github.com/anomalyco/blood/tree/v0.0.28/pkg/ui.
