import TwoStars.Follow

/-!
# The core tests of the page: `R`, `F_x`, `H_ℓ`, `D_z`

Their values are the normalisers `Env.Rt`, `Env.Ft`, `Env.Ht` that the laws of §6.2 and §6.3 use.
-/

open Finset

namespace TwoStars

open Env State

variable (S : State)

/-- the elements of the edges from `y` to the numbers `gs` -/
def lenEls (gs : List ℤ) (y : ℤ) : Finset Elem := (gs.map fun g => ((true, |y - g|) : Elem)).toFinset

theorem prod_lenEls (gs : List ℤ) (y : ℤ) (nd : (Env.lens gs y).Nodup) :
    term S (lenEls gs y) = S.env.prodS gs y := by
  have nd' : (gs.map fun g => ((true, |y - g|) : Elem)).Nodup := by
    have : (gs.map fun g => ((true, |y - g|) : Elem)) = (Env.lens gs y).map fun l => (true, l) := by
      unfold Env.lens; rw [List.map_map]; rfl
    rw [this]
    exact nd.map fun _ _ h => (Prod.mk.inj h).2
  unfold term lenEls
  rw [List.prod_toFinset _ nd', List.map_map]
  unfold Env.prodS Env.lens
  rw [List.map_map]
  rfl

theorem num_notin (gs : List ℤ) (y x : ℤ) : ((false, x) : Elem) ∉ lenEls gs y := by
  unfold lenEls
  rw [List.mem_toFinset, List.mem_map]
  rintro ⟨g, _, h⟩
  exact Bool.noConfusion (Prod.mk.inj h).1

/-- `R(g, g')`: terms with coinciding lengths are left out -/
noncomputable def testR (gs : List ℤ) : CTest ℤ where
  J := (X S.M).filter fun y => (Env.lens gs y).Nodup
  κ y := h S.M S.w S.z y / S.n'
  F y := insert (false, y) (lenEls gs y)

theorem testR_ev (gs : List ℤ) : (testR S gs).ev S = S.env.Rt gs := by
  show ∑ y ∈ (X S.M).filter _, h S.M S.w S.z y / S.n' * term S (insert (false, y) (lenEls gs y))
    = ∑ y ∈ X S.M, S.env.top gs y
  rw [sum_filter]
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

/-- `F_x(g, g')` -/
noncomputable def testF (x : ℤ) (gs : List ℤ) : CTest ℤ where
  J := (X S.M).filter fun y => (|x - y| :: Env.lens gs y).Nodup
  κ y := k S.M S.w S.z x y
  F y := insert (false, y) (insert (true, |x - y|) (lenEls gs y))

theorem testF_ev (x : ℤ) (gs : List ℤ) : (testF S x gs).ev S = S.env.Ft x gs := by
  show ∑ y ∈ (X S.M).filter _, k S.M S.w S.z x y * term S (insert (false, y) (insert (true, |x - y|) (lenEls gs y)))
    = ∑ y ∈ X S.M, S.env.child gs x y
  rw [sum_filter]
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

/-- `H_ℓ(g, g')`: ordered pairs `x, y` at distance `ℓ` -/
noncomputable def testH (l : ℤ) (gs : List ℤ) : CTest (ℤ × ℤ) where
  J := (X S.M ×ˢ X S.M).filter fun p => |p.1 - p.2| = l ∧ (l :: Env.lens gs p.1).Nodup
  κ p := k S.M S.w S.z p.1 p.2 / b S.M S.w S.z l
  F p := insert (false, p.1) (insert (false, p.2) (lenEls gs p.1))

theorem testH_ev (l : ℤ) (l0 : 0 < l) (gs : List ℤ) : (testH S l gs).ev S = S.env.Ht l gs := by
  show ∑ p ∈ (X S.M ×ˢ X S.M).filter _, k S.M S.w S.z p.1 p.2 / b S.M S.w S.z l
      * term S (insert (false, p.1) (insert (false, p.2) (lenEls gs p.1)))
    = ∑ x ∈ X S.M, ∑ y ∈ X S.M, _
  rw [sum_filter, sum_product]
  refine sum_congr rfl fun x _ => sum_congr rfl fun y _ => ?_
  change _ = if |x - y| = l then k S.M S.w S.z x y / b S.M S.w S.z l * S.env.ιN x * S.env.ιN y
    * S.env.prodS gs x * (if (l :: Env.lens gs x).Nodup then 1 else 0) else 0
  by_cases a : |x - y| = l
  swap
  · rw [if_neg a, if_neg fun h => a h.1]
  rw [if_pos a]
  by_cases nd : (l :: Env.lens gs x).Nodup
  swap
  · rw [if_neg nd, mul_zero, if_neg fun h => nd h.2]
  rw [if_pos ⟨a, nd⟩, if_pos nd]
  rw [List.nodup_cons] at nd
  have xy : x ≠ y := fun q => by rw [q, sub_self, abs_zero] at a; omega
  have n2 : ((false, y) : Elem) ∉ lenEls gs x := num_notin gs x y
  have n1 : ((false, x) : Elem) ∉ insert (false, y) (lenEls gs x) := by
    rw [mem_insert, not_or]
    exact ⟨fun h => xy (Prod.mk.inj h).2, num_notin gs x x⟩
  unfold term
  rw [prod_insert n1, prod_insert n2]
  change _ * (S.env.ιN x * (S.env.ιN y * term S (lenEls gs x))) = _
  rw [prod_lenEls S gs x nd.2]
  ring

/-- `D_z`: the available long lengths -/
noncomputable def testD (z : ℤ) : CTest ℤ where
  J := (Finset.Ioo 0 S.M).filter fun l => S.M - l ≤ z
  κ l := b S.M S.w S.z l / S.n'
  F l := {(true, l)}

end TwoStars
