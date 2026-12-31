import TwoStars.Frame3
import TwoStars.Rooting
import TwoStars.Statement

/-!
# §3: the special nodes, from the hypotheses of the theorem
-/

open Finset SimpleGraph

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]

theorem leaf_list (u : V) (k : ℕ) (h : k ≤ leaves G u) :
    ∃ l : List V, l.length = k ∧ l.Nodup ∧ ∀ w ∈ l, LeafAt G u w := by
  set S := (G.neighborFinset u).filter fun w => G.degree w = 1 with hS
  refine ⟨S.toList.take k, ?_, S.nodup_toList.sublist (List.take_sublist _ _), fun w hw => ?_⟩
  · rw [List.length_take, length_toList]
    exact min_eq_left h
  · have := mem_toList.1 (List.mem_of_mem_take hw)
    rw [hS, mem_filter, mem_neighborFinset] at this
    exact this

theorem two_le_degree {x a b : V} (ha : G.Adj x a) (hb : G.Adj x b) (ne : a ≠ b) : 2 ≤ G.degree x := by
  rw [← card_neighborFinset_eq_degree]
  refine one_lt_card.2 ⟨a, ?_, b, ?_, ne⟩
  · exact (mem_neighborFinset ..).2 ha
  · exact (mem_neighborFinset ..).2 hb

