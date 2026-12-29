import ThreeSteps.Graph
import Mathlib.Data.Multiset.Sort
import Mathlib.Tactic.IntervalCases

/-!
# README §43.7 as a statement about trees: Lemma 2 for graphs

`InClass G` is the class of §43.7, said with Mathlib's graphs and paths, with no letters in it.  `hanging_abj10`: at a
spine node of such a tree hangs one of the ten letters.  `exists_word`: for any letter list, a tree with a spine
(leaf to leaf, every node within 3 steps) at every node of which hangs a letter is isomorphic to `tree L v`.
-/

namespace ThreeSteps

open List SimpleGraph

variable {V : Type} [Fintype V] [DecidableEq V]

/-! ## The class -/

/-- **The full two-level fork** at the node `s` of the spine `S`: a neighbour `v` of `s` off the spine with two
further neighbours, each of which has two further neighbours (in the class these are leaves). -/
def FullFork (G : SimpleGraph V) [DecidableRel G.Adj] (S : List V) (s : V) : Prop :=
  ∃ v w₁ w₂, G.Adj s v ∧ v ∉ S ∧ w₁ ≠ w₂ ∧ w₁ ≠ s ∧ w₂ ≠ s ∧ G.Adj v w₁ ∧ G.Adj v w₂ ∧
    G.degree w₁ = 3 ∧ G.degree w₂ = 3

/-- **The class of README §43.7**: a tree with at most 3 edges per node that has a path `P` from a leaf to another
leaf such that every node is within 3 steps of `P` and no node of `P` carries the full two-level fork. -/
structure InClass (G : SimpleGraph V) [DecidableRel G.Adj] : Prop where
  tree : G.IsTree
  deg : ∀ x, G.degree x ≤ 3
  spine : ∃ (a b : V) (P : G.Walk a b), P.IsPath ∧ a ≠ b ∧ G.degree a = 1 ∧ G.degree b = 1 ∧
    (∀ x, ∃ s ∈ P.support, G.dist s x ≤ 3) ∧ ∀ s ∈ P.support, ¬ FullFork G P.support s

/-- The numbers of further neighbours of the neighbours of `c` other than `u`. -/
def below (G : SimpleGraph V) [DecidableRel G.Adj] (u c : V) : Multiset ℕ :=
  ((G.neighborFinset c).erase u).val.map fun w => G.degree w - 1

/-- What hangs at the node `u` off the spine `S`. -/
def branches (G : SimpleGraph V) [DecidableRel G.Adj] (S : List V) (u : V) : Multiset (Multiset ℕ) :=
  ((G.neighborFinset u).filter (· ∉ S)).val.map (below G u)

/-- A letter as a multiset of multisets. -/
def asSet (b : List (List Nat)) : Multiset (Multiset ℕ) := ↑(b.map fun br : List Nat => (br : Multiset ℕ))

/-- A spine for the letter list `L`: a path between two different nodes, neither of which has a neighbour off it,
every node within 3 steps of it, and at every node of it what hangs off is one of the letters. -/
structure Spine (L : Letters) (G : SimpleGraph V) [DecidableRel G.Adj] {a b : V} (P : G.Walk a b) : Prop where
  path : P.IsPath
  ne : a ≠ b
  enda : ∀ c, G.Adj a c → c ∈ P.support
  endb : ∀ c, G.Adj b c → c ∈ P.support
  near : ∀ x, ∃ s ∈ P.support, G.dist s x ≤ 3
  hanging : ∀ s ∈ P.support, ∃ letter ∈ L, branches G P.support s = asSet letter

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

/-! ## The class has the ten letters -/

/-- A node of a path other than its ends has two different neighbours on it. -/
theorem two_on {a b : V} {P : G.Walk a b} (hP : P.IsPath) {s : V} (hs : s ∈ P.support) (ha : s ≠ a) (hb : s ≠ b) :
    ∃ q r, q ≠ r ∧ q ∈ P.support ∧ r ∈ P.support ∧ G.Adj s q ∧ G.Adj s r := by
  obtain ⟨n, rfl, hn⟩ := Walk.mem_support_iff_exists_getVert.1 hs
  have h0 : n ≠ 0 := fun h => ha (by rw [h, P.getVert_zero])
  have h1 : n ≠ P.length := fun h => hb (by rw [h, P.getVert_length])
  have e : n - 1 + 1 = n := by omega
  refine ⟨P.getVert (n - 1), P.getVert (n + 1), fun h => ?_, P.getVert_mem_support _, P.getVert_mem_support _, ?_, ?_⟩
  · have := hP.getVert_injOn (x₁ := n - 1) (x₂ := n + 1) (by simp; omega) (by simp; omega) h
    omega
  · have := P.adj_getVert_succ (i := n - 1) (by omega)
    rw [e] at this; exact this.symm
  · exact P.adj_getVert_succ (i := n) (by omega)

