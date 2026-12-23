import Graceful.Defs
import Stack
import LeafInsert

/-!
# Bridges from the two older definitions on edge lists to `IsGraceful`

`Stack.Graceful E N` and `LeafInsert.Graceful E m` speak about lists of edges between numbers; a node is its label.
`GT.ofList` turns such a list into a graph on the labels.  Both older definitions give `IsGraceful` of that graph
with the identity labelling; `Stack.Graceful` also gives a tree (it contains connectivity), `LeafInsert.Graceful`
does once connectivity is added.
-/

open SimpleGraph

namespace GT

theorem stack_reach {E : List (ℕ × ℕ)} {N : ℕ} (hE : ∀ e ∈ E, e.1 ≤ N ∧ e.2 ≤ N) {u v : ℕ}
    (h : Stack.Reach E u v) (hu : u < N + 1) (hv : v < N + 1) :
    (ofList (N + 1) E).Reachable ⟨u, hu⟩ ⟨v, hv⟩ := by
  induction h with
  | refl => exact Reachable.refl _
  | @step v w _ hvw ih =>
    have hv' : v < N + 1 := by
      rcases hvw with h | h
      · have := hE _ h; simp only at this; omega
      · have := hE _ h; simp only at this; omega
    by_cases e : v = w
    · subst e; exact ih hv'
    · exact (ih hv').trans (Adj.reachable ⟨by simpa using e, hvw⟩)

/-- A connected graph given by a list of at most `N` edges on `0..N` is a tree. -/
theorem ofList_isTree {E : List (ℕ × ℕ)} {N : ℕ} (hs : E.length ≤ N) (hc : (ofList (N + 1) E).Connected) :
    (ofList (N + 1) E).IsTree := by
  classical
  rw [isTree_iff_connected_and_card]
  refine ⟨hc, ?_⟩
  have h1 := hc.card_vert_le_card_edgeSet_add_one
  have h2 : Nat.card (ofList (N + 1) E).edgeSet ≤ E.length := by
    rw [Nat.card_coe_set_eq]
    let S : Finset (Sym2 (Fin (N + 1))) :=
      (E.map fun e => s(Fin.ofNat (N + 1) e.1, Fin.ofNat (N + 1) e.2)).toFinset
    have hsub : (ofList (N + 1) E).edgeSet ⊆ ↑S := by
      intro e he
      induction e with | _ a b
      obtain ⟨-, h | h⟩ := he
      · exact List.mem_toFinset.2 (List.mem_map.2 ⟨_, h, by simp⟩)
      · exact List.mem_toFinset.2 (List.mem_map.2 ⟨_, h, by simp [Sym2.eq_swap]⟩)
    calc _ ≤ (S : Set _).ncard := Set.ncard_le_ncard hsub S.finite_toSet
      _ = S.card := Set.ncard_coe_finset S
      _ ≤ _ := (List.toFinset_card_le _).trans (by simp)
  rw [Nat.card_eq_fintype_card (α := Fin (N + 1)), Fintype.card_fin] at *
  omega

/-- If equal lengths in the list mean the same edge, the identity labelling is graceful. -/
theorem ofList_isGraceful {E : List (ℕ × ℕ)} {n : ℕ}
    (h : ∀ e ∈ E, ∀ e' ∈ E, ((e.1 : ℤ) - e.2).natAbs = ((e'.1 : ℤ) - e'.2).natAbs → e = e') :
    IsGraceful (ofList n E) Fin.val := by
  refine ⟨Fin.val_injective, fun v => by simp, ?_⟩
  rintro a b c d ⟨-, h1 | h1⟩ ⟨-, h2 | h2⟩ e
  all_goals
    have := h _ h1 _ h2 (by dsimp only; omega)
    simp only [Prod.mk.injEq, Fin.val_inj] at this
    obtain ⟨rfl, rfl⟩ := this
    first | rfl | exact Sym2.eq_swap

/-- `Stack.Graceful` gives a tree with `IsGraceful`. -/
theorem of_stack {E : List (ℕ × ℕ)} {N : ℕ} (h : Stack.Graceful E N) :
    (ofList (N + 1) E).IsTree ∧ IsGraceful (ofList (N + 1) E) Fin.val := by
  constructor
  · refine ofList_isTree h.size.le ((connected_iff_exists_forall_reachable _).2 ⟨⟨0, by omega⟩, fun v => ?_⟩)
    exact stack_reach h.verts (h.conn v (by omega)) _ v.2
  · apply ofList_isGraceful
    have hnd : (E.map Stack.len).Nodup := h.lens.nodup_iff.2 List.nodup_range'
    intro e he e' he' hl
    refine List.inj_on_of_nodup_map hnd he he' ?_
    simp only [Stack.len]; split_ifs <;> omega

