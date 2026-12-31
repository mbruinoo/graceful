import TwoStars.Base

/-!
# §3: cutting a rooted tree into pieces of at most `L` nodes, each touching `S` by at most two edges
-/

open Finset Function

namespace TwoStars

/-- a rooted tree as a parent map with depths -/
structure Rooted (N : Type) where
  par : N → N
  root : N
  d : N → ℕ
  d_root : d root = 0
  par_root : par root = root
  d_par : ∀ x, x ≠ root → d (par x) + 1 = d x

namespace Rooted

variable {N : Type} [Fintype N] [DecidableEq N] (T : Rooted N)

/-- `z` is `x` or below `x` -/
def le (z x : N) : Prop := T.d x ≤ T.d z ∧ T.par^[T.d z - T.d x] z = x

instance (z x : N) : Decidable (T.le z x) := by unfold le; infer_instance

theorem d_iter (z : N) : ∀ i ≤ T.d z, T.d (T.par^[i] z) = T.d z - i := by
  intro i
  induction i with
  | zero => simp
  | succ i ih =>
    intro h
    have e := ih (by omega)
    have ne : T.par^[i] z ≠ T.root := fun q => by rw [q, T.d_root] at e; omega
    have := T.d_par _ ne
    rw [iterate_succ_apply']
    omega

theorem le_refl (z : N) : T.le z z := ⟨Nat.le_refl _, by simp⟩

theorem le_d {z x : N} (h : T.le z x) : T.d x ≤ T.d z := h.1

theorem le_trans {a b c : N} (h : T.le a b) (h' : T.le b c) : T.le a c := by
  refine ⟨h'.1.trans h.1, ?_⟩
  have : T.d a - T.d c = (T.d b - T.d c) + (T.d a - T.d b) := by
    have := h.1; have := h'.1; omega
  rw [this, iterate_add_apply, h.2, h'.2]

/-- two nodes above `z` are comparable -/
theorem le_linear {z x y : N} (h : T.le z x) (h' : T.le z y) (dd : T.d y ≤ T.d x) : T.le x y := by
  refine ⟨dd, ?_⟩
  have : T.d z - T.d y = (T.d x - T.d y) + (T.d z - T.d x) := by
    have := h.1; omega
  have e := h'.2
  rwa [this, iterate_add_apply, h.2] at e

theorem le_eq {x y : N} (h : T.le x y) (dd : T.d x ≤ T.d y) : x = y := by
  have := h.1
  have e := h.2
  rw [show T.d x - T.d y = 0 by omega] at e
  exact e

theorem le_par (x : N) (ne : x ≠ T.root) : T.le x (T.par x) := by
  have := T.d_par x ne
  refine ⟨by omega, ?_⟩
  rw [show T.d x - T.d (T.par x) = 1 by omega]
  rfl

theorem le_root (z : N) : T.le z T.root := by
  refine ⟨by rw [T.d_root]; exact Nat.zero_le _, ?_⟩
  rw [T.d_root, Nat.sub_zero]
  have h := T.d_iter z (T.d z) (Nat.le_refl _)
  rw [Nat.sub_self] at h
  by_contra ne
  have := T.d_par _ ne
  omega

/-- what is left of the subtree of `x` when the nodes of `s` below it are cut off with their subtrees -/
def rem (s : Finset N) (x : N) : Finset N :=
  univ.filter fun z => T.le z x ∧ ∀ y ∈ s, T.le z y → T.le y x → y = x

theorem rem_congr (s s' : Finset N) (x : N) (h : ∀ y, T.d x < T.d y → (y ∈ s ↔ y ∈ s')) :
    T.rem s x = T.rem s' x := by
  unfold rem
  refine filter_congr fun z _ => and_congr_right fun _ => ?_
  have key : ∀ s s' : Finset N, (∀ y, T.d x < T.d y → (y ∈ s → y ∈ s')) →
      (∀ y ∈ s', T.le z y → T.le y x → y = x) → ∀ y ∈ s, T.le z y → T.le y x → y = x := by
    intro s s' imp H y ys a b'
    by_cases c : T.d x < T.d y
    · exact H y (imp y c ys) a b'
    · exact T.le_eq b' (Nat.le_of_not_lt c)
  exact ⟨key s' s fun y c => (h y c).2, key s s' fun y c => (h y c).1⟩

/-- the cut nodes: those whose remaining subtree has more than `L` nodes -/
theorem exists_cut (L : ℕ) : ∃ s : Finset N, ∀ x, x ∈ s ↔ L < (T.rem s x).card := by
  set D := univ.sup T.d with hD
  have dD : ∀ x : N, T.d x ≤ D := fun x => le_sup (mem_univ x)
  have main : ∀ k, ∃ s : Finset N, (∀ x ∈ s, D < T.d x + k)
      ∧ ∀ x, D < T.d x + k → (x ∈ s ↔ L < (T.rem s x).card) := by
    intro k
    induction k with
    | zero => exact ⟨∅, by simp, fun x h => by have := dD x; omega⟩
    | succ k ih =>
      obtain ⟨s, low, H⟩ := ih
      set new := univ.filter (fun x => T.d x + k = D ∧ L < (T.rem s x).card) with hnew
      have same : ∀ x, D < T.d x + (k+1) → T.rem (s ∪ new) x = T.rem s x := by
        intro x hx
        refine T.rem_congr _ _ x fun y c => ⟨fun h => ?_, fun h => mem_union_left _ h⟩
        rcases mem_union.1 h with h | h
        · exact h
        · have := (mem_filter.1 h).2.1
          omega
      refine ⟨s ∪ new, fun x hx => ?_, fun x hx => ?_⟩
      · rcases mem_union.1 hx with h | h
        · have := low x h; omega
        · have := (mem_filter.1 h).2.1; omega
      rw [same x hx, mem_union]
      by_cases c : D < T.d x + k
      · have n : x ∉ new := fun h => by have := (mem_filter.1 h).2.1; omega
        rw [or_iff_left n]
        exact H x c
      · have n : x ∉ s := fun h => c (low x h)
        rw [or_iff_right n, hnew, mem_filter]
        have := dD x
        exact ⟨fun h => h.2.2, fun h => ⟨mem_univ _, by omega, h⟩⟩
  obtain ⟨s, _, H⟩ := main (D+1)
  exact ⟨s, fun x => H x (by omega)⟩

/-- cut nodes have disjoint remainders, so there are few of them -/
theorem card_cut (L : ℕ) (s : Finset N) (hs : ∀ x, x ∈ s ↔ L < (T.rem s x).card) :
    s.card * (L+1) ≤ Fintype.card N := by
  have disj : (s : Set N).PairwiseDisjoint (T.rem s) := by
    intro x xs y ys ne
    rw [Function.onFun, disjoint_left]
    intro z a b'
    obtain ⟨_, a1, a2⟩ := mem_filter.1 a
    obtain ⟨_, b1, b2⟩ := mem_filter.1 b'
    rcases Nat.le_total (T.d y) (T.d x) with c | c
    · exact ne (b2 x xs a1 (T.le_linear a1 b1 c))
    · exact ne (a2 y ys b1 (T.le_linear b1 a1 c)).symm
  have := card_biUnion disj
  have h1 : ∑ x ∈ s, (L+1) ≤ ∑ x ∈ s, (T.rem s x).card :=
    sum_le_sum fun x hx => (hs x).1 hx
  rw [sum_const, smul_eq_mul, ← this] at h1
  exact h1.trans (card_le_univ _)

/-- the children of `x` with a node of `A` at or below them -/
def busy (A : Finset N) (x : N) : Finset N :=
  univ.filter fun c => c ≠ T.root ∧ T.par c = x ∧ ∃ a ∈ A, T.le a c

/-- `A` with every node where two branches towards `A` meet -/
def closure (A : Finset N) : Finset N := A ∪ univ.filter fun x => 2 ≤ (T.busy A x).card

/-- **the closure is at most twice as large** -/
theorem card_closure (A : Finset N) : (T.closure A).card ≤ 2 * A.card := by
  set U := univ.filter fun x => ∃ a ∈ A, T.le a x with hU
  set br := univ.filter fun x => 2 ≤ (T.busy A x).card with hbr
  have brU : br ⊆ U := by
    intro x hx
    have h2 := (mem_filter.1 hx).2
    obtain ⟨c, hc⟩ := card_pos.1 (show 0 < (T.busy A x).card by omega)
    obtain ⟨_, ne, p, a, aA, ac⟩ := mem_filter.1 hc
    exact mem_filter.2 ⟨mem_univ _, a, aA, T.le_trans ac (p ▸ T.le_par c ne)⟩
  have sum : ∑ x ∈ U, (T.busy A x).card = (U.filter fun c => c ≠ T.root).card := by
    have e : (U.filter fun c => c ≠ T.root) = U.biUnion (T.busy A) := by
      ext c
      rw [mem_filter, mem_biUnion]
      constructor
      · rintro ⟨cU, ne⟩
        obtain ⟨_, a, aA, ac⟩ := mem_filter.1 cU
        exact ⟨T.par c, mem_filter.2 ⟨mem_univ _, a, aA, T.le_trans ac (T.le_par c ne)⟩,
          mem_filter.2 ⟨mem_univ _, ne, rfl, a, aA, ac⟩⟩
      · rintro ⟨x, _, hc⟩
        obtain ⟨_, ne, _, a, aA, ac⟩ := mem_filter.1 hc
        exact ⟨mem_filter.2 ⟨mem_univ _, a, aA, ac⟩, ne⟩
    rw [e, card_biUnion]
    intro x _ y _ ne
    rw [Function.onFun, disjoint_left]
    intro c a b'
    exact ne ((mem_filter.1 a).2.2.1.symm.trans (mem_filter.1 b').2.2.1)
  have le : (U.filter fun c => c ≠ T.root).card ≤ U.card := card_filter_le _ _
  -- every `x` in `U` with no busy child is in `A`
  have key : ∀ x ∈ U, 1 + (if x ∈ br then 1 else 0) ≤ (T.busy A x).card + (if x ∈ A then 1 else 0) := by
    intro x xU
    by_cases h : x ∈ br
    · rw [if_pos h]
      have := (mem_filter.1 h).2
      omega
    rw [if_neg h]
    by_cases xA : x ∈ A
    · rw [if_pos xA]; omega
    rw [if_neg xA]
    obtain ⟨_, a, aA, ax⟩ := mem_filter.1 xU
    have ne : a ≠ x := fun q => xA (q ▸ aA)
    have dl : T.d x < T.d a := by
      refine lt_of_le_of_ne ax.1 fun q => ne (T.le_eq ax q.ge)
    set c := T.par^[T.d a - T.d x - 1] a with hc
    have dc : T.d c = T.d x + 1 := by
      rw [hc, T.d_iter a _ (by omega)]; omega
    have cr : c ≠ T.root := fun q => by rw [q, T.d_root] at dc; omega
    have pc : T.par c = x := by
      have e := ax.2
      rw [show T.d a - T.d x = (T.d a - T.d x - 1) + 1 by omega, iterate_succ_apply'] at e
      exact e
    have ac : T.le a c := ⟨by omega, by rw [show T.d a - T.d c = T.d a - T.d x - 1 by omega]⟩
    have : c ∈ T.busy A x := mem_filter.2 ⟨mem_univ _, cr, pc, a, aA, ac⟩
    have := card_pos.2 ⟨c, this⟩
    omega
  have tot := sum_le_sum key
  rw [sum_add_distrib, sum_add_distrib, sum_const, smul_eq_mul, mul_one, sum_ite_mem, sum_ite_mem,
    sum_const, sum_const, smul_eq_mul, smul_eq_mul, mul_one, mul_one, inter_eq_right.2 brU] at tot
  have i := card_le_card (inter_subset_right : U ∩ A ⊆ A)
  have : br.card ≤ A.card := by omega
  unfold closure
  rw [← hbr]
  exact (card_union_le _ _).trans (by omega)

/-- the piece below `t`: the nodes reached from `t` without passing through `S` -/
def piece (S : Finset N) (t : N) : Finset N :=
  univ.filter fun z => T.le z t ∧ ∀ y ∈ S, T.le z y → ¬ T.le y t

/-- the tops of the pieces -/
def tops (S : Finset N) : Finset N := univ.filter fun t => t ∉ S ∧ T.par t ∈ S

theorem piece_card (L : ℕ) (s S : Finset N) (hs : ∀ x, x ∈ s ↔ L < (T.rem s x).card) (sS : s ⊆ S) (t : N)
    (tS : t ∉ S) : (T.piece S t).card ≤ L := by
  have : t ∉ s := fun h => tS (sS h)
  rw [hs] at this
  refine (card_le_card fun z hz => ?_).trans (Nat.le_of_not_lt this)
  obtain ⟨_, a, b'⟩ := mem_filter.1 hz
  exact mem_filter.2 ⟨mem_univ _, a, fun y ys c d => absurd d (b' y (sS ys) c)⟩

/-- every node outside `S` is in exactly one piece -/
theorem piece_cover (S : Finset N) (rS : T.root ∈ S) (z : N) (zS : z ∉ S) :
    ∃ t ∈ T.tops S, z ∈ T.piece S t := by
  -- the highest node above `z` with nothing of `S` on the way
  set good := univ.filter fun t => T.le z t ∧ ∀ y ∈ S, T.le z y → ¬ T.le y t with hg
  have zg : z ∈ good := by
    refine mem_filter.2 ⟨mem_univ _, T.le_refl z, fun y yS a b' => ?_⟩
    have : y = z := T.le_eq b' a.1
    exact zS (this ▸ yS)
  obtain ⟨t, tg, min⟩ := exists_min_image good T.d ⟨z, zg⟩
  obtain ⟨_, zt, clean⟩ := mem_filter.1 tg
  have tS : t ∉ S := fun h => clean t h zt (T.le_refl t)
  have tr : t ≠ T.root := fun q => tS (q ▸ rS)
  refine ⟨t, mem_filter.2 ⟨mem_univ _, tS, ?_⟩, mem_filter.2 ⟨mem_univ _, zt, clean⟩⟩
  by_contra ps
  have : T.par t ∈ good := by
    have zp := T.le_trans zt (T.le_par t tr)
    refine mem_filter.2 ⟨mem_univ _, zp, fun y yS a b' => ?_⟩
    rcases Nat.le_total (T.d t) (T.d y) with c | c
    · exact clean y yS a (T.le_linear a zt c)
    · have ne : y ≠ t := fun q => tS (q ▸ yS)
      have ty : T.le t y := T.le_linear zt a c
      have dl : T.d y < T.d t := lt_of_le_of_ne c fun q => ne (T.le_eq ty q.ge).symm
      have := T.d_par t tr
      have yp : y = T.par t := T.le_eq b' (by omega)
      exact ps (yp ▸ yS)
  have := min _ this
  have := T.d_par t tr
  omega

theorem piece_disjoint (S : Finset N) : (T.tops S : Set N).PairwiseDisjoint (T.piece S) := by
  intro t ht t' ht' ne
  rw [Function.onFun, disjoint_left]
  intro z a b'
  have key : ∀ t t' : N, t ∈ T.tops S → t' ∈ T.tops S → t ≠ t' → T.d t' ≤ T.d t → z ∈ T.piece S t
      → z ∈ T.piece S t' → False := by
    intro t t' ht ht' ne dd a b'
    obtain ⟨_, tS, pS⟩ := mem_filter.1 ht
    obtain ⟨_, zt, _⟩ := mem_filter.1 a
    obtain ⟨_, zt', clean⟩ := mem_filter.1 b'
    have tt : T.le t t' := T.le_linear zt zt' dd
    have dl : T.d t' < T.d t := lt_of_le_of_ne dd fun q => ne (T.le_eq tt q.ge)
    have tr : t ≠ T.root := fun q => by rw [q, T.d_root] at dl; omega
    have dp := T.d_par t tr
    have pt' : T.le (T.par t) t' := T.le_linear (T.le_par t tr) tt (by omega)
    exact clean _ pS (T.le_trans zt (T.le_par t tr)) pt'
  rcases Nat.le_total (T.d t') (T.d t) with c | c
  · exact key t t' ht ht' ne c a b'
  · exact key t' t ht' ht ne.symm c b' a

/-- **a piece has at most one edge down into `S`** -/
theorem one_down (A : Finset N) (rA : T.root ∈ A) (t x y x' y' : N)
    (hx : x ∈ T.piece (T.closure A) t) (hx' : x' ∈ T.piece (T.closure A) t)
    (ys : y ∈ T.closure A) (ys' : y' ∈ T.closure A) (yr : y ≠ T.root) (yr' : y' ≠ T.root)
    (p : T.par y = x) (p' : T.par y' = x') : y = y' := by
  set S := T.closure A with hS
  -- a node of `S` has a node of `A` at or below it
  have below : ∀ s ∈ S, ∃ a ∈ A, T.le a s := by
    intro s hs
    rcases mem_union.1 hs with h | h
    · exact ⟨s, h, T.le_refl s⟩
    have h2 := (mem_filter.1 h).2
    obtain ⟨c, hc⟩ := card_pos.1 (show 0 < (T.busy A s).card by omega)
    obtain ⟨_, ne, pc, a, aA, ac⟩ := mem_filter.1 hc
    exact ⟨a, aA, T.le_trans ac (pc ▸ T.le_par c ne)⟩
  obtain ⟨a, aA, ay⟩ := below y ys
  obtain ⟨a', aA', ay'⟩ := below y' ys'
  have dy := T.d_par y yr
  have dy' := T.d_par y' yr'
  -- a node of a piece has at most one busy child
  have single : ∀ w ∈ T.piece S t, ∀ c ∈ T.busy A w, ∀ c' ∈ T.busy A w, c = c' := by
    intro w hw c hc c' hc'
    have wS : w ∉ S := fun h => (mem_filter.1 hw).2.2 w h (T.le_refl w) (mem_filter.1 hw).2.1
    have : (T.busy A w).card ≤ 1 := by
      by_contra q
      exact wS (mem_union_right _ (mem_filter.2 ⟨mem_univ _, by omega⟩))
    exact card_le_one.1 this c hc c' hc'
  -- the nodes between a node of the piece and `t` are in the piece
  have up : ∀ w ∈ T.piece S t, ∀ v, T.le w v → T.le v t → v ∈ T.piece S t := by
    intro w hw v wv vt
    obtain ⟨_, _, clean⟩ := mem_filter.1 hw
    exact mem_filter.2 ⟨mem_univ _, vt, fun s sS a b' => clean s sS (T.le_trans wv a) b'⟩
  -- if one parent is above the other, the two nodes of `S` are the same
  have key : ∀ x x' y y' a', x ∈ T.piece S t → x' ∈ T.piece S t → y' ∈ S → y ∈ S → y ≠ T.root → y' ≠ T.root
      → T.par y = x → T.par y' = x' → a' ∈ A → T.le a' y' → (∃ a ∈ A, T.le a y) → T.le x' x → y = y' := by
    intro x x' y y' a' hx hx' ys' ys yr yr' p p' aA' ay' ⟨a, aA, ay⟩ x'x
    have dy := T.d_par y yr
    have dy' := T.d_par y' yr'
    have xt : T.le x t := (mem_filter.1 hx).2.1
    have yx : T.le y x := p ▸ T.le_par y yr
    have y'x' : T.le y' x' := p' ▸ T.le_par y' yr'
    by_cases e : x' = x
    · refine single x hx y (mem_filter.2 ⟨mem_univ _, yr, p, a, aA, ay⟩) y'
        (mem_filter.2 ⟨mem_univ _, yr', p'.trans e, a', aA', ay'⟩)
    exfalso
    have dl : T.d x < T.d x' := lt_of_le_of_ne x'x.1 fun q => e (T.le_eq x'x q.ge)
    set c := T.par^[T.d x' - T.d x - 1] x' with hc
    have dc : T.d c = T.d x + 1 := by rw [hc, T.d_iter x' _ (by omega)]; omega
    have cr : c ≠ T.root := fun q => by rw [q, T.d_root] at dc; omega
    have pc : T.par c = x := by
      have e' := x'x.2
      rw [show T.d x' - T.d x = (T.d x' - T.d x - 1) + 1 by omega, iterate_succ_apply'] at e'
      exact e'
    have x'c : T.le x' c := ⟨by omega, by rw [show T.d x' - T.d c = T.d x' - T.d x - 1 by omega]⟩
    have cP : c ∈ T.piece S t := up x' hx' c x'c (T.le_trans (pc ▸ T.le_par c cr) xt)
    have cb : c ∈ T.busy A x :=
      mem_filter.2 ⟨mem_univ _, cr, pc, a', aA', T.le_trans ay' (T.le_trans y'x' x'c)⟩
    have yc := single x hx y (mem_filter.2 ⟨mem_univ _, yr, p, a, aA, ay⟩) c cb
    have cS : c ∉ S := fun h => (mem_filter.1 cP).2.2 c h (T.le_refl c) (mem_filter.1 cP).2.1
    exact cS (yc ▸ ys)
  -- two nodes of the piece with unrelated ancestors would meet at a node with two busy children
  have xt : T.le x t := (mem_filter.1 hx).2.1
  have xt' : T.le x' t := (mem_filter.1 hx').2.1
  -- the lowest common ancestor
  set com := univ.filter fun w => T.le x w ∧ T.le x' w with hcom
  obtain ⟨m, mc, max⟩ := exists_max_image com T.d ⟨t, mem_filter.2 ⟨mem_univ _, xt, xt'⟩⟩
  obtain ⟨_, xm, x'm⟩ := mem_filter.1 mc
  have mt : T.le m t := T.le_linear xm xt (max t (mem_filter.2 ⟨mem_univ _, xt, xt'⟩))
  have mP : m ∈ T.piece S t := up x hx m xm mt
  by_cases e1 : m = x
  · exact key x x' y y' a' hx hx' ys' ys yr yr' p p' aA' ay' ⟨a, aA, ay⟩ (e1 ▸ x'm)
  by_cases e2 : m = x'
  · exact (key x' x y' y a hx' hx ys ys' yr' yr p' p aA ay ⟨a', aA', ay'⟩ (e2 ▸ xm)).symm
  exfalso
  have child : ∀ w, T.le w m → m ≠ w → ∃ c, c ≠ T.root ∧ T.par c = m ∧ T.le w c ∧ T.d c = T.d m + 1 := by
    intro w wm ne
    have dl : T.d m < T.d w := lt_of_le_of_ne wm.1 fun q => ne (T.le_eq wm q.ge).symm
    set c := T.par^[T.d w - T.d m - 1] w with hc
    have dc : T.d c = T.d m + 1 := by rw [hc, T.d_iter w _ (by omega)]; omega
    refine ⟨c, fun q => by rw [q, T.d_root] at dc; omega, ?_, ⟨by omega, by rw [show T.d w - T.d c = T.d w - T.d m - 1 by omega]⟩, dc⟩
    have e' := wm.2
    rw [show T.d w - T.d m = (T.d w - T.d m - 1) + 1 by omega, iterate_succ_apply'] at e'
    exact e'
  obtain ⟨c, cr, pc, xc, dc⟩ := child x xm e1
  obtain ⟨c', cr', pc', xc', dc'⟩ := child x' x'm e2
  have b1 : c ∈ T.busy A m := mem_filter.2 ⟨mem_univ _, cr, pc, a, aA,
    T.le_trans ay (T.le_trans (p ▸ T.le_par y yr) xc)⟩
  have b2 : c' ∈ T.busy A m := mem_filter.2 ⟨mem_univ _, cr', pc', a', aA',
    T.le_trans ay' (T.le_trans (p' ▸ T.le_par y' yr') xc')⟩
  have cc := single m mP c b1 c' b2
  have : c ∈ com := mem_filter.2 ⟨mem_univ _, xc, cc ▸ xc'⟩
  have := max c this
  omega

end Rooted

end TwoStars
