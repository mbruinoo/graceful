/-!
# Lobsters of README §43.6: the objects (core Lean only)

A labelled stretch of spine is a list of spine nodes; each spine node carries *branches*, each branch node carries
*leaves*.  Every node has a number: its *own number*, counted inside its colour.  The colours are not stored: the
colour changes at every edge.  `false` is the colour of the first spine node.

`IsSum s` is a sum labelling (each colour numbered `0, 1, …` once each, edge sums `0, 1, …, m-1` once each); by
`GT.exists_isAlpha_iff` this is the same thing as an α-labelling (see `Lobster4.Graph`).
-/

namespace Lobster4

open List

/-- A branch node with its own number and the own numbers of its leaves. -/
structure Br where
  x : Nat
  ls : List Nat
deriving Repr, Inhabited, BEq

/-- A spine node with its own number and its branches. -/
structure Nd where
  x : Nat
  brs : List Br
deriving Repr, Inhabited, BEq

abbrev Stretch := List Nd

/-- The own numbers at one spine node and below it, of the colour of the node (`b = false`) or the other one. -/
def own (b : Bool) (v : Nd) : List Nat :=
  if b then v.brs.map (·.x) else v.x :: v.brs.flatMap (·.ls)

/-- The own numbers of the colour `b` (`false`: the colour of the first spine node). -/
def owns (b : Bool) : Stretch → List Nat
  | [] => []
  | v :: vs => own b v ++ owns (!b) vs

/-- The edge sums of the edges at and below one spine node. -/
def nsums (v : Nd) : List Nat :=
  v.brs.flatMap (fun r => (v.x + r.x) :: r.ls.map (r.x + ·))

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

The letter set is a parameter: a list of letters, each letter the list of the numbers of leaves of its branches.
Letter number `0` must be the bare spine node `[]`.  A word is a list of letter numbers. -/

abbrev Letters := List (List Nat)

/-- The eight letters of §43.6, in the order `e d a b c 0 1 2`. -/
def abc8 : Letters := [[], [0], [1], [2], [3], [0, 0], [0, 1], [0, 2]]

def letter (L : Letters) (l : Nat) : List Nat := L.getD l []

/-- What hangs on a spine node: the numbers of leaves of its branches. -/
def shape (v : Nd) : List Nat := v.brs.map (·.ls.length)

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

/-- Nodes of the letter `l`, spine node included. -/
def wt (L : Letters) (l : Nat) : Nat := 1 + ((letter L l).map (1 + ·)).sum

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

end Lobster4
