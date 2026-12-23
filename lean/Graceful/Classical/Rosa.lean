import Graceful.Shapes

/-!
# Rosa 1967 and 1977; Hrnčiar–Haviar 2001; Burzio–Ferrarese 1998

A statement here is a `def … : Prop`: it asserts nothing.  Tests: `STATUS.md`.  `[P]` in a comment: proved in Lean,
in the file named there.
-/

open SimpleGraph

namespace GT.Classical

/-- A. Rosa, *On certain valuations of the vertices of a graph*, Theory of Graphs (Rome 1966), 1967, pp. 349–355,
**Theorem 2**.  Read: OCR text layer (ledger row 190).  Printed: a tree that is a path or whose base (the tree
without its leaves) is a path has an α-valuation. -/
def Rosa1967_Theorem2 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), IsCaterpillar T → ∃ f, IsAlpha T f

/-- Rosa 1967, **Theorem 3** (printed without proof).  Read: OCR.  No tree of diameter 4 whose base is not a path has
an α-valuation.  First printed proof: Huang–Kotzig–Rosa 1982, Theorem 4.1.  [P] `Graceful/Diameter4.lean`. -/
def Rosa1967_Theorem3 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → T.diam = 4 → ¬ IsCaterpillar T → ¬ ∃ f, IsAlpha T f

/-- Rosa 1967, **Lemma 1** (parity condition).  Read: OCR.  About graphs, not trees: a graph with `m` edges, every
degree even, and a graceful labelling (labels `0..m`, lengths `1..m`) has `m ≡ 0` or `3 (mod 4)`.
`Nest.Graceful` cannot be used as it stands, because here labels may be left out. -/
def Rosa1967_Lemma1 : Prop :=
  ∀ (V : Type) [Fintype V] (G : SimpleGraph V) (f : V → ℕ) (m : ℕ), Function.Injective f → (∀ v, f v ≤ m) →
    Set.BijOn (Nest.edgeLen f) G.edgeSet (Set.Icc 1 m) → (∀ v, Even (deg G v)) → m % 4 = 0 ∨ m % 4 = 3

/-- Rosa 1967, **Theorem 5**, first half; proof in Rosa, *Labelling snakes*, Ars Combin. 3 (1977) 67–74 (**unread**,
known through Cattell 2007 and Superdock Thm 2.3).  Any node of a path can have 0 in a graceful labelling. -/
def Rosa1967_Theorem5_graceful : Prop := ∀ (n : ℕ) (v : Fin n), CanCarry (pathGraph n) v 0

/-- Rosa 1967, **Theorem 5**, second half (1977: Superdock Thm 2.7).  For α-labellings there is exactly one
exception, the middle node of the path of 5 nodes.  Superdock calls that path `P4` (4 edges). -/
def Rosa1967_Theorem5_alpha : Prop :=
  ∀ (n : ℕ) (v : Fin n), (∃ f, IsAlpha (pathGraph n) f ∧ f v = 0) ↔ ¬ (n = 5 ∧ v.1 = 2)

/-- P. Hrnčiar, A. Haviar, *All trees of diameter five are graceful*, Discrete Math. 233 (2001) 133–150,
**Theorem 3**.  Read: original (`notes/papers_read_1.md`). -/
def HrnciarHaviar2001_Theorem3 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → T.diam = 5 → ∃ f, IsGraceful T f

/-- Hrnčiar–Haviar 2001, second-hand (Superdock Thm 2.13).  In a caterpillar, a node of largest eccentricity, or one
joined to such a node, has 0 in some α-labelling. -/
def HrnciarHaviar2001_caterpillarEnd : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V) (v u : V), IsCaterpillar T → T.eccent u = T.ediam →
    (v = u ∨ T.Adj v u) → ∃ f, IsAlpha T f ∧ f v = 0

/-- M. Burzio, G. Ferrarese, *The subdivision graph of a graceful tree is a graceful tree*, Discrete Math. 181 (1998)
275–281, **Theorem 3**.  Read: original (`notes/papers_read_5.md`). -/
def BurzioFerrarese1998_Theorem3 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V) [Fintype T.edgeSet], T.IsTree → (∃ f, IsGraceful T f) →
    ∃ f, IsGraceful (subdivide T) f

end GT.Classical
