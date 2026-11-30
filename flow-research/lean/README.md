# Lean audit

Target toolchain: Lean 4.19.0 with mathlib v4.19.0. Both are pinned in the project files. In an environment with Elan installed and access to the public mathlib repository, run from this directory

```sh
lake exe cache get Mathlib/Algebra/BigOperators/Ring/Finset.lean Mathlib/Data/Real/Basic.lean Mathlib/Algebra/Order/BigOperators/Group/Finset.lean Mathlib/Tactic/Linarith.lean Mathlib/Tactic/NormNum.lean Mathlib/Tactic/Ring.lean
lake build Audit
lake env lean Audit.lean
```

The expected declarations are `FlowAudit.rectangle`, `moment_certificate`, `quadratic_residual`, `degree_two_extremizer`, `fair_of_centered` and `six_pulse_moments` in namespace `FlowAudit`. They cover the exact rectangular shear, the finite signed-weight certificate used in the displacement proof, the normalized degree-two bound and extremizer, endpoint probabilities at maximum variance, and the cubic moment identities.

**Verified with Lean 4.19.0 and mathlib v4.19.0.** Both lake build Audit and lake env lean Audit.lean exited successfully with warnings treated as errors. All six declarations depend only on propext, Classical.choice and Quot.sound, as reported by #print axioms. The checked dependency revisions are pinned in lake-manifest.json. Continuous control, process convergence and the all-degree stability theorem are proved analytically in the papers and are outside the six formal certificates.
