import Mathlib

/-!
# What this repository claims, in one file

Read this to check **what** is claimed; the proofs are elsewhere.  Every theorem here has `sorry` as its proof on
purpose.  Nothing is imported but Mathlib.  `STATEMENTS.md` is the table of contents.

* **Part A** is proved in Lean in this folder.  The program `comparator` (run as said in `STATEMENTS.md`, list of
  theorems in `statements.json`) checks that those proofs prove exactly the statements written here.
* **Part B** is proved on paper only.  Lean checks that the statements make sense, not that they are true.

The definitions of Part A are copies of the ones the proofs use (the comparator insists that they agree).
-/


/-! # Common definitions: a graceful labelling and an α-labelling -/

open SimpleGraph Finset

/-- A graceful labelling of a graph on `n` vertices: an injective map to `0..n-1`
whose edge differences are pairwise distinct. -/
def IsGraceful {V : Type} [Fintype V] (G : SimpleGraph V) (f : V → ℕ) : Prop :=
  Function.Injective f ∧ (∀ v, f v < Fintype.card V) ∧
  ∀ a b c d, G.Adj a b → G.Adj c d →
    Int.natAbs ((f a : ℤ) - f b) = Int.natAbs ((f c : ℤ) - f d) → s(a, b) = s(c, d)


namespace Nest
variable {V : Type}

/-- `g` is a throat: every edge joins a label at most `g` to a label greater than `g`. -/
def Throat (G : SimpleGraph V) (f : V → ℕ) (g : ℕ) : Prop :=
  ∀ a b, G.Adj a b → (f a ≤ g ∧ g < f b) ∨ (f b ≤ g ∧ g < f a)

end Nest

namespace GT

variable {V : Type} [Fintype V]

/-- `f` is an α-labelling: it is graceful, and some `g` separates the two ends of every edge
(one end has label at most `g`, the other more). -/
def IsAlpha (G : SimpleGraph V) (f : V → ℕ) : Prop :=
  IsGraceful G f ∧ ∃ g, Nest.Throat G f g

/-- `c` splits the nodes into two classes with every edge between them. -/
def Proper (G : SimpleGraph V) (c : V → Bool) : Prop := ∀ a b, G.Adj a b → c a ≠ c b

/-- The number of nodes in class `b`. -/
def cls (c : V → Bool) (b : Bool) : ℕ := (univ.filter fun v => c v = b).card

/-- `p` gives the *positions* of an α-labelling with classes `c`: in each class the positions are
`0, …, size - 1`, once each, and the sums `p x + p y` over the edges `xy` are all different.
(They then are `0, …, n - 2`, once each: `PosAlpha.sum_lt` and counting.) -/
structure PosAlpha (G : SimpleGraph V) (c : V → Bool) (p : V → ℕ) : Prop where
  proper : Proper G c
  lt : ∀ v, p v < cls c (c v)
  inj : ∀ v w, c v = c w → p v = p w → v = w
  sums : ∀ a b a' b', G.Adj a b → G.Adj a' b' → p a + p b = p a' + p b' → s(a, b) = s(a', b')

/-- The depth set `D(v)` (Kotzig 1973, via Superdock Def. 2.6 and Cattell Def. 6): all positions of `v` over all
α-labellings. -/
def depthSet (G : SimpleGraph V) (v : V) : Set ℕ := {t | ∃ c p, PosAlpha G c p ∧ p v = t}

open Classical in
/-- Number of nodes at even distance from `v`, `v` included. -/
noncomputable def far (G : SimpleGraph V) (v : V) : ℕ := (univ.filter fun w => Even (G.dist v w)).card

/-- The rest. -/
noncomputable def near (G : SimpleGraph V) (v : V) : ℕ := Fintype.card V - far G v

/-- `(G, v)` is full (Cattell: "complete depth set"): every position of its class occurs at `v`. -/
def Full (G : SimpleGraph V) (v : V) : Prop := ∀ t < far G v, t ∈ depthSet G v

/-- A caterpillar: a tree with a path such that every node is on the path or joined to a node of it. -/
def IsCaterpillar (G : SimpleGraph V) : Prop :=
  G.IsTree ∧ ∃ (u v : V) (p : G.Walk u v), p.IsPath ∧ ∀ w, w ∈ p.support ∨ ∃ x ∈ p.support, G.Adj w x


end GT

/-! # Part A.  Proved in Lean (in this repository) -/

