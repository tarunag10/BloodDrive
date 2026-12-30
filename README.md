# BloodDrive

**Experimental first milestone, not a full application.** Read-only indexing admission kernel that bounds cumulative data queued for scanning. No disk deletion or rename commands.

Consumes BloodWorks 0.1.0 at immutable revision `c54e35dff4fce5a82612c8de5bee765a5ba695be`. [BloodWorks](https://github.com/tarunag10/BloodWorks).

## Run native CLI

Requires Blood 0.0.26, Clang 16+ and Git. Run `blood pkg lock`, `blood pkg fetch`, `blood check`, `blood lint`, `blood test --engine native`, `blood build blood_drive.main -o app`, then `printf '2 3 4 9\n' | ./app`. Input is exactly four unsigned decimal fields separated by spaces; output is accept or reject, invalid input exits 2. This command is a small deterministic kernel interface, not a GUI.

## Contract

`scan_admission(processed: u64, queued: u64, next: u64, limit: u64) -> bool`

## Benchmarks

Run `blood bench` on the same pinned toolchain and hardware for repeated results. No measured results have been claimed before CI verification.

## Remaining work

Filesystem walking, incremental index, duplicate detection, hash verification, previews, search and guarded file operations.

The compiler is pre-alpha. Use reviewed mature external components for security-sensitive networking, credentials and native sandboxing.
