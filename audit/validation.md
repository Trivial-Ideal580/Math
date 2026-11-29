# Validation report

## Scope

This package contains a full English rendering of the current Chinese manuscript, with the same 15 theorems, 7 propositions, 8 corollaries, 30 proofs, and matching labels. Both PDFs have 25 pages. The English figure uses the same numeric coordinates and the executable certificate appendix is identical to the separate Python script.

Translation structure and compiled typography have been checked. This package does not establish publication priority or replace independent review of the mathematical arguments.

## Lean

- Lean 4.19.0, commit 6caaee842e94.
- Mathlib v4.19.0, commit c44e0c8ee63ca166450922a373c7409c5d26b00b.
- The exact Lake dependency manifest is included.
- LocalAudit.lean contains 21 proved theorems.
- Claims.lean defines 4 unproved paper-level proposition specifications.
- AxiomAudit.lean prints dependencies for all 21 proved theorems.
- The local Lake project build completed successfully.
- Every printed dependency is in the set propext, Classical.choice, Quot.sound.
- The package source has no proof placeholders, custom axioms, or native_decide calls.

The checked material includes target-translation symmetry, nonnegativity, the difference identity behind sign changes, sharp local quadratic bounds, the four-vertex quadratic antipodal case, and the integer comparison following an assumed numerical threshold enclosure. The real threshold enclosure itself is checked in Python. Its analytic reduction, all global minimizer classifications, all Gamma-limit theorems and complexity results remain paper proofs.

The Lean build performs type checking of the proposition specifications but supplies no proof of those propositions. See coverage.md and coverage.json for all 30 paper results.

Build and axiom output are in lean-build.log and lean-axioms.log.

## Executable calculations

The standard-library threshold certificate completed with output "verified". It checks 522 interval boxes for the derivative sign, two implicit root brackets, the signs bracketing the scalar minimum, and the enclosure yielding the integer threshold. Rational arithmetic is exact. Elementary functions rely on Python Decimal's correctly rounded logarithm and exponential with outward enlargement.

The certificate verifies the explicitly encoded interval expressions. Identifying those expressions with the relevant analytic derivatives uses the manuscript's derivation.

The small-instance script completed on all admissible steps for 2 <= N <= 6, including selected exponents below and above 1. It compares integer enumeration, numerical constrained optimization, and the quadratic active-set formula. The floating-point checks provide numerical validation, not formal proofs.

Recorded runtime versions are Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0. Logs are included.

## Documents and repository

XeLaTeX compilation of the English paper completed without missing-reference, missing-character, or overfull-box diagnostics on the final pass. PDF pages were inspected as a contact sheet. Source checks compare theorem ordering, labels, reference resolution, absence of untranslated Chinese in the English source, and identity of both certificate appendices with the script.

The archive contains source files, PDFs, Lean configuration, audit records, scripts, and GitHub Actions configuration. It excludes local toolchains, Mathlib downloads, .lake build trees, editor caches, and TeX intermediates.

GitHub-hosted CI has not run in this session because no GitHub repository has been created or pushed. The included workflow uses the official leanprover/lean-action configuration. No author identity or license grant was assigned.