theorem exists_frame (hT : G.IsTree) (u v : V) (uv' : u ≠ v) (lu : 4 ≤ leaves G u) (lv : 4 ≤ leaves G v)
    (w : V) (wu : w ≠ u) (wv : w ≠ v) (lw : 2 ≤ leaves G w) (n24 : 24 ≤ Fintype.card V) :
    Nonempty (Frame G u v) ∨ Nonempty (Frame G v u) := by
  obtain ⟨lU, lUl, lUn, lUa⟩ := leaf_list u 4 lu
  obtain ⟨lV, lVl, lVn, lVa⟩ := leaf_list v 4 lv
  obtain ⟨a, b, c, d, rfl⟩ : ∃ a b c d, lU = [a, b, c, d] := by
    match lU, lUl with
    | [a, b, c, d], _ => exact ⟨a, b, c, d, rfl⟩
  obtain ⟨a', b', c', d', rfl⟩ : ∃ a b c d, lV = [a, b, c, d] := by
    match lV, lVl with
    | [a, b, c, d], _ => exact ⟨a, b, c, d, rfl⟩
  have du : G.degree u ≠ 1 := by
    have h1 := lUa a (by simp)
    have h2 := lUa b (by simp)
    have : a ≠ b := by
      simp only [List.nodup_cons, List.mem_cons, not_or] at lUn
      exact lUn.1.1
    have := two_le_degree h1.1 h2.1 this
    omega
  have dv : G.degree v ≠ 1 := by
    have h1 := lVa a' (by simp)
    have h2 := lVa b' (by simp)
    have : a' ≠ b' := by
      simp only [List.nodup_cons, List.mem_cons, not_or] at lVn
      exact lVn.1.1
    have := two_le_degree h1.1 h2.1 this
    omega
  by_cases uv : G.Adj u v
  · have : a ≠ b := by
      simp only [List.nodup_cons, List.mem_cons, not_or] at lUn
      exact lUn.1.1
    exact Or.inl (frame_adj u v uv du dv (by omega) a b (lUa a (by simp)) (lUa b (by simp)) this)
  obtain ⟨R, hR⟩ := exists_rooted G hT u
  -- a leaf of `w`, not equal to a given node
  obtain ⟨lW, lWl, lWn, lWa⟩ := leaf_list w 2 lw
  obtain ⟨e, f, rfl⟩ : ∃ e f, lW = [e, f] := by
    match lW, lWl with
    | [e, f], _ => exact ⟨e, f, rfl⟩
  have leafw : ∀ t : V, ∃ z, LeafAt G w z ∧ z ≠ t := by
    intro t
    by_cases h : e = t
    · refine ⟨f, lWa f (by simp), fun c => ?_⟩
      simp only [List.nodup_cons, List.mem_cons] at lWn
      exact lWn.1 (Or.inl (h.trans c.symm))
    · exact ⟨e, lWa e (by simp), h⟩
  have rroot : R.root = u := hR.1
  have adj : ∀ z, z ≠ u → G.Adj z (R.par z) := fun z hz => (hR.2 _ _).2 (Or.inl ⟨rroot ▸ hz, rfl⟩)
  have step : ∀ z, z ≠ u → R.d (R.par z) + 1 = R.d z := fun z hz => R.d_par z (rroot ▸ hz)
  have d0 : ∀ z, R.d z = 0 ↔ z = u := by
    intro z
    constructor
    · intro h
      by_contra ne
      have := step z ne
      omega
    · rintro rfl
      rw [← rroot]; exact R.d_root
  -- the ancestor of `w` at a given depth
  have depth : ∀ m, m ≤ R.d w → R.d (R.par^[m] w) = R.d w - m := by
    intro m
    induction m with
    | zero => intro _; simp
    | succ m ih =>
      intro h
      have q := ih (by omega)
      have ne : R.par^[m] w ≠ u := fun c => by rw [(d0 _).2 c] at q; omega
      have := step _ ne
      rw [Function.iterate_succ_apply']
      omega
  set anc : ℕ → V := fun k => R.par^[R.d w - k] w with hanc
  have danc : ∀ k, k ≤ R.d w → R.d (anc k) = k := fun k h => by
    have := depth (R.d w - k) (by omega)
    simp only [hanc]
    omega
  have nu : ∀ k, 1 ≤ k → k ≤ R.d w → anc k ≠ u := fun k h1 h2 c => by
    have := (d0 _).2 c
    rw [danc k h2] at this
    omega
  have link : ∀ k, k + 1 ≤ R.d w → G.Adj (anc k) (anc (k+1)) := fun k h => by
    have e : R.par (anc (k+1)) = anc k := by
      simp only [hanc]
      rw [show R.d w - k = (R.d w - (k+1)) + 1 by omega, Function.iterate_succ_apply']
    exact e ▸ (adj _ (nu _ (by omega) h)).symm
  have top : anc (R.d w) = w := by simp [hanc]
  have a0 : anc 0 = u := (d0 _).1 (danc 0 (Nat.zero_le _))
  -- a path `u₀ — x — x'` with `x'` not `u` or `v`
  have go : ∀ (u0 v0 x x' : V) (a b c d g : V), ¬ G.Adj u0 v0 → u0 ≠ v0 → G.Adj u0 x → G.Adj x x' → x' ≠ u0 →
      x' ≠ v0 → G.degree u0 ≠ 1 → G.degree v0 ≠ 1 → LeafAt G u0 a → LeafAt G u0 b → LeafAt G u0 c →
      LeafAt G u0 d → LeafAt G v0 g → [a, b, c, d].Nodup → Nonempty (Frame G u0 v0) := by
    intro u0 v0 x x' a b c d g n n' ux xx x'u x'v d1 d2 la lb lc ld lg nd
    have dx : G.degree x ≠ 1 := by
      have := two_le_degree ux.symm xx x'u.symm
      omega
    have ne : ∀ {h z : V}, LeafAt G h z → h ≠ x → z ≠ x' := by
      intro h z l hx q
      exact hx (leafAt_only l x (q ▸ xx.symm)).symm
    have xu : u0 ≠ x := ux.ne
    have vx : v0 ≠ x := fun h => n (h ▸ ux)
    exact frame_far hT u0 v0 x x' n n' ux xx x'u x'v d1 d2 dx n24 a b c d g la lb lc ld lg nd
      ⟨ne la xu, ne lb xu, ne lc xu, ne ld xu, ne lg vx⟩
  have vu : v ≠ u := uv'.symm
  have dw1 : 1 ≤ R.d w := by
    have := (d0 w).not.2 wu
    omega
  have dv0 : R.d v ≠ 1 := fun h => by
    have := step v vu
    have : R.par v = u := (d0 _).1 (by omega)
    exact uv (this ▸ (adj v vu).symm)
  have ux : G.Adj u (anc 1) := a0 ▸ link 0 dw1
  have xv : anc 1 ≠ v := fun c => dv0 (c ▸ danc 1 dw1)
  have U : ∀ x', G.Adj (anc 1) x' → x' ≠ u → x' ≠ v → Nonempty (Frame G u v) ∨ Nonempty (Frame G v u) :=
    fun x' h1 h2 h3 => Or.inl (go u v (anc 1) x' a b c d a' uv uv' ux h1 h2 h3 du dv (lUa a (by simp))
      (lUa b (by simp)) (lUa c (by simp)) (lUa d (by simp)) (lVa a' (by simp)) lUn)
  rcases Nat.lt_or_ge 1 (R.d w) with two | one
  swap
  · have : anc 1 = w := by rw [show (1:ℕ) = R.d w by omega]; exact top
    obtain ⟨z, lz, zu⟩ := leafw u
    have zv : z ≠ v := fun c => dv (c ▸ lz.2)
    exact U z (this ▸ lz.1) zu zv
  by_cases c2v : anc 2 ≠ v
  · exact U _ (link 1 two) (nu 2 (by omega) two) c2v
  rw [not_not] at c2v
  -- the path goes on through `v`
  have three : 3 ≤ R.d w := by
    by_contra h
    have : anc 2 = w := by rw [show (2:ℕ) = R.d w by omega]; exact top
    exact wv (this.symm.trans c2v)
  have vy : G.Adj v (anc 3) := c2v ▸ link 2 three
  have yu : anc 3 ≠ u := nu 3 (by omega) three
  have vU : ¬ G.Adj v u := fun h => uv h.symm
  have V' : ∀ x', G.Adj (anc 3) x' → x' ≠ v → x' ≠ u → Nonempty (Frame G u v) ∨ Nonempty (Frame G v u) :=
    fun x' h1 h2 h3 => Or.inr (go v u (anc 3) x' a' b' c' d' a vU uv'.symm vy h1 h2 h3 dv du (lVa a' (by simp))
      (lVa b' (by simp)) (lVa c' (by simp)) (lVa d' (by simp)) (lUa a (by simp)) lVn)
  rcases Nat.lt_or_ge 3 (R.d w) with four | three'
  swap
  · have : anc 3 = w := by rw [show (3:ℕ) = R.d w by omega]; exact top
    obtain ⟨z, lz, zv⟩ := leafw v
    have zu : z ≠ u := fun c => du (c ▸ lz.2)
    exact V' z (this ▸ lz.1) zv zu
  refine V' _ (link 3 four) (fun c => ?_) (nu 4 (by omega) four)
  have h1 := danc 4 four
  have h2 := danc 2 two
  rw [c2v] at h2
  rw [c] at h1
  omega

end TwoStars
