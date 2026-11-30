# audit/ — provenance of the recorded run

`verification.txt` is the **only** file here, and it is a hand-assembled summary of one
recorded session: command lines, their output, and a few prose lines. It is not machine
output. Raw logs live next to the tools that produced them.

| File | Where | Produced by |
|---|---|---|
| `verification.txt` | here | written by hand from the outputs below |
| `../lean/verification.log` | `lean/` | `lake build Audit` and `lake env lean Audit.lean`, with the toolchain banner pasted on top |
| `../data/*.csv` | `data/` | `python3 scripts/experiments.py` |
| `../figures/experiments.{png,pdf}` | `figures/` | same script |

## Environment of the recorded run

- Lean 4.19.0, commit `6caaee842e94`; Mathlib v4.19.0, commit `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, SymPy 1.14.0.
- XeLaTeX from TeX Live 2025.

## Reproducing

```sh
python3 scripts/bch.py          # writes data/bch.csv, then checks all 126 word slots
python3 scripts/review_checks.py
python3 -m pip install -r requirements.txt
python3 scripts/experiments.py  # rewrites data/*.csv and figures/*

cd lean
lake exe cache get
lake build Audit
lake env lean Audit.lean
```

## Known limits

- **No timestamp and no per-command version echo** in `verification.txt`; the versions
  above come from the session and from the banner in `../lean/verification.log`.
- The Lean block in `verification.txt` repeats what `../lean/verification.log` already
  contains; if they ever disagree, the log in `lean/` is the raw one.
- Numerical results (20,000 paths per step, seed 314159) are evidence, not proof.
