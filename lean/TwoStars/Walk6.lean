import TwoStars.Walk5
import TwoStars.Last

/-!
# One tree: the last piece
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

section

variable (S : State)

theorem testR_ev_filter (gs : List ℤ) (p : ℤ → Prop) [DecidablePred p] :
    (⟨(testR S gs).J.filter p, (testR S gs).κ, (testR S gs).F⟩ : CTest ℤ).ev S
      = ∑ y ∈ (TwoStars.X S.M).filter p, S.env.top gs y := by
  show ∑ y ∈ ((TwoStars.X S.M).filter _).filter p,
      h S.M S.w S.z y / S.n' * term S (insert (false, y) (lenEls gs y)) = _
  rw [filter_comm, sum_filter]
  refine sum_congr rfl fun y _ => ?_
  unfold Env.top
  change _ = h S.M S.w S.z y / S.n' * S.env.ιN y * S.env.prodS gs y * _
  split
  · next nd =>
    unfold term
    rw [prod_insert (num_notin gs y y)]
    change _ * (S.env.ιN y * term S (lenEls gs y)) = _
    rw [prod_lenEls S gs y nd]
    ring
  · ring

theorem testF_ev_filter (x : ℤ) (gs : List ℤ) (p : ℤ → Prop) [DecidablePred p] :
    (⟨(testF S x gs).J.filter p, (testF S x gs).κ, (testF S x gs).F⟩ : CTest ℤ).ev S
      = ∑ y ∈ (TwoStars.X S.M).filter p, S.env.child gs x y := by
  show ∑ y ∈ ((TwoStars.X S.M).filter _).filter p,
      k S.M S.w S.z x y * term S (insert (false, y) (insert (true, |x - y|) (lenEls gs y))) = _
  rw [filter_comm, sum_filter]
  refine sum_congr rfl fun y _ => ?_
  unfold Env.child
  change _ = k S.M S.w S.z x y * S.env.ιN y * S.env.ιL |x - y| * S.env.prodS gs y * _
  split
  · next nd =>
    rw [List.nodup_cons] at nd
    have n1 : ((true, |x - y|) : Elem) ∉ lenEls gs y := by
      unfold lenEls
      rw [List.mem_toFinset, List.mem_map]
      rintro ⟨g, hg, h⟩
      exact nd.1 (List.mem_map.2 ⟨g, hg, (Prod.mk.inj h).2⟩)
    have n2 : ((false, y) : Elem) ∉ insert (true, |x - y|) (lenEls gs y) := by
      rw [mem_insert, not_or]
      exact ⟨fun h => Bool.noConfusion (Prod.mk.inj h).1, num_notin gs y y⟩
    unfold term
    rw [prod_insert n2, prod_insert n1]
    change _ * (S.env.ιN y * (S.env.ιL |x - y| * term S (lenEls gs y))) = _
    rw [prod_lenEls S gs y nd.2]
    ring
  · ring

end

namespace Env

variable {E : Env} {C : Piece} {P : ℝ} {r : ℕ} [Nonempty (Num E)]

/-- a sum over the values that may be drawn -/
theorem sum_num (p : ℤ → Prop) [DecidablePred p] (f : ℤ → ℝ) :
    ∑ z ∈ univ.filter (fun z : Num E => p z.1), f z.1 = ∑ y ∈ (TwoStars.X E.M).filter p, f y := by
  rw [sum_filter, sum_filter]
  exact sum_coe_sort (TwoStars.X E.M) fun y => if p y then f y else 0