/-! ## A.1  Theorem J of the note on root positions -/

namespace GT

variable {V W : Type} [Fintype V] [Fintype W]


/-- `X` and `C` side by side, with one new edge `b – c`. -/
def join {V W : Type} (X : SimpleGraph V) (b : V) (C : SimpleGraph W) (c : W) : SimpleGraph (V ⊕ W) where
  Adj
    | .inl x, .inl y => X.Adj x y
    | .inr x, .inr y => C.Adj x y
    | .inl x, .inr y => x = b ∧ y = c
    | .inr y, .inl x => x = b ∧ y = c
  symm := ⟨by rintro (x | x) (y | y) h; exacts [h.symm, h, h, h.symm]⟩
  loopless := ⟨by rintro (x | x) h; exacts [X.loopless.irrefl _ h, C.loopless.irrefl _ h]⟩


/-- **Theorem J**, wider form.  If `(X, b)` is full, `c` takes every position `0, …, far X - 1` in `C`, and
`near C ≤ far X`, then `X` with `C` hung on its root is full. -/
theorem theoremJ {X : SimpleGraph V} {C : SimpleGraph W} {b : V} {c : W} (hX : X.Connected) (hC : C.Connected)
    (hfull : Full X b) (hc : ∀ d < far X b, d ∈ depthSet C c) (hn : near C c ≤ far X b) :
    Full (join X b C c) (.inl b) := sorry


end GT

/-! ## A.2  Diameter 4 (Rosa 1967, Theorem 3) -/

namespace GT.Classical

/-- Rosa 1967, **Theorem 3** (printed without proof).  Read: OCR.  No tree of diameter 4 whose base is not a path has
an α-valuation.  First printed proof: Huang–Kotzig–Rosa 1982, Theorem 4.1.  [P] `Graceful/Diameter4.lean`. -/
def Rosa1967_Theorem3 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → T.diam = 4 → ¬ IsCaterpillar T → ¬ ∃ f, IsAlpha T f


end GT.Classical

namespace GT

theorem rosa3 : Classical.Rosa1967_Theorem3 := sorry

end GT


/-! ## A.3  Lobsters, README 43.6 (the proofs use `native_decide`) -/

namespace Lobster4

open List SimpleGraph


abbrev Letters := List (List Nat)

/-- The eight letters of §43.6, in the order `e d a b c 0 1 2`. -/
def abc8 : Letters := [[], [0], [1], [2], [3], [0, 0], [0, 1], [0, 2]]

def letter (L : Letters) (l : Nat) : List Nat := L.getD l []


section
variable {V : Type} [Fintype V] [DecidableEq V]
variable {L : Letters} {G : SimpleGraph V} [DecidableRel G.Adj]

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

end


