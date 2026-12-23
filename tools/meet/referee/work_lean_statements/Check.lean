-- NOTE (helm, 23 Dec 2026): this file is the reader's record against the library as of commit f8753869.
-- Its theorem cattell2_repaired_false refutes the OLD repaired statement, corrected in 5f841802 (ledger row 218),
-- so the file no longer compiles against the current library. Kept as a record; not part of the build.
import Graceful.Printed
import Graceful.TheoremJ
import Graceful.WideNode
import Graceful.Diameter4
import Graceful.Gluing
import Graceful.KotzigOrder

/-! Second reader's checks.  From `lean/`, after `lake build`:
`lake env lean ../tools/meet/referee/work_lean_statements/Check.lean` -/

open SimpleGraph Finset
namespace GT.Reader

set_option synthInstance.maxSize 4000 in
set_option synthInstance.maxHeartbeats 400000 in
set_option maxRecDepth 100000 in
/-- The centre of the path of 9 nodes never has position 1: every way to place 9 nodes, by the kernel. -/
theorem p9 : ∀ a c : Fin 5, a ≠ c → a.1 ≠ 1 → c.1 ≠ 1 → ∀ b : Fin 4, a.1 + b ≠ b.1 + c →
    ∀ d : Fin 4, b ≠ d → c.1 + d ≠ a.1 + b → c.1 + d ≠ b.1 + c → d.1 + 1 ≠ a.1 + b → d.1 + 1 ≠ b.1 + c →
    d.1 + 1 ≠ c.1 + d →
    ∀ f : Fin 4, b ≠ f → d ≠ f → 1 + f.1 ≠ a.1 + b → 1 + f.1 ≠ b.1 + c → 1 + f.1 ≠ c.1 + d →
    ∀ g : Fin 5, a ≠ g → c ≠ g → g.1 ≠ 1 → f.1 + g ≠ a.1 + b → f.1 + g ≠ b.1 + c → f.1 + g ≠ c.1 + d →
      f.1 + g ≠ d.1 + 1 →
    ∀ h : Fin 4, b ≠ h → d ≠ h → f ≠ h → g.1 + h ≠ a.1 + b → g.1 + h ≠ b.1 + c → g.1 + h ≠ c.1 + d →
      g.1 + h ≠ d.1 + 1 → g.1 + h ≠ 1 + f.1 →
    ∀ i : Fin 5, a ≠ i → c ≠ i → g ≠ i → i.1 ≠ 1 → h.1 + i ≠ a.1 + b → h.1 + i ≠ b.1 + c → h.1 + i ≠ c.1 + d →
      h.1 + i ≠ d.1 + 1 → h.1 + i ≠ 1 + f.1 → h.1 + i ≠ f.1 + g → False := by decide +kernel

