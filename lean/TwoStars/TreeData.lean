import TwoStars.PieceList
import TwoStars.Rooting
import TwoStars.Frame4

/-!
# What is fixed by the tree alone: special nodes, cherries, `S`, the pieces
-/

open Finset SimpleGraph

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- the leaves at `w` -/
def lvs (w : V) : Finset V := (G.neighborFinset w).filter fun x => G.degree x = 1

structure TreeData (u v : V) (L q : ℕ) where
  F : Frame G u v
  R : Rooted V
  root : R.root = u
  A : Finset V
  Cn : Finset V
  two : V → Finset V
  cut : Cut G R A (lvs G u ∪ lvs G v ∪ Cn.biUnion two)
  EA : F.E ⊆ R.closure A
  cS : (R.closure A).card ≤ 2 * (Fintype.card V / (L+1) + 4)
  size : ∀ t ∈ R.tops cut.S', (R.piece cut.S' t).card ≤ L
  cCn : Cn.card = q
  CnA : ∀ c ∈ Cn, c ∉ R.closure A
  twoc : ∀ c ∈ Cn, (two c).card = 2
  twol : ∀ c ∈ Cn, two c ⊆ lvs G c
  CnL : ∀ c ∈ Cn, c ∉ lvs G u ∪ lvs G v

theorem mem_lvs {w x : V} : x ∈ lvs G w ↔ G.Adj w x ∧ G.degree x = 1 := by
  rw [lvs, mem_filter, mem_neighborFinset]

theorem leaves_eq (w : V) : leaves G w = (lvs G w).card := rfl

theorem deg_one_only {x a b : V} (d : G.degree x = 1) (ha : G.Adj x a) (hb : G.Adj x b) : a = b := by
  rw [← card_neighborFinset_eq_degree] at d
  obtain ⟨z, hz⟩ := card_eq_one.1 d
  have h1 : a ∈ G.neighborFinset x := (mem_neighborFinset ..).2 ha
  have h2 : b ∈ G.neighborFinset x := (mem_neighborFinset ..).2 hb
  rw [hz, mem_singleton] at h1 h2
  exact h1.trans h2.symm

