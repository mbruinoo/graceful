import Lobster4.Graph

/-!
# README §43.6 as a statement about trees: Lemma 2 for graphs

`InClass L G` is the class of §43.6, said with Mathlib's graphs and paths.  `exists_word`: every tree of the class
with at least 2 nodes is isomorphic to `tree L v` for a word `v` in the eight letters.
-/

namespace Lobster4

open List SimpleGraph

variable {V : Type} [Fintype V] [DecidableEq V]

/-! ## The class -/

/-- What hangs at the node `s` off the spine `S`: for every neighbour of `s` that is not on `S`, the number of its
other neighbours. -/
def branches (G : SimpleGraph V) [DecidableRel G.Adj] (S : List V) (s : V) : Multiset ℕ :=
  ((G.neighborFinset s).filter (· ∉ S)).val.map fun c => G.degree c - 1

/-- `P` is a spine of `G` for the letter list `L`: a path, every node within 2 steps of it, and at every node of it
what hangs off is one of the letters.  A letter lists, for each branch, its number of leaves; `abc8`, the eight
letters of §43.6, is: nothing, `{0}`, `{1}`, `{2}`, `{3}`, `{0,0}`, `{0,1}`, `{0,2}`. -/
structure Spine (L : Letters) (G : SimpleGraph V) [DecidableRel G.Adj] {a b : V} (P : G.Walk a b) : Prop where
  path : P.IsPath
  near : ∀ x, ∃ s ∈ P.support, G.dist s x ≤ 2
  hanging : ∀ s ∈ P.support, ∃ letter ∈ L, branches G P.support s = (letter : Multiset ℕ)

/-- **The class with letter list `L`.**  `InClass abc8 G` is the class of README §43.6. -/
def InClass (L : Letters) (G : SimpleGraph V) [DecidableRel G.Adj] : Prop :=
  G.IsTree ∧ ∃ (a b : V) (P : G.Walk a b), Spine L G P

/-- What Lemma 2 needs of a letter list: the bare node first; a branch may be taken away; and with a branch of `k`
leaves in some letter, any fewer than `k` single leaves make a letter. -/
structure Closed (L : Letters) : Prop where
  bare : L.head? = some []
  erase : ∀ letter ∈ L, ∀ k ∈ letter, ∃ l' ∈ L, l'.Perm (letter.erase k)
  zeros : ∀ letter ∈ L, ∀ k ∈ letter, ∀ n < k, ∃ l' ∈ L, l'.Perm (replicate n 0)

theorem closed_abc8 : Closed abc8 := ⟨rfl, by decide, by decide⟩

theorem Closed.nil {L} (h : Closed L) : [] ∈ L := mem_of_mem_head? h.bare
theorem Closed.pos {L} (h : Closed L) : 0 < L.length := length_pos_of_mem h.nil

variable {L : Letters} {G : SimpleGraph V} [DecidableRel G.Adj]

set_option linter.unusedSectionVars false

/-! ## Distances in a tree -/

omit [Fintype V] in
theorem dist_of_path (hG : G.IsTree) {x y : V} (p : G.Walk x y) (hp : p.IsPath) : G.dist x y = p.length := by
  obtain ⟨q, hq, hl⟩ := (hG.1.preconnected x y).exists_path_of_dist
  have := (hG.2.subsingleton_path x y).elim ⟨p, hp⟩ ⟨q, hq⟩
  rw [← hl, show p = q from congrArg Subtype.val this]

omit [Fintype V] in
/-- A neighbour `y` of `x` is one step farther from `a`, or else the path from `a` to `x` runs through `y`. -/
theorem step_or (hG : G.IsTree) {a x y : V} (h : G.Adj x y) (p : G.Walk a x) (hp : p.IsPath) :
    (y ∉ p.support ∧ G.dist a y = G.dist a x + 1) ∨ (y ∈ p.support ∧ G.dist a y + 1 = G.dist a x) := by
  by_cases hy : y ∈ p.support
  · refine Or.inr ⟨hy, ?_⟩
    have h1 := dist_of_path hG _ (hp.takeUntil hy)
    have h2 := dist_of_path hG _ hp
    have h3 := dist_of_path hG _ (hp.dropUntil hy)
    have h4 : G.dist y x = 1 := dist_eq_one_iff_adj.2 h.symm
    have h5 := congrArg Walk.length (p.take_spec hy)
    rw [Walk.length_append] at h5
    omega
  · refine Or.inl ⟨hy, ?_⟩
    have := dist_of_path hG _ (hp.concat hy h)
    rw [this, Walk.length_concat, dist_of_path hG p hp]

omit [Fintype V] in
/-- Only one neighbour of `x` is nearer to `a`. -/
theorem parent_unique (hG : G.IsTree) {a x y z : V} (hy : G.Adj x y) (hz : G.Adj x z)
    (dy : G.dist a y < G.dist a x) (dz : G.dist a z < G.dist a x) : y = z := by
  obtain ⟨p, hp, -⟩ := (hG.1.preconnected a x).exists_path_of_dist
  have key : ∀ y, G.Adj x y → G.dist a y < G.dist a x → y = p.penultimate := by
    intro y hy dy
    rcases step_or hG hy p hp with ⟨-, h⟩ | ⟨h, -⟩
    · omega
    · exact hG.2.eq_penultimate_of_adj_end hp hy h
  exact (key y hy dy).trans (key z hz dz).symm

/-! ## The spine, seen from its first node -/

section
variable (hG : G.IsTree) {a b : V} {P : G.Walk a b} (hP : P.IsPath)
include hG hP

omit [Fintype V] in
theorem dist_on {u : V} (hu : u ∈ P.support) : G.dist a u ≤ P.length := by
  rw [dist_of_path hG _ (hP.takeUntil hu)]
  exact P.length_takeUntil_le_length hu

omit [Fintype V] in
/-- A neighbour off the spine of a spine node is one step farther. -/
theorem off_dist {u c : V} (hu : u ∈ P.support) (hc : c ∉ P.support) (h : G.Adj u c) :
    G.dist a c = G.dist a u + 1 := by
  rcases step_or hG h _ (hP.takeUntil hu) with ⟨-, h⟩ | ⟨h, -⟩
  · exact h
  · exact absurd (P.support_takeUntil_subset_support hu h) hc

