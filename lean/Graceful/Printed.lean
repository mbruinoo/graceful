import Graceful.Failures
import Graceful.Shapes
import Graceful.Classical.Zero
import Graceful.Classical.NoAlpha
import Graceful.Classical.Kotzig

/-!
# Printed against repaired

For every statement of `Graceful/Classical/` that needed a repair: the version before the repair, and a proof that it is
false, with the witness.  The repaired version has the plain name in the file for that paper.

* `…_AsPrinted`: the wording was checked in the paper (ledger rows 208, 218).
* `…_AsQuoted`: the wording of OUR NOTES, not of the paper.  Checked against the page images on 23 Dec 2026: in all
  five cases the paper prints the missing condition (Shiue–Lu Thm 2.2 p. 458 and Thm 2.3 p. 460: q ≥ 2, and in 2.3 the
  vertex is the centre; Rosa–Širáň Thm 14 p. 214: n ≥ 3 edges; Kotzig 1984 Lemma 1 p. 201 and Thm 7 p. 204: greater
  than 1).  So these record a slip in our quoting, not an error of the authors.  One printed slip remains:
  Rosa–Širáň Corollary 16 (p. 215) and the abstract omit n ≥ 3.
-/

open SimpleGraph Finset

namespace GT.Classical

/-! ## Cattell 2007, and Cattell's quotation of Flandrin–Fournier–Germa 1983 -/

/-- Exceptions in Theorem 2 as printed (p. 3166): the centre of the path of 5 misses only 0; none for the path of 9. -/
def CattellMissingPrinted (n v : ℕ) : Set ℕ :=
  {t | (n % 4 = 1 ∧ 1 < n ∧ (v = 0 ∨ v + 1 = n) ∧ t = n / 4) ∨ (n = 5 ∧ v = 2 ∧ t = 0) ∨
    (n = 6 ∧ (v = 1 ∨ v = 4) ∧ t = 1)}

/-- Cattell 2007, Theorem 2 (p. 3166). -/
def Cattell2007_Theorem2_AsPrinted : Prop :=
  ∀ (n : ℕ) (v : Fin n), depthSet (pathGraph n) v = {t | t < far (pathGraph n) v} \ CattellMissingPrinted n v

/-- Witness: the centre of the path of 5, position 2. -/
theorem cattell2_printed_false : ¬ Cattell2007_Theorem2_AsPrinted := by
  intro h
  have h2 : 2 ∈ depthSet (pathGraph 5) 2 := by
    rw [h 5 2]
    refine ⟨?_, by rintro (h | h | h) <;> omega⟩
    change 2 < far (pathGraph 5) 2
    rw [path5_far]; decide
  exact absurd (path5_depth h2) (by decide)

/-- Second witness: the centre of the path of 9.  The printed theorem promises position 1; it does not occur. -/
theorem cattell2_printed_path9 : 1 ∈ {t | t < far (pathGraph 9) 4} \ CattellMissingPrinted 9 4 ∧
    1 ∉ depthSet (pathGraph 9) 4 := by
  refine ⟨⟨?_, by rintro (h | h | h) <;> omega⟩, path9_not1⟩
  change 1 < far (pathGraph 9) 4
  rw [path9_far]; decide

/-- Cattell 2007, Corollary 1 (p. 3168), for the centre of the path of 5: every label but 0 and 4 in an
α-labelling. -/
def Cattell2007_Corollary1_centre5_AsPrinted : Prop :=
  ∀ k < 5, k ≠ 0 → k ≠ 4 → ∃ f, IsAlpha (pathGraph 5) f ∧ f 2 = k

/-- Witness: label 2. -/
theorem cattellCor1_printed_false : ¬ Cattell2007_Corollary1_centre5_AsPrinted := fun h =>
  have ⟨f, hf, e⟩ := h 2 (by decide) (by decide) (by decide)
  path5_label ⟨f, hf.1, e⟩

