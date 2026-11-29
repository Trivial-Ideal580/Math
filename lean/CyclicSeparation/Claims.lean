import CyclicSeparation.LocalAudit
/-!
Unproved specifications for selected paper-level claims.
These are proposition definitions, not axioms and not theorems.
Their compilation checks syntax and types only.
-/
namespace CyclicSeparation
noncomputable section

def TwoBlocks {N : ℕ} [NeZero N] (s : ℕ) (u : Fin N → ℝ) : Prop :=
  ∃ (b : ℕ) (c : ℝ) (η : ℝ), (η = 1 ∨ η = -1) ∧
    ∀ i : Fin N, u (rotate b i) = c + if i.val < s then 0 else η

/-- Paper thm:half, with attainment and equality characterization. -/
def AntipodalSpecification : Prop :=
  ∀ (N s : ℕ) (_ : NeZero N), N = 2*s → 0 < s →
    ∀ p : ℝ, 0 < p →
      (∀ u : Fin N → ℝ, Admissible s u → 2 ≤ energy p u) ∧
      (∃ u : Fin N → ℝ, Admissible s u ∧ energy p u = 2) ∧
      (∀ u : Fin N → ℝ, Admissible s u →
        (energy p u = 2 ↔ TwoBlocks s u))

/-- Integral minimizers, the strict-concavity part of thm:integer. -/
def IntegralSpecification : Prop :=
  ∀ (N : ℕ) (_ : NeZero N) (s : ℕ), 0 < s → 2*s ≤ N →
    ∀ p : ℝ, 0 < p → p < 1 →
      ∀ u : Fin N → ℝ, u 0 = 0 → Minimizes s p u →
        ∀ i, ∃ z : ℤ, u i = z

def thirdObjective (m : ℕ) (p c : ℝ) : ℝ :=
  2 * |1+c|^p + |2-c|^p + 3 * ((m:ℝ)-1)^(1-p) * |c|^p

def OneChangeWins (m : ℕ) (p : ℝ) : Prop :=
  1 < p ∧ ∃ c : ℝ, thirdObjective m p c < 4

/-- The phase-shape and exact integer threshold from thm:threshold. -/
def ThresholdSpecification : Prop :=
  (∀ m : ℕ, 2 ≤ m → m ≤ 39554 → ∀ p : ℝ, ¬ OneChangeWins m p) ∧
  (∀ m : ℕ, 39555 ≤ m →
    ∃ l r : ℝ, 1 < l ∧ l < r ∧
      ∀ p : ℝ, OneChangeWins m p ↔ l < p ∧ p < r)

/-- Exact odd antipodal-neighbor branch, prop:oddhalf. -/
def OddHalfSpecification : Prop :=
  ∀ (N s : ℕ) (_ : NeZero N), N = 2*s+1 → 0 < s →
    ∀ p : ℝ, 1 < p →
      ∃ u : Fin N → ℝ, Minimizes s p u ∧
        energy p u = (2:ℝ)^p * (1 + (2*(s:ℝ))^(1-p))

#check AntipodalSpecification
#check IntegralSpecification
#check ThresholdSpecification
#check OddHalfSpecification

end
end CyclicSeparation

