# Cyclic separation energies

[![Verify](https://github.com/Trivial-Ideal580/Math/actions/workflows/verify.yml/badge.svg)](https://github.com/Trivial-Ideal580/Math/actions/workflows/verify.yml)

Research manuscript and partial Lean 4 proposition audit for
\[
C_{N,s}(p)=\min_{|u_{i+s}-u_i|\ge1}\sum_i |u_{i+1}-u_i|^p,
\]
where \(u:\mathbb Z/N\mathbb Z\to\mathbb R\), \(1\le s\le N/2\), and \(p>0\).

## What this project does

The object is a discrete variational problem on a finite cycle. A real label
\(u_i\) is assigned to every vertex; adjacent labels are penalized by
\(|u_{i+1}-u_i|^p\), while vertices at distance \(s\) are required to differ by
at least \(1\). The constraint is nonlocal and directed, the labels may repeat,
and the separation is imposed on one edge family while variation is measured on
another. This places the problem between circular coloring and antibandwidth on
one side and discrete interface models on the other.

The manuscript asks four questions.

1. What is the exact minimum \(C_{N,s}(p)\), and what are all minimizers, for
   every \(N\), every nonzero step \(s\), and every exponent \(p>0\)?
2. How do the answers change with \(p\)? Concave and linear exponents penalize
   many small jumps, while convex exponents spread the variation; the change
   can be a genuine phase transition.
3. What continuum problem is obtained as \(N\to\infty\) along rational ratios
   \(s/N\to\alpha\)? The answer depends on the exponent and on arithmetic
   alignment.
4. How hard is the finite problem? Can the minimum be computed in polynomial
   time, and with what arithmetic model?

The methods combine difference identities that compare step-\(s\) gaps with
adjacent increments, sign chambers and KKT systems for convex exponents,
randomized rounding for concave exponents, a scalar strictly convex reduction in
the three-sector case \(N=3m,\ s=m\), \(\Gamma\)-convergence with cell and chain
problems, and block dynamic programming.

## Main results

- **Antipodal case (Theorem 2.1).** If \(N=2s\), then \(C_{N,s}(p)=2\) for every
  \(p>0\). All minimizers are two constant blocks of length \(s\) whose values
  differ by \(1\).
- **Uniform bounds and large steps (Theorems 2.2, Corollary 2.3).** The
  antipodal value is a lower bound, with an explicit gap away from the antipodal
  step. If \(N/3\le s<N/2\), then \(C_{N,s}(p)=2+2^p\) for \(0<p\le1\), and
  \(C_{N,s}(p)=N/s+O_p(1)\) for \(0<p\le1\), \(N/s^p+O_p(1)\) for \(p>1\).
- **Concave exponents (Theorem 3.1).** For \(0<p\le1\), common randomized
  rounding of any admissible vector is admissible and does not increase the
  energy. Hence
  \(C_{N,s}(p)=\min_{z\in\mathcal Z}\sum_j c_j(z)j^p\) over integral
  configurations with consecutive occupied levels. For \(p<1\) all normalized
  minimizers are integral; for \(p=1\) the minimizing set is the union of the
  convex hulls of the sign chambers of integral minimizers.
- **Convex exponents (Theorem 3.2).** For \(p>1\), every sign chamber and every
  independent set of active constraints determines a unique candidate through a
  finite KKT system, and the least candidate energy is \(C_{N,s}(p)\). Each
  chamber contains at most one normalized minimizer. For \(p=2\) the energy is
  \(\mathbf 1^\top G_I^{-1}\mathbf 1\), so the minimum and every minimizing
  coordinate are rational.
- **Three-sector phase transition (Theorems 5.1, 5.3, Corollaries 5.2, 5.4).**
  For \(N=3m,\ s=m,\ p>1\),
  \(C_{3m,m}(p)=\min\{4,B_m(p)\}\), where \(B_m\) is a strictly convex scalar
  problem. The one-change phase \(S_m=\{p>1:B_m(p)<4\}\) is nonempty exactly
  when \(m\ge39555\), and then it is a single open interval with exactly two
  boundary exponents. The limiting critical exponent is
  \(p_*\approx1.28326222\), and the certificate locates the switch at
  \(39553.2944<M(h_0)<39553.2955\).
- **Continuum limits (Theorems 6.1, 6.2).** For \(p=1\) the scaled energies
  \(\Gamma\)-converge to total variation; for \(0<p<1\) to the atomic jump
  energy \(\sum_t|u(t+)-u(t-)|^p\); for \(p>1\) to a directed interface energy
  whose edge weights are transition costs between chamber labels, with
  \(C_{qm,am}(p)\downarrow D\) and error \(O(m^{1-p})\). Exact replication
  \(C_{qm,am}(p)=C_{q,a}(p)\) holds for \(0<p\le1\).
- **Nonaligned and defect regimes (Section 7).** One-sided rational and
  irrational limits, the local-concavity transition, fixed-defect interface
  energies, an exact unit-defect branch, and an escape criterion for arbitrary
  grid sequences complement the aligned picture.
- **Algorithms (Theorems 8.1, 8.3, 8.4).** For \(0<p\le1\), block dynamic
  programming finds the minimum and a minimizer in \(N^{O(1)}\) real
  operations with the weights \(j^p\) supplied, uniformly in \(p\) and \(s\);
  for \(p=1\) the bit complexity is polynomial. For \(p>1\) every minimizer has
  at most \(K_p\) direction changes, so \(O_p(N^{K_p})\) convex problems
  suffice, and \(p=2\) has polynomial bit complexity.

The English and Chinese versions contain the same 30 numbered results
(15 theorems, 7 propositions, 8 corollaries) with matching labels and ordering,
and are 25 pages each. The English version includes the proofs, the references,
the phase figure, and the executable interval-certificate appendix.

## Verification scope

Lean checks a selected set of local algebraic lemmas, symmetries, a four-vertex
quadratic antipodal minimum, and the integer comparison step in the size
threshold. Four broader claims are registered as proposition definitions.

**The full manuscript is not formalized in Lean.** A successful build does not
verify the general antipodal theorem, randomized rounding, the scalar phase
reduction, the interval certificate's analytic reduction, any Gamma-convergence
theorem, or the complexity theorems. See [coverage](audit/coverage.md) and
[validation](audit/validation.md).

The Python interval certificate uses exact rational arithmetic and
outward-rounded decimal elementary functions. It is a verification layer
separate from Lean. Small-instance numerical optimization is exploratory
validation.

## Repository contents

| Path | Contents |
|---|---|
| `paper/` | English and Chinese PDFs and LaTeX sources |
| `lean/` | Lean 4.19.0 project: `LocalAudit.lean`, `Claims.lean`, `AxiomAudit.lean` |
| `scripts/` | Interval certificate, source checks, small-instance checks |
| `audit/` | Coverage table, validation report, build and certificate logs |
| `SHA256SUMS` | SHA-256 of every file in this directory |

This directory is the `cyclic-separation` project of the
[Math repository](https://github.com/Trivial-Ideal580/Math). GitHub Actions
workflows must live at the repository root, so the workflow that verifies this
project is `../.github/workflows/verify.yml`; it runs the certificate and the
Lean build with this directory as the working directory.

## Build the papers

Install XeLaTeX, the usual AMS packages, fontspec, PGFPlots, Latin Modern Roman,
and Noto Serif CJK SC. From this directory:

~~~sh
make papers
~~~

The PDFs are included for immediate reading.

## Build the Lean audit

The project pins Lean 4.19.0 and Mathlib v4.19.0, with exact transitive
revisions in the Lake manifest. Install Lean through
[the official guide](https://lean-lang.org/install/manual/), then run:

~~~sh
cd lean
lake exe cache get Mathlib/Tactic/Linarith.lean Mathlib/Tactic/NormNum.lean Mathlib/Tactic/Ring.lean Mathlib/Tactic/Positivity.lean Mathlib/Data/Real/Basic.lean Mathlib/Analysis/SpecialFunctions/Pow/Real.lean
lake build
~~~

`LocalAudit.lean` contains proved theorems. `Claims.lean` contains unproved
proposition definitions. `AxiomAudit.lean` prints dependencies for every proved
theorem in this package. The package introduces no custom axioms or proof
placeholders.

## Reproduce the computations

~~~sh
python3 scripts/threshold_certificate.py
python3 scripts/check_sources.py
python3 -m pip install -r requirements-numerics.txt
python3 scripts/verify_small.py
~~~

The numerical script checks every step for \(2\le N\le6\) at selected
exponents. Its real optimization uses SLSQP and separately checks the quadratic
active-set formula on these instances. The threshold certificate needs only the
Python standard library. On Windows, set `PYTHONUTF8=1` before running the
source checks so that the UTF-8 LaTeX sources are read correctly.

Verify the package contents from this directory with:

~~~sh
sha256sum -c SHA256SUMS
~~~

## Notes

The certificate verifies the explicitly encoded interval expressions; the
derivation identifying them with the analytic derivatives is the manuscript's.
The small-instance checks are numerical evidence, not proofs. No author
identity or license grant has been assigned in this package.