theorem path9_centre : 1 ∉ depthSet (pathGraph 9) 4 := by
  rintro ⟨c, p, h, h4⟩
  have col : Proper (pathGraph 9) (fun v => decide (v.1 % 2 = 0)) := by
    intro a b hab; have := pathGraph_adj.1 hab; simp only [ne_eq, decide_eq_decide]; omega
  replace h := h.recolor (connected_pathGraph_add_one 8) col
  clear col c
  set c : Fin 9 → Bool := fun v => decide (v.1 % 2 = 0) with hcdef
  have adj : ∀ i j : Fin 9, i.1 + 1 = j.1 → (pathGraph 9).Adj i j := fun i j e => pathGraph_adj.2 (.inl e)
  have e5 : cls c true = 5 := by decide
  have e4 : cls c false = 4 := by decide
  have l0 : p 0 < 5 := e5 ▸ h.lt 0
  have l1 : p 1 < 4 := e4 ▸ h.lt 1
  have l2 : p 2 < 5 := e5 ▸ h.lt 2
  have l3 : p 3 < 4 := e4 ▸ h.lt 3
  have l5 : p 5 < 4 := e4 ▸ h.lt 5
  have l6 : p 6 < 5 := e5 ▸ h.lt 6
  have l7 : p 7 < 4 := e4 ▸ h.lt 7
  have l8 : p 8 < 5 := e5 ▸ h.lt 8
  have ne : ∀ i j : Fin 9, i ≠ j → c i = c j → p i ≠ p j := fun i j hij hc e => hij (h.inj i j hc e)
  have se : ∀ i i' j j' : Fin 9, i.1 + 1 = i'.1 → j.1 + 1 = j'.1 → i ≠ j → p i + p i' ≠ p j + p j' := by
    intro i i' j j' hi hj hij e
    have := h.sums i i' j j' (adj _ _ hi) (adj _ _ hj) e
    rw [Sym2.eq_iff] at this
    rcases this with ⟨a, -⟩ | ⟨a, b⟩
    · exact hij a
    · subst a b; omega
  have F : ∀ {k : ℕ} {x y : ℕ} (hx : x < k) (hy : y < k), x ≠ y → (⟨x, hx⟩ : Fin k) ≠ ⟨y, hy⟩ := by
    intro k x y hx hy h e; exact h (Fin.mk.inj_iff.1 e)
  have hc : ∀ i j : Fin 9, i.1 % 2 = j.1 % 2 → c i = c j := by
    intro i j e; simp only [hcdef, e]
  have n4 : ∀ i : Fin 9, i ≠ 4 → i.1 % 2 = 0 → p i ≠ 1 := fun i a b => by
    rw [← h4]; exact ne i 4 a (hc _ _ (by simpa using b))
  have s34 : ∀ i i' : Fin 9, i.1 + 1 = i'.1 → i ≠ 3 → p 3 + 1 ≠ p i + p i' := fun i i' a b => by
    rw [← h4]; exact se 3 4 i i' rfl a (Ne.symm b)
  have s45 : ∀ i i' : Fin 9, i.1 + 1 = i'.1 → i ≠ 4 → 1 + p 5 ≠ p i + p i' := fun i i' a b => by
    rw [← h4]; exact se 4 5 i i' rfl a (Ne.symm b)
  have S := fun (i i' j j' : Fin 9) => se i i' j j'
  exact p9 ⟨p 0, l0⟩ ⟨p 2, l2⟩ (F _ _ (ne 0 2 (by decide) (hc _ _ rfl))) (n4 0 (by decide) rfl) (n4 2 (by decide) rfl)
    ⟨p 1, l1⟩ (S 0 1 1 2 rfl rfl (by decide))
    ⟨p 3, l3⟩ (F _ _ (ne 1 3 (by decide) (hc _ _ rfl))) (S 2 3 0 1 rfl rfl (by decide)) (S 2 3 1 2 rfl rfl (by decide))
    (s34 0 1 rfl (by decide)) (s34 1 2 rfl (by decide)) (s34 2 3 rfl (by decide))
    ⟨p 5, l5⟩ (F _ _ (ne 1 5 (by decide) (hc _ _ rfl))) (F _ _ (ne 3 5 (by decide) (hc _ _ rfl)))
    (s45 0 1 rfl (by decide)) (s45 1 2 rfl (by decide)) (s45 2 3 rfl (by decide))
    ⟨p 6, l6⟩ (F _ _ (ne 0 6 (by decide) (hc _ _ rfl))) (F _ _ (ne 2 6 (by decide) (hc _ _ rfl))) (n4 6 (by decide) rfl)
    (S 5 6 0 1 rfl rfl (by decide)) (S 5 6 1 2 rfl rfl (by decide)) (S 5 6 2 3 rfl rfl (by decide))
    (s34 5 6 rfl (by decide)).symm
    ⟨p 7, l7⟩ (F _ _ (ne 1 7 (by decide) (hc _ _ rfl))) (F _ _ (ne 3 7 (by decide) (hc _ _ rfl)))
    (F _ _ (ne 5 7 (by decide) (hc _ _ rfl)))
    (S 6 7 0 1 rfl rfl (by decide)) (S 6 7 1 2 rfl rfl (by decide)) (S 6 7 2 3 rfl rfl (by decide))
    (s34 6 7 rfl (by decide)).symm (s45 6 7 rfl (by decide)).symm
    ⟨p 8, l8⟩ (F _ _ (ne 0 8 (by decide) (hc _ _ rfl))) (F _ _ (ne 2 8 (by decide) (hc _ _ rfl)))
    (F _ _ (ne 6 8 (by decide) (hc _ _ rfl))) (n4 8 (by decide) rfl)
    (S 7 8 0 1 rfl rfl (by decide)) (S 7 8 1 2 rfl rfl (by decide)) (S 7 8 2 3 rfl rfl (by decide))
    (s34 7 8 rfl (by decide)).symm (s45 7 8 rfl (by decide)).symm (S 7 8 5 6 rfl rfl (by decide))

