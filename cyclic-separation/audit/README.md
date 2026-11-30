# audit/ — provenance of the recorded run

Everything in this directory comes from **one recorded session**, not from CI. CI re-runs
the same checks on every push (`.github/workflows/verify.yml`), so the authority for
"does the current tree still pass" is the Actions tab. These files are a snapshot kept
for readers who want to see the raw output without building anything.

## Files

| File | Produced by | Format |
|---|---|---|
| `lean-build.log` | `lake build` in `../lean` | raw stdout, 34 lines |
| `lean-axioms.log` | **derived by hand** from `lean-build.log` lines 12–32 | the same 21 output lines with the `info: <path>:<line>: ` prefix removed |
| `threshold-certificate.log` | `python3 ../scripts/threshold_certificate.py` | raw stdout, one line: `verified` |
| `source-checks.log` | `python3 ../scripts/check_sources.py` | raw stdout, one line |
| `small-instance-checks.log` | `python3 ../scripts/verify_small.py` | raw stdout |
| `coverage.md`, `coverage.json` | written by hand | per-result audit table; `coverage.json` holds the same 30 rows and is read by `check_sources.py` |
| `validation.md` | written by hand | narrative report |

`lean-axioms.log` is the only file that is a manual transformation of another file.
It is kept because 21 lines read better than 21 prefixed lines; treat `lean-build.log`
as the raw record.

## Environment of the recorded run

- Lean 4.19.0, commit `6caaee842e94`; Mathlib v4.19.0, commit `c44e0c8ee63ca166450922a373c7409c5d26b00b`
  (pinned in `../lean/lake-manifest.json`).
- Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0.
- XeLaTeX from TeX Live 2025 (for `validation.md`).

## Reproducing

```sh
# certificates and source checks (standard library only)
python3 scripts/threshold_certificate.py
python3 scripts/check_sources.py

# small-instance numerics
python3 -m pip install -r requirements-numerics.txt
python3 scripts/verify_small.py

# Lean build and axiom dependencies (needs Elan + network for Mathlib)
cd lean
lake exe cache get
lake build
lake env lean CyclicSeparation/AxiomAudit.lean
```

The last command prints one line per declaration; CI asserts that every bracket list
contains only `propext`, `Classical.choice` and `Quot.sound`.

## Known limits

- **No timestamps and no tool-version lines inside the logs.** The versions above are
  recorded from the session in `validation.md`, not embedded in the files.
- `lean-build.log` starts with `Replayed` entries: it is an incremental build, not a
  from-scratch build. A cold build prints the same `info:` lines but many more.
- `small-instance-checks.log` is numerical evidence, not a proof.
