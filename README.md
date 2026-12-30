# BloodDrive

**Experimental v0.2 JSON CLI; not a finished desktop application.** Read-only indexing admission kernel that bounds cumulative data queued for scanning. No disk deletion or rename commands.

Consumes BloodWorks 0.1.1 at immutable revision `1530f09bf38057655e7bdf5b6d4a698cc35c6191`. [BloodWorks](https://github.com/tarunag10/BloodWorks).

## Run native CLI

Requires Blood 0.0.26, Clang 16+ and Git. Run `blood pkg lock`, `blood pkg fetch`, `blood check`, `blood lint`, `blood test --engine native`, `blood build blood_drive.main -o app`, then `printf '2 3 4 9\n' | ./app`. The legacy command accepts four unsigned decimal fields separated by spaces. The v0.2 command accepts a JSON object on stdin, returning a structured JSON result. Malformed input exits 2. Domain rejection returns an object with ok=false. This command is a small deterministic kernel interface, not a GUI.

## Structured workflow

Read-only supplied inventory analysis. Counts bytes within budget and reports candidate duplicate file pairs based on caller-supplied digest and size. These are candidates only, not verified file equality.

```sh
./app < tests/example.json
```

Input and expected response examples are in `tests/cases.json`. The CLI is read-only and does not execute external applications. The maximum input size is 1 MiB. Verify the full JSON output and malformed input handling with `python3 tests/integration.py` after building.

## Contract

`scan_admission(processed: u64, queued: u64, next: u64, limit: u64) -> bool`

## Benchmarks

Run `blood bench` on the same pinned toolchain and hardware for repeated results. No measured results have been claimed before CI verification.

## Remaining work

Filesystem walking, incremental index, duplicate detection, hash verification, previews, search and guarded file operations.

The compiler is pre-alpha. Use reviewed mature external components for security-sensitive networking, credentials and native sandboxing.

## Real directory metadata inventory (v0.3)

`./app inventory /path/to/directory` traverses a caller-selected directory without reading file contents, reports relative paths and sizes, and skips symbolic links and special files at the observed metadata check. It has explicit directory/file caps and stops on errors. This is not a hardened filesystem sandbox: concurrent directory movement or substitution is outside the trust model. No deletion, write or digest calculation is performed.
