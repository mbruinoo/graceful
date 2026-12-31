import TwoStars.Seq
import TwoStars.Stop

/-!
# McDiarmid's inequality for finitely many independent choices

Choice `j` has the law `p j`, whatever the others are.  Constants are weak (`2Σc²` in the exponent).
-/

open Finset

namespace TwoStars

variable {α : Type} [Fintype α] [DecidableEq α]

/-- the laws of independent choices, as a sequential draw -/
def indep (p : ℕ → α → ℝ) : (j : ℕ) → (Fin j → α) → α → ℝ := fun j _ => p j

theorem indep_law (p : ℕ → α → ℝ) (k : ℕ) (p0 : ∀ j < k, ∀ a, 0 ≤ p j a) (p1 : ∀ j < k, ∑ a, p j a = 1) :
    IsLaw (indep p) k :=
  ⟨fun j hj _ a => p0 j hj a, fun j hj _ => p1 j hj⟩

theorem mgf (p : ℕ → α → ℝ) (l : ℝ) :
    ∀ (k : ℕ) (c : Fin k → ℝ) (f : (Fin k → α) → ℝ),
      (∀ j < k, ∀ a, 0 ≤ p j a) → (∀ j < k, ∑ a, p j a = 1) → (∀ i, 0 ≤ c i) →
      (∀ i u a, |f (Function.update u i a) - f u| ≤ c i) →
      ex (indep p) k (fun u => Real.exp (l * (f u - ex (indep p) k f)))
        ≤ Real.exp (l^2 * (∑ i, c i ^ 2) / 2) := by
  intro k
  induction k with
  | zero =>
    intro c f _ _ _ _
    show Real.exp (l * (f Fin.elim0 - f Fin.elim0)) ≤ _
    simp
  | succ k ih =>
    intro c f p0 p1 c0 bd
    set g : (Fin k → α) → ℝ := fun y => ∑ a, p k a * f (Fin.snoc y a) with hg
    have L : IsLaw (indep p) k :=
      indep_law p k (fun j hj => p0 j (Nat.lt_succ_of_lt hj)) (fun j hj => p1 j (Nat.lt_succ_of_lt hj))
    have mean : ex (indep p) (k+1) f = ex (indep p) k g := rfl
    have upd : ∀ (y : Fin k → α) (a b : α), Function.update (Fin.snoc y a : Fin (k+1) → α) (Fin.last k) b
        = Fin.snoc y b := fun y a b => Fin.update_snoc_last (α := fun _ => α) _ _ _
    have near : ∀ y a, |f (Fin.snoc y a) - g y| ≤ c (Fin.last k) := by
      intro y a
      have e : f (Fin.snoc y a) - g y = ∑ b, p k b * (f (Fin.snoc y a) - f (Fin.snoc y b)) := by
        simp only [mul_sub, sum_sub_distrib, ← sum_mul]
        rw [p1 k (Nat.lt_succ_self k), one_mul]
      rw [e]
      refine (abs_sum_le_sum_abs _ _).trans ?_
      have : ∀ b ∈ (univ : Finset α), |p k b * (f (Fin.snoc y a) - f (Fin.snoc y b))|
          ≤ p k b * c (Fin.last k) := by
        intro b _
        rw [abs_mul, abs_of_nonneg (p0 k (Nat.lt_succ_self k) b)]
        refine mul_le_mul_of_nonneg_left ?_ (p0 k (Nat.lt_succ_self k) b)
        have := bd (Fin.last k) (Fin.snoc y b) a
        rwa [upd] at this
      refine (sum_le_sum this).trans (le_of_eq ?_)
      rw [← sum_mul, p1 k (Nat.lt_succ_self k), one_mul]
    have gbd : ∀ (i : Fin k) (u : Fin k → α) (a : α), |g (Function.update u i a) - g u| ≤ c i.castSucc := by
      intro i u a
      have e : g (Function.update u i a) - g u
          = ∑ b, p k b * (f (Fin.snoc (Function.update u i a) b) - f (Fin.snoc u b)) := by
        simp only [hg, mul_sub, sum_sub_distrib]
      rw [e]
      refine (abs_sum_le_sum_abs _ _).trans ?_
      have : ∀ b ∈ (univ : Finset α), |p k b * (f (Fin.snoc (Function.update u i a) b) - f (Fin.snoc u b))|
          ≤ p k b * c i.castSucc := by
        intro b _
        rw [abs_mul, abs_of_nonneg (p0 k (Nat.lt_succ_self k) b)]
        refine mul_le_mul_of_nonneg_left ?_ (p0 k (Nat.lt_succ_self k) b)
        have := bd i.castSucc (Fin.snoc u b) a
        rwa [← Fin.snoc_update (α := fun _ => α)] at this
      refine (sum_le_sum this).trans (le_of_eq ?_)
      rw [← sum_mul, p1 k (Nat.lt_succ_self k), one_mul]
    have IH := ih (fun i => c i.castSucc) g (fun j hj => p0 j (Nat.lt_succ_of_lt hj))
      (fun j hj => p1 j (Nat.lt_succ_of_lt hj)) (fun i => c0 _) gbd
    set m := ex (indep p) k g with hm
    have step : ∀ y, ∑ a, p k a * Real.exp (l * (f (Fin.snoc y a) - m))
        ≤ Real.exp ((l * c (Fin.last k))^2 / 2) * Real.exp (l * (g y - m)) := by
      intro y
      have zero : ∑ a, p k a * (f (Fin.snoc y a) - g y) = 0 := by
        simp only [mul_sub, sum_sub_distrib, ← sum_mul]
        rw [p1 k (Nat.lt_succ_self k), one_mul]
        exact sub_self _
      have h := hoeffding (p k) _ (p0 k (Nat.lt_succ_self k)) (p1 k (Nat.lt_succ_self k)) (c (Fin.last k))
        (c0 _) (fun a _ => near y a) zero l
      have e : ∀ a, p k a * Real.exp (l * (f (Fin.snoc y a) - m))
          = Real.exp (l * (g y - m)) * (p k a * Real.exp (l * (f (Fin.snoc y a) - g y))) := by
        intro a
        rw [mul_left_comm, ← Real.exp_add]
        congr 2
        ring
      rw [sum_congr rfl fun a _ => e a, ← mul_sum, mul_comm (Real.exp _)]
      exact mul_le_mul_of_nonneg_right h (Real.exp_pos _).le
    rw [mean]
    show ex (indep p) k (fun y => ∑ a, p k a * Real.exp (l * (f (Fin.snoc y a) - m))) ≤ _
    refine (ex_le L step).trans ?_
    rw [ex_mul_left]
    refine (mul_le_mul_of_nonneg_left IH (Real.exp_pos _).le).trans (le_of_eq ?_)
    rw [← Real.exp_add, Fin.sum_univ_castSucc]
    congr 1
    ring

