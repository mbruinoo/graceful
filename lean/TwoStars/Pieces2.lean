import TwoStars.Setup2

/-!
# One tree: the sequence of pieces
-/

open Finset SimpleGraph

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

namespace Ctx

include X

noncomputable def len : ℕ := X.D.cut.order.length

noncomputable def top (i : Fin X.len) : V := X.D.cut.order[i.1]'i.2

theorem top_mem (i : Fin X.len) : X.top i ∈ X.tp :=
  (X.D.cut.mem_order).1 (List.getElem_mem _)

theorem top_inj : Function.Injective X.top := fun a b h =>
  Fin.ext ((X.D.cut.order_nodup.getElem_inj_iff).1 h)

theorem image_top : univ.image X.top = X.tp := by
  ext t
  rw [mem_image]
  constructor
  · rintro ⟨i, _, rfl⟩; exact X.top_mem i
  · intro h
    obtain ⟨i, hi, e⟩ := List.mem_iff_getElem.1 (X.D.cut.mem_order.2 h)
    exact ⟨⟨i, hi⟩, mem_univ _, e⟩

noncomputable def O (i : Fin X.len) : X.D.R.Order X.D.cut.S' (X.top i) :=
  Classical.choice (X.D.R.exists_order (mem_filter.1 (X.top_mem i)).2.1)

theorem O_card (i : Fin X.len) : (X.O i).k = (X.pc (X.top i)).card := (X.O i).card

theorem sum_sizes : ∑ i : Fin X.len, (X.O i).k = ∑ t ∈ X.tp, (X.pc t).card := by
  rw [← X.image_top, sum_image fun a _ b _ h => X.top_inj h]
  exact sum_congr rfl fun i _ => X.O_card i

def dummy : Piece := ⟨1, fun _ => 0, fun _ => Nat.succ_pos _, fun _ => []⟩

/-- the `i`-th piece, given the numbers of `S` -/
noncomputable def Cs (f : V → ℤ) (i : ℕ) : Piece :=
  if h : i < X.len then X.D.cut.toPiece f (X.O ⟨i, h⟩) else dummy

noncomputable def rr (i : ℕ) : ℕ := if h : i < X.len then X.D.cut.second (X.O ⟨i, h⟩) else 1

theorem Cs_eq (f : V → ℤ) {i : ℕ} (h : i < X.len) : X.Cs f i = X.D.cut.toPiece f (X.O ⟨i, h⟩) := dif_pos h

theorem size_eq (f : V → ℤ) {i : ℕ} (h : i < X.len) : (X.Cs f i).size = (X.O ⟨i, h⟩).k := by
  rw [X.Cs_eq f h]; rfl

theorem size_pos (f : V → ℤ) (i : ℕ) : 1 ≤ (X.Cs f i).size := by
  by_cases h : i < X.len
  · rw [X.size_eq f h]; exact (X.O _).k0
  · unfold Cs; rw [dif_neg h]; exact le_rfl

/-- the node of the tree at place `j` of piece `i` -/
noncomputable def node (f : V → ℤ) (i : ℕ) (h : i < X.len) (j : Fin (X.Cs f i).size) : V :=
  (X.O ⟨i, h⟩).node (Fin.cast (X.size_eq f h) j)

theorem node_mem (f : V → ℤ) (i : ℕ) (h : i < X.len) (j : Fin (X.Cs f i).size) :
    X.node f i h j ∈ X.pc (X.top ⟨i, h⟩) := ((X.O ⟨i, h⟩).mem _).2 ⟨_, rfl⟩

