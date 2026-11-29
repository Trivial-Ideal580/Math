# Cyclic separation energies

Research manuscript and partial Lean 4 proposition audit for
\[
C_{N,s}(p)=\min_{|u_{i+s}-u_i|\ge1}\sum_i |u_{i+1}-u_i|^p.
\]

## Papers

- [English PDF](paper/cyclic-separation-en.pdf) and [English LaTeX](paper/cyclic-separation-en.tex).
- [Chinese PDF](paper/cyclic-separation-zh.pdf) and [Chinese LaTeX](paper/cyclic-separation-zh.tex).

Both versions contain the same 30 numbered results and preserve their labels and ordering. The English version includes proofs, references, the phase figure, and the executable interval-certificate appendix. Chinese punctuation is half-width and arithmetic fractions use LaTeX fraction notation.

## Verification scope

Lean checks a selected set of local algebraic lemmas, symmetries, a four-vertex quadratic antipodal minimum, and the integer comparison step in the size threshold. Four broader claims are registered as proposition definitions.

**The full manuscript is not formalized in Lean.** A successful build does not verify the general antipodal theorem, randomized rounding, the scalar phase reduction, the interval certificate's analytic reduction, any Gamma-convergence theorem, or the complexity theorems. See [coverage](audit/coverage.md) and [validation](audit/validation.md).

The Python interval certificate uses exact rational arithmetic and outward-rounded decimal elementary functions. It is a verification layer separate from Lean. Small-instance numerical optimization is exploratory validation.

## Build the papers

Install XeLaTeX, the usual AMS packages, fontspec, PGFPlots, Latin Modern Roman, and Noto Serif CJK SC. From the repository root:

~~~sh
make papers
~~~

The PDFs are included for immediate reading.

## Build the Lean audit

The project pins Lean 4.19.0 and Mathlib v4.19.0, with exact transitive revisions in the Lake manifest. Install Lean through [the official guide](https://lean-lang.org/install/manual/), then run:

~~~sh
cd lean
lake exe cache get Mathlib/Tactic/Linarith.lean Mathlib/Tactic/NormNum.lean Mathlib/Tactic/Ring.lean Mathlib/Tactic/Positivity.lean Mathlib/Data/Real/Basic.lean Mathlib/Analysis/SpecialFunctions/Pow/Real.lean
lake build
~~~

LocalAudit.lean contains proved theorems. Claims.lean contains unproved proposition definitions. AxiomAudit.lean prints dependencies for every proved theorem in this package. The package introduces no custom axioms or proof placeholders.

The workflow runs the Lean build and the standard-library Python certificate on pushes and pull requests. A local build has been run. A GitHub-hosted workflow run requires uploading the repository.

## Reproduce the computations

~~~sh
python3 scripts/threshold_certificate.py
python3 scripts/check_sources.py
python3 -m pip install -r requirements-numerics.txt
python3 scripts/verify_small.py
~~~

The numerical script checks every step for 2 <= N <= 6 at selected exponents. Its real optimization uses SLSQP and separately checks the quadratic active-set formula on these instances. The threshold certificate needs only the Python standard library.

## Upload to GitHub

Extract the ZIP and upload the contents of cyclic-separation-github to an empty repository. Include .github/, lean/lake-manifest.json, all source files, and the PDFs. Generated TeX intermediates and the Lean cache are excluded.

No author identity or license grant has been assigned in this package.