/-- **McDiarmid**: the chance to be `t` away from the mean -/
theorem mcdiarmid (p : ℕ → α → ℝ) (k : ℕ) (c : Fin k → ℝ) (f : (Fin k → α) → ℝ)
    (p0 : ∀ j < k, ∀ a, 0 ≤ p j a) (p1 : ∀ j < k, ∑ a, p j a = 1) (c0 : ∀ i, 0 ≤ c i)
    (bd : ∀ i u a, |f (Function.update u i a) - f u| ≤ c i) (t V : ℝ) (t0 : 0 ≤ t) (V0 : 0 < V)
    (hV : ∑ i, c i ^ 2 ≤ V) :
    ex (indep p) k (fun u => if t ≤ |f u - ex (indep p) k f| then 1 else 0)
      ≤ 2 * Real.exp (-(t^2 / (2 * V))) := by
  have L := indep_law p k p0 p1
  set m := ex (indep p) k f with hm
  set l := t / V with hl
  have l0 : 0 ≤ l := by positivity
  have one : ∀ s : ℝ, s^2 = 1 → ex (indep p) k (fun u => Real.exp (s * l * (f u - m)))
      ≤ Real.exp (l^2 * V / 2) := by
    intro s s1
    refine (mgf p (s * l) k c f p0 p1 c0 bd).trans (Real.exp_le_exp.2 ?_)
    have e : (s * l)^2 = l^2 := by rw [mul_pow, s1, one_mul]
    rw [e]
    have := mul_le_mul_of_nonneg_left hV (sq_nonneg l)
    linarith
  have pt : ∀ u, (if t ≤ |f u - m| then (1:ℝ) else 0)
      ≤ Real.exp (-(l * t)) * (Real.exp (1 * l * (f u - m)) + Real.exp (-1 * l * (f u - m))) := by
    intro u
    have pos : 0 ≤ Real.exp (-(l * t)) * (Real.exp (1 * l * (f u - m)) + Real.exp (-1 * l * (f u - m))) := by
      positivity
    split
    swap
    · exact pos
    next h =>
    rw [mul_add, ← Real.exp_add, ← Real.exp_add]
    rcases abs_cases (f u - m) with ⟨a, _⟩ | ⟨a, _⟩
    · rw [a] at h
      have : 1 ≤ Real.exp (-(l * t) + 1 * l * (f u - m)) := by
        refine Real.one_le_exp ?_
        have := mul_le_mul_of_nonneg_left h l0
        linarith
      linarith [Real.exp_pos (-(l * t) + -1 * l * (f u - m))]
    · rw [a] at h
      have : 1 ≤ Real.exp (-(l * t) + -1 * l * (f u - m)) := by
        refine Real.one_le_exp ?_
        have := mul_le_mul_of_nonneg_left h l0
        linarith
      linarith [Real.exp_pos (-(l * t) + 1 * l * (f u - m))]
  refine (ex_le L pt).trans ?_
  rw [ex_mul_left, ex_add]
  have a := one 1 (by norm_num)
  have b' := one (-1) (by norm_num)
  refine (mul_le_mul_of_nonneg_left (add_le_add a b') (Real.exp_pos _).le).trans (le_of_eq ?_)
  have e : -(l * t) + l^2 * V / 2 = -(t^2 / (2 * V)) := by
    rw [hl]
    have := V0.ne'
    field_simp
    ring
  rw [← two_mul, mul_left_comm, ← Real.exp_add, e]

end TwoStars
