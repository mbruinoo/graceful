import TwoStars.Place
import TwoStars.Low

/-!
# §3: many usable numbers, also when lengths and the number share a fold pair
-/

open Finset

namespace TwoStars

namespace Start

variable {B : Start}

theorem count_low' (O : B.Ok) (gs : List ℤ) (Y good : Finset ℤ) (gY : good ⊆ Y)
    (hY : ∀ y ∈ Y, ∀ el ∈ els gs y, el.2 ∈ B.Xn)
    (q : ℝ) (q0 : 0 ≤ q) (q1 : q ≤ 1) (hq : ∀ y ∈ good, ∀ el ∈ els gs y, q ≤ B.pe el)
    (μ V : ℝ) (μ0 : 0 ≤ μ) (hμ : μ ≤ q ^ (gs.length + 1) * good.card) (V0 : 0 < V)
    (hV : (B.H:ℝ) * (2 + 4 * (gs.length:ℝ)) ^ 2 ≤ V) :
    ex (indep B.prob) B.H (fun ω => if B.count gs Y ω < μ / 2 then 1 else 0)
      ≤ 2 * Real.exp (-((μ/2)^2 / (2 * V))) := by
  have L := indep_law B.prob B.H (fun j hj a => prob_nn O j hj a) (fun j _ => prob_one j)
  have mean : μ ≤ ex (indep B.prob) B.H (B.count gs Y) := by
    refine hμ.trans ?_
    have e : B.count gs Y = fun ω => ∑ y ∈ Y, if B.usable gs ω y then (1:ℝ) else 0 := rfl
    rw [e, ex_sum]
    have each : ∀ y ∈ good, q ^ (gs.length + 1)
        ≤ ex (indep B.prob) B.H (fun ω => if B.usable gs ω y then (1:ℝ) else 0) := by
      intro y yg
      have inj : ∀ el ∈ els gs y, ∀ el' ∈ els gs y, el.1 = false → el'.1 = false →
          B.fold el.2 = B.fold el'.2 → el = el' := by
        have num : ∀ el ∈ els gs y, el.1 = false → el = (false, y) := by
          intro el h f
          rcases mem_insert.1 h with h | h
          · exact h
          · obtain ⟨g, _, rfl⟩ := List.mem_map.1 (List.mem_toFinset.1 h)
            exact absurd f (by simp)
        intro el h el' h' f f' _
        rw [num el h f, num el' h' f']
      have a := all_free_ge B O (els gs y) (hY y (gY yg)) inj
      calc q ^ (gs.length + 1) ≤ q ^ (els gs y).card := pow_le_pow_of_le_one q0 q1 (card_els gs y)
        _ = ∏ el ∈ els gs y, q := (prod_const q).symm
        _ ≤ ∏ el ∈ els gs y, B.pe el := prod_le_prod₀ (fun _ _ => q0) (hq y yg)
        _ ≤ _ := a
        _ = _ := congrArg _ (funext fun ω => if_congr Iff.rfl rfl rfl)
    have h1 := sum_le_sum each
    rw [sum_const, nsmul_eq_mul, mul_comm] at h1
    refine h1.trans (sum_le_sum_of_subset_of_nonneg gY fun y _ _ => ex_nonneg L fun _ => by split <;> norm_num)
  have dev := mcdiarmid B.prob B.H (fun _ => 2 + 4 * (gs.length:ℝ)) (B.count gs Y)
    (fun j hj a => prob_nn O j hj a) (fun j _ => prob_one j) (fun _ => by positivity)
    (fun i u a => count_diff O gs Y hY i u a) (μ/2) V (by linarith) V0 (by simpa using hV)
  refine (ex_le L fun ω => ?_).trans dev
  by_cases c : B.count gs Y ω < μ / 2
  · rw [if_pos c, if_pos]
    have := neg_le_abs (B.count gs Y ω - ex (indep B.prob) B.H (B.count gs Y))
    linarith
  · rw [if_neg c]; split <;> norm_num

end Start

end TwoStars