/-- The nodes with an odd number of edges are one side of the tree, those with an even number the other, and
`m(m-1)/2 - l(l-1)/2` is odd (`m` edges, `l` nodes with an odd number of edges; a difference of whole numbers is
odd when the sum is). -/
def ParityProperty {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : Prop :=
  (∀ a b, G.Adj a b → (Odd (G.degree a) ↔ Even (G.degree b))) ∧
  Odd ((Fintype.card V - 1).choose 2 + (Finset.univ.filter fun x => Odd (G.degree x)).card.choose 2)


def kindsOfLetter (L : Letters) (l : Nat) : List Nat :=
  0 :: (letter L l).flatMap fun k => 1 :: replicate k 2


section
variable (L : Letters)

/-- For every node, in the order spine node, then each branch node followed by its leaves: its colour and the node
it hangs on.  `col` is the colour of the current spine node, `i` the index of the next node, `sp`, `br` the current
spine and branch node. -/
def nodesOf : List Nat → Bool → Bool → Nat → Nat → Nat → List (Bool × Option Nat)
  | [], _, _, _, _, _ => []
  | 0 :: ks, col, first, i, sp, br =>
    (!col, if first then none else some sp) :: nodesOf ks (!col) false (i + 1) i br
  | 1 :: ks, col, first, i, sp, _ => (!col, some sp) :: nodesOf ks col first (i + 1) sp i
  | _ :: ks, col, first, i, sp, br => (col, some br) :: nodesOf ks col first (i + 1) sp br

def kinds (L : Letters) (v : List Nat) : List Nat := (0 :: (v ++ [0])).flatMap (kindsOfLetter L)

def nodeList (L : Letters) (v : List Nat) : List (Bool × Option Nat) :=
  nodesOf (kinds L v) true true 0 (kinds L v).length (kinds L v).length

def parent (L : Letters) (v : List Nat) (i : Nat) : Option Nat := (nodeList L v).getD i (false, none) |>.2
def colour (L : Letters) (v : List Nat) (i : Nat) : Bool := (nodeList L v).getD i (false, none) |>.1

/-- The number of nodes of the tree. -/
def order (L : Letters) (v : List Nat) : Nat := (kinds L v).length

/-- The tree of the word `v e`: each node is joined to the node it hangs on. -/
def tree (L : Letters) (v : List Nat) : SimpleGraph (Fin (order L v)) where
  Adj a b := a ≠ b ∧ (parent L v a.1 = some b.1 ∨ parent L v b.1 = some a.1)
  symm := ⟨fun _ _ h => ⟨h.1.symm, h.2.symm⟩⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

instance (L v) : DecidableRel (tree L v).Adj := fun a b => by unfold tree; infer_instance

end


def exceptionTrees : List (List String) := [
  ["dae", "ead", "ebe"],
  ["e1e"],
  ["d1e", "e1d", "e2e"],
  ["dad", "dbe", "ebd"],
  ["01e", "e10"],
  ["0ad", "0be", "da0", "dce", "eb0", "ecd"],
  ["d1d", "d2e", "e2d"],
  ["dbd"],
  ["dbee", "eebd"],
  ["01d", "02e", "d10", "e20"],
  ["0bd", "db0", "dcd"],
  ["0bee", "dcee", "eeb0", "eecd"],
  ["d2d"],
  ["d2ee", "ee2d"],
  ["010"],
  ["02d", "d20"],
  ["02ee", "ee20"],
  ["0b0", "0cd", "dc0"],
  ["0cee", "eec0"],
  ["dbae", "eabd"],
  ["020"],
  ["0bae", "dcae", "eab0", "eacd"],
  ["0ced", "dec0"],
  ["0cdee", "eedc0"]]

/-- The letter numbers of a word written with the characters `edabc012`. -/
def ofString (s : String) : List Nat := s.toList.map fun c => "edabc012".toList.idxOf c

/-- The first word of each line of `exceptionTrees`: the 24 trees. -/
def exceptionReps : List (List Nat) := exceptionTrees.filterMap fun g => g.head?.map ofString


section
variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]

/-- **README §43.6.**  A tree of the class has an α-labelling exactly when it does not have the parity property and
is not isomorphic to one of the 24 listed trees. -/
theorem theorem_43_6_trees (h : InClass abc8 G) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G ∧ ∀ r ∈ exceptionReps, IsEmpty (G ≃g tree abc8 r) := sorry

/-- **Question 6.2, part 1, of Brinkmann et al., for this class:** from 15 nodes on the parity property is the only
obstacle. -/
theorem question_6_2 (h : InClass abc8 G) (h15 : 15 ≤ Fintype.card V) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G := sorry

/-- No two of the 24 are isomorphic. -/
theorem reps_different : exceptionReps.Pairwise fun r r' => IsEmpty (tree abc8 r ≃g tree abc8 r') := sorry

end



end Lobster4

namespace Lobster4.Nine

open List SimpleGraph Lobster4


/-- The eight letters of §43.6 and `3` (a single leaf and a branch with 3 leaves). -/
def abc9 : Letters := [[], [0], [1], [2], [3], [0, 0], [0, 1], [0, 2], [0, 3]]


def exceptionTrees : List (List String) := [
  ["ead", "ebe", "dae"],
  ["e1e"],
  ["ebd", "dad", "dbe"],
  ["e1d", "e2e", "d1e"],
  ["eebd", "dbee"],
  ["eb0", "ecd", "da0", "dce", "0ad", "0be"],
  ["e10", "e3e", "01e"],
  ["dbd"],
  ["e2d", "d1d", "d2e"],
  ["eeb0", "eecd", "dcee", "0bee"],
  ["ee2d", "d2ee"],
  ["db0", "dcd", "0bd"],
  ["e20", "e3d", "d10", "d3e", "01d", "02e"],
  ["d2d"],
  ["eec0", "0cee"],
  ["ee20", "ee3d", "d3ee", "02ee"],
  ["eabd", "dbae"],
  ["dc0", "0b0", "0cd"],
  ["e30", "010", "03e"],
  ["d20", "d3d", "02d"],
  ["ee30", "03ee"],
  ["dec0", "0ced"],
  ["eab0", "eacd", "dcae", "0bae"],
  ["d30", "020", "03d"],
  ["de30", "03ed"],
  ["ed30", "a30", "03de", "03a"],
  ["eedc0", "0cdee"],
  ["030"],
  ["eed30", "03dee"],
  ["dd30", "b30", "03dd", "03b"]]

