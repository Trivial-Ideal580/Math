import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

set_option warningAsError true

/-! Algebraic certificates accompanying the paper.
The continuous-control reduction and the diffusion limit are not formalized.
Target: leanprover/lean4:v4.19.0, mathlib v4.19.0.
-/
open scoped BigOperators

namespace FlowAudit

/-- Exact integral shear after the four signed pulses, in coordinates (x,z). -/
noncomputable def horizontal (s : ℝ) (p : ℝ × ℝ) : ℝ × ℝ := (p.1 + s, p.2)
noncomputable def vertical (t : ℝ) (p : ℝ × ℝ) : ℝ × ℝ := (p.1, p.2 + t * p.1)

theorem rectangle (s t x z : ℝ) :
    vertical (-t) (horizontal (-s) (vertical t (horizontal s (x,z)))) =
    (x, z + s*t) := by
  apply Prod.ext
  · dsimp [vertical, horizontal]
    ring
  · dsimp [vertical, horizontal]
    ring

/-- If a lower-degree correction cancels and the residual is bounded,
the top moment is bounded by total variation times the uniform bound. -/
theorem moment_certificate {n : ℕ} (w top correction : Fin n → ℝ) (D : ℝ)
    (hzero : ∑ i, w i * correction i = 0)
    (hcert : ∀ i, |top i - correction i| ≤ D) :
    |∑ i, w i * top i| ≤ (∑ i, |w i|) * D := by
  classical
  have split : (∑ i, w i * (top i - correction i)) = ∑ i, w i * top i := by
    simp only [mul_sub, Finset.sum_sub_distrib, hzero, sub_zero]
  rw [← split]
  calc
    |∑ i, w i * (top i - correction i)| ≤ ∑ i, |w i * (top i - correction i)| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i, |w i| * D := by
      apply Finset.sum_le_sum
      intro i hi
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (hcert i) (abs_nonneg _)
    _ = (∑ i, |w i|) * D := (Finset.sum_mul _ _ _).symm

/-- Degree two on [-1,1], with the monic Chebyshev certificate x²−1/2. -/
theorem quadratic_residual (x : ℝ) (hx : |x| ≤ 1) :
    |x^2 - 1/2| ≤ 1/2 := by
  rcases abs_le.mp hx with ⟨hl, hu⟩
  apply abs_le.mpr
  constructor
  · nlinarith [sq_nonneg x]
  · nlinarith [mul_nonneg (sub_nonneg.mpr hu) (show 0 ≤ 1 + x by linarith)]

/-- The three pulses (1,-2,1)/4 at levels (-1,0,1). -/
theorem degree_two_extremizer :
    (1:ℚ)/4 - 2/4 + 1/4 = 0 ∧
    (1:ℚ)/4*(-1) + (-2/4)*0 + (1/4)*1 = 0 ∧
    (1:ℚ)/4*(-1)^2 + (-2/4)*0^2 + (1/4)*1^2 = 1/2 := by
  norm_num

/-- Centered endpoint law at the two extremal displacements. -/
theorem fair_of_centered (p D : ℝ) (hD : 0 < D)
    (hmean : p*D + (1-p)*(-D) = 0) : p = 1/2 := by
  have h : (2*p-1)*D = 0 := by nlinarith only [hmean]
  rcases mul_eq_zero.mp h with h | h
  · linarith
  · linarith

/-- The two independent cubic word coordinates of the six-pulse family. -/
theorem six_pulse_moments (a b t : ℝ) :
    a^2*(-t*b) + b^2*(t*a) = t*a*b*(b-a) ∧
    a*(t*(b-a))^2 + (b-a)*(-t*a)^2 = t^2*a*b*(b-a) := by
  constructor <;> ring

end FlowAudit

#print axioms FlowAudit.rectangle
#print axioms FlowAudit.moment_certificate
#print axioms FlowAudit.quadratic_residual
#print axioms FlowAudit.degree_two_extremizer
#print axioms FlowAudit.fair_of_centered
#print axioms FlowAudit.six_pulse_moments