omit [Fintype V] in
/-- A node off the spine has at most one neighbour on it. -/
theorem off_one {c u u' : V} (hc : c ∉ P.support) (hu : u ∈ P.support) (hu' : u' ∈ P.support)
    (h : G.Adj c u) (h' : G.Adj c u') : u = u' := by
  have d := off_dist hG hP hu hc h.symm
  have d' := off_dist hG hP hu' hc h'.symm
  exact parent_unique hG (a := a) h h' (by omega) (by omega)

omit [Fintype V] in
/-- A node on the spine other than the first has its parent on the spine. -/
theorem on_parent {u : V} (hu : u ∈ P.support) (h0 : 0 < G.dist a u) :
    ∃ q ∈ P.support, G.Adj u q ∧ G.dist a q + 1 = G.dist a u := by
  have hp := hP.takeUntil hu
  have hn : ¬ (P.takeUntil u hu).Nil := by
    intro h
    have := dist_of_path hG _ hp
    rw [h.length_eq_zero] at this; omega
  have had := (Walk.adj_penultimate hn).symm
  have hmem := (P.takeUntil u hu).getVert_mem_support ((P.takeUntil u hu).length - 1)
  refine ⟨_, P.support_takeUntil_subset_support hu hmem, had, ?_⟩
  rcases step_or hG had _ hp with ⟨h, -⟩ | ⟨-, h⟩
  · exact absurd hmem h
  · exact h

omit [Fintype V] in
/-- A child of a node off the spine is off the spine. -/
theorem off_child {c w : V} (hc : c ∉ P.support) (h : G.Adj c w) (d : G.dist a w = G.dist a c + 1) :
    w ∉ P.support := by
  intro hw
  obtain ⟨q, hq, hq1, hq2⟩ := on_parent hG hP hw (by omega)
  have := parent_unique hG (a := a) h.symm hq1 (by omega) (by omega)
  exact hc (this ▸ hq)

end

/-! ## A longest spine ends in leaves -/

/-- At the far end of a spine, a neighbour of `c` other than its parent `b` is a leaf. -/
theorem beyond_end (hG : G.IsTree) {a b : V} {P : G.Walk a b} (h : Spine L G P) {c w : V}
    (hc : c ∉ P.support) (hbc : G.Adj b c) (hcw : G.Adj c w) (hwb : w ≠ b) :
    w ∉ P.support ∧ G.dist a w = P.length + 2 ∧ G.degree w = 1 := by
  have hb : b ∈ P.support := P.end_mem_support
  have db : G.dist a b = P.length := dist_of_path hG _ h.path
  have dc : G.dist a c = P.length + 1 := by rw [off_dist hG h.path hb hc hbc, db]
  have far : ∀ t, G.dist a t ≤ P.length + 2 := by
    intro t
    obtain ⟨s, hs, ht⟩ := h.near t
    have := dist_on hG h.path hs
    have := hG.1.dist_triangle (u := a) (v := s) (w := t)
    omega
  -- a neighbour of a node other than its one nearer neighbour is farther
  have child : ∀ {x p y : V}, G.Adj x p → G.dist a p < G.dist a x → G.Adj x y → y ≠ p →
      G.dist a y = G.dist a x + 1 := by
    intro x p y hp dp hy hne
    obtain ⟨q, hq, -⟩ := (hG.1.preconnected a x).exists_path_of_dist
    rcases step_or hG hy q hq with ⟨-, h⟩ | ⟨-, h⟩
    · exact h
    · exact absurd (parent_unique hG hy hp (by omega) dp) hne
  have dw : G.dist a w = P.length + 2 := by
    rw [child hbc.symm (by omega) hcw hwb, dc]
  have hw : w ∉ P.support := off_child hG h.path hc hcw (by omega)
  refine ⟨hw, dw, ?_⟩
  rw [← card_neighborFinset_eq_degree, Finset.card_eq_one]
  refine ⟨c, ?_⟩
  ext t
  simp only [mem_neighborFinset, Finset.mem_singleton]
  constructor
  · intro ht
    by_contra hne
    have := child hcw.symm (by omega) ht hne
    have := far t
    omega
  · rintro rfl; exact hcw.symm

/-- A spine with a neighbour of its far end off it can be made longer. -/
theorem extend (cl : Closed L) (hG : G.IsTree) {a b : V} {P : G.Walk a b} (h : Spine L G P) {c : V}
    (hc : c ∉ P.support) (hbc : G.Adj b c) :
    ∃ (b' : V) (P' : G.Walk a b'), Spine L G P' ∧ P.length < P'.length := by
  have hb : b ∈ P.support := P.end_mem_support
  have db : G.dist a b = P.length := dist_of_path hG _ h.path
  have dc : G.dist a c = P.length + 1 := by rw [off_dist hG h.path hb hc hbc, db]
  -- what hangs at the old nodes stays allowed
  have old : ∀ (S : List V), (∀ x, x ∈ S ↔ x ∈ P.support ∨ x = c ∨ (x ∉ P.support ∧ G.dist a x = P.length + 2 ∧ x ∈ S)) →
      ∀ s ∈ P.support, ∃ letter ∈ L, branches G S s = (letter : Multiset ℕ) := by
    intro S hS s hs
    obtain ⟨l, hl, e⟩ := h.hanging s hs
    have far : ∀ x, G.Adj s x → x ∉ P.support → (x ∈ S ↔ x = c) := by
      intro x hsx hx
      rw [hS]
      constructor
      · rintro (h1 | h1 | ⟨-, h2, -⟩)
        · exact absurd h1 hx
        · exact h1
        · have := off_dist hG h.path hs hx hsx
          have := dist_on hG h.path hs
          omega
      · exact fun h => Or.inr (Or.inl h)
    by_cases hsb : s = b
    · subst hsb
      have mc : c ∈ (G.neighborFinset s).filter (· ∉ P.support) := by simp [hbc, hc]
      have hfil : (G.neighborFinset s).filter (· ∉ S) = ((G.neighborFinset s).filter (· ∉ P.support)).erase c := by
        ext x
        simp only [Finset.mem_filter, mem_neighborFinset, Finset.mem_erase]
        constructor
        · rintro ⟨hx, hxS⟩
          have hxP : x ∉ P.support := fun hh => hxS ((hS x).2 (Or.inl hh))
          exact ⟨fun e => hxS ((far x hx hxP).2 e), hx, hxP⟩
        · rintro ⟨hne, hx, hxP⟩
          exact ⟨hx, fun hh => hne ((far x hx hxP).1 hh)⟩
      have mk : G.degree c - 1 ∈ l := by
        rw [← Multiset.mem_coe, ← e]; exact Multiset.mem_map_of_mem _ mc
      obtain ⟨l', hl', pl⟩ := cl.erase l hl _ mk
      refine ⟨l', hl', ?_⟩
      rw [Multiset.coe_eq_coe.2 pl, ← Multiset.coe_erase, ← e]
      unfold branches
      rw [hfil, Finset.erase_val, Multiset.map_erase_of_mem]
      exact mc
    · refine ⟨l, hl, ?_⟩
      rw [← e]
      unfold branches
      congr 2
      apply Finset.filter_congr
      intro x hx
      rw [mem_neighborFinset] at hx
      by_cases hxP : x ∈ P.support
      · simp [hxP, (hS x).2 (Or.inl hxP)]
      · have : x ≠ c := fun e => hsb (off_one hG h.path hc hs hb (e ▸ hx.symm) hbc.symm)
        simp [hxP, far x hx hxP, this]
  have nil : ∀ (S : List V) (s : V), (∀ x, G.Adj s x → x ∈ S) → ∃ letter ∈ L, branches G S s = (letter : Multiset ℕ) := by
    intro S s hs
    refine ⟨[], cl.nil, ?_⟩
    unfold branches
    rw [Finset.filter_false_of_mem (fun x hx => not_not_intro (hs x ((mem_neighborFinset ..).1 hx)))]
    rfl
  have pc : (P.concat hbc).IsPath := h.path.concat hc hbc
  have sc : (P.concat hbc).support = P.support ++ [c] := by rw [Walk.support_concat]
  have near1 : ∀ x, ∃ s ∈ (P.concat hbc).support, G.dist s x ≤ 2 := by
    intro x
    obtain ⟨s, hs, hd⟩ := h.near x
    exact ⟨s, by rw [sc]; exact mem_append_left _ hs, hd⟩
  by_cases hw : ∃ w, G.Adj c w ∧ w ≠ b
  · obtain ⟨w, hcw, hwb⟩ := hw
    obtain ⟨hwP, dw, degw⟩ := beyond_end hG h hc hbc hcw hwb
    have hwc : w ∉ (P.concat hbc).support := by
      rw [sc, mem_append, not_or, mem_singleton]; exact ⟨hwP, hcw.ne'⟩
    have s2 : ((P.concat hbc).concat hcw).support = P.support ++ [c, w] := by
      rw [Walk.support_concat, sc, append_assoc]; rfl
    refine ⟨w, (P.concat hbc).concat hcw, ⟨pc.concat hwc hcw, ?_, ?_⟩, by simp⟩
    · intro x
      obtain ⟨s, hs, hd⟩ := h.near x
      exact ⟨s, by rw [s2]; exact mem_append_left _ hs, hd⟩
    · intro s hs
      rw [s2] at hs ⊢
      rcases mem_append.1 hs with hs | hs
      · refine old _ (fun x => ?_) s hs
        simp only [mem_append, mem_cons, not_mem_nil, or_false]
        constructor
        · rintro (h1 | rfl | rfl)
          · exact Or.inl h1
          · exact Or.inr (Or.inl rfl)
          · exact Or.inr (Or.inr ⟨hwP, dw, Or.inr (Or.inr rfl)⟩)
        · rintro (h1 | h1 | ⟨-, -, h1⟩)
          · exact Or.inl h1
          · exact Or.inr (Or.inl h1)
          · exact h1
      · rcases mem_cons.1 hs with es | hs
        · rw [es]
          -- what is left at `c` is leaves, at most two
          set F := (G.neighborFinset c).filter (· ∉ P.support ++ [c, w]) with hF
          have leaf : ∀ x ∈ F, G.degree x - 1 = 0 := by
            intro x hx
            simp only [hF, Finset.mem_filter, mem_neighborFinset] at hx
            have : x ≠ b := fun e => hx.2 (mem_append_left _ (e ▸ hb))
            rw [(beyond_end hG h hc hbc hx.1 this).2.2]
          have mc : c ∈ (G.neighborFinset b).filter (· ∉ P.support) := by simp [hbc, hc]
          obtain ⟨l, hl, e⟩ := h.hanging b hb
          have mk : G.degree c - 1 ∈ l := by
            rw [← Multiset.mem_coe, ← e]; exact Multiset.mem_map_of_mem _ mc
          have card : F.card < G.degree c - 1 := by
            have sub : insert b (insert w F) ⊆ G.neighborFinset c := by
              intro x hx
              simp only [Finset.mem_insert] at hx
              rcases hx with rfl | rfl | hx
              · exact (mem_neighborFinset ..).2 hbc.symm
              · exact (mem_neighborFinset ..).2 hcw
              · exact (Finset.mem_filter.1 hx).1
            have h1 : w ∉ F := fun hh => (Finset.mem_filter.1 hh).2 (by simp)
            have h2 : b ∉ insert w F := by
              rw [Finset.mem_insert, not_or]
              exact ⟨Ne.symm hwb, fun hh => (Finset.mem_filter.1 hh).2 (mem_append_left _ hb)⟩
            have := Finset.card_le_card sub
            rw [Finset.card_insert_of_notMem h2, Finset.card_insert_of_notMem h1,
              card_neighborFinset_eq_degree] at this
            omega
          obtain ⟨l', hl', pl⟩ := cl.zeros l hl _ mk _ card
          refine ⟨l', hl', ?_⟩
          unfold branches
          rw [← hF, Multiset.coe_eq_coe.2 pl, Multiset.coe_replicate,
            Multiset.map_congr rfl (fun x hx => leaf x hx), Multiset.map_const']
          rfl
        · rw [mem_singleton.1 hs]
          apply nil
          intro x hx
          have : x = c := by
            rw [← card_neighborFinset_eq_degree, Finset.card_eq_one] at degw
            obtain ⟨y, hy⟩ := degw
            have h1 : c ∈ G.neighborFinset w := (mem_neighborFinset ..).2 hcw.symm
            have h2 : x ∈ G.neighborFinset w := (mem_neighborFinset ..).2 hx
            rw [hy, Finset.mem_singleton] at h1 h2
            rw [h1, h2]
          rw [this]; simp
  · refine ⟨c, P.concat hbc, ⟨pc, near1, ?_⟩, by simp⟩
    intro s hs
    rw [sc] at hs ⊢
    rcases mem_append.1 hs with hs | hs
    · refine old _ (fun x => ?_) s hs
      simp only [mem_append, mem_singleton]
      constructor
      · rintro (h1 | h1)
        · exact Or.inl h1
        · exact Or.inr (Or.inl h1)
      · rintro (h1 | h1 | ⟨-, -, h1⟩)
        · exact Or.inl h1
        · exact Or.inr h1
        · exact h1
    · rw [mem_singleton.1 hs]
      apply nil
      intro x hx
      have : x = b := Classical.byContradiction fun hne => hw ⟨x, hx, hne⟩
      exact mem_append_left _ (this ▸ hb)

theorem Spine.reverse {a b : V} {P : G.Walk a b} (h : Spine L G P) : Spine L G P.reverse := by
  have mem : ∀ x, x ∈ P.reverse.support ↔ x ∈ P.support := by simp
  refine ⟨h.path.reverse, fun x => ?_, fun s hs => ?_⟩
  · obtain ⟨s, hs, hd⟩ := h.near x
    exact ⟨s, (mem s).2 hs, hd⟩
  · have : branches G P.reverse.support s = branches G P.support s := by
      unfold branches
      congr 2
      exact Finset.filter_congr fun x _ => by rw [mem]
    rw [this]
    exact h.hanging s ((mem s).1 hs)

/-- **Lemma 2, first half.**  There is a spine neither of whose ends has a neighbour off it. -/
theorem exists_closed (cl : Closed L) (h : InClass L G) :
    ∃ (a b : V) (P : G.Walk a b), Spine L G P ∧ (∀ c, G.Adj a c → c ∈ P.support) ∧ (∀ c, G.Adj b c → c ∈ P.support) := by
  obtain ⟨hG, a, b, P, hP⟩ := h
  have : ∀ n (a b : V) (P : G.Walk a b), Spine L G P → Fintype.card V - P.length = n →
      (∀ (a b : V) (P : G.Walk a b), Spine L G P → Fintype.card V - P.length < n →
        ∃ (a b : V) (P : G.Walk a b), Spine L G P ∧ (∀ c, G.Adj a c → c ∈ P.support) ∧ (∀ c, G.Adj b c → c ∈ P.support)) →
      ∃ (a b : V) (P : G.Walk a b), Spine L G P ∧ (∀ c, G.Adj a c → c ∈ P.support) ∧ (∀ c, G.Adj b c → c ∈ P.support) := by
    intro n a b P hP hn ih
    by_cases hb : ∀ c, G.Adj b c → c ∈ P.support
    · by_cases ha : ∀ c, G.Adj a c → c ∈ P.support
      · exact ⟨a, b, P, hP, ha, hb⟩
      · obtain ⟨c, hc⟩ := not_forall.1 ha
        obtain ⟨hac, hc⟩ := Classical.not_imp.1 hc
        obtain ⟨b', P', hP', lt⟩ := extend cl hG hP.reverse (c := c) (by simpa using hc) hac
        have := hP'.path.length_lt
        rw [Walk.length_reverse] at lt
        exact ih _ _ P' hP' (by omega)
    · obtain ⟨c, hc⟩ := not_forall.1 hb
      obtain ⟨hbc, hc⟩ := Classical.not_imp.1 hc
      obtain ⟨b', P', hP', lt⟩ := extend cl hG hP hc hbc
      have := hP'.path.length_lt
      exact ih _ _ P' hP' (by omega)
  have all : ∀ n (a b : V) (P : G.Walk a b), Spine L G P → Fintype.card V - P.length = n →
      ∃ (a b : V) (P : G.Walk a b), Spine L G P ∧ (∀ c, G.Adj a c → c ∈ P.support) ∧ (∀ c, G.Adj b c → c ∈ P.support) := by
    intro n
    induction n using Nat.strongRecOn with
    | _ n ih =>
      intro a b P hP hn
      exact this n a b P hP hn fun a b P hP lt => ih _ lt a b P hP rfl
  exact all _ a b P hP rfl

/-! ## Reading the word -/

omit [Fintype V] [DecidableEq V] [DecidableRel G.Adj] in
/-- Every node of the list is joined to the one it should hang on: a spine node (kind `0`) to the last spine node,
a branch node (kind `1`) to the last spine node, a leaf (kind `2` or more) to the last branch node. -/
def Follows (G : SimpleGraph V) : List (Nat × V) → Option V → Option V → Prop
  | [], _, _ => True
  | (0, x) :: r, sp, br => (∀ s, sp = some s → G.Adj s x) ∧ Follows G r (some x) br
  | (1, c) :: r, sp, _ => (∃ s, sp = some s ∧ G.Adj s c) ∧ Follows G r sp (some c)
  | (_ + 2, w) :: r, sp, br => (∃ c, br = some c ∧ G.Adj c w) ∧ Follows G r sp br

omit [Fintype V] [DecidableEq V] [DecidableRel G.Adj] in
theorem follows_parent (r : List (Nat × V)) :
    ∀ (pre : List V) (col first : Bool) (i j : Nat) (sp br : Option V), Follows G r sp br →
      (∀ s, sp = some s → pre[i]? = some s) → (∀ c, br = some c → pre[j]? = some c) → (first = true ↔ sp = none) →
      ∀ k p, ((nodesOf (r.map (·.1)) col first pre.length i j).getD k (false, none)).2 = some p →
        ∃ x y, (pre ++ r.map (·.2))[p]? = some x ∧ (pre ++ r.map (·.2))[pre.length + k]? = some y ∧ G.Adj x y := by
  induction r with
  | nil => intro pre col first i j sp br _ _ _ _ k p h; simp [nodesOf] at h
  | cons it r ih =>
    obtain ⟨t, x⟩ := it
    intro pre col first i j sp br hf hsp hbr hfirst k p h
    have get : ∀ (q : Nat) (z : V), pre[q]? = some z → (pre ++ x :: r.map (·.2))[q]? = some z := by
      intro q z hq
      obtain ⟨hlt, -⟩ := List.getElem?_eq_some_iff.1 hq
      rw [getElem?_append_left hlt]; exact hq
    have here : (pre ++ x :: r.map (·.2))[pre.length]? = some x := by simp
    have app : (pre ++ [x]) ++ r.map (·.2) = pre ++ x :: r.map (·.2) := by simp
    have len : (pre ++ [x]).length = pre.length + 1 := by simp
    have keep : ∀ (o : Option V) (q : Nat), (∀ z, o = some z → pre[q]? = some z) →
        ∀ z, o = some z → (pre ++ [x])[q]? = some z := by
      intro o q ho z hz
      have := ho z hz
      obtain ⟨hlt, -⟩ := List.getElem?_eq_some_iff.1 this
      rw [getElem?_append_left hlt]; exact this
    have me : ∀ z, some x = some z → (pre ++ [x])[pre.length]? = some z := by
      intro z hz; simp [Option.some.inj hz]
    have later : ∀ (col first : Bool) (i j : Nat) (sp br : Option V), Follows G r sp br →
        (∀ s, sp = some s → (pre ++ [x])[i]? = some s) → (∀ c, br = some c → (pre ++ [x])[j]? = some c) →
        (first = true ↔ sp = none) → ∀ k' p, k = k' + 1 →
        ((nodesOf (r.map (·.1)) col first (pre.length + 1) i j).getD k' (false, none)).2 = some p →
        ∃ x' y, (pre ++ x :: r.map (·.2))[p]? = some x' ∧ (pre ++ x :: r.map (·.2))[pre.length + k]? = some y
          ∧ G.Adj x' y := by
      intro col first i j sp br a b c d k' p hk h
      have := ih (pre ++ [x]) col first i j sp br a b c d k' p (by rw [len]; exact h)
      rw [app, len] at this
      rw [show pre.length + k = pre.length + 1 + k' by omega]
      exact this
    simp only [map_cons] at h ⊢
    match t, hf, h with
    | 0, hf, h =>
      obtain ⟨had, hf⟩ := hf
      simp only [nodesOf] at h
      cases k with
      | zero =>
        simp only [getD_cons_zero] at h
        cases first with
        | true => cases h
        | false =>
          have : sp ≠ none := fun e => by simpa using hfirst.2 e
          obtain ⟨s, hs⟩ := Option.ne_none_iff_exists'.1 this
          have : i = p := by simpa using h
          subst this
          exact ⟨s, x, get _ _ (hsp s hs), here, had s hs⟩
      | succ k =>
        simp only [getD_cons_succ] at h
        exact later _ _ _ _ (some x) br hf me (keep br j hbr) (by simp) k p rfl h
    | 1, hf, h =>
      obtain ⟨⟨s, hs, had⟩, hf⟩ := hf
      simp only [nodesOf] at h
      cases k with
      | zero =>
        have : i = p := by simpa using h
        subst this
        exact ⟨s, x, get _ _ (hsp s hs), here, had⟩
      | succ k =>
        simp only [getD_cons_succ] at h
        exact later _ _ _ _ sp (some x) hf (keep sp i hsp) me hfirst k p rfl h
    | n + 2, hf, h =>
      obtain ⟨⟨c, hc, had⟩, hf⟩ := hf
      simp only [nodesOf] at h
      cases k with
      | zero =>
        have : j = p := by simpa using h
        subst this
        exact ⟨c, x, get _ _ (hbr c hc), here, had⟩
      | succ k =>
        simp only [getD_cons_succ] at h
        exact later _ _ _ _ sp br hf (keep sp i hsp) (keep br j hbr) hfirst k p rfl h

theorem perm_map_of_perm {α β : Type} [DecidableEq α] (f : α → β) (ys : List β) :
    ∀ xs : List α, (xs.map f).Perm ys → ∃ zs : List α, zs.Perm xs ∧ zs.map f = ys := by
  induction ys with
  | nil =>
    intro xs h
    have : xs = [] := by simpa using h.eq_nil
    exact ⟨[], by rw [this], rfl⟩
  | cons y ys ih =>
    intro xs h
    have hy : y ∈ xs.map f := h.mem_iff.2 mem_cons_self
    obtain ⟨x, hx, rfl⟩ := mem_map.1 hy
    have px := perm_cons_erase hx
    have : ((xs.erase x).map f).Perm ys := by
      have := (px.map f).symm.trans h
      exact this.cons_inv
    obtain ⟨zs, p, e⟩ := ih _ this
    exact ⟨x :: zs, (p.cons x).trans px.symm, by rw [map_cons, e]⟩

/-- A spine node, then each of its branches: the branch node and its leaves. -/
def block (lv : V → List V) (u : V) (bs : List V) : List (Nat × V) :=
  (0, u) :: bs.flatMap fun c => (1, c) :: (lv c).map fun w => (2, w)

omit [Fintype V] [DecidableEq V] [DecidableRel G.Adj] in
theorem follows_leaves (ws : List V) (r : List (Nat × V)) (s c : V) (h : ∀ w ∈ ws, G.Adj c w)
    (hr : Follows G r (some s) (some c)) : Follows G (ws.map (fun w => (2, w)) ++ r) (some s) (some c) := by
  induction ws with
  | nil => exact hr
  | cons w ws ih =>
    exact ⟨⟨c, rfl, h w mem_cons_self⟩, ih fun w hw => h w (mem_cons_of_mem _ hw)⟩

omit [Fintype V] [DecidableEq V] [DecidableRel G.Adj] in
theorem follows_branches (lv : V → List V) (bs : List V) (r : List (Nat × V)) (s : V)
    (h : ∀ c ∈ bs, G.Adj s c ∧ ∀ w ∈ lv c, G.Adj c w) (hr : ∀ br, Follows G r (some s) br) (br : Option V) :
    Follows G ((bs.flatMap fun c => (1, c) :: (lv c).map fun w => (2, w)) ++ r) (some s) br := by
  induction bs generalizing br with
  | nil => exact hr br
  | cons c bs ih =>
    simp only [flatMap_cons, cons_append, append_assoc]
    refine ⟨⟨s, rfl, (h c mem_cons_self).1⟩, ?_⟩
    exact follows_leaves _ _ _ _ (h c mem_cons_self).2 (ih (fun c hc => h c (mem_cons_of_mem _ hc)) _)

omit [Fintype V] [DecidableEq V] [DecidableRel G.Adj] in
theorem follows_blocks (lv : V → List V) (bs : V → List V) :
    ∀ (U : List V), U.IsChain G.Adj → (∀ u ∈ U, ∀ c ∈ bs u, G.Adj u c ∧ ∀ w ∈ lv c, G.Adj c w) →
      ∀ (sp br : Option V), (∀ s, sp = some s → ∀ u ∈ U.head?, G.Adj s u) →
        Follows G (U.flatMap fun u => block lv u (bs u)) sp br := by
  intro U
  induction U with
  | nil => intro _ _ _ _ _; trivial
  | cons u U ih =>
    intro hc h sp br hsp
    simp only [flatMap_cons, block, cons_append]
    refine ⟨fun s hs => hsp s hs u rfl, ?_⟩
    refine follows_branches lv (bs u) _ u (h u mem_cons_self) (fun br => ?_) br
    refine ih hc.of_cons (fun v hv => h v (mem_cons_of_mem _ hv)) (some u) br fun s hs v hv => ?_
    cases U with
    | nil => cases hv
    | cons w U =>
      cases hv
      exact Option.some.inj hs ▸ (isChain_cons_cons.1 hc).1

/-! ## Two trees on as many nodes, one inside the other -/

/-- A bijection of the nodes that keeps the edges of a tree, into a tree, is an isomorphism. -/
def isoOfTrees {W : Type} [Fintype W] [DecidableEq W] {H : SimpleGraph W} [DecidableRel H.Adj]
    (hH : H.IsTree) (hG : G.IsTree) (e : W ≃ V) (h : ∀ x y, H.Adj x y → G.Adj (e x) (e y)) : H ≃g G where
  toEquiv := e
  map_rel_iff' := by
    intro x y
    refine ⟨fun had => ?_, h x y⟩
    have sub : H.edgeFinset.map ⟨Sym2.map e, Sym2.map.injective e.injective⟩ ⊆ G.edgeFinset := by
      intro d hd
      simp only [Finset.mem_map, mem_edgeFinset, Function.Embedding.coeFn_mk] at hd ⊢
      obtain ⟨d', hd', rfl⟩ := hd
      induction d' with
      | _ x y => exact h x y hd'
    have card : G.edgeFinset.card ≤ (H.edgeFinset.map ⟨Sym2.map e, Sym2.map.injective e.injective⟩).card := by
      have h1 := hH.card_edgeFinset
      have h2 := hG.card_edgeFinset
      have h3 := Fintype.card_congr e
      rw [Finset.card_map]; omega
    have eq := Finset.eq_of_subset_of_card_le sub card
    have : s(e x, e y) ∈ G.edgeFinset := mem_edgeFinset.2 had
    rw [← eq, Finset.mem_map] at this
    obtain ⟨d, hd, he⟩ := this
    have : d = s(x, y) := Sym2.map.injective e.injective (he.trans (by simp))
    rw [this] at hd
    exact mem_edgeFinset.1 hd

/-! ## Lemma 2 -/

/-- **Lemma 2.**  A tree of the class with at least 2 nodes is the tree of a word in the eight letters. -/
theorem exists_word (cl : Closed L) (h : InClass L G) (h2 : 2 ≤ Fintype.card V) :
    ∃ v : List Nat, (∀ l ∈ v, l < L.length) ∧ Nonempty (tree L v ≃g G) := by
  have hG := h.1
  obtain ⟨a, b, P, hP, ha, hb⟩ := exists_closed cl h
  set U := P.support with hU
  have Und : U.Nodup := hP.path.support_nodup
  -- the letter and the order of the branches at each spine node
  set B : V → Finset V := fun u => (G.neighborFinset u).filter (· ∉ U) with hB
  set lv : V → V → List V := fun u c => ((G.neighborFinset c).erase u).toList with hlv
  have pick : ∀ u, ∃ (l : Nat) (bs : List V), u ∈ U → l < L.length ∧ bs.Perm (B u).toList ∧ bs.map (fun c => G.degree c - 1) = letter L l := by
    intro u
    by_cases hu : u ∈ U
    · obtain ⟨lt, hlt, e⟩ := hP.hanging u hu
      obtain ⟨l, hl, rfl⟩ := getElem_of_mem hlt
      have : ((B u).toList.map fun c => G.degree c - 1).Perm L[l] := by
        rw [← Multiset.coe_eq_coe, ← e, ← Multiset.map_coe, Finset.coe_toList]
        rfl
      obtain ⟨bs, p, q⟩ := perm_map_of_perm _ _ _ this
      refine ⟨l, bs, fun _ => ⟨hl, p, ?_⟩⟩
      rw [q]; simp [letter, getD_eq_getElem?_getD, hl]
    · exact ⟨0, [], fun h => absurd h hu⟩
  have pick0 : ∀ u, ∃ (l : Nat) (bs : List V), (u ∈ U → l < L.length ∧ bs.Perm (B u).toList ∧ bs.map (fun c => G.degree c - 1) = letter L l) ∧ (u ∈ U → B u = ∅ → l = 0) := by
    intro u
    by_cases he : B u = ∅
    · have h0 : letter L 0 = [] := by
        unfold letter
        have := cl.bare
        cases L <;> simp_all
      refine ⟨0, [], fun _ => ⟨cl.pos, by simp [he], by simp [h0]⟩, fun _ _ => rfl⟩
    · obtain ⟨l, bs, h⟩ := pick u
      exact ⟨l, bs, h, fun _ h => absurd h he⟩
  choose ℓ bs pick pick0 using pick0
  have hbs : ∀ u ∈ U, ∀ c, c ∈ bs u ↔ G.Adj u c ∧ c ∉ U := by
    intro u hu c
    rw [(pick u hu).2.1.mem_iff, Finset.mem_toList, hB]
    simp
  have hlvm : ∀ u c w, w ∈ lv u c ↔ G.Adj c w ∧ w ≠ u := by
    intro u c w
    simp [hlv, and_comm]
  -- the list of nodes with their kinds
  set N : List (Nat × V) := U.flatMap fun u => block (lv u) u (bs u) with hN
  have hfol : Follows G N none none := by
    have : ∀ (U' : List V), U'.IsChain G.Adj → (∀ u ∈ U', u ∈ U) → ∀ (sp br : Option V),
        (∀ s, sp = some s → ∀ u ∈ U'.head?, G.Adj s u) →
        Follows G (U'.flatMap fun u => block (lv u) u (bs u)) sp br := by
      intro U'
      induction U' with
      | nil => intro _ _ _ _ _; trivial
      | cons u U' ih =>
        intro hc hmem sp br hsp
        simp only [flatMap_cons, block, cons_append]
        refine ⟨fun s hs => hsp s hs u rfl, ?_⟩
        refine follows_branches (lv u) (bs u) _ u (fun c hc' => ?_) (fun br => ?_) br
        · exact ⟨((hbs u (hmem u mem_cons_self) c).1 hc').1, fun w hw => ((hlvm _ _ _).1 hw).1⟩
        refine ih hc.of_cons (fun v hv => hmem v (mem_cons_of_mem _ hv)) (some u) br fun s hs v hv => ?_
        cases U' with
        | nil => cases hv
        | cons w U' =>
          cases hv
          exact Option.some.inj hs ▸ (isChain_cons_cons.1 hc).1
    exact this U P.isChain_adj_support (fun _ h => h) none none (fun _ h => by cases h)
  -- the word
  have U2 : 2 ≤ U.length := by
    rw [hU, Walk.length_support]
    by_contra hlt
    have hn : P.length = 0 := by omega
    have hab := Walk.eq_of_length_eq_zero hn
    obtain ⟨c, hc⟩ : ∃ c : V, c ≠ a := Fintype.exists_ne_of_one_lt_card (by omega) a
    obtain ⟨p⟩ := hG.1.preconnected a c
    cases p with
    | nil => exact hc rfl
    | @cons _ d _ had _ =>
      have := ha d had
      have hs : P.support = [a] := by
        have h1 := P.length_support
        rw [hn] at h1
        obtain ⟨x, hx⟩ := length_eq_one_iff.1 h1
        have := P.start_mem_support
        rw [hx, mem_singleton] at this
        rw [hx, this]
      rw [hU, hs, mem_singleton] at this
      exact had.ne' this
  have split : ∃ mid, U = a :: (mid ++ [b]) := by
    have h1 : U = a :: U.tail := by rw [hU]; exact P.cons_tail_support.symm
    have h2 : U.getLast? = some b := by
      rw [hU, getLast?_eq_some_getLast P.support_ne_nil, P.getLast_support]
    have h3 : U.tail ≠ [] := by
      intro h; rw [h1, h] at U2; simp at U2
    refine ⟨U.tail.dropLast, ?_⟩
    have h4 : U.tail.getLast h3 = b := by
      have := h2
      rw [h1, getLast?_cons, getLast?_eq_some_getLast h3] at this
      simpa using this
    conv_lhs => rw [h1, ← dropLast_append_getLast h3, h4]
  obtain ⟨mid, hmid⟩ := split
  have memU : ∀ u, u ∈ a :: (mid ++ [b]) → u ∈ U := by intro u hu; rwa [hmid]
  have ends : ∀ u, u = a ∨ u = b → u ∈ U ∧ bs u = [] ∧ ℓ u = 0 := by
    intro u hu
    have huU : u ∈ U := by
      rcases hu with rfl | rfl
      · exact P.start_mem_support
      · exact P.end_mem_support
    have nb : bs u = [] := by
      apply eq_nil_iff_forall_not_mem.2
      intro c hc
      obtain ⟨h1, h2⟩ := (hbs u huU c).1 hc
      rcases hu with rfl | rfl
      · exact h2 (ha c h1)
      · exact h2 (hb c h1)
    refine ⟨huU, nb, pick0 u huU ?_⟩
    have := (pick u huU).2.1.length_eq
    rw [nb] at this
    exact Finset.card_eq_zero.1 (by simpa using this.symm)
  set v := mid.map ℓ with hv
  have hv8 : ∀ l ∈ v, l < L.length := by
    intro l hl
    obtain ⟨u, hu, rfl⟩ := mem_map.1 hl
    exact (pick u (memU u (by simp [hu]))).1
  have hkinds : N.map (·.1) = kinds L v := by
    have word : 0 :: (v ++ [0]) = U.map ℓ := by
      rw [hmid]
      simp only [map_cons, map_append, map_nil, (ends a (Or.inl rfl)).2.2, (ends b (Or.inr rfl)).2.2, hv]
    have one : ∀ u ∈ U, (block (lv u) u (bs u)).map (·.1) = kindsOfLetter L (ℓ u) := by
      intro u hu
      have e := (pick u hu).2.2
      simp only [block, map_cons, kindsOfLetter]
      rw [← e, map_flatMap, flatMap_map]
      congr 1
      apply flatMap_congr
      intro c hc
      have had := ((hbs u hu c).1 hc).1
      have len : (lv u c).length = G.degree c - 1 := by
        rw [hlv]
        simp only [Finset.length_toList]
        rw [Finset.card_erase_of_mem ((mem_neighborFinset ..).2 had.symm), card_neighborFinset_eq_degree]
      simp only [map_cons, List.map_map, Function.comp_def, map_const', len]
    unfold kinds
    rw [word, flatMap_map, hN, map_flatMap]
    exact flatMap_congr one
  -- every node once
  have dist_c : ∀ u ∈ U, ∀ c ∈ bs u, c ∉ U ∧ G.Adj u c ∧ G.dist a c = G.dist a u + 1 := by
    intro u hu c hc
    obtain ⟨h1, h2⟩ := (hbs u hu c).1 hc
    exact ⟨h2, h1, off_dist hG hP.path hu h2 h1⟩
  have dist_w : ∀ u ∈ U, ∀ c ∈ bs u, ∀ w ∈ lv u c, w ∉ U ∧ G.Adj c w ∧ G.dist a w = G.dist a u + 2 := by
    intro u hu c hc w hw
    obtain ⟨cU, uc, dc⟩ := dist_c u hu c hc
    obtain ⟨cw, wu⟩ := (hlvm _ _ _).1 hw
    have dw : G.dist a w = G.dist a u + 2 := by
      obtain ⟨p, hp, -⟩ := (hG.1.preconnected a c).exists_path_of_dist
      rcases step_or hG cw p hp with ⟨-, e⟩ | ⟨-, e⟩
      · omega
      · exact absurd (parent_unique hG (a := a) cw uc.symm (by omega) (by omega)) wu
    exact ⟨off_child hG hP.path cU cw (by omega), cw, dw⟩
  set nodes : V → List V := fun u => u :: (bs u).flatMap fun c => c :: lv u c with hnodes
  have hsnd : N.map (·.2) = U.flatMap nodes := by
    rw [hN, map_flatMap]
    apply flatMap_congr
    intro u _
    simp only [block, map_cons, map_flatMap, List.map_map, Function.comp_def, map_id', hnodes]
  have mem_nodes : ∀ u ∈ U, ∀ x ∈ nodes u, (x = u) ∨
      (x ∉ U ∧ x ∈ bs u) ∨ (x ∉ U ∧ ∃ c ∈ bs u, x ∈ lv u c) := by
    intro u hu x hx
    simp only [hnodes, mem_cons, mem_flatMap] at hx
    rcases hx with rfl | ⟨c, hc, rfl | hx⟩
    · exact Or.inl rfl
    · exact Or.inr (Or.inl ⟨(dist_c u hu _ hc).1, hc⟩)
    · exact Or.inr (Or.inr ⟨(dist_w u hu c hc x hx).1, c, hc, hx⟩)
  -- a branch node is not a leaf of any branch
  have br_leaf : ∀ u ∈ U, ∀ u' ∈ U, ∀ x ∈ bs u, ∀ c ∈ bs u', x ∉ lv u' c := by
    intro u hu u' hu' x hx c hc hxc
    obtain ⟨-, ux, dx⟩ := dist_c u hu x hx
    obtain ⟨cU, -, dc⟩ := dist_c u' hu' c hc
    obtain ⟨-, cx, dx'⟩ := dist_w u' hu' c hc x hxc
    have := parent_unique hG (a := a) ux.symm cx.symm (by omega) (by omega)
    exact cU (this ▸ hu)
  have leaf_leaf : ∀ u ∈ U, ∀ u' ∈ U, ∀ c ∈ bs u, ∀ c' ∈ bs u', ∀ x, x ∈ lv u c → x ∈ lv u' c' → c = c' := by
    intro u hu u' hu' c hc c' hc' x hx hx'
    obtain ⟨-, cx, dx⟩ := dist_w u hu c hc x hx
    obtain ⟨-, cx', dx'⟩ := dist_w u' hu' c' hc' x hx'
    have := (dist_c u hu c hc).2.2
    have := (dist_c u' hu' c' hc').2.2
    exact parent_unique hG (a := a) cx.symm cx'.symm (by omega) (by omega)
  have ndN : (N.map (·.2)).Nodup := by
    rw [hsnd, nodup_flatMap]
    refine ⟨fun u hu => ?_, ?_⟩
    · have bnd : (bs u).Nodup := (pick u hu).2.1.nodup_iff.2 (Finset.nodup_toList _)
      simp only [hnodes]
      refine nodup_cons.2 ⟨?_, ?_⟩
      · intro hm
        obtain ⟨c, hc, hm⟩ := mem_flatMap.1 hm
        rcases mem_cons.1 hm with e | hm
        · exact (dist_c u hu c hc).1 (e ▸ hu)
        · exact (dist_w u hu c hc u hm).1 hu
      rw [nodup_flatMap]
      refine ⟨fun c hc => nodup_cons.2 ⟨fun hm => ((hlvm _ _ _).1 hm).1.ne rfl, Finset.nodup_toList _⟩, ?_⟩
      refine bnd.imp_of_mem fun {c c'} hc hc' hne => ?_
      intro x hx hx'
      rcases mem_cons.1 hx with rfl | hx <;> rcases mem_cons.1 hx' with e | hx'
      · exact hne e
      · exact br_leaf u hu u hu x hc c' hc' hx'
      · exact br_leaf u hu u hu x (e ▸ hc') c hc hx
      · exact hne (leaf_leaf u hu u hu c hc c' hc' x hx hx')
    · refine Und.imp_of_mem fun {u u'} hu hu' hne => ?_
      intro x hx hx'
      apply hne
      rcases mem_nodes u hu x hx with e | ⟨xU, hx⟩ | ⟨xU, c, hc, hx⟩ <;>
        rcases mem_nodes u' hu' x hx' with e' | ⟨xU', hx'⟩ | ⟨xU', c', hc', hx'⟩
      · exact e.symm.trans e'
      · exact absurd (e ▸ hu) xU'
      · exact absurd (e ▸ hu) xU'
      · exact absurd (e' ▸ hu') xU
      · exact off_one hG hP.path xU hu hu' (dist_c u hu x hx).2.1.symm (dist_c u' hu' x hx').2.1.symm
      · exact absurd hx' (br_leaf u hu u' hu' x hx c' hc')
      · exact absurd (e' ▸ hu') xU
      · exact absurd hx (br_leaf u' hu' u hu x hx' c hc)
      · have := leaf_leaf u hu u' hu' c hc c' hc' x hx hx'
        subst this
        exact off_one hG hP.path (dist_c u hu c hc).1 hu hu' (dist_c u hu c hc).2.1.symm
          (dist_c u' hu' c hc').2.1.symm
  have allN : ∀ x, x ∈ N.map (·.2) := by
    intro x
    rw [hsnd, mem_flatMap]
    by_cases xU : x ∈ U
    · exact ⟨x, xU, mem_cons_self⟩
    have branch : ∀ u ∈ U, G.Adj u x → ∃ u ∈ U, x ∈ nodes u := by
      intro u hu ux
      refine ⟨u, hu, mem_cons_of_mem _ (mem_flatMap.2 ⟨x, (hbs u hu x).2 ⟨ux, xU⟩, mem_cons_self⟩)⟩
    obtain ⟨s, hs, hd⟩ := hP.near x
    obtain ⟨p, hp⟩ := (hG.1.preconnected s x).exists_walk_length_eq_dist
    cases p with
    | nil => exact absurd hs xU
    | @cons _ m _ h1 p =>
      cases p with
      | nil => exact branch s hs h1
      | @cons _ m' _ h2 p =>
        cases p with
        | nil =>
          by_cases mU : m ∈ U
          · exact branch m mU h2
          have xs : x ≠ s := fun e => xU (e ▸ hs)
          refine ⟨s, hs, mem_cons_of_mem _ (mem_flatMap.2 ⟨m, (hbs s hs m).2 ⟨h1, mU⟩, ?_⟩)⟩
          exact mem_cons_of_mem _ ((hlvm _ _ _).2 ⟨h2, xs⟩)
        | cons h3 p =>
          simp only [Walk.length_cons] at hp
          omega
  -- the isomorphism
  set M := N.map (·.2) with hM
  have len : M.length = order L v := by rw [hM, length_map, order, ← hkinds, length_map]
  have inj : Function.Injective fun i : Fin (order L v) => M[i.1]'(by rw [len]; exact i.2) := by
    intro i j h
    exact Fin.ext ((ndN.getElem_inj_iff).1 h)
  have surj : Function.Surjective fun i : Fin (order L v) => M[i.1]'(by rw [len]; exact i.2) := by
    intro x
    obtain ⟨i, hi, e⟩ := getElem_of_mem (allN x)
    exact ⟨⟨i, len ▸ hi⟩, e⟩
  let e := Equiv.ofBijective _ ⟨inj, surj⟩
  refine ⟨v, hv8, ⟨isoOfTrees (tree_isTree L v) hG e fun x y hxy => ?_⟩⟩
  have key : ∀ x y : Fin (order L v), parent L v x.1 = some y.1 → G.Adj (e y) (e x) := by
    intro x y hp
    have := follows_parent (G := G) N [] true true (kinds L v).length (kinds L v).length none none hfol
      (fun _ h => by cases h) (fun _ h => by cases h) (by simp) x.1 y.1
      (by rw [hkinds]; simpa [parent, nodeList] using hp)
    obtain ⟨p, q, h1, h2, h3⟩ := this
    simp only [nil_append, length_nil, Nat.zero_add] at h1 h2
    rw [← hM] at h1 h2
    obtain ⟨_, h1⟩ := List.getElem?_eq_some_iff.1 h1
    obtain ⟨_, h2⟩ := List.getElem?_eq_some_iff.1 h2
    show G.Adj (M[y.1]'_) (M[x.1]'_)
    rw [h1, h2]; exact h3
  rcases hxy.2 with h | h
  · exact (key _ _ h).symm
  · exact key _ _ h

end Lobster4