theorem exists_treeData (hT : G.IsTree) (u v : V) (F : Frame G u v) (L q : ℕ) (L1 : 1 ≤ L)
    (du : 2 ≤ G.degree u)
    (many : q + 2 * (Fintype.card V / (L+1) + 4) + 4
      ≤ (univ.filter fun w => w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w).card) :
    Nonempty (TreeData G u v L q) := by
  obtain ⟨R, root, adj⟩ := exists_rooted G hT u
  obtain ⟨s, hs⟩ := R.exists_cut L
  set A := s ∪ F.E with hA
  -- leaves are not in the closure
  have nochild : ∀ x : V, G.degree x = 1 → x ≠ R.root → ∀ c, c ≠ R.root → R.par c ≠ x := by
    intro x dx xr c cr h
    have a1 : G.Adj x c := (adj _ _).2 (Or.inr ⟨root ▸ cr, h⟩)
    have a2 : G.Adj x (R.par x) := (adj _ _).2 (Or.inl ⟨root ▸ xr, rfl⟩)
    have e := deg_one_only G dx a1 a2
    have d1 := R.d_par c cr
    have d2 := R.d_par x xr
    rw [h] at d1
    rw [← e] at d2
    omega
  have below : ∀ x : V, G.degree x = 1 → x ≠ R.root → ∀ z, R.le z x → z = x := by
    intro x dx xr z h
    obtain ⟨d, e⟩ := h
    by_contra ne
    have pos : R.d z - R.d x ≠ 0 := fun c => by rw [c] at e; exact ne e
    obtain ⟨k, hk⟩ := Nat.exists_eq_succ_of_ne_zero pos
    rw [hk, Function.iterate_succ_apply'] at e
    refine nochild x dx xr _ (fun c => ?_) e
    rw [c, R.par_root] at e
    exact xr e.symm
  have notcl : ∀ x : V, G.degree x = 1 → x ≠ R.root → x ∉ F.E → x ∉ R.closure A := by
    intro x dx xr xE h
    have xs : x ∉ s := by
      intro c
      have : (R.rem s x).card ≤ 1 := by
        refine card_le_one.2 fun a ha b hb => ?_
        rw [below x dx xr a (mem_filter.1 ha).2.1, below x dx xr b (mem_filter.1 hb).2.1]
      have := (hs x).1 c
      omega
    rcases mem_union.1 h with h | h
    · rcases mem_union.1 h with h | h
      exacts [xs h, xE h]
    · have : R.busy A x = ∅ := by
        refine filter_eq_empty_iff.2 fun c _ ⟨cr, pc, _⟩ => nochild x dx xr c cr pc
      have c := (mem_filter.1 h).2
      rw [this, card_empty] at c
      omega
  have EA : F.E ⊆ R.closure A := fun x hx => mem_union_left _ (mem_union_right _ hx)
  have cS : (R.closure A).card ≤ 2 * (Fintype.card V / (L+1) + 4) := by
    refine (R.card_closure A).trans (Nat.mul_le_mul_left 2 ?_)
    refine (card_union_le _ _).trans (Nat.add_le_add ?_ F.cE)
    exact (Nat.le_div_iff_mul_le (by omega)).2 (R.card_cut L s hs)
  -- the cherry nodes
  set near := F.E.biUnion (fun e => if G.degree e = 1 then G.neighborFinset e else ∅) with hnear
  have cnear : near.card ≤ 4 := by
    refine card_biUnion_le.trans ?_
    refine (sum_le_card_nsmul _ _ 1 fun e _ => ?_).trans (by rw [smul_eq_mul, mul_one]; exact F.cE)
    split
    · next d => rw [card_neighborFinset_eq_degree, d]
    · simp
  set Cand := univ.filter fun w => w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w with hC
  have room : q ≤ (Cand \ (R.closure A ∪ near)).card := by
    have h1 := card_le_card_sdiff_add_card (s := Cand) (t := R.closure A ∪ near)
    have h2 := card_union_le (R.closure A) near
    omega
  obtain ⟨Cn, sub, cCn⟩ := exists_subset_card_eq room
  have pick : ∀ c : V, ∃ t : Finset V, 2 ≤ leaves G c → t ⊆ lvs G c ∧ t.card = 2 := by
    intro c
    by_cases h : 2 ≤ leaves G c
    · obtain ⟨t, a, b⟩ := exists_subset_card_eq (show 2 ≤ (lvs G c).card from h)
      exact ⟨t, fun _ => ⟨a, b⟩⟩
    · exact ⟨∅, fun x => absurd x h⟩
  choose two htwo using pick
  have cand : ∀ c ∈ Cn, c ≠ u ∧ c ≠ v ∧ 2 ≤ leaves G c ∧ c ∉ R.closure A ∧ c ∉ near := by
    intro c hc
    obtain ⟨a, b⟩ := Finset.mem_sdiff.1 (sub hc)
    rw [mem_union, not_or] at b
    obtain ⟨_, x, y, z⟩ := mem_filter.1 a
    exact ⟨x, y, z, b.1, b.2⟩
  have uE := F.uE
  have vE := F.vE
  -- what is taken out of the pieces
  set Xl := lvs G u ∪ lvs G v ∪ Cn.biUnion two with hXl
  have Xleaf : ∀ x ∈ Xl, G.degree x = 1 ∧ x ∉ F.E := by
    intro x hx
    rcases mem_union.1 hx with h | h
    · rcases mem_union.1 h with h | h
      · obtain ⟨a, d⟩ := (mem_lvs G).1 h
        exact ⟨d, fun c => (F.Eleaf x c).1 ⟨a, d⟩⟩
      · obtain ⟨a, d⟩ := (mem_lvs G).1 h
        exact ⟨d, fun c => (F.Eleaf x c).2 ⟨a, d⟩⟩
    · obtain ⟨c, hc, h⟩ := mem_biUnion.1 h
      obtain ⟨_, _, l, _, nn⟩ := cand c hc
      obtain ⟨a, d⟩ := (mem_lvs G).1 ((htwo c l).1 h)
      refine ⟨d, fun xE => nn (mem_biUnion.2 ⟨x, xE, ?_⟩)⟩
      rw [if_pos d, mem_neighborFinset]
      exact a.symm
  have dis : Disjoint Xl (R.closure A) := by
    refine disjoint_left.2 fun x hx => ?_
    obtain ⟨d, xE⟩ := Xleaf x hx
    exact notcl x d (fun c => xE (by rw [c, root]; exact uE)) xE
  have cut : Cut G R A Xl :=
    { adj := fun a b => by rw [root]; exact adj a b
      rA := by rw [root]; exact mem_union_right _ uE
      leaf := fun x hx => (Xleaf x hx).1
      dis := dis }
  refine ⟨{ F := F, R := R, root := root, A := A, Cn := Cn, two := two, cut := cut, EA := EA, cS := cS,
            size := fun t ht => ?_, cCn := cCn, CnA := fun c hc => (cand c hc).2.2.2.1,
            twoc := fun c hc => (htwo c (cand c hc).2.2.1).2, twol := fun c hc => (htwo c (cand c hc).2.2.1).1,
            CnL := fun c hc h => ?_ }⟩
  · have tS : t ∉ cut.S' := (mem_filter.1 ht).2.1
    refine R.piece_card L s _ hs (fun x hx => ?_) t tS
    exact mem_union_left _ (mem_union_left _ (mem_union_left _ hx))
  · have d1 : G.degree c = 1 := by
      rcases mem_union.1 h with h | h <;> exact ((mem_lvs G).1 h).2
    have l := (cand c hc).2.2.1
    have : (lvs G c).card ≤ G.degree c := by
      rw [← card_neighborFinset_eq_degree]; exact card_filter_le _ _
    rw [leaves_eq] at l
    omega

end TwoStars