/-- Cattell 2007, Theorem 3 (p. 3170): four conditions joined by "or", no exception. -/
def Cattell2007_Theorem3_AsPrinted : Prop :=
  ∀ (n : ℕ) (v : Fin n) (k : ℕ), k < n →
    (Even n ∨ n % 12 = 5 ∨ n % 12 = 9 ∨ Even v.1 ∨ 2 * k ≠ n - 1) → CanCarry (pathGraph n) v k

/-- Witness: the centre of the path of 5, label 2. -/
theorem cattell3_printed_false : ¬ Cattell2007_Theorem3_AsPrinted := fun h =>
  path5_label (h 5 2 2 (by decide) (by decide))

/-- **Cattell's misquotation** (note added in proof, 2007) of Flandrin–Fournier–Germa 1983: `n` counts nodes, but the
range is "0 at most k at most n".  The original (Ars Combin. 16, pp. 149–181, ledger row 215) is correct: there `P_n`
has `n` edges, so `n + 1` nodes and labels `0..n`.  The false statement is Cattell's, not theirs. -/
def Cattell2007_quoting_FlandrinFournierGerma_AsPrinted : Prop :=
  ∀ (n : ℕ) (v : Fin n) (k : ℕ), k ≤ n → (Even n ∨ 9 ≤ n) → CanCarry (pathGraph n) v k

/-- Cattell's sentence is false.  Witness: the path of 2 nodes, label 2. -/
theorem flandrin_printed_false : ¬ Cattell2007_quoting_FlandrinFournierGerma_AsPrinted := by
  intro h
  obtain ⟨f, hf, e⟩ := h 2 0 2 le_rfl (.inl (by decide))
  have := hf.2.1 0
  rw [e, Fintype.card_fin] at this
  exact lt_irrefl _ this

/-! ## Shiue–Lu 2012 -/

/-- Theorem 2.2 as our ledger quoted it, without `q ≥ 2`.  The paper's abstract has it: the slip is ours. -/
def ShiueLu2012_Theorem22_AsQuoted : Prop := ∀ k q : ℕ, 4 * (q - 1) < k → ¬ ∃ f, IsAlpha (comet k q) f

/-- Witness: `k = 3`, `q = 1`, the star with 3 leaves. -/
theorem shiueLu22_quoted_false : ¬ ShiueLu2012_Theorem22_AsQuoted := fun h =>
  h 3 1 (by decide) ⟨fun x => match x with | none => 0 | some (i, _) => i.1 + 1, by decide⟩

/-- Theorem 2.3 without "at least two branches". -/
def ShiueLu2012_Theorem23_AsQuoted : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V) (c : V), T.IsTree →
    (∀ x, T.Adj c x → StarSet T (branch T c x)) →
    (∀ x y, T.Adj c x → T.Adj c y → x ≠ y →
      (branch T c x).ncard - 1 + ((branch T c y).ncard - 1) < far T c - 1) → ¬ ∃ f, IsAlpha T f

theorem path2_adj {a b : Fin 2} : (pathGraph 2).Adj a b ↔ a ≠ b := by
  rw [pathGraph_adj]; omega

/-- Witness: the tree of 2 nodes. -/
theorem shiueLu23_quoted_false : ¬ ShiueLu2012_Theorem23_AsQuoted := by
  intro h
  refine h (Fin 2) (pathGraph 2) 0 (isTree_pathGraph_add_one 1) ?_ ?_ ⟨Fin.val, by decide⟩
  · intro x hx
    obtain rfl : x = 1 := by have := path2_adj.1 hx; omega
    have d : (pathGraph 2).dist 0 1 = 1 := dist_eq_one_iff_adj.2 (path2_adj.2 (by decide))
    refine ⟨1, ?_, fun z hz hne => ?_⟩
    · change (pathGraph 2).dist 0 1 = (pathGraph 2).dist 1 1 + 1
      rw [d, SimpleGraph.dist_self]
    · exact path2_adj.2 hne.symm
  · intro x y hx hy hxy
    have := path2_adj.1 hx; have := path2_adj.1 hy; omega

/-! ## Rosa–Širáň 1995 -/