/-- A leaf that is an end of a path of positive length has its neighbour on it. -/
theorem end_on {a b : V} (P : G.Walk a b) (ne : a ≠ b) (d : G.degree a = 1) : ∀ c, G.Adj a c → c ∈ P.support := by
  intro c hc
  cases P with
  | nil => exact absurd rfl ne
  | @cons _ m _ h p =>
    rw [← card_neighborFinset_eq_degree, Finset.card_eq_one] at d
    obtain ⟨y, hy⟩ := d
    have h1 : c ∈ G.neighborFinset a := (mem_neighborFinset ..).2 hc
    have h2 : m ∈ G.neighborFinset a := (mem_neighborFinset ..).2 h
    rw [hy, Finset.mem_singleton] at h1 h2
    rw [h1, ← h2, Walk.support_cons]
    exact mem_cons_of_mem _ p.start_mem_support

theorem exists_letter (m : Multiset ℕ) (hc : Multiset.card m ≤ 2) (hle : ∀ x ∈ m, x ≤ 2) (hf : m ≠ {2, 2}) :
    ∃ letter ∈ abj10, ({m} : Multiset (Multiset ℕ)) = asSet letter := by
  have key : ∀ br : List Nat, [br] ∈ abj10 → m = (br : Multiset ℕ) →
      ∃ letter ∈ abj10, ({m} : Multiset (Multiset ℕ)) = asSet letter := by
    intro br h e; exact ⟨[br], h, by rw [e]; rfl⟩
  have h3 : ∀ x ≤ 2, x = 0 ∨ x = 1 ∨ x = 2 := by omega
  interval_cases hm : Multiset.card m
  · rw [Multiset.card_eq_zero] at hm
    exact key [] (by decide) hm
  · obtain ⟨x, rfl⟩ := Multiset.card_eq_one.1 hm
    rcases h3 x (hle x (by simp)) with rfl | rfl | rfl
    · exact key [0] (by decide) rfl
    · exact key [1] (by decide) rfl
    · exact key [2] (by decide) rfl
  · obtain ⟨x, y, rfl⟩ := Multiset.card_eq_two.1 hm
    rcases h3 x (hle x (by simp)) with rfl | rfl | rfl <;> rcases h3 y (hle y (by simp)) with rfl | rfl | rfl
    · exact key [0, 0] (by decide) rfl
    · exact key [0, 1] (by decide) rfl
    · exact key [0, 2] (by decide) rfl
    · exact key [0, 1] (by decide) (Multiset.pair_comm _ _)
    · exact key [1, 1] (by decide) rfl
    · exact key [1, 2] (by decide) rfl
    · exact key [0, 2] (by decide) (Multiset.pair_comm _ _)
    · exact key [1, 2] (by decide) (Multiset.pair_comm _ _)
    · exact absurd rfl hf

/-- **The class of §43.7 has a spine for the ten letters.** -/
theorem InClass.spine10 (h : InClass G) : ∃ (a b : V) (P : G.Walk a b), Spine abj10 G P := by
  obtain ⟨a, b, P, hP, ne, da, db, near, fork⟩ := h.spine
  have enda := end_on P ne da
  have endb : ∀ c, G.Adj b c → c ∈ P.support := fun c hc => by
    have := end_on P.reverse ne.symm db c hc
    simpa using this
  refine ⟨a, b, P, hP, ne, enda, endb, near, fun s hs => ?_⟩
  set F := (G.neighborFinset s).filter (· ∉ P.support) with hF
  have one : F.card ≤ 1 := by
    by_cases ha : s = a
    · have : F = ∅ := Finset.filter_false_of_mem fun c hc => not_not_intro (enda c (ha ▸ (mem_neighborFinset ..).1 hc))
      simp [this]
    by_cases hb : s = b
    · have : F = ∅ := Finset.filter_false_of_mem fun c hc => not_not_intro (endb c (hb ▸ (mem_neighborFinset ..).1 hc))
      simp [this]
    obtain ⟨q, r, qr, qP, rP, sq, sr⟩ := two_on hP hs ha hb
    have sub : insert q (insert r F) ⊆ G.neighborFinset s := by
      intro x hx
      simp only [Finset.mem_insert] at hx
      rcases hx with rfl | rfl | hx
      · exact (mem_neighborFinset ..).2 sq
      · exact (mem_neighborFinset ..).2 sr
      · exact (Finset.mem_filter.1 hx).1
    have h1 : r ∉ F := fun hh => (Finset.mem_filter.1 hh).2 rP
    have h2 : q ∉ insert r F := by
      rw [Finset.mem_insert, not_or]
      exact ⟨qr, fun hh => (Finset.mem_filter.1 hh).2 qP⟩
    have := Finset.card_le_card sub
    rw [Finset.card_insert_of_notMem h2, Finset.card_insert_of_notMem h1, card_neighborFinset_eq_degree] at this
    have := h.deg s
    omega
  rcases Nat.le_one_iff_eq_zero_or_eq_one.1 one with h0 | h1
  · refine ⟨[], by decide, ?_⟩
    rw [Finset.card_eq_zero] at h0
    unfold branches; rw [← hF, h0]; rfl
  · obtain ⟨c, hc⟩ := Finset.card_eq_one.1 h1
    have mc : c ∈ F := by rw [hc]; simp
    rw [hF, Finset.mem_filter, mem_neighborFinset] at mc
    have hb : branches G P.support s = {below G s c} := by unfold branches; rw [← hF, hc]; rfl
    rw [hb]
    refine exists_letter _ ?_ (fun x hx => ?_) (fun e => fork s hs ?_)
    · have := h.deg c
      rw [below, Multiset.card_map, Finset.card_val,
        Finset.card_erase_of_mem ((mem_neighborFinset ..).2 mc.1.symm), card_neighborFinset_eq_degree]
      omega
    · obtain ⟨w, -, rfl⟩ := Multiset.mem_map.1 hx
      have := h.deg w
      omega
    · have card : ((G.neighborFinset c).erase s).card = 2 := by
        have := congrArg Multiset.card e
        rwa [below, Multiset.card_map] at this
      obtain ⟨w₁, w₂, ne, e12⟩ := Finset.card_eq_two.1 card
      have m1 : w₁ ∈ (G.neighborFinset c).erase s := by rw [e12]; simp
      have m2 : w₂ ∈ (G.neighborFinset c).erase s := by rw [e12]; simp
      have deg : ∀ w ∈ (G.neighborFinset c).erase s, G.degree w = 3 := by
        intro w hw
        have : G.degree w - 1 ∈ below G s c := Multiset.mem_map_of_mem _ hw
        rw [e] at this
        simp at this
        omega
      have d1 := deg _ m1
      have d2 := deg _ m2
      rw [Finset.mem_erase, mem_neighborFinset] at m1 m2
      exact ⟨c, w₁, w₂, mc.1, mc.2, ne, m1.1, m2.1, m1.2, m2.2, d1, d2⟩

