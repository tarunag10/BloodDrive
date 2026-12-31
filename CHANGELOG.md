# Changelog

## 1.0.0 — 2026-12-31

- Domain completion: `Response` now carries `duplicates` (pair count),
  `duplicate_pairs`, `unique_files`, `unique_bytes`, `remaining_budget`,
  `budget_used_pct` and `over_budget` alongside `ok`, `error` and `total`.
- Validation: up to 4096 files, non-blank unique paths, hex digests of length
  16/32/64, overflow-safe byte totals via `bloodworks.fits`.
- Duplicate pairs are emitted in input order; budget rejections keep the exact
  `byte budget` error string and set `over_budget`.
- Expanded test suite (20 workflow tests, 8 desktop tests) and 11 integration
  fixtures with exact JSON equality.
- Desktop app: header, description, editable input, Analyze / Load sample /
  Clear actions, and a summary panel; desktop kernel mirrored in
  `desktop/kernel.blood`.
- Added held-out evaluation harness (`evals/`) with 16 cases, scorer unit tests
  and a JSON report threshold of 9000 bps.
- Added `bench_plan` benchmark alongside `bench_workflow` and `bench_kernel`.
- Documentation: README, architecture notes, contributing guide, examples,
  MIT license.

## 0.3.0

- Initial native Blood JSON CLI prototype with read-only inventory mode.
- Native Blood desktop prototype backed by a mirrored workflow kernel.
