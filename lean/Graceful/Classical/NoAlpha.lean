import Graceful.Shapes

/-!
# Trees without an α-labelling, and how close one can come

* A. Rosa, J. Širáň, *Bipartite labelings of trees and the gracesize*, J. Graph Theory 19 (1995) 201–215.
  Read: page images and OCR (ledger row 187).
* C.-L. Shiue, H.-C. Lu, *Trees which admit no α-labelings*, Ars Combin. 103 (2012) 453–463.
  Read: OCR text layer, proofs partly garbled (ledger row 189).
* G. Brinkmann, S. Crevals, H. Mélot, L. Rylands, E. Steffen, *α-labelings and the structure of trees with nonzero
  α-deficit*, DMTCS 14:1 (2012) 159–174.  Read: text layer (ledger row 184).
-/

open SimpleGraph Finset

namespace GT.Classical

/-- Rosa–Širáň 1995, **Lemma 1**: take an edge out of a tree; the α-size of the tree is at least the sum of the
α-sizes of the two parts. -/
def RosaSiran1995_Lemma1 : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (X : SimpleGraph V) (C : SimpleGraph W) (b : V) (c : W) (k l : ℕ),
    X.IsTree → C.IsTree → AlphaSizeGE X k → AlphaSizeGE C l → AlphaSizeGE (join X b C c) (k + l)

/-- Rosa–Širáň 1995, **Corollary 9**: the comet with `m` legs of 2 nodes (`n = 2m` edges) has α-size
`⌊(5n + 4)/6⌋`. -/
def RosaSiran1995_Corollary9 : Prop :=
  ∀ m k : ℕ, 1 ≤ m → (AlphaSizeGE (comet m 2) k ↔ k ≤ (5 * (2 * m) + 4) / 6)

/-- Rosa–Širáň 1995, **Theorem 14**: every tree with `n` edges has α-size at least `5(n+1)/7`.  Repair: as a real
number this **Fails** for 0, 1 and 2 edges (one edge: 1 < 10/7); rounded down it passes every test. -/
def RosaSiran1995_Theorem14 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → AlphaSizeGE T (5 * Fintype.card V / 7)

/-- Shiue–Lu 2012, **Theorem 2.2**: the comet `S_{k,q}` has no α-labelling when `k > 4(q − 1)`.  Our ledger left out
`q ≥ 2`, which the abstract has; without it the statement **Fails** (stars, `q = 1`). -/
def ShiueLu2012_Theorem22 : Prop := ∀ k q : ℕ, 2 ≤ q → 4 * (q - 1) < k → ¬ ∃ f, IsAlpha (comet k q) f

/-- Shiue–Lu 2012, **Corollary 2.2**: `S_{k,3}` has an α-labelling exactly when `k ≤ 4`. -/
def ShiueLu2012_Corollary22 : Prop := ∀ k : ℕ, (∃ f, IsAlpha (comet k 3) f) ↔ k ≤ 4

/-- Shiue–Lu 2012, **Theorem 2.3**.  A node `c` whose branches are all stars (one or two nodes count), any two of them
having together fewer than `far(c) − 1` edges: no α-labelling.  Our notes wrote "`f − 1`"; that `f` is the number of
nodes in the class of `c` is our inference from their two examples, and the test agrees.
Repair: `c` needs at least two branches, otherwise the condition is empty and stars are counterexamples. -/
def ShiueLu2012_Theorem23 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V) (c : V), T.IsTree → 2 ≤ deg T c →
    (∀ x, T.Adj c x → StarSet T (branch T c x)) →
    (∀ x y, T.Adj c x → T.Adj c y → x ≠ y →
      (branch T c x).ncard - 1 + ((branch T c y).ncard - 1) < far T c - 1) → ¬ ∃ f, IsAlpha T f

/-- Shiue–Lu 2012, **Corollary 2.1** (they credit Rosa 1967): a tree of diameter 4 that contains `S_{3,2}` has no
α-labelling. -/
def ShiueLu2012_Corollary21 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → T.diam = 4 → (comet 3 2).IsContained T →
    ¬ ∃ f, IsAlpha T f

/-- The edges with label at most `s` (label `= n − 1 −` sum of the two positions). -/
def shortest {V : Type} [Fintype V] (T : SimpleGraph V) (p : V → ℕ) (s : ℕ) : SimpleGraph V where
  Adj a b := T.Adj a b ∧ Fintype.card V - 1 - (p a + p b) ≤ s
  symm := ⟨fun a b h => ⟨h.1.symm, by rw [Nat.add_comm]; exact h.2⟩⟩
  loopless := ⟨fun a h => T.loopless.irrefl a h.1⟩

/-- Shiue–Lu 2012, **equation (3)** in the proof of Lemma 2.3 (the wording of that lemma is not in our notes): counting
only the `s` shortest edges, the sum of degree times depth is `s(s − 1)/2`.  [P] `Graceful/Balance.lean`. -/
def ShiueLu2012_equation3 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V) (c : V → Bool) (p : V → ℕ) (s : ℕ), T.IsTree → PosAlpha T c p →
    s < Fintype.card V → ∑ v, deg (shortest T p s) v * negDepth c p v = s * (s - 1) / 2

/-- Shiue–Lu 2012, **Lemma 2.6**: the `s` shortest edges never form two or more separate stars.  In Lean: if every one
of these edges has an end that is on no other of them, they all hang together. -/
def ShiueLu2012_Lemma26 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V) (c : V → Bool) (p : V → ℕ) (s : ℕ), T.IsTree → PosAlpha T c p →
    (∀ a b, (shortest T p s).Adj a b → deg (shortest T p s) a = 1 ∨ deg (shortest T p s) b = 1) →
    ∀ a b a' b', (shortest T p s).Adj a b → (shortest T p s).Adj a' b' → (shortest T p s).Reachable a a'

/-- Brinkmann et al. 2012, **Theorem 1.1** ("edge parity equals vertex parity"), in the form the notebook uses: a tree
with the parity property has no α-labelling.  [P] `Graceful/Balance.lean`. -/
def Brinkmann2012_Theorem11 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → ParityProperty T → ¬ ∃ f, IsAlpha T f

/-- Brinkmann et al. 2012, **Question 6.2.1**, open: for maximum degree at most 3 and at least 15 nodes, is the parity
property the only obstruction?  Their data: yes to 36 nodes. -/
def Brinkmann2012_Question621 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → (∀ v, deg T v ≤ 3) → 15 ≤ Fintype.card V →
    ((¬ ∃ f, IsAlpha T f) ↔ ParityProperty T)

end GT.Classical