/-- The letter numbers of a word written with the characters `edabc0123`. -/
def ofString (s : String) : List Nat := s.toList.map fun c => "edabc0123".toList.idxOf c

/-- The first word of each line of `exceptionTrees`: the 30 trees. -/
def exceptionReps : List (List Nat) := exceptionTrees.filterMap fun g => g.head?.map ofString


section
variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]

/-- A tree of the class has an α-labelling exactly when it does not have the parity property and is not isomorphic
to one of the 30 listed trees. -/
theorem theorem_nine_trees (h : InClass abc9 G) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G ∧ ∀ r ∈ exceptionReps, IsEmpty (G ≃g tree abc9 r) := sorry

/-- **Question 6.2, part 1, of Brinkmann et al., for this class:** from 16 nodes on the parity property is the only
obstacle. -/
theorem question_6_2_nine (h : InClass abc9 G) (h16 : 16 ≤ Fintype.card V) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G := sorry

/-- No two of the 30 are isomorphic. -/
theorem reps_different : exceptionReps.Pairwise fun r r' => IsEmpty (tree abc9 r ≃g tree abc9 r') := sorry

end

end Lobster4.Nine


/-! ## A.4  Every tree within 3 steps of a path, at most 3 edges per node, README 43.7 (`native_decide`) -/

namespace ThreeSteps

open List SimpleGraph


section
variable {V : Type} [Fintype V] [DecidableEq V]

/-- **The class**: a tree with at most 3 edges per node that has a path `P` from a leaf to another leaf such that
every node is within 3 steps of `P`. -/
structure InClass (G : SimpleGraph V) [DecidableRel G.Adj] : Prop where
  tree : G.IsTree
  deg : ∀ x, G.degree x ≤ 3
  spine : ∃ (a b : V) (P : G.Walk a b), P.IsPath ∧ a ≠ b ∧ G.degree a = 1 ∧ G.degree b = 1 ∧
    ∀ x, ∃ s ∈ P.support, G.dist s x ≤ 3

/-- The numbers of further neighbours of the neighbours of `c` other than `u`. -/
def below (G : SimpleGraph V) [DecidableRel G.Adj] (u c : V) : Multiset ℕ :=
  ((G.neighborFinset c).erase u).val.map fun w => G.degree w - 1

/-- What hangs at the node `u` off the spine `S`. -/
def branches (G : SimpleGraph V) [DecidableRel G.Adj] (S : List V) (u : V) : Multiset (Multiset ℕ) :=
  ((G.neighborFinset u).filter (· ∉ S)).val.map (below G u)

end


