# Noncommutativity of vector field flows

[![Verify](https://github.com/Trivial-Ideal580/Math/actions/workflows/verify.yml/badge.svg)](https://github.com/Trivial-Ideal580/Math/actions/workflows/verify.yml)

This project studies when and how the flows of two vector fields fail to commute. It contains Chinese and English manuscripts, an independent audit report, exact symbolic computations, numerical experiments, and Lean audit sources.

## What this project does

Interchanging two flows leaves a displacement, and that displacement has three different quantitative regimes:

1. **Fixed times:** compare the endpoints of $Q_tP_s$ and $P_sQ_t$ and bound the difference sharply in terms of two derivative bounds.
2. **Fixed total time:** cancel every lower-order displacement, spend the budget on a prescribed central direction, and minimize the number of axial pulses and the total time.
3. **Fixed macroscopic time:** determine what survives many random microloops: bias, variance, a central limit, and a diffusion limit.

The central model is the driftless control system on $\mathbb R^{k+2}$

$$
X=\partial_x,\qquad Y=\sum_{j=0}^{k}\frac{x^j}{j!}\partial_{z_j},\qquad
\dot q=uX+vY,\qquad q(0)=0,
$$

with budgets $H=\int|u|$ and $V=\int|v|$. Lower-order closure means $x(T)=z_0(T)=\cdots=z_{k-1}(T)=0$, leaving the central displacement $z_k(T)$. Merging the vertical control into a signed measure in the $x$ variable turns lower closure into vanishing lower moments and makes $z_k$ the top moment; optimal pulses become a moment problem at the Chebyshev nodes. The free cubic layer is classified by enclosure area and third moments; BCH coefficients are checked in a Lyndon basis; optimal-order conditions for shears are exactly Gaussian quadrature; random orderings are handled by conditional moments, martingales and a Markov limit.

## Main results

- **Sharp propagation factor (Theorem 3.1).** On a convex domain containing all intermediate trajectories, with derivative bounds $L_X,L_Y$ and bracket bound $M$,
  $\displaystyle D\le M E_{L_X}(|s|)E_{L_Y}(|t|),\qquad E_L(a)=\int_0^a e^{Lu}\thinspace du .$
  The coefficient is optimal for every pair of nonnegative derivative bounds; as $s,t\to0$ with $st\ne0$, $D/|st|\to\lVert[X,Y]\rVert_{C^0(K)}$. For locally $C^{1,1}$ fields the loop displacement satisfies $C(p)=p+stB(p)+O(|st|(|s|+|t|))$.
- **Optimal pulses and minimal time (Theorem 4.1).** Every lower-closed trajectory satisfies
  $\displaystyle |z_k(T)|\le\frac{VH^k}{k!\thinspace 2^{3k-1}},$
  with equality for every pair of positive budgets. Every nonzero pure central displacement needs at least $2(k+1)$ axial pulses, and extremal trajectories use exactly that many. Under $|u|+|v|\le1$ the minimal time to reach $|z_k|=d$ is
  $\displaystyle T_{\min}(d)=\left(\frac{k!\thinspace 2^{3k-1}(k+1)^{k+1}|d|}{k^k}\right)^{\frac{1}{k+1}} .$
- **Near-equality rigidity (Theorem 4.2).** For a measure of total variation at most $1$ whose moments below degree $k$ vanish, with deficit $\delta=1-\int T_k\thinspace d\nu$, the bounded-Lipschitz distance to the Chebyshev extremizer $\nu_{\ast}$ obeys
  $\displaystyle \lVert\nu-\nu_{\ast}\rVert_{\mathrm{BL}}\le \delta+\frac{\pi}{\sqrt 2\thinspace k}\left(1+\sum_{i=0}^k\lVert L_i'\rVert_\infty\right)\sqrt{\delta}.$
  For every fixed $k\ge2$ the exponent $1/2$ is optimal; for $k=1$ the bound is linear, $\lVert\nu-\nu_{\ast}\rVert_{\rm BL}\le\delta$.
- **BCH through degree six.** Two independent algorithms (a tensor logarithm and a differential recurrence) agree on all $126$ word coordinates in degrees one through six; Lyndon elimination leaves $23$ coordinates with zero residual. The table is in `data/bch.csv`.
- **Contact criterion for flow words (Theorem 6.1).** For fixed $q\ge2$ and a point $p$, the following are equivalent: every Lie monomial of lengths $2$ through $q$ vanishes at $p$; and, for every fixed flow word, its endpoint and that of the total $X$ time followed by the total $Y$ time have the same $q$-jet in the segment times at the origin. Testing a Lyndon basis at each degree suffices.
- **Free cubic layer (Theorem 6.2).** If the first two orders vanish and the cubic logarithm is $m[X,[X,Y]]+n[Y,[Y,X]]$ with $(m,n)\ne(0,0)$, the minimum number of stages is six when $mn\ne0$ and eight when $mn=0$.
- **Optimal order for shears (Theorem 6.3).** For $X=\partial_x$ and $Y=f(x)\partial_z$, with total horizontal time $h$ and vertical pulses $b_ih$ at relative levels $c_i$, the conditions for global order $p$ are $\sum b_ic_i^j=1/(j+1)$ for $0\le j \lt p$. The maximum order is $2m$, attained uniquely by Gaussian quadrature nodes and weights on $[0,1]$.
- **Variance and central limit for random orderings (Theorem 7.1).** For independent fair orderings the terminal vertical error satisfies
  $\displaystyle \mathbb E E_n=\frac{h^2}{12}\left(f'(T)-f'(0)\right)+O(h^3),\qquad \operatorname{Var}E_n=\frac{h^2}{4}\sum_{i=0}^{n-1}\left(f(x_{i+1})-f(x_i)\right)^2,$
  and $h^{-3/2}(E_n-\mathbb E E_n)\Rightarrow N\left(0,\frac14\int_0^T f'(x)^2\thinspace dx\right)$.
- **Markov limit for microloops (Theorem 7.2).** On the flat torus, with loops of common order, independent type selection and signs of conditional probability $\frac{1\pm ab_i}{2}$, the step chain at macroscopic scale $\Delta=a^2$ converges in law in $D([0,T],\mathbb T^d)$ to the continuous diffusion with generator
  $L=\sum_i p_i\left(b_iW_i+\frac12W_i^2\right)$, with terminal weak error $O(\varepsilon)$.
- **Budget for pure central diffusion (Corollary 7.3).** If each random loop closes the lower coordinates exactly with budgets at most $\varepsilon H,\varepsilon V$, the central process at time step $\varepsilon^{2(k+1)}$ converges to Brownian motion with variance rate $\mathbb E\xi^2$, and
  $\displaystyle \mathbb E\xi^2\le D_k^2,\qquad D_k=\frac{VH^k}{k!\thinspace 2^{3k-1}} .$
  For positive budgets equality holds exactly when $\mathbb P(\xi=\pm D_k)=\frac12$.
- **Worst near-equality constant (Theorem 9.1).** For every fixed $k\ge2$ there is a positive real algebraic number $\beta_k$ with $B_k(d)=\beta_k\sqrt d+o(\sqrt d)$. For $0\le d\le1$ at most $k+3$ atoms attain the supremum. Explicit values of $\beta_k$ remain open.

## Verification and evidence levels

The audit report classifies the material into four levels and deliberately keeps no unproved class D items:

- **A:** analytic proof, using explicitly cited standard theorems;
- **B:** finite exact computation certificate with rigorous bounds (rational or symbolic arithmetic);
- **C:** reproducible floating-point experiment;
- **E:** project boundary, listing questions outside the proved results.

Recorded results:

- Exact checks: all $126$ word coefficients matched by chain matrices; Chebyshev endpoint identities for $k=1,\ldots,14$; the $k=4$ interior-node deficit identity $2h^2$; the six-stage cubic law and the eight-stage pure word.
- Numerical experiments: $20{,}000$ paths per step size with seed $314159$; in the matrix example the Lie error over $h^2$ is about $0.5000003$ and the Strang error over $h^3$ about $0.1666667$.
- Manuscripts: Chinese $16$ pages, English $19$ pages, audit $5$ pages; $28$ matching Chinese and English labels are recorded.

**The Lean audit is kernel-checked.** `lean/Audit.lean` contains six declarations (`rectangle`, `moment_certificate`, `quadratic_residual`, `degree_two_extremizer`, `fair_of_centered`, `six_pulse_moments`) with no `sorry` or custom axioms. Under Lean 4.19.0 and mathlib v4.19.0, both `lake build Audit` and `lake env lean Audit.lean` completed successfully with warnings treated as errors, and all six declarations depend only on `propext`, `Classical.choice` and `Quot.sound`. The run is recorded in [`lean/verification.log`](lean/verification.log); exact dependency revisions are pinned in [`lean/lake-manifest.json`](lean/lake-manifest.json). Continuous control, process convergence and the all-degree stability theorem remain outside the six certificates. See [`lean/README.md`](lean/README.md).

The analytic results are proved in prose. The audit is a project self-review with independent recomputation, counterexamples and a literature check; it is **not external peer review** and makes no priority claim.

## Contents

| Path | Contents |
|---|---|
| `paper/flows-zh.tex` / `paper/flows-zh.pdf` | Chinese manuscript (16 pages): abstract, complete degree-six BCH table, figures, references |
| `paper/flows-en.tex` / `paper/flows-en.pdf` | English manuscript (19 pages), sharing labels and data with the Chinese version |
| `paper/flows-audit.tex` / `paper/flows-audit.pdf` | A–E classification, independent recomputation, counterexamples, literature check, limitations (5 pages) |
| `scripts/bch.py` | Two exact BCH constructions (tensor logarithm and differential recurrence) and Lyndon-basis conversion |
| `scripts/review_checks.py` | Independent chain-matrix word checks, Chebyshev and moment certificates, six/eight-stage identities |
| `scripts/experiments.py` | Random splitting, stability and matrix-error experiments; writes CSV and figures |
| `data/` | Rational BCH coefficients and numerical results |
| `figures/` | Experimental figure in PDF and PNG |
| `lean/` | Lean 4.19.0 audit source, mathlib pins and instructions |
| `lean/verification.log` | Recorded Lean build and axiom output |
| `audit/verification.txt` | Recorded execution results and environment |

## Reproduce

Python 3.12 and the pinned versions in `requirements.txt` are expected. From this directory:

```sh
python -m pip install -r requirements.txt
make checks          # exact checks: bch.py and review_checks.py
make experiments     # random splitting and matrix experiments; rewrites data/ and figures/
make pdf             # requires XeLaTeX and the listed fonts
```

`review_checks.py` needs SymPy; `make experiments` needs NumPy, SciPy and Matplotlib and uses `OPENBLAS_NUM_THREADS=1`. CSV files keep unrounded floating-point output, and the figure is regenerated by the script.

The manuscripts use XeLaTeX with fontspec, amsmath, amssymb, amsthm, booktabs, geometry, TikZ and hyperref, plus Noto Serif CJK SC and Latin Modern Roman. Each TeX file is self-contained.

## Notes

`audit/verification.txt` records runs in the authoring environment; floating-point tails can differ under other library versions. No author identity or license grant has been assigned in this package; see the repository README.
