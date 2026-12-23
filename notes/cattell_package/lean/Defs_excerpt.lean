    funext v
    have := hf.2.1 v
    by_cases h : f v ≤ g <;> simp [toLabel, h]; omega
  · rintro ⟨c, p, h, rfl⟩; exact h.isAlpha

/-! ## Depth, depth set, full -/

/-- Positive depth of a node (our reading of Cattell 2007, Def. 5, after Kotzig 1973): its position. -/
def posDepth (p : V → ℕ) (v : V) : ℕ := p v

/-- Negative depth: the position counted from the other end of the class.  The note calls this "depth".
Cattell's Definition 5 prints `m - i` (`m` the size of the class) for the node of position `i`; Example 4 uses
`m - 1 - i`.  Repaired here to `m - 1 - i`, which keeps depths inside `0, …, m - 1` and depth sets symmetric. -/
def negDepth (c : V → Bool) (p : V → ℕ) (v : V) : ℕ := flip c p v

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

omit [Fintype V] in
theorem Proper.iff_even {G : SimpleGraph V} {c : V → Bool} (hc : Proper G c) (hG : G.Connected) (v w : V) :