/-- The nodes with an odd number of edges are one side of the tree, those with an even number the other, and
`m(m-1)/2 - l(l-1)/2` is odd (`m` edges, `l` nodes with an odd number of edges; a difference of whole numbers is
odd when the sum is). -/
def ParityProperty {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : Prop :=
  (∀ a b, G.Adj a b → (Odd (G.degree a) ↔ Even (G.degree b))) ∧
  Odd ((Fintype.card V - 1).choose 2 + (Finset.univ.filter fun x => Odd (G.degree x)).card.choose 2)


abbrev Letters := List (List (List Nat))

/-- The eleven letters, in the order `e a b c d f g h i j k` (`k = [[2,2]]` is the full two-level fork). -/
def abj11 : Letters :=
  [[], [[]], [[0]], [[0, 0]], [[1]], [[2]], [[0, 1]], [[0, 2]], [[1, 1]], [[1, 2]], [[2, 2]]]

def letter (L : Letters) (l : Nat) : List (List Nat) := L.getD l []


def kindsOfBr (b : List Nat) : List Nat := 1 :: b.flatMap fun k => 2 :: replicate k 3

def kindsOfLetter (L : Letters) (l : Nat) : List Nat := 0 :: (letter L l).flatMap kindsOfBr


section
variable (L : Letters)

/-- For every node, in the order of the items (spine node, then each branch node, each of its children and their
leaves): its colour and the node it hangs on.  `col` is the colour of the current spine node, `i` the index of the
next node, `sp`, `br`, `ch` the current spine node, branch node and child. -/
def nodesOf : List Nat → Bool → Bool → Nat → Nat → Nat → Nat → List (Bool × Option Nat)
  | [], _, _, _, _, _, _ => []
  | 0 :: ks, col, first, i, sp, br, ch =>
    (!col, if first then none else some sp) :: nodesOf ks (!col) false (i + 1) i br ch
  | 1 :: ks, col, first, i, sp, _, ch => (!col, some sp) :: nodesOf ks col first (i + 1) sp i ch
  | 2 :: ks, col, first, i, sp, br, _ => (col, some br) :: nodesOf ks col first (i + 1) sp br i
  | _ :: ks, col, first, i, sp, br, ch => (!col, some ch) :: nodesOf ks col first (i + 1) sp br ch

def kinds (L : Letters) (v : List Nat) : List Nat := (0 :: (v ++ [0])).flatMap (kindsOfLetter L)

def nodeList (L : Letters) (v : List Nat) : List (Bool × Option Nat) :=
  nodesOf (kinds L v) true true 0 (kinds L v).length (kinds L v).length (kinds L v).length

def parent (L : Letters) (v : List Nat) (i : Nat) : Option Nat := (nodeList L v).getD i (false, none) |>.2
def colour (L : Letters) (v : List Nat) (i : Nat) : Bool := (nodeList L v).getD i (false, none) |>.1

/-- The number of nodes of the tree. -/
def order (L : Letters) (v : List Nat) : Nat := (kinds L v).length

/-- The tree of the word `v e`: each node is joined to the node it hangs on. -/
def tree (L : Letters) (v : List Nat) : SimpleGraph (Fin (order L v)) where
  Adj a b := a ≠ b ∧ (parent L v a.1 = some b.1 ∨ parent L v b.1 = some a.1)
  symm := ⟨fun _ _ h => ⟨h.1.symm, h.2.symm⟩⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

instance (L v) : DecidableRel (tree L v).Adj := fun a b => by unfold tree; infer_instance

end


def letterChars : List Char := "eabcdfghijk".toList

def ofString (s : String) : List Nat := s.toList.map fun c => letterChars.idxOf c

def exceptionTrees : List (List String) := [
  ["abe", "ece", "eba", "i"],
  ["ace", "aba", "eca", "j"],
  ["aca", "k"],
  ["acee", "eeca", "ada"],
  ["acbe", "aia", "ebca", "eke"]]

/-- The first word of each line of `exceptionTrees`: the 5 trees. -/
def exceptionReps : List (List Nat) := exceptionTrees.filterMap fun g => g.head?.map ofString


section
variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]

/-- **The theorem.**  A tree with at most 3 edges per node that has a leaf-to-leaf path with every node within 3
steps of it has an α-labelling exactly when it does not have the parity property and
is not isomorphic to one of the 5 listed trees. -/
theorem theorem_43_7_trees (h : InClass G) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G ∧ ∀ r ∈ exceptionReps, IsEmpty (G ≃g tree abj11 r) := sorry

/-- **Question 6.2, part 1, of Brinkmann et al. (maximum degree 3), for this class:** from 13 nodes on the parity
property is the only obstacle. -/
theorem question_6_2 (h : InClass G) (h13 : 13 ≤ Fintype.card V) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G := sorry

/-- No two of the 5 are isomorphic. -/
theorem reps_different : exceptionReps.Pairwise fun r r' => IsEmpty (tree abj11 r ≃g tree abj11 r') := sorry

end

/-- **The list cannot be shortened.**  Each of the 5 trees is in the class, has no α-labelling and does not have the
parity property. -/
theorem reps_are_exceptions : ∀ r ∈ exceptionReps,
    InClass (tree abj11 r) ∧ (¬ ∃ f, GT.IsAlpha (tree abj11 r) f) ∧ ¬ ParityProperty (tree abj11 r) := sorry

end ThreeSteps


/-! # Part B.  Statement only: proved on paper, **not** checked by Lean -/

namespace OnPaper

open SimpleGraph Finset

/-! ## B.1  README 45: every tree is 6-gracious and 7-gracious
Statement only, proved on paper: `notes/proofs/gracious6_B_30dec.md` (the labellings of 519 and 1,148 pieces are
machine-only). -/

