import Graceful.Shapes

/-!
# Which node can have which label: Van Bussel 2004, Cattell 2007, Flandrin–Fournier–Germa 1983

* F. Van Bussel, *0-Centred and 0-ubiquitously graceful trees*, Discrete Math. 277 (2004) 193–218.  Read: original
  (ledger row 188, `notes/papers_read_1.md`).
* K. Cattell, *Graceful labellings of paths*, Discrete Math. 307 (2007) 3161–3176.  Read: text layer, figures not seen
  (ledger row 206, `notes/papers_read_2.md`).
* E. Flandrin, I. Fournier, A. Germa, *Numérotations gracieuses des chemins*, Ars Combin. 16 (1983) 149–181.  Read:
  page images (ledger row 215).
-/

open SimpleGraph

namespace GT.Classical

/-- A graceful labelling with 0 on a central node (for odd diameter: on one of the two). -/
def ZeroCentred {V : Type} [Fintype V] (T : SimpleGraph V) : Prop := ∃ v ∈ T.center, CanCarry T v 0

/-- The arithmetic of Van Bussel's Theorem 3 for two stars with `a ≥ b` leaves, `a + b + 2` edges. -/
def VBtest (a b : ℕ) : Prop :=
  ∃ r x : ℕ, 2 ≤ r ∧ 2 * r ≤ a + b + 2 ∧ x ≤ r - 1 ∧ x ≤ b ∧ (Odd r → Even x) ∧ a + x = (b + 2 - x) * (r - 1)

/-- Van Bussel 2004, **Theorem 3**: `D(a, b)` (diameter 4, centre `w` with two branches, stars with `a ≥ b ≥ 1` leaves)
has a graceful labelling with 0 on `w` exactly when integers `r`, `x` with `a = (b + 2 − x)(r − 1) − x` exist. -/
def VanBussel2004_Theorem3 : Prop :=
  ∀ a b : ℕ, 1 ≤ b → b ≤ a → (CanCarry (dPrime a b 0) (.inl 0) 0 ↔ VBtest a b)

/-- Van Bussel's class 𝒟: the trees `D(a, b)` that fail Theorem 3. -/
def ClassD {V : Type} (T : SimpleGraph V) : Prop :=
  ∃ a b, 1 ≤ b ∧ b ≤ a ∧ ¬ VBtest a b ∧ Nonempty (T ≃g dPrime a b 0)

/-- Van Bussel's class 𝒟′: a tree of 𝒟 with a path of `L ≥ 0` edges hung at its centre. -/
def ClassD' {V : Type} (T : SimpleGraph V) : Prop :=
  ∃ a b L, 1 ≤ b ∧ b ≤ a ∧ ¬ VBtest a b ∧ Nonempty (T ≃g dPrime a b L)

/-- Van Bussel 2004, **Theorem 5**: a tree of diameter at most 4 outside 𝒟 has a graceful labelling with 0 on its
centre. -/
def VanBussel2004_Theorem5 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → T.diam ≤ 4 → ¬ ClassD T → ZeroCentred T

/-- Van Bussel 2004, **Theorem 7** (1): a tree of diameter at most 4 outside 𝒟′ can have 0 on every node. -/
def VanBussel2004_Theorem7_1 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → T.diam ≤ 4 → ¬ ClassD' T → ∀ v, CanCarry T v 0

/-- Van Bussel 2004, **Theorem 7** (2): in a tree of 𝒟′ of diameter at most 4, 0 can go on any node but one, up to
automorphism.  "Up to automorphism" is needed: `D′(2, 1, 2)` on 8 nodes has two such nodes, exchanged by a
symmetry. -/
def VanBussel2004_Theorem7_2 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → T.diam ≤ 4 → ClassD' T →
    (∃ v, ¬ CanCarry T v 0) ∧ ∀ v w, ¬ CanCarry T v 0 → ¬ CanCarry T w 0 → ∃ φ : T ≃g T, φ v = w

/-- Van Bussel 2004, **Conjecture 4**, open: the trees with no graceful labelling with 0 on the centre are exactly 𝒟. -/
def VanBussel2004_Conjecture4 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → (¬ ZeroCentred T ↔ ClassD T)

/-- Van Bussel 2004, **Conjecture 6**, open: the trees with a node that cannot have 0 are exactly 𝒟′. -/
def VanBussel2004_Conjecture6 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → ((∃ v, ¬ CanCarry T v 0) ↔ ClassD' T)

/-- What Cattell's Theorem 2 leaves out of the depth set of node `v` (counted from 0) of the path with `n` nodes. -/
def CattellMissing (n v : ℕ) : Set ℕ :=
  {t | (n % 4 = 1 ∧ 1 < n ∧ (v = 0 ∨ v + 1 = n) ∧ t = n / 4) ∨ (n = 5 ∧ v = 2 ∧ (t = 0 ∨ t = 2)) ∨
    (n = 6 ∧ (v = 1 ∨ v = 4) ∧ t = 1) ∨ (n = 9 ∧ v = 4 ∧ (t = 1 ∨ t = 3))}

/-- Cattell 2007, **Theorem 2**, repaired.  Every node of a path has every position of its class, except: an end of
the path of `4s + 1` nodes misses `s`; the centre of the path of 5 misses **0 and 2**; the neighbour of an end of the
path of 6 misses 1; the centre of the path of 9 misses **1 and 3**.  Printed: only 0 for the centre of the path of 5, and
nothing for the path of 9.  Both **Fail**: `path5_depth`, `path9_depth` in `Graceful/Failures.lean`. -/
def Cattell2007_Theorem2 : Prop :=
  ∀ (n : ℕ) (v : Fin n), depthSet (pathGraph n) v = {t | t < far (pathGraph n) v} \ CattellMissing n v

/-- Cattell 2007, **Theorem 3**, repaired.  Node `v` (from 0) of the path with `n` nodes can have label `k` in a
graceful labelling if `n` is even, or `n ≡ 5, 9 (mod 12)`, or `v` is in the larger class, or `k ≠ (n − 1)/2`.
Repair: except label 2 on the centre of the path of 5 nodes.  As our notes quote it the theorem **Fails** there. -/
def Cattell2007_Theorem3 : Prop :=
  ∀ (n : ℕ) (v : Fin n) (k : ℕ), k < n →
    (Even n ∨ n % 12 = 5 ∨ n % 12 = 9 ∨ Even v.1 ∨ 2 * k ≠ n - 1) → ¬ (n = 5 ∧ v.1 = 2 ∧ k = 2) →
    CanCarry (pathGraph n) v k

/-- Flandrin–Fournier–Germa 1983, **Theorems 1 and 2** (p. 150), the graceful part, with `n` the number of nodes: for even
`n` and for odd `n ≥ 9`, every node of the path can have every label `0, …, n - 1`.  In the paper `n` counts edges and
the labels are `0, …, n`; the paper is correct.  (Its Theorem 1 gives more: for an even number of nodes other than 6 the
labelling can be an α-labelling.) -/
def FlandrinFournierGerma1983 : Prop :=
  ∀ (n : ℕ) (v : Fin n) (k : ℕ), k < n → (Even n ∨ 9 ≤ n) → CanCarry (pathGraph n) v k

end GT.Classical