/-- different places are different nodes -/
theorem node_inj (f : V → ℤ) {i i' : ℕ} (h : i < X.len) (h' : i' < X.len) (j : Fin (X.Cs f i).size)
    (j' : Fin (X.Cs f i').size) (e : X.node f i h j = X.node f i' h' j') : i = i' ∧ j.1 = j'.1 := by
  have a := X.node_mem f i h j
  have b := X.node_mem f i' h' j'
  rw [e] at a
  have ii : i = i' := by
    by_contra ne
    have tn : X.top ⟨i, h⟩ ≠ X.top ⟨i', h'⟩ := fun c => ne (Fin.val_eq_of_eq (X.top_inj c))
    exact disjoint_left.1 (X.D.R.piece_disjoint _ (X.top_mem _) (X.top_mem _) tn) a b
  subst ii
  have := (X.O ⟨i, h⟩).inj e
  exact ⟨rfl, by simpa using congrArg Fin.val this⟩

/-- the places of piece `i` that are cherry nodes -/
noncomputable def Kc (f : V → ℤ) (i : ℕ) : Finset (Fin (X.Cs f i).size) :=
  if h : i < X.len then univ.filter fun j => X.node f i h j ∈ X.D.Cn else ∅

theorem mem_Kc (f : V → ℤ) {i : ℕ} (h : i < X.len) (j : Fin (X.Cs f i).size) :
    j ∈ X.Kc f i ↔ X.node f i h j ∈ X.D.Cn := by
  unfold Kc
  rw [dif_pos h, mem_filter]
  exact ⟨fun a => a.2, fun a => ⟨mem_univ _, a⟩⟩

/-- the nodes of the cherries in piece `i` -/
noncomputable def cn (i : ℕ) : Finset V :=
  if h : i < X.len then X.D.Cn ∩ X.pc (X.top ⟨i, h⟩) else ∅

theorem card_Kc (f : V → ℤ) (i : ℕ) : (X.Kc f i).card = (X.cn i).card := by
  by_cases h : i < X.len
  swap
  · unfold Kc cn; rw [dif_neg h, dif_neg h]; rfl
  have e : (X.Kc f i).image (X.node f i h) = X.cn i := by
    unfold cn
    rw [dif_pos h]
    ext z
    rw [mem_image, mem_inter]
    constructor
    · rintro ⟨j, hj, rfl⟩
      exact ⟨(X.mem_Kc f h j).1 hj, X.node_mem f i h j⟩
    · rintro ⟨a, b⟩
      obtain ⟨j, e⟩ := ((X.O ⟨i, h⟩).mem _).1 b
      have e' : X.node f i h (Fin.cast (X.size_eq f h).symm j) = z := by
        unfold node; rw [← e]; congr 1
      exact ⟨_, (X.mem_Kc f h _).2 (e' ▸ a), e'⟩
  rw [← e, card_image_of_injective]
  exact fun a b c => Fin.ext (X.node_inj f h h a b c).2

theorem cn_disj : (Set.univ : Set ℕ).PairwiseDisjoint X.cn := by
  intro i _ i' _ ne
  refine disjoint_left.2 fun z a b => ?_
  unfold cn at a b
  split at a
  swap
  · exact notMem_empty _ a
  split at b
  swap
  · exact notMem_empty _ b
  next h h' =>
  have tn : X.top ⟨i, h⟩ ≠ X.top ⟨i', h'⟩ := fun c => ne (Fin.val_eq_of_eq (X.top_inj c))
  exact disjoint_left.1 (X.D.R.piece_disjoint _ (X.top_mem _) (X.top_mem _) tn)
    (mem_inter.1 a).2 (mem_inter.1 b).2

/-- every cherry node is in a piece -/
theorem cherry_piece {z : V} (hz : z ∈ X.D.Cn) : ∃ i : Fin X.len, z ∈ X.pc (X.top i) := by
  have zS : z ∉ X.D.cut.S' := by
    intro h
    rcases mem_union.1 h with h | h
    · exact X.D.CnA z hz h
    rcases mem_union.1 h with h | h
    · exact X.D.CnL z hz h
    obtain ⟨c, cn, zc⟩ := mem_biUnion.1 h
    have d := ((mem_lvs G).1 (X.D.twol c cn zc)).2
    have l : (lvs G z).card ≤ G.degree z := by
      rw [← card_neighborFinset_eq_degree]; exact card_filter_le _ _
    have two : 2 ≤ (lvs G z).card := by
      have := (X.D.twoc z hz)
      have := card_le_card (X.D.twol z hz)
      omega
    omega
  obtain ⟨t, tt, m⟩ := X.D.R.piece_cover X.D.cut.S' (X.D.cut.root_S |> fun h => mem_union_left _ h) z zS
  rw [← show X.tp = X.D.R.tops X.D.cut.S' from rfl, ← X.image_top] at tt
  obtain ⟨i, _, e⟩ := mem_image.1 tt
  exact ⟨i, e ▸ m⟩

theorem len_pos : 0 < X.len := by
  have q : 0 < X.D.Cn.card := by
    rw [X.D.cCn]
    unfold qP
    refine Nat.ceil_pos.2 (mul_pos (pow_pos ?_ _) X.large.n0)
    rw [X.large.eps_eq]
    exact inv_pos.2 X.large.X0
  obtain ⟨z, hz⟩ := card_pos.1 q
  obtain ⟨i, _⟩ := X.cherry_piece hz
  exact lt_of_le_of_lt (Nat.zero_le _) i.2

theorem cn_all : (range X.len).biUnion X.cn = X.D.Cn := by
  ext z
  rw [mem_biUnion]
  constructor
  · rintro ⟨i, _, h⟩
    unfold cn at h
    split at h
    exacts [(mem_inter.1 h).1, absurd h (notMem_empty _)]
  · intro h
    obtain ⟨i, m⟩ := X.cherry_piece h
    refine ⟨i.1, mem_range.2 i.2, ?_⟩
    unfold cn
    rw [dif_pos i.2]
    exact mem_inter.2 ⟨h, m⟩

theorem sum_Kc (f : V → ℤ) : ∑ i ∈ range X.len, (X.Kc f i).card = qP c (Fintype.card V) := by
  rw [sum_congr rfl fun i _ => X.card_Kc f i, ← card_biUnion (X.cn_disj.subset (Set.subset_univ _)),
    X.cn_all, X.D.cCn]

theorem sum_Kc_le (f : V → ℤ) {m : ℕ} (h : m ≤ X.len) :
    ∑ i ∈ range m, (X.Kc f i).card ≤ qP c (Fintype.card V) :=
  (sum_le_sum_of_subset (range_mono h)).trans (X.sum_Kc f).le

theorem sum_Cs (f : V → ℤ) : ∑ i ∈ range X.len, (X.Cs f i).size = ∑ t ∈ X.tp, (X.pc t).card := by
  rw [← X.sum_sizes, ← Fin.sum_univ_eq_sum_range (fun i => (X.Cs f i).size)]
  exact sum_congr rfl fun i _ => X.size_eq f i.2

/-! ## shapes -/

theorem shape (f : V → ℤ) (G0 : Finset ℤ) (inj : Set.InjOn f X.Sc) (i : ℕ)
    (gm : ∀ h : i < X.len, ∀ s ∈ X.Sc, (∃ z ∈ X.pc (X.top ⟨i, h⟩), G.Adj z s) → f s ∈ G0) :
    Shape2 G0 (X.Cs f i) (X.rr i) := by
  unfold Cs rr
  split
  · next h =>
    exact X.D.cut.shape f (X.top_mem _) (X.O ⟨i, h⟩) G0 (gm h) inj
  · next h =>
    refine ⟨fun _ => ?_, Nat.one_pos, fun _ _ _ _ => rfl, fun c => ?_⟩
    · exact mem_insert_self _ _
    · exact absurd c (Nat.lt_irrefl 1)

/-- does piece `i` touch a special node? -/
def touch (i : ℕ) : Prop := ∃ h : i < X.len, ∃ z ∈ X.pc (X.top ⟨i, h⟩), ∃ e ∈ X.D.F.E, G.Adj z e

/-- the pieces that touch special nodes, without the last one -/
noncomputable def sp : Finset ℕ := by
  classical
  exact (range (X.len - 1)).filter X.touch

theorem sp_sub : X.sp ⊆ range (X.len - 1) := by
  classical
  unfold sp; exact filter_subset _ _

/-- there are few of them, among all pieces -/
theorem card_sp (Δ : ℕ) (hΔ : ∀ s ∈ X.D.F.E, ((G.neighborFinset s).filter (· ∉ X.Xl)).card ≤ Δ) :
    X.sp.card ≤ 4 * Δ := by
  classical
  set T : Finset V := (univ.filter fun i : Fin X.len => X.touch i.1).image X.top with hT
  have c1 : X.sp.card ≤ T.card := by
    have : X.sp ⊆ (univ.filter fun i : Fin X.len => X.touch i.1).image Fin.val := by
      intro i hi
      unfold sp at hi
      obtain ⟨_, t⟩ := mem_filter.1 hi
      obtain ⟨h, _⟩ := id t
      exact mem_image.2 ⟨⟨i, h⟩, mem_filter.2 ⟨mem_univ _, t⟩, rfl⟩
    refine (card_le_card this).trans (card_image_le.trans (le_of_eq ?_))
    rw [hT, card_image_of_injective _ X.top_inj]
  refine c1.trans ((X.D.cut.card_special X.D.F.E X.D.EA Δ hΔ T (fun t ht => ?_) fun t ht => ?_).trans
    (Nat.mul_le_mul_right _ X.D.F.cE))
  · obtain ⟨i, _, rfl⟩ := mem_image.1 ht
    exact X.top_mem i
  · obtain ⟨i, hi, rfl⟩ := mem_image.1 ht
    obtain ⟨_, z, zm, e, eE, a⟩ := (mem_filter.1 hi).2
    exact ⟨z, zm, e, eE, a⟩

end Ctx

end TwoStars