/-- `k`-gracious: two colours `c` with every edge between them, a number mod `k` on each node, such that the numbers
are `0, 1, …, m` reduced mod `k` (as often each), and the lengths, **number on the `true` end minus number on the
`false` end**, are `1, …, m` reduced mod `k`.  `m + 1` is the number of nodes. -/
def IsGracious (k : ℕ) {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : Prop :=
  ∃ (c : V → Bool) (f : V → ZMod k), (∀ a b, G.Adj a b → c a ≠ c b) ∧
    univ.val.map f = (Multiset.range (Fintype.card V)).map (fun i : ℕ => (i : ZMod k)) ∧
    ((univ ×ˢ univ).filter fun p : V × V => G.Adj p.1 p.2 ∧ c p.1 = true).val.map (fun p => f p.1 - f p.2)
      = (Multiset.range (Fintype.card V - 1)).map (fun i : ℕ => ((i + 1 : ℕ) : ZMod k))

theorem gracious_6_7 (k : ℕ) (hk : k = 6 ∨ k = 7) {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hG : G.IsTree) : IsGracious k G := sorry

/-! ## B.2  README 46: large trees without very wide nodes
Statement only, proved on paper: `notes/proofs/step_B_30dec.md` (sums: its section 9). -/

/-- Fewer than `k` leaves at every node. -/
def FewLeaves (k : ℕ) {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : Prop :=
  ∀ v, ((G.neighborFinset v).filter fun w => G.degree w = 1).card < k

theorem gracious_of_large (k : ℕ) (hk : 1 ≤ k) {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hG : G.IsTree) (large : 10 ^ 24 * k ^ 4 ≤ Fintype.card V - 1) (few : FewLeaves k G) : IsGracious k G := sorry

/-- The sum of the two labels of an edge. -/
def edgeSum {V A : Type} [AddCommMonoid A] (f : V → A) : Sym2 V → A :=
  Sym2.lift ⟨fun a b => f a + f b, fun _ _ => add_comm _ _⟩

/-- `A`-cordial: a label from the group `A` on each node, such that any two elements of `A` are used equally often,
within 1, on the nodes, and also as the sums on the edges. -/
def IsCordial (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] {V : Type} [Fintype V] (G : SimpleGraph V)
    [Fintype G.edgeSet] : Prop :=
  ∃ f : V → A, ∀ x y : A,
    (univ.filter fun v => f v = x).card ≤ (univ.filter fun v => f v = y).card + 1 ∧
    (G.edgeFinset.filter fun e => edgeSum f e = x).card ≤ (G.edgeFinset.filter fun e => edgeSum f e = y).card + 1

theorem cordial_of_large (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] (hA : 2 ≤ Fintype.card A)
    {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] (hG : G.IsTree)
    (large : 10 ^ 24 * Fintype.card A ^ 4 ≤ Fintype.card V - 1) (few : FewLeaves (Fintype.card A) G) :
    IsCordial A G := sorry

/-! ## B.3  README 43.10, first theorem: balanced junctions, to any depth
Statement only, proved on paper: `notes/proofs/long_arms_8_B_29dec.md` (uses the computer-assisted Statement D).

A **stretch** is a path (its spine) with something hanging at each spine node, written as a list of letters:
`0` nothing, `1` a leaf, `2` a path of 2 nodes, `3` a node that carries two leaves. -/

/-- Nodes of a stretch: the letter `x` has `x + 1` nodes. -/
def nodes (w : List ℕ) : ℕ := (w.map (· + 1)).sum

/-- An **end stretch**, or a **junction**: a new node joined to the roots of two branches and to the first spine
node of its **parent stretch** `w`.  The root of an end stretch is its first spine node, the root of a junction is
the last spine node of `w`. -/
inductive Branch where
  | stretch (w : List ℕ)
  | junction (w : List ℕ) (left right : Branch)

namespace Branch

def height : Branch → ℕ
  | .stretch _ => 0
  | .junction _ l r => 1 + max l.height r.height

/-- Nodes on the stretches (junction nodes not counted). -/
def size : Branch → ℕ
  | .stretch w => nodes w
  | .junction w l r => l.size + r.size + nodes w

/-- All nodes. -/
def order : Branch → ℕ
  | .stretch w => nodes w
  | .junction w l r => l.order + r.order + 1 + nodes w

def ends : Branch → List (List ℕ)
  | .stretch w => [w]
  | .junction _ l r => l.ends ++ r.ends

def parents : Branch → List (List ℕ)
  | .stretch _ => []
  | .junction w l r => w :: (l.parents ++ r.parents)

/-- The parent stretch of a branch that is a junction is at least 8 times `n` nodes. -/
def ParentAtLeast (n : ℕ) : Branch → Prop
  | .stretch _ => True
  | .junction w _ _ => 8 * n ≤ nodes w

/-- At every junction: parent stretches shrink at least 8-fold going up, and the two branches differ at most by a
factor 2.9. -/
def Balanced : Branch → Prop
  | .stretch _ => True
  | .junction w l r => l.ParentAtLeast (nodes w) ∧ r.ParentAtLeast (nodes w) ∧
      10 * max l.size r.size ≤ 29 * min l.size r.size ∧ l.Balanced ∧ r.Balanced

end Branch

/-- What letter `x` adds to (nodes of the colour of its spine node) − (nodes of the other colour). -/
def surplus : ℕ → ℤ
  | 0 => 1
  | 1 => 0
  | 2 => 1
  | _ => 2

/-- The same for a whole stretch, in the colour of its first spine node (the colour changes along the spine). -/
def colourDiff : List ℕ → ℤ
  | [] => 0
  | x :: w => surplus x - colourDiff w

/-- "Mixed and even": letters are 0 to 3; no three bare spine nodes in a row; no 15 letters in a row all from
{1, 3}; no 15 in a row that are 0 and 2 in turn; in every initial part the two colours differ by at most `e`. -/
def Mixed (e : ℕ) (w : List ℕ) : Prop :=
  (∀ x ∈ w, x ≤ 3) ∧
  ¬ [0, 0, 0] <:+: w ∧
  (∀ s ∈ w.tails, 15 ≤ s.length → ¬ ∀ x ∈ s.take 15, x = 1 ∨ x = 3) ∧
  (∀ s ∈ w.tails, s.take 15 ≠ (List.range 15).map (fun i => 2 * (i % 2)) ∧
    s.take 15 ≠ (List.range 15).map (fun i => 2 - 2 * (i % 2))) ∧
  (∀ t ∈ w.inits, (colourDiff t).natAbs ≤ e)

/-- The edges at and below spine node number `s`; its other nodes are `s + 1, …`. -/
def letterEdges (s : ℕ) : ℕ → List (ℕ × ℕ)
  | 0 => []
  | 1 => [(s, s + 1)]
  | 2 => [(s, s + 1), (s + 1, s + 2)]
  | _ => [(s, s + 1), (s + 1, s + 2), (s + 1, s + 3)]

/-- The edges of a stretch whose first spine node has number `s`. -/
def stretchEdges : ℕ → List ℕ → List (ℕ × ℕ)
  | _, [] => []
  | s, [x] => letterEdges s x
  | s, x :: y :: w => letterEdges s x ++ (s, s + x + 1) :: stretchEdges (s + x + 1) (y :: w)

/-- Number of the root, if the branch's nodes are numbered from `s`. -/
def root : ℕ → Branch → ℕ
  | s, .stretch _ => s
  | s, .junction w l r => s + l.order + r.order + 1 + nodes w.dropLast

/-- The edges of a branch numbered from `s`: left branch, right branch, the junction node, the parent stretch. -/
def edges : ℕ → Branch → List (ℕ × ℕ)
  | s, .stretch w => stretchEdges s w
  | s, .junction w l r =>
    let u := s + l.order + r.order
    edges s l ++ edges (s + l.order) r ++
      (u, root s l) :: (u, root (s + l.order) r) :: (u, u + 1) :: stretchEdges (u + 1) w

/-- The tree of a branch. -/
def graph (T : Branch) : SimpleGraph (Fin T.order) where
  Adj a b := a ≠ b ∧ ((a.1, b.1) ∈ edges 0 T ∨ (b.1, a.1) ∈ edges 0 T)
  symm := ⟨fun _ _ h => ⟨h.1.symm, h.2.symm⟩⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

theorem balanced_junctions (T : Branch) (e : ℕ) (he : 1 ≤ e) (hH : 1 ≤ T.height)
    -- 1. every parent stretch is short against every end stretch
    (h1 : ∀ p ∈ T.parents, ∀ s ∈ T.ends, 100 * 8 ^ T.height * nodes p ≤ nodes s)
    -- 2 and 3. parent stretches shrink going up; the branches at a junction are comparable
    (h23 : T.Balanced)
    -- 4. every parent stretch is long enough
    (h4 : ∀ p ∈ T.parents, 2 ^ T.height * (320 * e + 1200) ≤ nodes p)
    -- 5. every stretch is mixed and even
    (h5 : ∀ w ∈ T.ends ++ T.parents, Mixed e w) :
    ∃ f, GT.IsAlpha (graph T) f := sorry

/-! ## Tests of the definitions of Part B: a small case that has the property and one that has not -/

/-- The path of `n` nodes. -/
def path (n : ℕ) : SimpleGraph (Fin n) := SimpleGraph.fromRel fun a b => a.1 + 1 = b.1

instance (n : ℕ) : DecidableRel (path n).Adj := fun a b => by unfold path; infer_instance

/-- The path of 3 nodes, numbered 0, 2, 1 with the middle node `false`: lengths 0 − 2 = 4 and 1 − 2 = 5 mod 6 are
not 1, 2; with the middle node `true` they are 2 and 1. -/
example : IsGracious 6 (path 3) := ⟨![false, true, false], ![0, 2, 1], by decide, by decide, by decide⟩

/-- Has not: a triangle cannot even be coloured in two colours.  (No small *tree* lacks the property.) -/
example : ¬ IsGracious 6 (⊤ : SimpleGraph (Fin 3)) := by
  rintro ⟨c, _, h, -⟩
  exact (by decide : ∀ c : Fin 3 → Bool, ¬ ∀ a b, (⊤ : SimpleGraph (Fin 3)).Adj a b → c a ≠ c b) c h

example : FewLeaves 3 (path 3) := by unfold FewLeaves; decide
example : ¬ FewLeaves 2 (path 3) := by unfold FewLeaves; decide

/-- Has: the path of 2 nodes over `Z/2 × Z/2`. -/
example : IsCordial (ZMod 2 × ZMod 2) (path 2) := by
  refine ⟨![(0, 0), (0, 1)], ?_⟩; decide

set_option maxRecDepth 20000 in
/-- Has not: the path of 4 nodes over `Z/2 × Z/2` (Pechenik and Wise 2012). -/
example : ¬ IsCordial (ZMod 2 × ZMod 2) (path 4) := by unfold IsCordial; decide

/-- Three end stretches of 2 nodes at one junction: three paths of 2 nodes at a node. -/
example : edges 0 (.junction [0, 0] (.stretch [0, 0]) (.stretch [0, 0]))
    = [(0, 1), (2, 3), (4, 0), (4, 2), (4, 5), (5, 6)] := by decide

example : Mixed 1 [2, 1, 1] := by unfold Mixed; decide
example : ¬ Mixed 5 [0, 0, 0] := by unfold Mixed; decide
example : Branch.Balanced (.junction [0] (.stretch [1]) (.stretch [1])) := by
  simp [Branch.Balanced, Branch.ParentAtLeast, Branch.size, nodes]
example : ¬ Branch.Balanced (.junction [0] (.stretch [0]) (.stretch [3])) := by
  simp [Branch.Balanced, Branch.ParentAtLeast, Branch.size, nodes]

/-! ## Tests of two definitions of Part A -/

/-- Has the parity property: three paths of 2 nodes at one node (7 nodes).  Has not: the path of 3 nodes. -/
instance (T : Branch) : DecidableRel (graph T).Adj := fun a b => by unfold graph; infer_instance

example : ThreeSteps.ParityProperty (graph (.junction [0, 0] (.stretch [0, 0]) (.stretch [0, 0]))) := by
  unfold ThreeSteps.ParityProperty; decide

example : ¬ ThreeSteps.ParityProperty (path 3) := by
  unfold ThreeSteps.ParityProperty; decide

example : GT.IsAlpha (path 3) ![0, 2, 1] :=
  ⟨⟨by decide, by decide, by unfold path; decide⟩, 1, by unfold Nest.Throat path; decide⟩

end OnPaper

/-! ## The lengths of the three lists of exceptions, and their numbers of nodes -/

example : Lobster4.exceptionReps.length = 24 ∧ Lobster4.Nine.exceptionReps.length = 30 ∧
    ThreeSteps.exceptionReps.length = 5 := by decide
example : ThreeSteps.exceptionReps.map (ThreeSteps.order ThreeSteps.abj11) = [8, 9, 10, 10, 12] := by decide