theorem num_le_one {p : ℕ × ℕ → Prop} [DecidablePred p] :
    ∀ {E : List (ℕ × ℕ)}, LeafInsert.num p E ≤ 1 → ∀ e ∈ E, ∀ e' ∈ E, p e → p e' → e = e'
  | [], _, _, h, _, _, _, _ => by simp at h
  | x :: E, h, e, he, e', he', pe, pe' => by
    have pos : ∀ {F : List (ℕ × ℕ)} {y}, y ∈ F → p y → 1 ≤ LeafInsert.num p F := by
      intro F
      induction F with
      | nil => intro y hy; simp at hy
      | cons z F ih =>
        intro y hy py
        rcases List.mem_cons.1 hy with rfl | hy
        · simp [LeafInsert.num, py]
        · have := ih hy py; simp only [LeafInsert.num]; omega
    simp only [LeafInsert.num] at h
    rcases List.mem_cons.1 he with rfl | k <;> rcases List.mem_cons.1 he' with rfl | k'
    · rfl
    · have := pos k' pe'; rw [ite_eq_left pe] at h; omega
    · have := pos k pe; rw [ite_eq_left pe'] at h; omega
    · exact num_le_one (by omega) e k e' k' pe pe'

/-- `LeafInsert.Graceful` gives `IsGraceful`; with connectivity, a tree. -/
theorem of_leafInsert {E : List (ℕ × ℕ)} {m : ℕ} (h : LeafInsert.Graceful E m) :
    IsGraceful (ofList (m + 1) E) Fin.val ∧
      ((ofList (m + 1) E).Connected → (ofList (m + 1) E).IsTree) := by
  refine ⟨ofList_isGraceful fun e he e' he' hl => ?_, ofList_isTree h.size.le⟩
  have h1 := h.ends e he
  have h2 := h.ends e' he'
  exact num_le_one (h.once (LeafInsert.len e) (by simp only [LeafInsert.len]; omega)
    (by simp only [LeafInsert.len]; omega)).le e he e' he' rfl (by simp only [LeafInsert.len]; omega)

/-- `Nest.Graceful` and `IsGraceful` agree on trees (`Nest.isGraceful_iff`), restated for the α form. -/
theorem isAlpha_iff_nest {V : Type} [Fintype V] {G : SimpleGraph V} (hG : G.IsTree) (f : V → ℕ) :
    IsAlpha G f ↔ Nest.Graceful G f (Fintype.card V - 1) ∧ ∃ g, Nest.Throat G f g := by
  rw [IsAlpha, Nest.isGraceful_iff hG]

/-! ### Small checks of the definitions by `decide` -/

/-- The path on 4 nodes, labels 0, 3, 1, 2 along it. -/
abbrev P4 := ofList 4 [(0, 3), (3, 1), (1, 2)]

example : P4.IsTree := by decide
example : IsGraceful P4 Fin.val := by decide
example : IsAlpha P4 Fin.val := by decide
/-- Positions of the same labelling: low nodes 0, 1 on 0, 1; high nodes 3, 2 on 0, 1; sums 0, 1, 2. -/
example : PosAlpha P4 ![true, true, false, false] ![0, 1, 1, 0] := by decide
/-- Not graceful: two edges of length 1. -/
example : ¬ IsGraceful (ofList 3 [(0, 1), (1, 2)]) Fin.val := by decide
/-- Graceful but not an α-labelling: the path 3, 0, 4, 2, 1; node 2 has a smaller and a larger neighbour. -/
example : IsGraceful (ofList 5 [(0, 4), (0, 3), (2, 4), (1, 2)]) Fin.val ∧
    ¬ IsAlpha (ofList 5 [(0, 4), (0, 3), (2, 4), (1, 2)]) Fin.val := by decide

end GT

#print axioms GT.isAlpha_iff_exists_pos
#print axioms GT.of_stack
#print axioms GT.of_leafInsert
#print axioms GT.isAlpha_iff_nest
