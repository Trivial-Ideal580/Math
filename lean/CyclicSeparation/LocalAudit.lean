import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
Kernel-checked local audit for the paper.
Theorems in this file are proved. Specifications in Claims.lean are definitions
of propositions, and have no proof status attached to them.
-/
namespace CyclicSeparation
noncomputable section

def rotate {N : ℕ} [NeZero N] (s : ℕ) (i : Fin N) : Fin N :=
  ⟨(i.val + s) % N, Nat.mod_lt _ (Nat.pos_of_ne_zero (NeZero.ne N))⟩

def Admissible {N : ℕ} [NeZero N] (s : ℕ) (u : Fin N → ℝ) : Prop :=
  ∀ i, 1 ≤ |u (rotate s i) - u i|

def energy {N : ℕ} [NeZero N] (p : ℝ) (u : Fin N → ℝ) : ℝ :=
  ∑ i, |u (rotate 1 i) - u i| ^ p

def quadraticEnergy {N : ℕ} [NeZero N] (u : Fin N → ℝ) : ℝ :=
  ∑ i, (u (rotate 1 i) - u i) ^ (2 : ℕ)

def Minimizes {N : ℕ} [NeZero N] (s : ℕ) (p : ℝ) (u : Fin N → ℝ) : Prop :=
  Admissible s u ∧ ∀ v : Fin N → ℝ, Admissible s v → energy p u ≤ energy p v

theorem separation_translation (a b c : ℝ) :
    (a + c) - (b + c) = a - b := by ring

theorem admissible_translation {N : ℕ} [NeZero N] (s : ℕ)
    (u : Fin N → ℝ) (c : ℝ) :
    Admissible s (fun i => u i + c) ↔ Admissible s u := by
  simp only [Admissible, separation_translation]

theorem energy_translation {N : ℕ} [NeZero N] (p : ℝ)
    (u : Fin N → ℝ) (c : ℝ) :
    energy p (fun i => u i + c) = energy p u := by
  simp only [energy, separation_translation]

theorem energy_nonneg {N : ℕ} [NeZero N] (p : ℝ) (u : Fin N → ℝ) :
    0 ≤ energy p u := by
  exact Finset.sum_nonneg (fun i _ => Real.rpow_nonneg (abs_nonneg _) _)

theorem difference_identity (a b c d : ℝ) :
    (d - c) - (b - a) = (d - b) - (c - a) := by ring

theorem sign_flip_gap (y z : ℝ) (hy : y ≤ -1) (hz : 1 ≤ z) :
    2 ≤ z - y := by linarith

theorem pair_square_identity (a b : ℝ) :
    2 * (a^2 + b^2) = (a-b)^2 + (a+b)^2 := by ring

theorem pair_gap_lower (a b : ℝ) (h : 2 ≤ |a-b|) :
    2 ≤ a^2 + b^2 := by
  have hsq : 4 ≤ (a-b)^2 := by
    have := sq_nonneg (|a-b| - 2)
    nlinarith [sq_abs (a-b)]
  nlinarith [sq_nonneg (a+b), pair_square_identity a b]

theorem pair_gap_equality (a b : ℝ) (h : 2 ≤ |a-b|)
    (he : a^2 + b^2 = 2) :
    (a = 1 ∧ b = -1) ∨ (a = -1 ∧ b = 1) := by
  have hsq : 4 ≤ (a-b)^2 := by
    nlinarith [sq_nonneg (|a-b| - 2), sq_abs (a-b)]
  have hab : a+b=0 := by
    nlinarith [sq_nonneg (a+b), pair_square_identity a b]
  have ha : a^2=1 := by nlinarith [sq_nonneg (a-b)]
  have hprod : (a-1)*(a+1)=0 := by nlinarith
  rcases mul_eq_zero.mp hprod with hpos | hneg
  · left
    constructor <;> linarith
  · right
    constructor <;> linarith

theorem shared_square_identity (a b c : ℝ) :
    3*(a^2+b^2+c^2) =
      (a-b)^2 + (a-c)^2 + (b+c+a)^2 + (b-c)^2 := by ring

