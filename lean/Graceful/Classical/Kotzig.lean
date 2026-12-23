import Graceful.Shapes

/-!
# Kotzig 1973 (second-hand) and Kotzig 1984

**Kotzig 1973** is A. Kotzig, *On certain vertex-valuations of finite graphs*, Utilitas Math. 4 (1973) 261–290.
We have **not read it**.  What stands here is what Cattell 2007 and Superdock (arXiv:1403.1564) say it contains.
**Kotzig 1984** is A. Kotzig, *Recent results and open problems in graceful graphs*, Congr. Numer. 44 (1984) 197–219.
Read: library scan, pp. 197, 199–202, 204 as page images, the rest OCR (ledger row 197).
-/

open SimpleGraph

namespace GT.Classical

/-- Kotzig 1973 via Cattell 2007, **Lemma 3**: "Two representations can be joined by inserting an edge between
vertices of equal depth."  Our reading: the depth of `b` counted from one end equals that of `c` counted from the
other (by reversal it does not matter which).  [P] `Graceful/Joining.lean`. -/
def Kotzig1973_joining : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (X : SimpleGraph V) (C : SimpleGraph W) (b : V) (c : W)
    (cX : V → Bool) (pX : V → ℕ) (cC : W → Bool) (pC : W → ℕ),
    PosAlpha X cX pX → PosAlpha C cC pC → negDepth cX pX b = posDepth pC c →
    ∃ k p, PosAlpha (join X b C c) k p ∧ p (.inl b) = pX b

/-- Kotzig 1973 via Cattell 2007, **Lemma 1**: in an α-labelling of a path the positive depth of one end is the
negative depth of the other.  [P] `Graceful/Balance.lean`. -/
def Kotzig1973_pathEnds : Prop :=
  ∀ (n : ℕ) (c : Fin (n + 1) → Bool) (p : Fin (n + 1) → ℕ), PosAlpha (pathGraph (n + 1)) c p →
    posDepth p 0 = negDepth c p (Fin.last n)

/-- Kotzig 1973 via Superdock **Theorem 2.74**.  Replace an edge of a tree by a longer and longer path: only finitely
many of the trees have no α-labelling.  Here the edge `b – c` joins `X` and `C`, and the path has `L` inner nodes
(`L ≥ 1`); it is joined to `b` by its first node and to `c` by its last. -/
def Kotzig1973_subdivision : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (X : SimpleGraph V) (C : SimpleGraph W) (b : V) (c : W),
    X.IsTree → C.IsTree → ∃ L₀, ∀ L ≥ L₀,
      ∃ f, IsAlpha (join (join X b (pathGraph (L + 1)) 0) (.inr (Fin.last L)) C c) f

/-- Kotzig 1984, **Theorem 5**.  Add edges on the labels `0..n`, longest first, each joining two components: this
never gets stuck.  In Lean: if a forest on `0..n` has only edges longer than `l`, all of different length, then some
two labels at distance `l` lie in different components.  (Conversely every graceful tree arises so: take its edges
longest first.)  [P] `Graceful/KotzigOrder.lean`. -/
def Kotzig1984_Theorem5 : Prop :=
  ∀ (n l : ℕ) (F : SimpleGraph (Fin (n + 1))), 1 ≤ l → l ≤ n → F.IsAcyclic →
    (∀ e ∈ F.edgeSet, l < Nest.edgeLen Fin.val e) → Set.InjOn (Nest.edgeLen Fin.val) F.edgeSet →
    ∃ a b : Fin (n + 1), b.1 = a.1 + l ∧ ¬ F.Reachable a b

/-- No two edges cross when drawn as arcs above the line. -/
def NonCrossing {n : ℕ} (G : SimpleGraph (Fin n)) : Prop :=
  ∀ a b c d, G.Adj a b → G.Adj c d → ¬ (a < c ∧ c < b ∧ b < d)

/-- Kotzig's graph `T_n`: all gracefully labelled trees on `n` nodes, two joined when one move leads from one to the
other. -/
def moveGraph (n : ℕ) : SimpleGraph {G : SimpleGraph (Fin n) // LabTree G} := fromRel fun G H => Move G.1 H.1

/-- Kotzig 1984, **Lemma 1**: in a non-crossing gracefully labelled tree exactly one of the nodes `0`, `n` is a leaf.
Repair: needs at least 2 edges (with one edge both are leaves).  That the rest stays non-crossing is clear. -/
def Kotzig1984_Lemma1 : Prop :=
  ∀ (n : ℕ), 2 ≤ n → ∀ G : SimpleGraph (Fin (n + 1)), LabTree G → NonCrossing G →
    Xor (deg G 0 = 1) (deg G (Fin.last n) = 1)

/-- Kotzig 1984, **Theorem 6**: with `n ≥ 1` edges there are `2^(n-1)` non-crossing gracefully labelled trees, and
moves among them connect them all. -/
def Kotzig1984_Theorem6 : Prop :=
  ∀ (n : ℕ), 1 ≤ n → {G : SimpleGraph (Fin (n + 1)) | LabTree G ∧ NonCrossing G}.ncard = 2 ^ (n - 1) ∧
    ((moveGraph (n + 1)).induce {G | NonCrossing G.1}).Connected

/-- Kotzig 1984, **Remark 3**: a non-crossing gracefully labelled tree is a caterpillar. -/
def Kotzig1984_Remark3 : Prop :=
  ∀ (n : ℕ) (G : SimpleGraph (Fin (n + 1))), LabTree G → NonCrossing G → IsCaterpillar G

/-- Kotzig 1984, **Theorem 7**: the edge of length 1 can always be exchanged.  Repair: needs at least 2 edges. -/
def Kotzig1984_Theorem7 : Prop :=
  ∀ (n : ℕ), 2 ≤ n → ∀ G : SimpleGraph (Fin (n + 1)), LabTree G →
    ∃ H, LabTree H ∧ ∃ e e', Nest.edgeLen Fin.val e = 1 ∧ e ∈ G.edgeSet ∧ e' ∉ G.edgeSet ∧
      H.edgeSet = insert e' (G.edgeSet \ {e})

/-- Kotzig 1984, **Conjecture 1** (p. 204), open: single-edge moves connect all gracefully labelled trees with `n`
edges, and at most `n(n-1)/2` moves are ever needed. -/
def Kotzig1984_Conjecture1 : Prop :=
  ∀ (n : ℕ), 1 ≤ n → (moveGraph (n + 1)).Connected ∧ (moveGraph (n + 1)).diam ≤ n.choose 2

end GT.Classical
