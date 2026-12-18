/-
  The parity rule.  Core Lean 4 only (no Mathlib).

  Statement (`parity_rule`).  Let `E` be any finite list of edges on the labels `0 … m` (a vertex IS its label;
  an edge is a pair of labels, in either order; tree-ness, connectivity and simplicity are not assumed), and suppose
  the edge lengths `|a − b|` are a rearrangement of `1 … m` (so `E` has exactly `m` edges).  Then the labels
  `v ∈ {0, …, m}` whose degree is even add up to an even number.

  The degree `deg E v` counts edge-ends at `v`: an edge `(a, b)` adds one for `a = v` and one for `b = v`.  Every
  label `0 … m` is counted, including labels of degree 0 (which are even).  For a graceful tree every label `0 … m`
  is a vertex, so this is the README's "labels on even-degree vertices sum to an even number".

  Proof, as on paper:
    (1) `dist a b + 2 * min a b = a + b`, so `Σ_e |a − b| ≡ Σ_e (a + b)  (mod 2)`.
    (2) `Σ_e (a + b) = Σ_{v ≤ m} deg v · v`  (each edge-end counted at its vertex).
    (3) `Σ_e |a − b| = Σ (1 … m) = Σ_{v ≤ m} v =: T`  (rearrangement; `range (m+1) = 0 :: map succ (range m)`).
    (4) pointwise, `[deg v even] · v ≡ (deg v + 1) · v  (mod 2)`;  summing,
        `Σ_{deg v even} v ≡ T + Σ deg v · v ≡ T + T ≡ 0  (mod 2)`.
  No closed formula for `T` is needed.
-/
namespace Parity

abbrev Edge := Nat × Nat

/-- the length of an edge: `|a − b|` -/
def dist (e : Edge) : Nat := if e.1 ≤ e.2 then e.2 - e.1 else e.1 - e.2

/-- degree of label `v`: number of edge-ends equal to `v` -/
def deg (E : List Edge) (v : Nat) : Nat :=
  (E.map (fun e => (if e.1 = v then 1 else 0) + (if e.2 = v then 1 else 0))).sum

/-- the hypothesis: every label is in `0 … m`, and the lengths are `1 … m`, each exactly once -/
structure GracefulLengths (E : List Edge) (m : Nat) : Prop where
  ends : ∀ e ∈ E, e.1 ≤ m ∧ e.2 ≤ m
  lens : (E.map dist).Perm ((List.range m).map (· + 1))

/-- sum of the labels `v ∈ {0, …, m}` of even degree -/
def evenSum (E : List Edge) (m : Nat) : Nat :=
  ((List.range (m + 1)).filter (fun v => deg E v % 2 == 0)).sum

/-! ### (1) length ≡ a + b mod 2 -/

theorem dist_add_min (e : Edge) : dist e + 2 * min e.1 e.2 = e.1 + e.2 := by
  unfold dist; split <;> omega

theorem dist_mod (e : Edge) : dist e % 2 = (e.1 + e.2) % 2 := by
  have := dist_add_min e; omega

/-! ### sums mod 2 -/

theorem sum_map_mod {α : Type} (f g : α → Nat) :
    ∀ (L : List α), (∀ x ∈ L, f x % 2 = g x % 2) → (L.map f).sum % 2 = (L.map g).sum % 2
  | [], _ => rfl
  | x :: L, h => by
    simp only [List.map_cons, List.sum_cons]
    have h1 := h x List.mem_cons_self
    have h2 := sum_map_mod f g L (fun y hy => h y (List.mem_cons_of_mem _ hy))
    omega

theorem sum_map_add {α : Type} (f g : α → Nat) :
    ∀ (L : List α), (L.map (fun x => f x + g x)).sum = (L.map f).sum + (L.map g).sum
  | [] => rfl
  | x :: L => by
    simp only [List.map_cons, List.sum_cons, sum_map_add f g L]; omega

theorem sum_filter {α : Type} (p : α → Bool) (f : α → Nat) :
    ∀ (L : List α), ((L.filter p).map f).sum = (L.map (fun x => if p x then f x else 0)).sum
  | [] => rfl
  | x :: L => by
    rw [List.filter_cons]
    by_cases hp : p x = true
    · simp only [hp, ↓reduceIte, List.map_cons, List.sum_cons, sum_filter p f L]
    · simp only [hp, Bool.false_eq_true, ↓reduceIte, List.map_cons, List.sum_cons, sum_filter p f L,
        Nat.zero_add]

/-! ### (2) Σ_e (a + b) = Σ_v deg v · v -/

