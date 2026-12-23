import Graceful.Defs

/-!
# Constructions and shapes used in the classical statements

Each is followed by a small check by `decide`, so the drawing can be compared with the definition.
-/

open SimpleGraph Finset

namespace GT

/-! ## Two trees made into one -/

/-- `X` and `C` side by side, with one new edge `b – c`. -/
def join {V W : Type} (X : SimpleGraph V) (b : V) (C : SimpleGraph W) (c : W) : SimpleGraph (V ⊕ W) where
  Adj
    | .inl x, .inl y => X.Adj x y
    | .inr x, .inr y => C.Adj x y
    | .inl x, .inr y => x = b ∧ y = c
    | .inr y, .inl x => x = b ∧ y = c
  symm := ⟨by rintro (x | x) (y | y) h; exacts [h.symm, h, h, h.symm]⟩
  loopless := ⟨by rintro (x | x) h; exacts [X.loopless.irrefl _ h, C.loopless.irrefl _ h]⟩

/-- `X` and `C` with the node `c` of `C` laid on the node `b` of `X` (gluing at a node). -/
def glue {V W : Type} (X : SimpleGraph V) (b : V) (C : SimpleGraph W) (c : W) :
    SimpleGraph (V ⊕ {w : W // w ≠ c}) where
  Adj
    | .inl x, .inl y => X.Adj x y
    | .inr x, .inr y => C.Adj x.1 y.1
    | .inl x, .inr y => x = b ∧ C.Adj c y.1
    | .inr y, .inl x => x = b ∧ C.Adj c y.1
  symm := ⟨by rintro (x | x) (y | y) h; exacts [h.symm, h, h, h.symm]⟩
  loopless := ⟨by rintro (x | x) h; exacts [X.loopless.irrefl _ h, C.loopless.irrefl _ h]⟩

/-- One new node on every edge. -/
def subdivide {V : Type} (G : SimpleGraph V) : SimpleGraph (V ⊕ G.edgeSet) where
  Adj
    | .inl x, .inr e => x ∈ e.1
    | .inr e, .inl x => x ∈ e.1
    | _, _ => False
  symm := ⟨by rintro (x | x) (y | y) h; exacts [h, h, h, h]⟩
  loopless := ⟨by rintro (x | x) h; exacts [h, h]⟩

/-! ## Named trees -/

/-- The comet `S_{k,q}`: `k` bare paths of `q` nodes, each joined by its first node to the centre `none`. -/
def comet (k q : ℕ) : SimpleGraph (Option (Fin k × Fin q)) where
  Adj
    | none, some (_, j) => j.1 = 0
    | some (_, j), none => j.1 = 0
    | some (i, j), some (i', j') => i = i' ∧ (j.1 + 1 = j'.1 ∨ j'.1 + 1 = j.1)
    | none, none => False
  symm := ⟨by rintro (_ | ⟨i, j⟩) (_ | ⟨i', j'⟩) h; exacts [h, h, h, ⟨h.1.symm, h.2.symm⟩]⟩
  loopless := ⟨by rintro (_ | ⟨i, j⟩) h; exacts [h, by have := h.2; omega]⟩

/-- The double star: two joined nodes, `inl false` with `r` leaves and `inl true` with `s` leaves (diameter 3). -/
def doubleStar (r s : ℕ) : SimpleGraph (Bool ⊕ (Fin r ⊕ Fin s)) where
  Adj
    | .inl x, .inl y => x ≠ y
    | .inl x, .inr (.inl _) => x = false
    | .inl x, .inr (.inr _) => x = true
    | .inr (.inl _), .inl x => x = false
    | .inr (.inr _), .inl x => x = true
    | .inr _, .inr _ => False
  symm := ⟨by rintro (x | x | x) (y | y | y) h; exacts [h.symm, h, h, h, h, h, h, h, h]⟩
  loopless := ⟨by rintro (x | x | x) h; exacts [h rfl, h, h]⟩

/-- Van Bussel's `D′(a, b, L)`.  Node `w = inl 0` is joined to the centres `false`, `true` of two stars with `a` and
`b` leaves; a bare path `inl 0, inl 1, …, inl L` hangs at `w`.  `L = 0` gives `D(a, b)`. -/
def dPrime (a b L : ℕ) : SimpleGraph (Fin (L + 1) ⊕ (Bool ⊕ (Fin a ⊕ Fin b))) where
  Adj
    | .inl i, .inl j => i.1 + 1 = j.1 ∨ j.1 + 1 = i.1
    | .inl i, .inr (.inl _) => i.1 = 0
    | .inr (.inl _), .inl i => i.1 = 0
    | .inr (.inl x), .inr (.inr (.inl _)) => x = false
    | .inr (.inl x), .inr (.inr (.inr _)) => x = true
    | .inr (.inr (.inl _)), .inr (.inl x) => x = false
    | .inr (.inr (.inr _)), .inr (.inl x) => x = true
    | _, _ => False
  symm := ⟨by rintro (x | x | x | x) (y | y | y | y) h <;> first | exact h.symm | exact h⟩
  loopless := ⟨by rintro (x | x | x | x) h <;> first | exact h | (change _ ∨ _ at h; omega)⟩

/-! ## Words for shapes -/

variable {V : Type}

/-- The number of neighbours of `v`. -/
noncomputable def deg (G : SimpleGraph V) (v : V) : ℕ := (G.neighborSet v).ncard

/-- The number of leaves. -/
noncomputable def leaves (G : SimpleGraph V) : ℕ := {v | deg G v = 1}.ncard

/-- In a tree: the branch of `c` that starts with its neighbour `x` (the nodes one step nearer to `x` than to `c`). -/
def branch (G : SimpleGraph V) (c x : V) : Set V := {w | G.dist c w = G.dist x w + 1}

/-- In a tree: the nodes of `S` form a star (one node joined to all the others; one or two nodes count). -/
def StarSet (G : SimpleGraph V) (S : Set V) : Prop := ∃ y ∈ S, ∀ z ∈ S, z ≠ y → G.Adj y z

/-- The parity property of Brinkmann et al.: all degrees in one class are odd, all in the other even, and
`m(m-1)/2`, `n(n-1)/2` have different parity, `m` the size of the odd class. -/
def ParityProperty [Fintype V] (G : SimpleGraph V) : Prop :=
  ∃ c, Proper G c ∧ (∀ v, c v = true ↔ Odd (deg G v)) ∧
    ¬ (cls c true * (cls c true - 1) / 2 ≡ Fintype.card V * (Fintype.card V - 1) / 2 [MOD 2])

/-- `T` has a bipartite labelling with at least `k` different edge labels (Rosa–Širáň: α-size at least `k`). -/
def AlphaSizeGE [Fintype V] (G : SimpleGraph V) (k : ℕ) : Prop :=
  ∃ (c : V → Bool) (p : V → ℕ), Proper G c ∧ (∀ v, p v < cls c (c v)) ∧ (∀ v w, c v = c w → p v = p w → v = w) ∧
    k ≤ {t | ∃ a b, G.Adj a b ∧ p a + p b = t}.ncard

/-! ## Checks -/

section Checks

instance {W : Type} [DecidableEq V] [DecidableEq W] (X : SimpleGraph V) (b : V) (C : SimpleGraph W) (c : W)
    [DecidableRel X.Adj] [DecidableRel C.Adj] : DecidableRel (join X b C c).Adj := by
  rintro (x | x) (y | y) <;> unfold join <;> dsimp only <;> infer_instance

instance {W : Type} [DecidableEq V] [DecidableEq W] (X : SimpleGraph V) (b : V) (C : SimpleGraph W) (c : W)
    [DecidableRel X.Adj] [DecidableRel C.Adj] : DecidableRel (glue X b C c).Adj := by
  rintro (x | x) (y | y) <;> unfold glue <;> dsimp only <;> infer_instance

instance (k q : ℕ) : DecidableRel (comet k q).Adj := by
  rintro (_ | ⟨i, j⟩) (_ | ⟨i', j'⟩) <;> unfold comet <;> dsimp only <;> infer_instance

instance (r s : ℕ) : DecidableRel (doubleStar r s).Adj := by
  rintro (x | x | x) (y | y | y) <;> unfold doubleStar <;> dsimp only <;> infer_instance

instance (a b L : ℕ) : DecidableRel (dPrime a b L).Adj := by
  rintro (x | x | x | x) (y | y | y | y) <;> unfold dPrime <;> dsimp only <;> infer_instance

/-- number of ordered adjacent pairs, and nodes, of a finite graph -/
def count2 [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : ℕ × ℕ :=
  ((univ.filter fun x : V × V => G.Adj x.1 x.2).card, Fintype.card V)

example : count2 (comet 3 2) = (12, 7) := by decide
example : (comet 3 2).IsTree := by decide
example : count2 (doubleStar 2 1) = (8, 5) := by decide
example : (doubleStar 2 1).IsTree := by decide
example : (dPrime 2 1 1).IsTree ∧ count2 (dPrime 2 1 1) = (12, 7) := by decide
/-- Two paths of 2 nodes: joined they are a path of 4 nodes, glued a path of 3. -/
example : (join (ofList 2 [(0, 1)]) 0 (ofList 2 [(0, 1)]) 0).IsTree ∧
    (glue (ofList 2 [(0, 1)]) 0 (ofList 2 [(0, 1)]) 0).IsTree := by decide

end Checks

end GT