/-- Theorem 14 with the bound `5(n+1)/7` (`n` edges) as a real number, not rounded down. -/
def RosaSiran1995_Theorem14_AsQuoted : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → ∃ k, AlphaSizeGE T k ∧ 5 * Fintype.card V ≤ 7 * k

/-- Witness: one edge, where `1 < 10/7`. -/
theorem rosaSiran14_quoted_false : ¬ RosaSiran1995_Theorem14_AsQuoted := by
  intro h
  obtain ⟨k, ⟨c, p, -, -, -, h1⟩, h2⟩ := h (Fin 2) (pathGraph 2) (isTree_pathGraph_add_one 1)
  have h3 : {t | ∃ a b, (pathGraph 2).Adj a b ∧ p a + p b = t} ⊆ {p 0 + p 1} := by
    rintro t ⟨a, b, hab, rfl⟩
    have := path2_adj.1 hab
    rcases (show (a = 0 ∧ b = 1) ∨ (a = 1 ∧ b = 0) by omega) with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · rfl
    · exact Nat.add_comm _ _
  have h4 := Set.ncard_le_ncard h3 (Set.toFinite _)
  rw [Set.ncard_singleton] at h4
  rw [Fintype.card_fin] at h2
  omega

/-! ## Kotzig 1984 -/

theorem path2_labTree : LabTree (pathGraph 2) := ⟨isTree_pathGraph_add_one 1, by decide⟩

/-- Lemma 1 without "at least 2 edges". -/
def Kotzig1984_Lemma1_AsQuoted : Prop :=
  ∀ (n : ℕ), 1 ≤ n → ∀ G : SimpleGraph (Fin (n + 1)), LabTree G → NonCrossing G →
    Xor (deg G 0 = 1) (deg G (Fin.last n) = 1)

/-- Witness: one edge; both nodes are leaves. -/
theorem kotzigLemma1_quoted_false : ¬ Kotzig1984_Lemma1_AsQuoted := by
  intro h
  have h1 := h 1 le_rfl (pathGraph 2) path2_labTree (by intro a b c d _ _ h; omega)
  have a := deg_path 1 0
  have b := deg_path 1 (Fin.last 1)
  have a : deg (pathGraph 2) 0 = 1 := by simpa using a
  have b : deg (pathGraph 2) (Fin.last 1) = 1 := by simpa using b
  rcases h1 with ⟨-, h2⟩ | ⟨-, h2⟩
  · exact h2 b
  · exact h2 a

/-- Theorem 7 without "at least 2 edges". -/
def Kotzig1984_Theorem7_AsQuoted : Prop :=
  ∀ (n : ℕ), 1 ≤ n → ∀ G : SimpleGraph (Fin (n + 1)), LabTree G →
    ∃ H, LabTree H ∧ ∃ e e', Nest.edgeLen Fin.val e = 1 ∧ e ∈ G.edgeSet ∧ e' ∉ G.edgeSet ∧
      H.edgeSet = insert e' (G.edgeSet \ {e})

/-- Witness: one edge; two nodes have no other edge to offer. -/
theorem kotzig7_quoted_false : ¬ Kotzig1984_Theorem7_AsQuoted := by
  intro h
  obtain ⟨H, -, e, e', -, -, h1, h2⟩ := h 1 le_rfl (pathGraph 2) path2_labTree
  have h3 : e' ∈ H.edgeSet := by rw [h2]; exact Set.mem_insert _ _
  induction e' with | _ a b
  exact h1 (path2_adj.2 (H.ne_of_adj h3))

end GT.Classical

#print axioms GT.Classical.cattell2_printed_false
#print axioms GT.Classical.cattell2_printed_path9
#print axioms GT.Classical.cattellCor1_printed_false
#print axioms GT.Classical.cattell3_printed_false
#print axioms GT.Classical.flandrin_printed_false
#print axioms GT.Classical.shiueLu22_quoted_false
#print axioms GT.Classical.shiueLu23_quoted_false
#print axioms GT.Classical.rosaSiran14_quoted_false
#print axioms GT.Classical.kotzigLemma1_quoted_false
#print axioms GT.Classical.kotzig7_quoted_false