/-! ## Sides of an edge -/

/-- A neighbour of `x` other than `p` sees only nodes that `x` sees from the far side of `p`. -/
theorem side_step (hG : G.IsTree) {x c p y : V} (hc : G.Adj x c) (hp : G.Adj x p) (ne : c ≠ p)
    (h : G.dist c y < G.dist x y) : G.dist x y < G.dist p y := by
  rw [G.dist_comm (u := c), G.dist_comm (u := x)] at h
  rw [G.dist_comm (u := x), G.dist_comm (u := p)]
  obtain ⟨q, hq, -⟩ := (hG.1.preconnected y x).exists_path_of_dist
  rcases step_or hG hp q hq with ⟨-, e⟩ | ⟨-, e⟩
  · omega
  · exact absurd (parent_unique hG (a := y) hc hp h (by omega)) ne

/-- A node, then lists below some of its neighbours: no node twice, and every node on the node's side. -/
theorem nodup_fan (hG : G.IsTree) (x : V) (cs : List V) (f : V → List V) (hcs : cs.Nodup)
    (hadj : ∀ c ∈ cs, G.Adj x c) (hf : ∀ c ∈ cs, (f c).Nodup) (hside : ∀ c ∈ cs, ∀ y ∈ f c, G.dist c y < G.dist x y) :
    (x :: cs.flatMap f).Nodup ∧ ∀ p, G.Adj x p → p ∉ cs → ∀ y ∈ x :: cs.flatMap f, G.dist x y < G.dist p y := by
  refine ⟨nodup_cons.2 ⟨fun hm => ?_, ?_⟩, fun p hp np y hy => ?_⟩
  · obtain ⟨c, hc, hm⟩ := mem_flatMap.1 hm
    have := hside c hc x hm
    rw [G.dist_self] at this
    omega
  · rw [nodup_flatMap]
    refine ⟨hf, hcs.imp_of_mem fun {c c'} hc hc' ne => ?_⟩
    intro y hy hy'
    have h1 := side_step hG (hadj c hc) (hadj c' hc') ne (hside c hc y hy)
    have h2 := hside c' hc' y hy'
    omega
  · rcases mem_cons.1 hy with rfl | hy
    · rw [G.dist_self, dist_eq_one_iff_adj.2 hp.symm]; omega
    · obtain ⟨c, hc, hm⟩ := mem_flatMap.1 hy
      exact side_step hG (hadj c hc) hp (fun e => np (e ▸ hc)) (hside c hc y hm)

/-- Along a path that starts away from `y`, the distance from `y` grows step by step. -/
theorem dist_grow (hG : G.IsTree) (y : V) {u s : V} (p : G.Walk u s) (hp : p.IsPath)
    (h : ¬ p.Nil → G.dist u y < G.dist p.snd y) : G.dist s y = G.dist u y + p.length := by
  induction p with
  | nil => simp
  | @cons u q s had p ih =>
    have h1 := h (by simp)
    rw [Walk.snd_cons] at h1
    rw [Walk.cons_isPath_iff] at hp
    have h2 : G.dist q y = G.dist u y + 1 := by
      rw [G.dist_comm (u := q), G.dist_comm (u := u)]
      obtain ⟨w, hw, -⟩ := (hG.1.preconnected y u).exists_path_of_dist
      rcases step_or hG had w hw with ⟨-, e⟩ | ⟨-, e⟩
      · exact e
      · rw [G.dist_comm (u := y), G.dist_comm (u := y)] at e; omega
    have := ih hp.1 (fun hn => by
      have had2 := Walk.adj_snd hn
      have mem : p.snd ∈ p.support := p.getVert_mem_support 1
      have ne : p.snd ≠ u := fun e => hp.2 (e ▸ mem)
      rw [G.dist_comm (u := q), G.dist_comm (u := p.snd)]
      obtain ⟨w, hw, -⟩ := (hG.1.preconnected y q).exists_path_of_dist
      rcases step_or hG had2 w hw with ⟨-, e⟩ | ⟨-, e⟩
      · omega
      · exact absurd (parent_unique hG (a := y) had2 had.symm (by omega)
          (by rw [G.dist_comm (u := y), G.dist_comm (u := y) (v := q)]; omega)) ne)
    rw [this, h2, Walk.length_cons]; omega

/-! ## Reading the word -/

/-- Every node of the list is joined to the one it should hang on: a spine node (kind `0`) to the last spine node,
a branch node (`1`) to the last spine node, a child (`2`) to the last branch node, a leaf to the last child. -/
def Follows (G : SimpleGraph V) : List (Nat × V) → Option V → Option V → Option V → Prop
  | [], _, _, _ => True
  | (0, x) :: r, sp, br, ch => (∀ s, sp = some s → G.Adj s x) ∧ Follows G r (some x) br ch
  | (1, c) :: r, sp, _, ch => (∃ s, sp = some s ∧ G.Adj s c) ∧ Follows G r sp (some c) ch
  | (2, w) :: r, sp, br, _ => (∃ c, br = some c ∧ G.Adj c w) ∧ Follows G r sp br (some w)
  | (_ + 3, z) :: r, sp, br, ch => (∃ w, ch = some w ∧ G.Adj w z) ∧ Follows G r sp br ch

theorem follows_parent (r : List (Nat × V)) :
    ∀ (pre : List V) (col first : Bool) (i j h : Nat) (sp br ch : Option V), Follows G r sp br ch →
      (∀ s, sp = some s → pre[i]? = some s) → (∀ c, br = some c → pre[j]? = some c) →
      (∀ w, ch = some w → pre[h]? = some w) → (first = true ↔ sp = none) →
      ∀ k p, ((nodesOf (r.map (·.1)) col first pre.length i j h).getD k (false, none)).2 = some p →
        ∃ x y, (pre ++ r.map (·.2))[p]? = some x ∧ (pre ++ r.map (·.2))[pre.length + k]? = some y ∧ G.Adj x y := by
  induction r with
  | nil => intro pre col first i j h sp br ch _ _ _ _ _ k p hh; simp [nodesOf] at hh
  | cons it r ih =>
    obtain ⟨t, x⟩ := it
    intro pre col first i j h sp br ch hf hsp hbr hch hfirst k p hh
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
    have later : ∀ (col first : Bool) (i j h : Nat) (sp br ch : Option V), Follows G r sp br ch →
        (∀ s, sp = some s → (pre ++ [x])[i]? = some s) → (∀ c, br = some c → (pre ++ [x])[j]? = some c) →
        (∀ w, ch = some w → (pre ++ [x])[h]? = some w) → (first = true ↔ sp = none) → ∀ k' p, k = k' + 1 →
        ((nodesOf (r.map (·.1)) col first (pre.length + 1) i j h).getD k' (false, none)).2 = some p →
        ∃ x' y, (pre ++ x :: r.map (·.2))[p]? = some x' ∧ (pre ++ x :: r.map (·.2))[pre.length + k]? = some y
          ∧ G.Adj x' y := by
      intro col first i j h sp br ch a b c d e k' p hk hh
      have := ih (pre ++ [x]) col first i j h sp br ch a b c d e k' p (by rw [len]; exact hh)
      rw [app, len] at this
      rw [show pre.length + k = pre.length + 1 + k' by omega]
      exact this
    simp only [map_cons] at hh ⊢
    match t, hf, hh with
    | 0, hf, hh =>
      obtain ⟨had, hf⟩ := hf
      simp only [nodesOf] at hh
      cases k with
      | zero =>
        simp only [getD_cons_zero] at hh
        cases first with
        | true => cases hh
        | false =>
          have : sp ≠ none := fun e => by simpa using hfirst.2 e
          obtain ⟨s, hs⟩ := Option.ne_none_iff_exists'.1 this
          have : i = p := by simpa using hh
          subst this
          exact ⟨s, x, get _ _ (hsp s hs), here, had s hs⟩
      | succ k =>
        simp only [getD_cons_succ] at hh
        exact later _ _ _ _ _ (some x) br ch hf me (keep br j hbr) (keep ch h hch) (by simp) k p rfl hh
    | 1, hf, hh =>
      obtain ⟨⟨s, hs, had⟩, hf⟩ := hf
      simp only [nodesOf] at hh
      cases k with
      | zero =>
        have : i = p := by simpa using hh
        subst this
        exact ⟨s, x, get _ _ (hsp s hs), here, had⟩
      | succ k =>
        simp only [getD_cons_succ] at hh
        exact later _ _ _ _ _ sp (some x) ch hf (keep sp i hsp) me (keep ch h hch) hfirst k p rfl hh
    | 2, hf, hh =>
      obtain ⟨⟨c, hc, had⟩, hf⟩ := hf
      simp only [nodesOf] at hh
      cases k with
      | zero =>
        have : j = p := by simpa using hh
        subst this
        exact ⟨c, x, get _ _ (hbr c hc), here, had⟩
      | succ k =>
        simp only [getD_cons_succ] at hh
        exact later _ _ _ _ _ sp br (some x) hf (keep sp i hsp) (keep br j hbr) me hfirst k p rfl hh
    | n + 3, hf, hh =>
      obtain ⟨⟨w, hw, had⟩, hf⟩ := hf
      simp only [nodesOf] at hh
      cases k with
      | zero =>
        have : h = p := by simpa using hh
        subst this
        exact ⟨w, x, get _ _ (hch w hw), here, had⟩
      | succ k =>
        simp only [getD_cons_succ] at hh
        exact later _ _ _ _ _ sp br ch hf (keep sp i hsp) (keep br j hbr) (keep ch h hch) hfirst k p rfl hh

/-- A spine node, then each of its branches: the branch node, then each child followed by its leaves. -/
def block (bs : List V) (ws : V → List V) (lv : V → V → List V) (u : V) : List (Nat × V) :=
  (0, u) :: bs.flatMap fun c => (1, c) :: (ws c).flatMap fun w => (2, w) :: (lv c w).map fun z => (3, z)

theorem follows_leaves (zs : List V) (r : List (Nat × V)) (s c w : V) (h : ∀ z ∈ zs, G.Adj w z)
    (hr : Follows G r (some s) (some c) (some w)) :
    Follows G (zs.map (fun z => (3, z)) ++ r) (some s) (some c) (some w) := by
  induction zs with
  | nil => exact hr
  | cons z zs ih =>
    exact ⟨⟨w, rfl, h z mem_cons_self⟩, ih fun z hz => h z (mem_cons_of_mem _ hz)⟩

theorem follows_children (lv : V → V → List V) (s c : V) (ws : List V) (r : List (Nat × V))
    (h : ∀ w ∈ ws, G.Adj c w ∧ ∀ z ∈ lv c w, G.Adj w z) (hr : ∀ ch, Follows G r (some s) (some c) ch)
    (ch : Option V) :
    Follows G ((ws.flatMap fun w => (2, w) :: (lv c w).map fun z => (3, z)) ++ r) (some s) (some c) ch := by
  induction ws generalizing ch with
  | nil => exact hr ch
  | cons w ws ih =>
    simp only [flatMap_cons, cons_append, append_assoc]
    refine ⟨⟨c, rfl, (h w mem_cons_self).1⟩, ?_⟩
    exact follows_leaves _ _ _ _ _ (h w mem_cons_self).2 (ih (fun w hw => h w (mem_cons_of_mem _ hw)) _)

theorem follows_branches (ws : V → List V) (lv : V → V → List V) (bs : List V) (r : List (Nat × V)) (s : V)
    (h : ∀ c ∈ bs, G.Adj s c ∧ ∀ w ∈ ws c, G.Adj c w ∧ ∀ z ∈ lv c w, G.Adj w z)
    (hr : ∀ br ch, Follows G r (some s) br ch) (br ch : Option V) :
    Follows G ((bs.flatMap fun c => (1, c) :: (ws c).flatMap fun w => (2, w) :: (lv c w).map fun z => (3, z)) ++ r)
      (some s) br ch := by
  induction bs generalizing br ch with
  | nil => exact hr br ch
  | cons c bs ih =>
    simp only [flatMap_cons, cons_append, append_assoc]
    refine ⟨⟨s, rfl, (h c mem_cons_self).1⟩, ?_⟩
    exact follows_children lv s c (ws c) _ (h c mem_cons_self).2 (fun ch => ih (fun c hc => h c (mem_cons_of_mem _ hc)) _ _) ch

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

/-- **Lemma 2.**  A tree with a spine for the letter list `L` is the tree of a word in these letters. -/
theorem exists_word (hb : L.head? = some []) (hL : Sorted L) (hG : G.IsTree) {a b : V} {P : G.Walk a b}
    (hP : Spine L G P) : ∃ v : List Nat, (∀ l ∈ v, l < L.length) ∧ Nonempty (tree L v ≃g G) := by
  have pos : 0 < L.length := by cases L <;> simp_all
  have h0 : letter L 0 = [] := by
    unfold letter; cases L <;> simp_all
  set U := P.support with hU
  have Und : U.Nodup := hP.path.support_nodup
  set F : V → Finset V := fun u => (G.neighborFinset u).filter (· ∉ U) with hF
  set lv : V → V → List V := fun c w => ((G.neighborFinset w).erase c).toList with hlv
  -- the letter, and the order of the branches and of their children, at each spine node
  have pick : ∀ u, ∃ (l : Nat) (bs : List V) (ws : V → List V), u ∈ U → l < L.length ∧ bs.Perm (F u).toList ∧
      (∀ c ∈ bs, (ws c).Perm ((G.neighborFinset c).erase u).toList) ∧
      bs.map (fun c => (ws c).map fun w => G.degree w - 1) = letter L l := by
    intro u
    by_cases hu : u ∈ U
    · obtain ⟨lt, hlt, e⟩ := hP.hanging u hu
      obtain ⟨l, hl, el⟩ := getElem_of_mem hlt
      set srt : V → List Nat := fun c => (below G u c).sort (· ≤ ·) with hsrt
      have perm1 : ((F u).toList.map srt).Perm lt := by
        rw [← Multiset.coe_eq_coe, ← Multiset.map_coe, Finset.coe_toList]
        have := congrArg (Multiset.map fun m : Multiset ℕ => m.sort (· ≤ ·)) e
        unfold branches asSet at this
        rw [Multiset.map_map, Multiset.map_coe, List.map_map] at this
        refine this.trans (congrArg _ ?_)
        conv_rhs => rw [← map_id lt]
        apply map_congr_left; intro br hbr
        show (br : Multiset ℕ).sort (· ≤ ·) = br
        rw [Multiset.coe_sort]
        exact hL lt hlt br hbr
      obtain ⟨bs, p, q⟩ := perm_map_of_perm _ _ _ perm1
      have ch : ∀ c, ∃ ws : List V, ws.Perm ((G.neighborFinset c).erase u).toList ∧
          ws.map (fun w => G.degree w - 1) = srt c := by
        intro c
        apply perm_map_of_perm
        rw [← Multiset.coe_eq_coe, ← Multiset.map_coe, Finset.coe_toList, hsrt]
        simp only [Multiset.sort_eq]
        rfl
      choose ws wp wq using ch
      refine ⟨l, bs, ws, fun _ => ⟨hl, p, fun c _ => wp c, ?_⟩⟩
      rw [show letter L l = lt by simp [letter, getD_eq_getElem?_getD, hl, el], ← q]
      exact map_congr_left fun c _ => wq c
    · exact ⟨0, [], fun _ => [], fun h => absurd h hu⟩
  choose ℓ bs ws pick using pick
  have hbs : ∀ u ∈ U, ∀ c, c ∈ bs u ↔ G.Adj u c ∧ c ∉ U := by
    intro u hu c
    rw [(pick u hu).2.1.mem_iff, Finset.mem_toList, hF]
    simp
  have hws : ∀ u ∈ U, ∀ c ∈ bs u, ∀ w, w ∈ ws u c ↔ G.Adj c w ∧ w ≠ u := by
    intro u hu c hc w
    rw [((pick u hu).2.2.1 c hc).mem_iff]
    simp [and_comm]
  have hlvm : ∀ c w z, z ∈ lv c w ↔ G.Adj w z ∧ z ≠ c := by
    intro c w z
    simp [hlv, and_comm]
  -- the list of nodes with their kinds
  set N : List (Nat × V) := U.flatMap fun u => block (bs u) (ws u) lv u with hN
  have hfol : Follows G N none none none := by
    have : ∀ (U' : List V), U'.IsChain G.Adj → (∀ u ∈ U', u ∈ U) → ∀ (sp br ch : Option V),
        (∀ s, sp = some s → ∀ u ∈ U'.head?, G.Adj s u) →
        Follows G (U'.flatMap fun u => block (bs u) (ws u) lv u) sp br ch := by
      intro U'
      induction U' with
      | nil => intro _ _ _ _ _ _; trivial
      | cons u U' ih =>
        intro hc hmem sp br ch hsp
        simp only [flatMap_cons, block, cons_append]
        refine ⟨fun s hs => hsp s hs u rfl, ?_⟩
        have hu := hmem u mem_cons_self
        refine follows_branches (ws u) lv (bs u) _ u (fun c hc' => ?_) (fun br ch => ?_) br ch
        · refine ⟨((hbs u hu c).1 hc').1, fun w hw => ⟨((hws u hu c hc' w).1 hw).1, fun z hz => ((hlvm _ _ _).1 hz).1⟩⟩
        refine ih hc.of_cons (fun v hv => hmem v (mem_cons_of_mem _ hv)) (some u) br ch fun s hs v hv => ?_
        cases U' with
        | nil => cases hv
        | cons w U' =>
          cases hv
          exact Option.some.inj hs ▸ (isChain_cons_cons.1 hc).1
    exact this U P.isChain_adj_support (fun _ h => h) none none none (fun _ h => by cases h)
  -- the word
  have U2 : 2 ≤ U.length := by
    rw [hU, Walk.length_support]
    by_contra hlt
    exact hP.ne (Walk.eq_of_length_eq_zero (p := P) (by omega))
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
  -- the ends are bare
  have ends : ∀ u, u = a ∨ u = b → u ∈ U ∧ letter L (ℓ u) = [] := by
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
      · exact h2 (hP.enda c h1)
      · exact h2 (hP.endb c h1)
    refine ⟨huU, ?_⟩
    rw [← (pick u huU).2.2.2, nb]; rfl
  set v := mid.map ℓ with hv
  have hv8 : ∀ l ∈ v, l < L.length := by
    intro l hl
    obtain ⟨u, hu, rfl⟩ := mem_map.1 hl
    exact (pick u (memU u (by simp [hu]))).1
  have hkinds : N.map (·.1) = kinds L v := by
    have one : ∀ u ∈ U, (block (bs u) (ws u) lv u).map (·.1) = kindsOfLetter L (ℓ u) := by
      intro u hu
      have e := (pick u hu).2.2.2
      simp only [block, map_cons, kindsOfLetter]
      rw [← e, map_flatMap, flatMap_map]
      congr 1
      apply flatMap_congr
      intro c hc
      simp only [map_cons, map_flatMap, kindsOfBr, flatMap_map]
      congr 1
      apply flatMap_congr
      intro w hw
      have had := ((hws u hu c hc w).1 hw).1
      have len : (lv c w).length = G.degree w - 1 := by
        rw [hlv]
        simp only [Finset.length_toList]
        rw [Finset.card_erase_of_mem ((mem_neighborFinset ..).2 had.symm), card_neighborFinset_eq_degree]
      simp only [map_cons, List.map_map, Function.comp_def, map_const', len]
    have bare : ∀ u, u = a ∨ u = b → (block (bs u) (ws u) lv u).map (·.1) = kindsOfLetter L 0 := by
      intro u hu
      rw [one u (ends u hu).1]
      unfold kindsOfLetter; rw [(ends u hu).2, h0]
    have mids : ∀ u ∈ mid, (block (bs u) (ws u) lv u).map (·.1) = kindsOfLetter L (ℓ u) :=
      fun u hu => one u (memU u (by simp [hu]))
    have e1 : mid.flatMap (fun u => (block (bs u) (ws u) lv u).map (·.1)) = mid.flatMap (fun u => kindsOfLetter L (ℓ u)) :=
      flatMap_congr mids
    rw [hN, hmid]
    unfold kinds
    simp only [flatMap_cons, flatMap_append, flatMap_nil, map_append, map_flatMap, append_nil,
      bare a (Or.inl rfl), bare b (Or.inr rfl), e1, hv, flatMap_map]
  -- the nodes below one spine node
  set nodes : V → List V := fun u => u :: (bs u).flatMap fun c => c :: (ws u c).flatMap fun w => w :: lv c w
    with hnodes
  have hsnd : N.map (·.2) = U.flatMap nodes := by
    rw [hN, map_flatMap]
    apply flatMap_congr
    intro u _
    simp only [block, map_cons, map_flatMap, List.map_map, Function.comp_def, map_id', hnodes]
  have blockOK : ∀ u ∈ U, (nodes u).Nodup ∧ ∀ q, G.Adj u q → q ∈ U → ∀ y ∈ nodes u, G.dist u y < G.dist q y := by
    intro u hu
    have bnd : (bs u).Nodup := (pick u hu).2.1.nodup_iff.2 (Finset.nodup_toList _)
    have br : ∀ c ∈ bs u, (c :: (ws u c).flatMap fun w => w :: lv c w).Nodup ∧
        ∀ y ∈ c :: (ws u c).flatMap (fun w => w :: lv c w), G.dist c y < G.dist u y := by
      intro c hc
      have uc := ((hbs u hu c).1 hc).1
      have wnd : (ws u c).Nodup := ((pick u hu).2.2.1 c hc).nodup_iff.2 (Finset.nodup_toList _)
      have ch : ∀ w ∈ ws u c, (w :: lv c w).Nodup ∧ ∀ y ∈ w :: lv c w, G.dist w y < G.dist c y := by
        intro w hw
        have cw := ((hws u hu c hc w).1 hw).1
        have := nodup_fan hG w (lv c w) (fun z => [z]) (Finset.nodup_toList _)
          (fun z hz => ((hlvm _ _ _).1 hz).1) (fun z _ => nodup_singleton z)
          (fun z hz y hy => by
            rw [mem_singleton] at hy; subst hy
            rw [G.dist_self, dist_eq_one_iff_adj.2 ((hlvm _ _ _).1 hz).1]; omega)
        rw [flatMap_singleton' (lv c w)] at this
        exact ⟨this.1, this.2 c cw.symm (fun hh => ((hlvm _ _ _).1 hh).2 rfl)⟩
      have := nodup_fan hG c (ws u c) (fun w => w :: lv c w) wnd
        (fun w hw => ((hws u hu c hc w).1 hw).1) (fun w hw => (ch w hw).1) (fun w hw => (ch w hw).2)
      exact ⟨this.1, this.2 u uc.symm (fun hh => ((hws u hu c hc u).1 hh).2 rfl)⟩
    have := nodup_fan hG u (bs u) (fun c => c :: (ws u c).flatMap fun w => w :: lv c w) bnd
      (fun c hc => ((hbs u hu c).1 hc).1) (fun c hc => (br c hc).1) (fun c hc => (br c hc).2)
    exact ⟨this.1, fun q uq qU => this.2 q uq (fun hh => ((hbs u hu q).1 hh).2 qU)⟩
  -- no node below two spine nodes
  have apart : ∀ (u u' : V) (Q : G.Walk u u'), Q.IsPath → Q.support ⊆ U → ∀ y, y ∈ nodes u → y ∈ nodes u' → u = u' := by
    intro u u' Q hQ sub y hy hy'
    have go : ∀ (u u' : V) (Q : G.Walk u u'), Q.IsPath → Q.support ⊆ U → y ∈ nodes u →
        G.dist u' y = G.dist u y + Q.length := by
      intro u u' Q hQ sub hy
      apply dist_grow hG y Q hQ
      intro hn
      exact (blockOK u (sub Q.start_mem_support)).2 _ (Walk.adj_snd hn) (sub (Q.getVert_mem_support 1)) y hy
    have h1 := go u u' Q hQ sub hy
    have h2 := go u' u Q.reverse hQ.reverse (by simpa using sub) hy'
    rw [Walk.length_reverse] at h2
    exact Walk.eq_of_length_eq_zero (p := Q) (by omega)
  have ndN : (N.map (·.2)).Nodup := by
    rw [hsnd, nodup_flatMap]
    refine ⟨fun u hu => (blockOK u hu).1, Und.imp_of_mem fun {u u'} hu hu' ne => ?_⟩
    intro y hy hy'
    apply ne
    have : u' ∈ (P.takeUntil u hu).support ∨ u' ∈ (P.dropUntil u hu).support := by
      rw [← Walk.mem_support_append_iff, P.take_spec hu]; exact hu'
    rcases this with h | h
    · refine (apart u' u ((P.takeUntil u hu).dropUntil u' h) ((hP.path.takeUntil hu).dropUntil h) ?_ y hy' hy).symm
      exact fun z hz => P.support_takeUntil_subset_support hu
        ((P.takeUntil u hu).support_dropUntil_subset_support h hz)
    · refine apart u u' ((P.dropUntil u hu).takeUntil u' h) ((hP.path.dropUntil hu).takeUntil h) ?_ y hy hy'
      exact fun z hz => P.support_dropUntil_subset_support hu
        ((P.dropUntil u hu).support_takeUntil_subset_support h hz)
  -- every node is there
  have allN : ∀ x, x ∈ N.map (·.2) := by
    intro x
    rw [hsnd, mem_flatMap]
    by_cases xU : x ∈ U
    · exact ⟨x, xU, mem_cons_self⟩
    obtain ⟨s, hs, hmin⟩ := Finset.exists_min_image U.toFinset (fun s => G.dist s x)
      ⟨a, mem_toFinset.2 P.start_mem_support⟩
    rw [mem_toFinset] at hs
    have d3 : G.dist s x ≤ 3 := by
      obtain ⟨t, ht, hd⟩ := hP.near x
      exact Nat.le_trans (hmin t (mem_toFinset.2 ht)) hd
    refine ⟨s, hs, mem_cons_of_mem _ (mem_flatMap.2 ?_)⟩
    obtain ⟨p, hp, hl⟩ := (hG.1.preconnected s x).exists_path_of_dist
    have off : ∀ (m : V) (q : G.Walk m x), q.length < G.dist s x → m ∉ U := by
      intro m q hq hm
      have := hmin m (mem_toFinset.2 hm)
      have := dist_le q
      omega
    cases p with
    | nil => exact absurd hs xU
    | @cons _ m _ h1 p =>
      rw [Walk.length_cons] at hl
      have mU : m ∉ U := off m p (by omega)
      have mb : m ∈ bs s := (hbs s hs m).2 ⟨h1, mU⟩
      refine ⟨m, mb, ?_⟩
      cases p with
      | nil => exact mem_cons_self
      | @cons _ m2 _ h2 p =>
        rw [Walk.cons_isPath_iff] at hp
        rw [Walk.support_cons, mem_cons, not_or] at hp
        obtain ⟨hp, -, s2⟩ := hp
        have s2' : m2 ≠ s := fun e => s2 (e ▸ p.start_mem_support)
        have w2 : m2 ∈ ws s m := (hws s hs m mb m2).2 ⟨h2, s2'⟩
        refine mem_cons_of_mem _ (mem_flatMap.2 ⟨m2, w2, ?_⟩)
        cases p with
        | nil => exact mem_cons_self
        | @cons _ m3 _ h3 p =>
          have m3m : m3 ≠ m := by
            intro e
            rw [Walk.cons_isPath_iff, Walk.support_cons, mem_cons, not_or] at hp
            exact hp.2.2 (e ▸ p.start_mem_support)
          cases p with
          | nil => exact mem_cons_of_mem _ ((hlvm _ _ _).2 ⟨h3, m3m⟩)
          | cons h4 p =>
            rw [Walk.length_cons, Walk.length_cons, Walk.length_cons] at hl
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
    have := follows_parent (G := G) N [] true true (kinds L v).length (kinds L v).length (kinds L v).length
      none none none hfol (fun _ h => by cases h) (fun _ h => by cases h) (fun _ h => by cases h) (by simp) x.1 y.1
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

end ThreeSteps
