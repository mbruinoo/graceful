import TwoStars.Place
import TwoStars.Run

/-!
# §3 and §5: one outcome of the random start with every wanted property, and the placing of `S`
-/

open Finset

namespace TwoStars

/-- **union bound**: if the chances of the bad events add up to less than 1, some outcome of positive weight avoids all -/
theorem exists_good {α T : Type} [Fintype α] [DecidableEq α] [Fintype T] (p : ℕ → α → ℝ) (k : ℕ)
    (p0 : ∀ j < k, ∀ a, 0 ≤ p j a) (p1 : ∀ j < k, ∑ a, p j a = 1)
    (bad : T → (Fin k → α) → Prop) [∀ t, DecidablePred (bad t)] (δ : T → ℝ)
    (h : ∀ t, ex (indep p) k (fun u => if bad t u then 1 else 0) ≤ δ t) (lt : ∑ t, δ t < 1) :
    ∃ u : Fin k → α, (∀ j : Fin k, 0 < p j (u j)) ∧ ∀ t, ¬ bad t u := by
  have L := indep_law p k p0 p1
  by_contra none
  have pt : ∀ u : Fin k → α, (∏ j : Fin k, p j (u j)) * 1
      ≤ (∏ j : Fin k, p j (u j)) * ∑ t, (if bad t u then (1:ℝ) else 0) := by
    intro u
    by_cases z : ∃ j : Fin k, p j (u j) = 0
    · obtain ⟨j, z⟩ := z
      rw [prod_eq_zero (f := fun j : Fin k => p j (u j)) (mem_univ j) z, zero_mul, zero_mul]
    refine mul_le_mul_of_nonneg_left ?_ (prod_nonneg fun j _ => p0 j.1 j.2 _)
    push Not at z
    have pos : ∀ j : Fin k, 0 < p j (u j) := fun j => lt_of_le_of_ne (p0 j.1 j.2 _) (z j).symm
    have : ∃ t, bad t u := by
      by_contra c
      push Not at c
      exact none ⟨u, pos, c⟩
    obtain ⟨t, ht⟩ := this
    refine le_trans (by rw [if_pos ht]) (single_le_sum (fun t _ => ?_) (mem_univ t))
    split <;> norm_num
  have sum := sum_le_sum (s := univ) fun u (_ : u ∈ univ) => pt u
  have w : ∀ f : (Fin k → α) → ℝ, ex (indep p) k f = ∑ u, (∏ j : Fin k, p j (u j)) * f u :=
    fun f => ex_eq_sum (indep p) k f
  rw [← w, ← w, ex_const L, ex_sum] at sum
  exact absurd (sum.trans (sum_le_sum fun t _ => h t)) (not_le.2 lt)

/-- **one step of placing `S`**: with more candidates than the earlier choices can spoil, some `y` uses a new number
and new, different lengths -/
theorem pick_y (C U Lu : Finset ℤ) (gs : List ℤ) (nd : gs.Nodup)
    (big : U.card + 2 * gs.length * Lu.card + gs.length * gs.length < C.card) :
    ∃ y ∈ C, y ∉ U ∧ (∀ g ∈ gs, |y - g| ∉ Lu) ∧ (gs.map fun g => |y - g|).Nodup := by
  set B1 : Finset ℤ := gs.toFinset.biUnion fun g => Lu.biUnion fun l => {g + l, g - l} with hB1
  set B2 : Finset ℤ := gs.toFinset.biUnion fun g => gs.toFinset.image fun g' => (g + g') / 2 with hB2
  have len : gs.toFinset.card ≤ gs.length := List.toFinset_card_le _
  have c1 : B1.card ≤ 2 * gs.length * Lu.card := by
    refine card_biUnion_le.trans ?_
    have : ∀ g ∈ gs.toFinset, (Lu.biUnion fun l => ({g + l, g - l} : Finset ℤ)).card ≤ 2 * Lu.card := by
      intro g _
      refine card_biUnion_le.trans ?_
      refine (sum_le_card_nsmul _ _ 2 fun l _ => card_le_two).trans ?_
      rw [smul_eq_mul, mul_comm]
    refine (sum_le_card_nsmul _ _ _ this).trans ?_
    rw [smul_eq_mul]
    calc gs.toFinset.card * (2 * Lu.card) ≤ gs.length * (2 * Lu.card) := Nat.mul_le_mul_right _ len
      _ = _ := by ring
  have c2 : B2.card ≤ gs.length * gs.length := by
    refine card_biUnion_le.trans ?_
    refine (sum_le_card_nsmul _ _ gs.length fun g _ => card_image_le.trans len).trans ?_
    rw [smul_eq_mul]
    exact Nat.mul_le_mul_right _ len
  have : (U ∪ B1 ∪ B2).card < C.card := by
    have a := card_union_le (U ∪ B1) B2
    have b := card_union_le U B1
    omega
  obtain ⟨y, yC, ny⟩ := exists_mem_notMem_of_card_lt_card this
  rw [mem_union, mem_union, not_or, not_or] at ny
  obtain ⟨⟨yU, y1⟩, y2⟩ := ny
  refine ⟨y, yC, yU, fun g hg c => y1 ?_, ?_⟩
  · refine mem_biUnion.2 ⟨g, List.mem_toFinset.2 hg, mem_biUnion.2 ⟨_, c, ?_⟩⟩
    rw [mem_insert, mem_singleton]
    rcases abs_cases (y - g) with ⟨a, _⟩ | ⟨a, _⟩ <;> omega
  · refine (List.nodup_map_iff_inj_on nd).2 fun g hg g' hg' e => ?_
    by_contra ne
    refine y2 (mem_biUnion.2 ⟨g, List.mem_toFinset.2 hg, mem_image.2 ⟨g', List.mem_toFinset.2 hg', ?_⟩⟩)
    have : y - g = y - g' ∨ y - g = -(y - g') := abs_eq_abs.1 e
    omega

end TwoStars