/-- The REPAIRED Theorem 2 of `Classical/Zero.lean` is false: it promises position 1. -/
theorem cattell2_repaired_false : ¬ Classical.Cattell2007_Theorem2 := by
  intro h
  refine path9_centre ?_
  rw [h 9 4]
  refine ⟨?_, by rintro (h | h | h) <;> omega⟩
  have : 3 ≤ far (pathGraph 9) 4 := by
    unfold far
    refine le_trans (by decide : 3 ≤ ({4, 3 + 3, 2} : Finset (Fin 9)).card) (card_le_card ?_)
    intro w hw
    have col : Proper (pathGraph 9) (fun v => decide (v.1 % 2 = 0)) := by
      intro a b hab; have := pathGraph_adj.1 hab; simp only [ne_eq, decide_eq_decide]; omega
    rw [mem_filter]
    refine ⟨mem_univ _, (col.iff_even (connected_pathGraph_add_one 8) 4 w).1 ?_⟩
    simp only [mem_insert, mem_singleton] at hw
    rcases hw with rfl | rfl | rfl <;> decide
  change 1 < far (pathGraph 9) 4
  omega

#print axioms cattell2_repaired_false

/-! ### The hypotheses can be met, and the bounds bite -/

/-- The path of 5 nodes: position 1 of the centre does occur, so `D = {1}` exactly. -/
example : (1 : ℕ) ∈ depthSet (pathGraph 5) 2 :=
  ⟨fun v => decide (v.1 % 2 = 0), fun v => ![0, 0, 1, 1, 2] v, by decide, rfl⟩

/-- Rosa 1967, Thm 3 is not empty: `S_{3,2}` is a tree, and nobody can label it. -/
example : (comet 3 2).IsTree := by decide

/-- The parity property is met by a tree: a star with 3 leaves, every edge subdivided (7 nodes). -/
example : 4 * 3 / 2 % 2 ≠ 7 * 6 / 2 % 2 := by decide

/-- `balance` as Lean reads it: the subtraction is in the integers. -/
example (G : SimpleGraph (Fin 4)) (c p) (h : PosAlpha G c p) (hG : G.Connected) :
    ∑ v, ((deg G v : ℤ) - (1 : ℤ)) * ((2 : ℤ) * (p v : ℤ) - ((cls c (c v) : ℤ) - (1 : ℤ))) = 0 := balance h hG

/-- `wideNode`: the truncated subtractions never truncate. -/
example {V : Type} [Fintype V] {G : SimpleGraph V} {c : V → Bool} {p} (h : PosAlpha G c p) (z : V) :
    1 ≤ cls c (c z) ∧ deg G z ≤ cls c (!c z) := by
  classical
  refine ⟨by have := h.lt z; omega, ?_⟩
  unfold deg cls
  rw [Set.ncard_eq_toFinset_card']
  refine card_le_card fun w hw => ?_
  have hw : G.Adj z w := by simpa using hw
  have := h.proper z w hw
  rw [mem_filter]; refine ⟨mem_univ _, ?_⟩
  cases h1 : c z <;> cases h2 : c w <;> simp_all

/-- Gluing two trees gives as many edges as a tree has: path of 3 (middle) and star of 4 (centre), 6 nodes. -/
example : (glue (ofList 3 [(0, 1), (1, 2)]) 1 (ofList 4 [(0, 1), (0, 2), (0, 3)]) 0).IsTree := by decide

set_option pp.coercions.types true in
#check @wideNode_sqrt
#check @theoremJ_full
end GT.Reader