theorem shared_gap_lower (a b c : ℝ)
    (hb : 2 ≤ a-b) (hc : 2 ≤ a-c) :
    (8:ℝ)/3 ≤ a^2+b^2+c^2 := by
  have h1 : 4 ≤ (a-b)^2 := by nlinarith [sq_nonneg (a-b-2)]
  have h2 : 4 ≤ (a-c)^2 := by nlinarith [sq_nonneg (a-c-2)]
  nlinarith [shared_square_identity a b c, sq_nonneg (b+c+a), sq_nonneg (b-c)]

theorem shared_gap_witness :
    (4/3:ℝ)^2 + (-2/3:ℝ)^2 + (-2/3:ℝ)^2 = 8/3 := by norm_num

def fourEnergy (a b c d : ℝ) :=
  (a-b)^2+(b-c)^2+(c-d)^2+(d-a)^2

theorem four_identity (a b c d : ℝ) :
    fourEnergy a b c d =
      (a-c)^2+(b-d)^2+(a+c-b-d)^2 := by
  unfold fourEnergy
  ring

theorem square_of_unit_separation (x : ℝ) (h : 1 ≤ |x|) : 1 ≤ x^2 := by
  nlinarith [sq_nonneg (|x|-1), sq_abs x]

theorem four_antipodal_lower (a b c d : ℝ)
    (h1 : 1 ≤ |a-c|) (h2 : 1 ≤ |b-d|) :
    2 ≤ fourEnergy a b c d := by
  nlinarith [four_identity a b c d, square_of_unit_separation (a-c) h1,
    square_of_unit_separation (b-d) h2, sq_nonneg (a+c-b-d)]

theorem four_antipodal_witness : fourEnergy 0 0 1 1 = 2 := by
  norm_num [fourEnergy]

theorem four_antipodal_exact :
    (∀ a b c d : ℝ, 1 ≤ |a-c| → 1 ≤ |b-d| → 2 ≤ fourEnergy a b c d) ∧
    (1 ≤ |(0:ℝ)-1| ∧ fourEnergy 0 0 1 1 = 2) := by
  exact ⟨four_antipodal_lower, by norm_num [fourEnergy]⟩

theorem threshold_integer_step (v : ℝ)
    (lo : (39553.2944:ℝ) < v) (hi : v < (39553.2955:ℝ)) :
    (∀ m : ℕ, m ≤ 39554 → (m:ℝ)-1 < v) ∧
    (∀ m : ℕ, 39555 ≤ m → v < (m:ℝ)-1) := by
  constructor
  · intro m hm
    have : (m:ℝ) ≤ 39554 := by exact_mod_cast hm
    linarith
  · intro m hm
    have : (39555:ℝ) ≤ m := by exact_mod_cast hm
    linarith

theorem energy_two_eq_quadratic {N : ℕ} [NeZero N] (u : Fin N → ℝ) :
    energy 2 u = quadraticEnergy u := by
  simp only [energy, quadraticEnergy, Real.rpow_two, sq_abs]

theorem four_model_identity (u : Fin 4 → ℝ) :
    quadraticEnergy u = fourEnergy (u 0) (u 1) (u 2) (u 3) := by
  simp only [quadraticEnergy, Fin.sum_univ_four]
  change (u 1-u 0)^2 + (u 2-u 1)^2 + (u 3-u 2)^2 + (u 0-u 3)^2 =
    fourEnergy (u 0) (u 1) (u 2) (u 3)
  unfold fourEnergy
  ring

theorem four_model_lower (u : Fin 4 → ℝ) (hu : Admissible 2 u) :
    2 ≤ energy 2 u := by
  have h0 := hu 0
  have h1 := hu 1
  norm_num [rotate] at h0 h1
  rw [energy_two_eq_quadratic, four_model_identity]
  apply four_antipodal_lower
  · simpa [abs_sub_comm] using h0
  · simpa [abs_sub_comm] using h1

#print axioms four_antipodal_exact
#print axioms pair_gap_lower
#print axioms shared_gap_lower
#print axioms threshold_integer_step

end
end CyclicSeparation

