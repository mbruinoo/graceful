/-!
# Trees with at most 3 edges per node within 3 steps of a spine (README §43.7): the objects (core Lean only)

A labelled stretch of spine is a list of spine nodes; each spine node carries *branches* (one step off the spine),
each branch node carries *children* (two steps), each child carries *leaves* (three steps).  Every node has a number:
its *own number*, counted inside its colour.  The colours are not stored: the colour changes at every edge.  `false`
is the colour of the first spine node.

`IsSum s` is a sum labelling (each colour numbered `0, 1, …` once each, edge sums `0, 1, …, m-1` once each); by
`GT.exists_isAlpha_iff` this is the same thing as an α-labelling (see `ThreeSteps.Graph`).
-/

namespace ThreeSteps

open List

/-- A child of a branch node with its own number and the own numbers of its leaves. -/
structure Ch where
  x : Nat
  ls : List Nat
deriving Repr, Inhabited, BEq

/-- A branch node with its own number and its children. -/
structure Br where
  x : Nat
  ls : List Ch
deriving Repr, Inhabited, BEq

/-- A spine node with its own number and its branches. -/
structure Nd where
  x : Nat
  brs : List Br
deriving Repr, Inhabited, BEq

abbrev Stretch := List Nd

/-- The own numbers at one spine node and below it, of the colour of the node (`b = false`) or the other one. -/
def own (b : Bool) (v : Nd) : List Nat :=
  if b then v.brs.flatMap (fun r => r.x :: r.ls.flatMap (·.ls))
  else v.x :: v.brs.flatMap (fun r => r.ls.map (·.x))

/-- The own numbers of the colour `b` (`false`: the colour of the first spine node). -/
def owns (b : Bool) : Stretch → List Nat
  | [] => []
  | v :: vs => own b v ++ owns (!b) vs

/-- The edge sums of one branch hanging on a node numbered `x`. -/
def bsums (x : Nat) (r : Br) : List Nat :=
  (x + r.x) :: r.ls.flatMap (fun c => (r.x + c.x) :: c.ls.map (c.x + ·))

/-- The edge sums of the edges at and below one spine node. -/
def nsums (v : Nd) : List Nat := v.brs.flatMap (bsums v.x)

/-- All edge sums. -/
def sums : Stretch → List Nat
  | [] => []
  | [v] => nsums v
  | v :: w :: vs => nsums v ++ (v.x + w.x) :: sums (w :: vs)

def size (b : Bool) (s : Stretch) : Nat := (owns b s).length

/-- A sum labelling. -/
structure IsSum (s : Stretch) : Prop where
  ne : s ≠ []
  col0 : (owns false s).Perm (range (size false s))
  col1 : (owns true s).Perm (range (size true s))
  edges : (sums s).Perm (range (size false s + size true s - 1))

instance (s : Stretch) : Decidable (IsSum s) :=
  decidable_of_iff (s ≠ [] ∧ (owns false s).Perm (range (size false s)) ∧
    (owns true s).Perm (range (size true s)) ∧ (sums s).Perm (range (size false s + size true s - 1)))
    ⟨fun ⟨a, b, c, d⟩ => ⟨a, b, c, d⟩, fun h => ⟨h.ne, h.col0, h.col1, h.edges⟩⟩

/-- The colour of the last spine node. -/
def lastCol (s : Stretch) : Bool := s.length % 2 == 0

/-- The last spine node ends on *place* `q`: its own number is `(size of its colour) - 1 - q`. -/
def Place (s : Stretch) (q : Nat) : Prop :=
  ∃ v, s.getLast? = some v ∧ v.x + q + 1 = size (lastCol s) s

/-- The own number of the first spine node. -/
def headX : Stretch → Nat
  | [] => 0
  | v :: _ => v.x

/-! ## Letters

The letter set is a parameter: a list of letters.  A letter is what hangs at one spine node: the list of its branches,
a branch being the list of the numbers of leaves of its children, in increasing order.  Letter number `0` must be the
bare spine node `[]`.  A word is a list of letter numbers. -/

abbrev Letters := List (List (List Nat))

/-- The ten letters of §43.7, in the order `e a b c d f g h i j` (the full two-level fork `k = [[2,2]]` is left out). -/
def abj10 : Letters :=
  [[], [[]], [[0]], [[0, 0]], [[1]], [[2]], [[0, 1]], [[0, 2]], [[1, 1]], [[1, 2]]]

def letter (L : Letters) (l : Nat) : List (List Nat) := L.getD l []

/-- The numbers of leaves of the children of a branch, in increasing order. -/
def brShape (r : Br) : List Nat := (r.ls.map (·.ls.length)).mergeSort

/-- What hangs on a spine node. -/
def shape (v : Nd) : List (List Nat) := v.brs.map brShape

/-- The stretch `s` is a labelling of the word `w`: spine node by spine node, the branches are those of the letter
(in any order). -/
def Spells (L : Letters) : Stretch → List Nat → Prop
  | [], [] => True
  | v :: s, l :: w => (shape v).Perm (letter L l) ∧ Spells L s w
  | _, _ => False

instance decSpells (L : Letters) : (s : Stretch) → (w : List Nat) → Decidable (Spells L s w)
  | [], [] => isTrue trivial
  | v :: s, l :: w =>
    have := decSpells L s w
    decidable_of_iff ((shape v).Perm (letter L l) ∧ Spells L s w) Iff.rfl
  | [], _ :: _ => isFalse (fun h => h)
  | _ :: _, [] => isFalse (fun h => h)

/-- Nodes of one branch. -/
def brWt (b : List Nat) : Nat := 1 + (b.map (1 + ·)).sum

/-- Nodes of the letter `l`, spine node included. -/
def wt (L : Letters) (l : Nat) : Nat := 1 + ((letter L l).map brWt).sum

/-- A **block** `(p, w, q)`: a sum labelling of the stretch with word `w`, first spine node `p`, ending on place `q`. -/
def Blk (L : Letters) (p : Nat) (w : List Nat) (q : Nat) : Prop :=
  ∃ s, IsSum s ∧ Spells L s w ∧ headX s = p ∧ Place s q

/-- The word `v` has been built: the cap (letter `0`) followed by `v` has a sum labelling ending on place `q`. -/
def Done (L : Letters) (v : List Nat) (q : Nat) : Prop :=
  ∃ s, IsSum s ∧ Spells L s (0 :: v) ∧ Place s q

/-- The tree of the word `v e`, cap included, has a sum labelling. -/
def HasSum (L : Letters) (v : List Nat) : Prop := ∃ s, IsSum s ∧ Spells L s (0 :: (v ++ [0]))

theorem Done.hasSum {L v q} (h : Done L (v ++ [0]) q) : HasSum L v := by
  obtain ⟨s, h1, h2, -⟩ := h; exact ⟨s, h1, h2⟩

end ThreeSteps