/-- a share of the draw of the top node -/
theorem share_top (T : E.Floor C P r) (p : ℤ → Prop) [DecidablePred p] (a q : ℝ)
    (total : E.n' = ∑ x ∈ TwoStars.X E.M, h E.M E.w E.z x) (l : (C.tch 0).length ≤ 2)
    (low : a ≤ ∑ y ∈ (TwoStars.X E.M).filter p, E.top (C.tch 0) y) (a0 : 0 < a) (q0 : q * P ^ 4 * 2 ≤ a)
    (v : Fin 0 → Num E) : q ≤ ∑ z ∈ univ.filter (fun z : Num E => p z.1), E.Q C 0 v z := by
  have P1 := T.P1
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one P1
  have n0 := T.pos.n'
  have w0 : (0:ℝ) < E.w := by exact_mod_cast T.pos.w
  have h0 : ∀ y, 0 ≤ h E.M E.w E.z y := fun y => h_nn T.pos y
  have prod0 : ∀ gs y, 0 ≤ E.prodS gs y := fun gs y => by
    refine List.prod_nonneg fun a ha => ?_
    obtain ⟨b, _, rfl⟩ := List.mem_map.1 ha
    exact T.pos.ιL _
  have f0 : ∀ y, 0 ≤ E.top (C.tch 0) y := fun y => by
    unfold Env.top
    refine mul_nonneg (mul_nonneg (mul_nonneg (div_nonneg (h0 y) n0.le) (T.pos.ιN _)) (prod0 _ _)) ?_
    split
    exacts [zero_le_one, le_rfl]
  have fle : ∀ y, E.top (C.tch 0) y ≤ h E.M E.w E.z y / E.n' * P ^ 3 := fun y => by
    unfold Env.top
    have a1 := prodS_leF T (C.tch 0) l y
    have a2 := T.ιN y
    have a3 : (if (lens (C.tch 0) y).Nodup then (1:ℝ) else 0) ≤ 1 := by split <;> norm_num
    have b0 := div_nonneg (h0 y) n0.le
    refine (mul_le_mul (mul_le_mul (mul_le_mul_of_nonneg_left a2 b0) a1 (prod0 _ _)
      (mul_nonneg b0 P0)) a3 (by split <;> norm_num) (mul_nonneg (mul_nonneg b0 P0) (pow_nonneg P0 _))).trans
      (le_of_eq ?_)
    ring
  set f : Num E → ℝ := fun z => E.top (C.tch 0) z.1 with hf
  have big : ∑ z, f z ≤ 2 * P ^ 4 := by
    have h1 : ∑ z, f z ≤ ∑ z : Num E, h E.M E.w E.z z.1 / E.n' * P ^ 3 := sum_le_sum fun z _ => fle z.1
    have h2 : ∑ z : Num E, h E.M E.w E.z z.1 / E.n' * P ^ 3 = P ^ 3 := by
      rw [← sum_mul, ← sum_div]
      have : ∑ z : Num E, h E.M E.w E.z z.1 = E.n' := by
        rw [total]; exact sum_coe_sort (TwoStars.X E.M) fun y => h E.M E.w E.z y
      rw [this, div_self n0.ne', one_mul]
    have h3 : P ^ 3 ≤ P ^ 4 := pow_le_pow_right₀ P1 (by norm_num)
    have := pow_nonneg P0 4
    linarith
  have part : a ≤ ∑ z ∈ univ.filter (fun z : Num E => p z.1), f z := by
    rw [hf, sum_num p fun y => E.top (C.tch 0) y]; exact low
  have pos : 0 < ∑ z, f z :=
    lt_of_lt_of_le a0 (part.trans (sum_le_univ_sum_of_nonneg fun z => f0 z.1))
  have e : ∀ z, E.Q C 0 v z = f z / ∑ u, f u := fun z => by
    show E.norm f z = _
    unfold norm
    rw [if_neg pos.ne']
  rw [sum_congr rfl fun z _ => e z, ← sum_div, le_div_iff₀ pos]
  rcases le_or_gt q 0 with c | c
  · exact (mul_nonpos_of_nonpos_of_nonneg c pos.le).trans (le_trans a0.le part)
  refine le_trans ?_ (q0.trans part)
  have := mul_le_mul_of_nonneg_left big c.le
  linarith

/-- a share of the draw of a child -/
theorem share_child (T : E.Floor C P r) (j : ℕ) (p : ℤ → Prop) [DecidablePred p] (a q : ℝ)
    (l : (C.tch (j+1)).length ≤ 2) (v : Fin (j+1) → Num E)
    (xX : (v ⟨C.par (j+1), C.lt j⟩).1 ∈ TwoStars.X E.M)
    (hle : h E.M E.w E.z (v ⟨C.par (j+1), C.lt j⟩).1 ≤ 1)
    (low : a ≤ ∑ y ∈ (TwoStars.X E.M).filter p, E.child (C.tch (j+1)) (v ⟨C.par (j+1), C.lt j⟩).1 y)
    (a0 : 0 < a) (q0 : q * P ^ 4 * 2 ≤ a) :
    q ≤ ∑ z ∈ univ.filter (fun z : Num E => p z.1), E.Q C (j+1) v z := by
  have P1 := T.P1
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one P1
  have w0 : (0:ℝ) < E.w := by exact_mod_cast T.pos.w
  set x := (v ⟨C.par (j+1), C.lt j⟩).1 with hx
  have k0 : ∀ y, 0 ≤ k E.M E.w E.z x y := fun y => by
    unfold k; split
    exacts [div_nonneg zero_le_one w0.le, le_rfl]
  have prod0 : ∀ gs y, 0 ≤ E.prodS gs y := fun gs y => by
    refine List.prod_nonneg fun a ha => ?_
    obtain ⟨b, _, rfl⟩ := List.mem_map.1 ha
    exact T.pos.ιL _
  have f0 : ∀ y, 0 ≤ E.child (C.tch (j+1)) x y := fun y => by
    unfold Env.child
    refine mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (k0 y) (T.pos.ιN _)) (T.pos.ιL _)) (prod0 _ _)) ?_
    split
    exacts [zero_le_one, le_rfl]
  have fle : ∀ y, E.child (C.tch (j+1)) x y ≤ k E.M E.w E.z x y * P ^ 4 := fun y => by
    unfold Env.child
    have a1 := prodS_leF T (C.tch (j+1)) l y
    have a2 := T.ιN y
    have a2' := T.ιL |x - y|
    have a3 : (if (|x - y| :: lens (C.tch (j+1)) y).Nodup then (1:ℝ) else 0) ≤ 1 := by split <;> norm_num
    refine (mul_le_mul (mul_le_mul (mul_le_mul (mul_le_mul_of_nonneg_left a2 (k0 y)) a2' (T.pos.ιL _)
      (mul_nonneg (k0 y) P0)) a1 (prod0 _ _) (mul_nonneg (mul_nonneg (k0 y) P0) P0)) a3
      (by split <;> norm_num)
      (mul_nonneg (mul_nonneg (mul_nonneg (k0 y) P0) P0) (pow_nonneg P0 _))).trans (le_of_eq ?_)
    ring
  set f : Num E → ℝ := fun z => E.child (C.tch (j+1)) x z.1 with hf
  have big : ∑ z, f z ≤ 2 * P ^ 4 := by
    have h1 : ∑ z, f z ≤ ∑ z : Num E, k E.M E.w E.z x z.1 * P ^ 4 := sum_le_sum fun z _ => fle z.1
    have h2 : ∑ z : Num E, k E.M E.w E.z x z.1 = 2 * h E.M E.w E.z x := by
      have : ∑ z : Num E, k E.M E.w E.z x z.1 = ∑ y ∈ TwoStars.X E.M, k E.M E.w E.z x y :=
        sum_coe_sort (TwoStars.X E.M) fun y => k E.M E.w E.z x y
      rw [this]; unfold h; ring
    rw [← sum_mul, h2] at h1
    have := mul_le_mul_of_nonneg_right hle (pow_nonneg P0 4)
    linarith
  have part : a ≤ ∑ z ∈ univ.filter (fun z : Num E => p z.1), f z := by
    rw [hf, sum_num p fun y => E.child (C.tch (j+1)) x y]; exact low
  have pos : 0 < ∑ z, f z :=
    lt_of_lt_of_le a0 (part.trans (sum_le_univ_sum_of_nonneg fun z => f0 z.1))
  have e : ∀ z, E.Q C (j+1) v z = f z / ∑ u, f u := fun z => by
    show E.norm f z = _
    unfold norm
    rw [if_neg pos.ne']
  rw [sum_congr rfl fun z _ => e z, ← sum_div, le_div_iff₀ pos]
  rcases le_or_gt q 0 with c | c
  · exact (mul_nonpos_of_nonpos_of_nonneg c pos.le).trans (le_trans a0.le part)
  refine le_trans ?_ (q0.trans part)
  have := mul_le_mul_of_nonneg_left big c.le
  linarith

end Env

end TwoStars