/-- one label `a < N`, picked out of `0 … N−1` -/
theorem pick (a : Nat) : ∀ N, a < N →
    ((List.range N).map (fun v => (if a = v then 1 else 0) * v)).sum = a
  | 0, h => by omega
  | N + 1, h => by
    rw [List.range_succ, List.map_append, List.sum_append]
    by_cases hN : a = N
    · subst hN
      have : ((List.range a).map (fun v => (if a = v then 1 else 0) * v)).sum = 0 := by
        have hz : ∀ v ∈ List.range a, (if a = v then 1 else 0) * v = 0 := by
          intro v hv
          have : v < a := List.mem_range.mp hv
          simp only [show a ≠ v by omega, ↓reduceIte, Nat.zero_mul]
        rw [List.map_congr_left hz]
        induction (List.range a) with
        | nil => rfl
        | cons _ _ ih => simp [ih]
      simp [this]
    · have := pick a N (by omega)
      simp [this, hN]

theorem sum_deg (N : Nat) : ∀ (E : List Edge), (∀ e ∈ E, e.1 < N ∧ e.2 < N) →
    ((List.range N).map (fun v => deg E v * v)).sum = (E.map (fun e => e.1 + e.2)).sum
  | [], _ => by
    simp only [deg, List.map_nil, List.sum_nil, Nat.zero_mul]
    induction (List.range N) with
    | nil => rfl
    | cons _ _ ih => simp [ih]
  | e :: E, h => by
    have he := h e List.mem_cons_self
    have ih := sum_deg N E (fun x hx => h x (List.mem_cons_of_mem _ hx))
    have hsplit : ∀ v, deg (e :: E) v * v
        = ((if e.1 = v then 1 else 0) * v + (if e.2 = v then 1 else 0) * v) + deg E v * v := by
      intro v
      simp only [deg, List.map_cons, List.sum_cons]
      rw [Nat.add_mul, Nat.add_mul]
    simp only [hsplit]
    rw [sum_map_add, sum_map_add, pick e.1 N he.1, pick e.2 N he.2, ih]
    simp only [List.map_cons, List.sum_cons]

/-! ### (3) Σ (1 … m) = Σ (0 … m) -/

theorem sum_range_succ_eq (m : Nat) : (List.range (m + 1)).sum = ((List.range m).map (· + 1)).sum := by
  rw [List.range_succ_eq_map]
  simp only [List.sum_cons, Nat.zero_add]

/-! ### (4) the parity rule -/

theorem parity_rule (E : List Edge) (m : Nat) (h : GracefulLengths E m) : evenSum E m % 2 = 0 := by
  let S := List.range (m + 1)
  -- T = Σ_{v ≤ m} v = Σ_e |a − b|
  have hT : (S.map id).sum = (E.map dist).sum := by
    rw [List.map_id, h.lens.sum_nat]; exact sum_range_succ_eq m
  -- Σ_e |a − b| ≡ Σ_e (a + b) = Σ_v deg v · v
  have hD : (E.map dist).sum % 2 = (S.map (fun v => deg E v * v)).sum % 2 := by
    rw [sum_deg (m + 1) E (fun e he => ⟨Nat.lt_succ_of_le (h.ends e he).1, Nat.lt_succ_of_le (h.ends e he).2⟩)]
    exact sum_map_mod dist (fun e => e.1 + e.2) E (fun e _ => dist_mod e)
  -- pointwise: [deg v even]·v ≡ v + deg v · v
  have hP : (S.map (fun v => if (deg E v % 2 == 0) then v else 0)).sum % 2
      = (S.map (fun v => id v + deg E v * v)).sum % 2 := by
    apply sum_map_mod
    intro v _
    simp only [id]
    by_cases hd : deg E v % 2 = 0
    · simp only [hd, beq_self_eq_true, ↓reduceIte]
      have : deg E v * v % 2 = 0 := by rw [Nat.mul_mod, hd]; simp
      omega
    · have hd1 : deg E v % 2 = 1 := by omega
      simp only [hd1, show ((1 : Nat) == 0) = false from rfl, Bool.false_eq_true, ↓reduceIte]
      have : deg E v * v % 2 = v % 2 := by rw [Nat.mul_mod, hd1]; simp
      omega
  have hE : evenSum E m = (S.map (fun v => if (deg E v % 2 == 0) then v else 0)).sum := by
    unfold evenSum
    have := sum_filter (fun v => deg E v % 2 == 0) id S
    simp only [List.map_id] at this
    exact this
  rw [hE, hP, sum_map_add]
  omega

/-! ### sanity checks on small graceful trees (by `decide`, no axioms needed) -/

-- path 0-3-1-2 : lengths 3,2,1; degrees 1,2,2,1 → even-degree labels 3+1 = 4
example : evenSum [(0, 3), (3, 1), (1, 2)] 3 = 4 := by decide
-- star centred at 0 on 4 edges: degrees 4,1,1,1,1 → even-degree labels 0
example : evenSum [(0, 1), (0, 2), (0, 3), (0, 4)] 4 = 0 := by decide

end Parity

#print axioms Parity.parity_rule
