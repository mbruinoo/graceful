import Mathlib

/-!
# A second moment over all numberings

No probability library: counting over the finite set of all numberings.
-/

open Finset

namespace Cordial

/-- A surjective homomorphism takes every value equally often. -/
theorem uniform {G H : Type} [AddCommGroup G] [Fintype G] [AddCommGroup H] [Fintype H] [DecidableEq H]
    (φ : G →+ H) (hφ : Function.Surjective φ) (h : H) :
    (univ.filter fun x => φ x = h).card * Fintype.card H = Fintype.card G := by
  have same : ∀ h', (univ.filter fun x => φ x = h').card = (univ.filter fun x => φ x = h).card := by
    intro h'
    obtain ⟨d, hd⟩ := hφ (h - h')
    refine card_bij (fun x _ => x + d) (fun x hx => ?_) (fun a _ b _ hab => add_right_cancel hab) (fun y hy => ?_)
    · rw [mem_filter] at hx ⊢
      exact ⟨mem_univ _, by rw [map_add, hx.2, hd]; abel⟩
    · rw [mem_filter] at hy
      refine ⟨y - d, ?_, sub_add_cancel _ _⟩
      rw [mem_filter]
      exact ⟨mem_univ _, by rw [map_sub, hy.2, hd]; abel⟩
  have := card_eq_sum_card_fiberwise (s := (univ : Finset G)) (t := univ) (f := φ) (by simp)
  rw [card_univ, sum_congr rfl (fun h' _ => same h'), sum_const, card_univ, smul_eq_mul, mul_comm] at this
  exact this.symm

/-- **Chebyshev.**  Events that each happen for one `x` in `k`, and are independent in pairs except for at most `B`
pairs: for few `x` is the number of events far from its mean. -/
theorem chebyshev {Ω ι : Type} [Fintype Ω] [DecidableEq ι] (J : Finset ι) (E : ι → Ω → Prop)
    [∀ i, DecidablePred (E i)] (k B t : ℕ)
    (one : ∀ i ∈ J, (univ.filter fun x => E i x).card * k = Fintype.card Ω)
    (dep : Finset (ι × ι))
    (two : ∀ i ∈ J, ∀ j ∈ J, (i, j) ∉ dep → (univ.filter fun x => E i x ∧ E j x).card * (k * k) = Fintype.card Ω)
    (hB : dep.card ≤ B) :
    (univ.filter fun x => (t : ℤ) ≤ |(k : ℤ) * (J.filter fun i => E i x).card - J.card|).card * t ^ 2
      ≤ Fintype.card Ω * (k ^ 2 * B) := by
  set Y : Ω → ℤ := fun x => ∑ i ∈ J, ((k : ℤ) * (if E i x then 1 else 0) - 1) with hY
  have Yeq : ∀ x, Y x = (k : ℤ) * (J.filter fun i => E i x).card - J.card := by
    intro x
    simp only [hY, sum_sub_distrib, ← mul_sum, sum_boole, sum_const, nsmul_eq_mul, mul_one]
  have pair : ∀ i ∈ J, ∀ j ∈ J, ∑ x, ((k : ℤ) * (if E i x then 1 else 0) - 1) * ((k : ℤ) * (if E j x then 1 else 0) - 1)
      ≤ if (i, j) ∈ dep then (Fintype.card Ω : ℤ) * k ^ 2 else 0 := by
    intro i hi j hj
    have e : ∑ x, ((k : ℤ) * (if E i x then 1 else 0) - 1) * ((k : ℤ) * (if E j x then 1 else 0) - 1)
        = (k : ℤ) * k * (univ.filter fun x => E i x ∧ E j x).card - (k : ℤ) * (univ.filter fun x => E i x).card
          - (k : ℤ) * (univ.filter fun x => E j x).card + Fintype.card Ω := by
      have : ∀ x, ((k : ℤ) * (if E i x then 1 else 0) - 1) * ((k : ℤ) * (if E j x then 1 else 0) - 1)
          = (k : ℤ) * k * (if E i x ∧ E j x then 1 else 0) - (k : ℤ) * (if E i x then 1 else 0)
            - (k : ℤ) * (if E j x then 1 else 0) + 1 := by
        intro x
        by_cases h1 : E i x <;> by_cases h2 : E j x <;> simp [h1, h2] <;> ring
      simp only [this, sum_add_distrib, sum_sub_distrib, ← mul_sum, sum_boole, sum_const, card_univ,
        nsmul_eq_mul, mul_one]
    have a : (k : ℤ) * (univ.filter fun x => E i x).card = Fintype.card Ω := by
      rw [mul_comm]; exact_mod_cast one i hi
    have b : (k : ℤ) * (univ.filter fun x => E j x).card = Fintype.card Ω := by
      rw [mul_comm]; exact_mod_cast one j hj
    rw [e, a, b]
    split
    · rename_i h
      have c : (univ.filter fun x => E i x ∧ E j x).card ≤ Fintype.card Ω := card_le_univ _
      have c' : (k : ℤ) * k * (univ.filter fun x => E i x ∧ E j x).card ≤ (k : ℤ) * k * Fintype.card Ω :=
        mul_le_mul_of_nonneg_left (by exact_mod_cast c) (by positivity)
      have : (0 : ℤ) ≤ Fintype.card Ω := by positivity
      nlinarith
    · rename_i h
      have c : (k : ℤ) * k * (univ.filter fun x => E i x ∧ E j x).card = Fintype.card Ω := by
        rw [mul_comm]; exact_mod_cast two i hi j hj h
      rw [c]; omega
  have second : ∑ x, Y x ^ 2 ≤ (Fintype.card Ω : ℤ) * (k ^ 2 * B) := by
    have e : ∑ x, Y x ^ 2 = ∑ i ∈ J, ∑ j ∈ J, ∑ x,
        ((k : ℤ) * (if E i x then 1 else 0) - 1) * ((k : ℤ) * (if E j x then 1 else 0) - 1) := by
      simp only [hY, sq, sum_mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun i _ => sum_comm
    rw [e]
    refine (sum_le_sum fun i hi => sum_le_sum fun j hj => pair i hi j hj).trans ?_
    rw [← sum_product', sum_ite_mem, sum_const, nsmul_eq_mul]
    have : ((J ×ˢ J) ∩ dep).card ≤ B := (card_le_card inter_subset_right).trans hB
    have h2 : (((J ×ˢ J) ∩ dep).card : ℤ) ≤ B := by exact_mod_cast this
    have h3 : (0 : ℤ) ≤ (Fintype.card Ω : ℤ) * k ^ 2 := by positivity
    calc (((J ×ˢ J) ∩ dep).card : ℤ) * ((Fintype.card Ω : ℤ) * k ^ 2)
        ≤ (B : ℤ) * ((Fintype.card Ω : ℤ) * k ^ 2) := mul_le_mul_of_nonneg_right h2 h3
      _ = (Fintype.card Ω : ℤ) * (k ^ 2 * B) := by ring
  have markov : ((univ.filter fun x => (t : ℤ) ≤ |Y x|).card : ℤ) * t ^ 2 ≤ ∑ x, Y x ^ 2 := by
    rw [← nsmul_eq_mul]
    refine (card_nsmul_le_sum _ (fun x => Y x ^ 2) _ fun x hx => ?_).trans
      (sum_le_sum_of_subset_of_nonneg (subset_univ _) fun x _ _ => sq_nonneg _)
    rw [mem_filter] at hx
    rw [← sq_abs (Y x)]
    exact pow_le_pow_left₀ (by positivity) hx.2 2
  have := markov.trans second
  simp only [Yeq] at this
  exact_mod_cast this

end Cordial
