import TwoStars.Walk

/-!
# The state after `S` is placed is a base for the run
-/

open Finset

namespace TwoStars

variable {B : Start} {G0 : Finset ℤ} {β P : ℝ}

theorem base_state0 (O : B.Ok) (wz : 4 * B.z + 8 ≤ B.w) (z1 : 1 ≤ B.z) (ω : B.Ω) (n' : ℝ) (n0 : 0 < n') (q : ℕ)
    (UN UL : Finset ℤ) (GU : G0 ⊆ UN) (β0 : 0 < β) (near : ((B.z:ℝ) + 3) / (2 * B.w) ≤ β / 8)
    (P1 : 1 ≤ P) (PN : 8 ≤ P * β) (PL : (B.w:ℝ) ≤ P * β * B.z) :
    Base (state0 B ω n' q UN UL) G0 β P := by
  refine
    { room := O.room, wz := wz, z1 := z1, n0 := n0, β0 := β0
      avN := fun x hx => Xn_X B (mem_filter.1 hx).1
      avL := fun l hl => ?_
      near := fun x hx => ?_
      cher := fun x _ => by simp [state0]
      used := fun g hg c => (mem_filter.1 c).2.2 (GU hg)
      P1 := P1, PN := PN, PL := PL }
  · obtain ⟨a, _, c, _⟩ := mem_filter.1 hl
    have := Xn_X B a
    unfold X at this
    exact ⟨(mem_Ioo.1 this).1, c⟩
  · have xX := Xn_X B (mem_filter.1 hx).1
    unfold X at xX
    have h := h_vs_b O.room (mem_Ioo.1 xX).1 (mem_Ioo.1 xX).2
    have e : A0 B (false, x) - B.ξ * TwoStars.h B.M B.w B.z x
        = B.ξ * ((1 + b B.M B.w B.z (B.M - min x (B.M - x))) / 2 - TwoStars.h B.M B.w B.z x) := by
      unfold A0 Start.cy Start.fold
      simp only [Bool.false_eq_true, if_false]
      ring
    show |A0 B (false, x) - B.ξ * TwoStars.h B.M B.w B.z x| ≤ β / 8
    rw [e, abs_mul, abs_of_nonneg O.ξ0, abs_sub_comm]
    exact ((mul_le_of_le_one_left (abs_nonneg _) O.ξ1).trans h).trans near

end TwoStars
