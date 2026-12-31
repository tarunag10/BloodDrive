# Contributing to BloodDrive

Thanks for helping improve BloodDrive. The project is a native Blood package
(toolchain 0.0.28) with a JSON CLI, a desktop app and a held-out eval harness.

## Ground rules

- Keep the kernel read-only. No feature may delete, rename or move user files.
- Keep existing JSON fields and exact error strings stable; add fields rather
  than changing the meaning of `ok`, `error`, `total` or `duplicates`.
- Preserve overflow safety: cumulative sums must go through
  `scan_admission` / `bloodworks.fits`, never bare wrapping arithmetic.
- Keep the desktop kernel (`desktop/kernel.blood`) in sync with the root
  `workflow.blood`; CI compares the two.
- Do not weaken validation to make a case pass; add or update fixtures with a
  documented rule instead.

## Local checks

```sh
blood pkg lock && blood check && blood lint && blood test
blood test --engine native
blood build blood_drive.main -o app
python3 tests/integration.py && python3 tests/host_integration.py
python3 evals/run.py
blood bench
cd desktop && blood check && blood lint && blood test && blood bench
```

`blood lint` must report 0 findings and every test must pass before a pull
request is opened.

## Changing behavior

1. Update `workflow.blood` (and `desktop/kernel.blood` when domain behavior
   changes).
2. Add or adjust tests in `workflow_tests.blood` and `desktop/desktop_tests.blood`.
3. Update `tests/cases.json` (exact JSON output) and `evals/cases.json`
   (held-out expected `Response` objects) plus `CHANGELOG.md`.
4. Run all checks above and include the results in the pull request.

## Style

- `//` comments only, one statement per line, no trailing semicolons.
- Prefer small `priv fn` helpers over duplicated logic.
- Keep error strings short, lowercase and exact.
