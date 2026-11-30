# Lean audit

Target toolchain: Lean 4.19.0 with mathlib v4.19.0. Both are pinned in the project files. In an environment with Elan installed and access to the public mathlib repository, run from this directory

```sh
lake update
lake exe cache get
lake env lean Audit.lean
```

The expected declarations are `FlowAudit.rectangle`, `moment_certificate`, `quadratic_residual`, `degree_two_extremizer`, `fair_of_centered` and `six_pulse_moments` in namespace `FlowAudit`. They cover the exact rectangular shear, the finite signed-weight certificate used in the displacement proof, the normalized degree-two bound and extremizer, endpoint probabilities at maximum variance, and the cubic moment identities.

Status: source supplied, not kernel-checked in the authoring environment. No Lean or Lake executable or cached Lean toolchain was available. The file contains no proof placeholders. Continuous control, process convergence and the all-degree stability theorem are proved analytically in the papers and are outside this formal audit.
