/-
  Lemma IC2 ("two points at once", src/attack2/explore/legmove/PROOF_IC2.txt).  Core Lean 4 only.

  Same conventions as LeafInsert.lean (definitions copied, same names and meaning): an edge is a pair
  (smaller label, larger label), a vertex IS its label, `Graceful E m` = m edges, labels ≤ m, each length
  1..m used by exactly one edge (lengths only: no tree / connectivity field).

  The move.  Put two new points on the rail at gaps g1 ≤ g2 (equal allowed).  Old label z goes to
  z + [z ≥ g1] + [z ≥ g2] (`up2`, `shift2`); the new points are X = g1 and Y = g2 + 1.  Hang a new leaf on X
  (joined to old vertex u: `leafX`) and one on Y (joined to old vertex v: `leafY`).

  The stretch of an old edge is the number of the two gaps it crosses (0, 1 or 2).

  Main results.
    `len_shift2`      : each old edge's new length is  len + stretch.
    `two_leaf_iff`    : the new placement is graceful (m+2)  ↔
                          the stretched old lengths are pairwise distinct (each value taken at most once), and
                          the lengths of the two new edges are different, and a value k in 1..m+2 is taken by
                          no stretched old edge exactly when k is one of the two new lengths.
    `two_leaf_iff'`   : the same with "exactly": distinct, the two new lengths differ, and neither is taken
                          by a stretched old edge (counting then forces the rest).
    `distinct_iff_patterns` : stretched lengths are distinct  ↔  no pattern (c_d, c_{d+1}) = (1,0) or (2,1)
                          and no pattern (c_d, c_{d+2}) = (2,0)   (c_d = stretch of the edge of length d).
    `free_left`, `free_right` : with a leading 0s and b trailing 2s, the values a+1 and m−b+2 are not taken.
    `example_*`       : one non-splittable D move from draw_m12_1_D.out (the second move), checked by `decide`.
-/
namespace TwoLeaf

/-! ### Definitions copied from LeafInsert.lean -/

abbrev Edge := Nat × Nat
def len (e : Edge) : Nat := e.2 - e.1

/-- number of edges of `E` with property `p` -/
def num (p : Edge → Prop) [DecidablePred p] : List Edge → Nat
  | [] => 0
  | e :: E => (if p e then 1 else 0) + num p E

/-- labels 0..m, each edge written (smaller, larger), and every length 1..m used by exactly one edge -/
structure Graceful (E : List Edge) (m : Nat) : Prop where
  size : E.length = m
  ends : ∀ e ∈ E, e.1 < e.2 ∧ e.2 ≤ m
  once : ∀ k, 1 ≤ k → k ≤ m → num (fun e => len e = k) E = 1

/-- the bracket e passes over gap g (the slot just before label g) -/
def Crosses (g : Nat) (e : Edge) : Prop := e.1 < g ∧ g ≤ e.2
instance (g : Nat) : DecidablePred (Crosses g) := fun _ => inferInstanceAs (Decidable (_ ∧ _))

/-- one new point at gap g (LeafInsert.lean; used here only for the example) -/
def up (g x : Nat) : Nat := if g ≤ x then x + 1 else x
def shift (g : Nat) (E : List Edge) : List Edge := E.map (fun e => (up g e.1, up g e.2))
def leafEdge (g u : Nat) : Edge := if u < g then (u, g) else (g, u + 1)

/-! ### Definitions: two points at once -/

/-- make room at gaps g1 ≤ g2: old label z goes to z + [z ≥ g1] + [z ≥ g2] -/
def up2 (g1 g2 z : Nat) : Nat := z + (if g1 ≤ z then 1 else 0) + (if g2 ≤ z then 1 else 0)
def shift2 (g1 g2 : Nat) (E : List Edge) : List Edge := E.map (fun e => (up2 g1 g2 e.1, up2 g1 g2 e.2))

/-- stretch of an edge: how many of the two gaps it crosses (0, 1 or 2) -/
def stretch (g1 g2 : Nat) (e : Edge) : Nat :=
  (if Crosses g1 e then 1 else 0) + (if Crosses g2 e then 1 else 0)

/-- new edge at X: new point X = g1 joined to old vertex u (new label `up2 g1 g2 u`), smaller label first -/
def leafX (g1 g2 u : Nat) : Edge := if u < g1 then (u, g1) else (g1, up2 g1 g2 u)
/-- new edge at Y: new point Y = g2 + 1 joined to old vertex v (new label `up2 g1 g2 v`), smaller first -/
def leafY (g1 g2 v : Nat) : Edge := if v < g2 then (up2 g1 g2 v, g2 + 1) else (g2 + 1, up2 g1 g2 v)

/-- the placement after the move -/
def twoLeaf (g1 g2 u v : Nat) (E : List Edge) : List Edge := leafX g1 g2 u :: leafY g1 g2 v :: shift2 g1 g2 E

/-! ### Counting lemmas (as in LeafInsert.lean) -/

theorem num_congr {p q : Edge → Prop} [DecidablePred p] [DecidablePred q] :
    ∀ (E : List Edge), (∀ e ∈ E, p e ↔ q e) → num p E = num q E
  | [], _ => rfl
  | e :: E, h => by
    simp only [num]
    rw [num_congr E (fun x hx => h x (List.mem_cons_of_mem _ hx))]
    by_cases hp : p e
    · simp [hp, (h e List.mem_cons_self).mp hp]
    · have : ¬ q e := fun hq => hp ((h e List.mem_cons_self).mpr hq)
      simp [hp, this]

theorem num_zero {p : Edge → Prop} [DecidablePred p] :
    ∀ (E : List Edge), (∀ e ∈ E, ¬ p e) → num p E = 0
  | [], _ => rfl
  | e :: E, h => by
    simp only [num]
    simp only [h e List.mem_cons_self, ↓reduceIte, Nat.zero_add]
    exact num_zero E (fun x hx => h x (List.mem_cons_of_mem _ hx))

theorem num_pos {p : Edge → Prop} [DecidablePred p] :
    ∀ {E : List Edge} {e : Edge}, e ∈ E → p e → 1 ≤ num p E
  | [], _, h, _ => by cases h
  | x :: E, e, h, hp => by
    simp only [num]
    rcases List.mem_cons.mp h with h | h
    · subst h; simp [hp]
    · have := num_pos h hp; omega

theorem exists_of_num {p : Edge → Prop} [DecidablePred p] :
    ∀ {E : List Edge}, 1 ≤ num p E → ∃ e ∈ E, p e
  | [], h => by simp [num] at h
  | x :: E, h => by
    simp only [num] at h
    by_cases hp : p x
    · exact ⟨x, List.mem_cons_self, hp⟩
    · simp only [hp, ↓reduceIte, Nat.zero_add] at h
      obtain ⟨e, he, hpe⟩ := exists_of_num (E := E) (by omega)
      exact ⟨e, List.mem_cons_of_mem _ he, hpe⟩

theorem num_map (p : Edge → Prop) [DecidablePred p] (f : Edge → Edge) :
    ∀ (E : List Edge), num p (E.map f) = num (fun e => p (f e)) E
  | [] => rfl
  | e :: E => by simp only [List.map, num]; rw [num_map p f E]

/-- a count that splits edge by edge into three counts -/
theorem num_three {p a b c : Edge → Prop} [DecidablePred p] [DecidablePred a] [DecidablePred b]
    [DecidablePred c] : ∀ (E : List Edge),
    (∀ e ∈ E, (if p e then 1 else 0) = (if a e then 1 else 0) + (if b e then 1 else 0) + (if c e then 1 else 0)) →
    num p E = num a E + num b E + num c E
  | [], _ => rfl
  | e :: E, h => by
    simp only [num]
    have := num_three E (fun x hx => h x (List.mem_cons_of_mem _ hx))
    have := h e List.mem_cons_self
    omega

theorem num_le_one_of_once {E : List Edge} {m : Nat} (hE : Graceful E m) (q : Edge → Prop) [DecidablePred q]
    (d : Nat) : num (fun e => len e = d ∧ q e) E ≤ 1 := by
  by_cases hd : 1 ≤ d ∧ d ≤ m
  · have h := hE.once d hd.1 hd.2
    have : ∀ (F : List Edge), num (fun e => len e = d ∧ q e) F ≤ num (fun e => len e = d) F := by
      intro F; induction F with
      | nil => exact Nat.le_refl 0
      | cons x F ih => simp only [num]; by_cases h1 : len x = d <;> by_cases h2 : q x <;> simp [h1, h2] <;> omega
    have := this E; omega
  · rw [num_zero E (fun e he h => by
      have := hE.ends e he; have := h.1; simp only [len] at *; omega)]
    exact Nat.zero_le 1

/-! ### Theorem (lengths): every old edge's new length is len + stretch -/

theorem len_up2 (g1 g2 : Nat) (e : Edge) (h : e.1 < e.2) :
    len (up2 g1 g2 e.1, up2 g1 g2 e.2) = len e + stretch g1 g2 e := by
  obtain ⟨x, y⟩ := e
  simp only [stretch]
  by_cases c1 : Crosses g1 (x, y) <;> by_cases c2 : Crosses g2 (x, y) <;>
    simp only [c1, c2, ↓reduceIte] <;> simp only [Crosses] at c1 c2 <;> simp only [len, up2] at * <;>
    split <;> split <;> split <;> split <;> omega

/-- **Lengths.** In a graceful placement, every old edge's new length is its old length plus its stretch. -/
theorem len_shift2 {E : List Edge} {m : Nat} (hE : Graceful E m) (g1 g2 : Nat) :
    ∀ e ∈ E, len (up2 g1 g2 e.1, up2 g1 g2 e.2) = len e + stretch g1 g2 e :=
  fun e he => len_up2 g1 g2 e (hE.ends e he).1

theorem stretch_le (g1 g2 : Nat) (e : Edge) : stretch g1 g2 e ≤ 2 := by
  simp only [stretch]
  by_cases c1 : Crosses g1 e <;> by_cases c2 : Crosses g2 e <;> simp [c1, c2]

/-- the number of new edges of length k among the old ones = number of old edges of stretched length k -/
theorem num_shift2 {E : List Edge} {m : Nat} (hE : Graceful E m) (g1 g2 k : Nat) :
    num (fun e => len e = k) (shift2 g1 g2 E) = num (fun e => len e + stretch g1 g2 e = k) E := by
  rw [shift2, num_map]
  exact num_congr E (fun e he => by rw [len_shift2 hE g1 g2 e he])

/-! ### The new placement is well formed; counting its lengths -/

theorem ends_twoLeaf {E : List Edge} {m g1 g2 u v : Nat} (hE : Graceful E m) (h12 : g1 ≤ g2)
    (h2 : g2 ≤ m + 1) (hu : u ≤ m) (hv : v ≤ m) :
    ∀ e ∈ twoLeaf g1 g2 u v E, e.1 < e.2 ∧ e.2 ≤ m + 2 := by
  intro e he
  simp only [twoLeaf, List.mem_cons] at he
  rcases he with rfl | rfl | he
  · simp only [leafX, up2]; (repeat' split) <;> simp_all <;> omega
  · simp only [leafY, up2]; (repeat' split) <;> simp_all <;> omega
  · simp only [shift2, List.mem_map] at he
    obtain ⟨x, hx, rfl⟩ := he
    have := hE.ends x hx
    simp only [up2]; (repeat' split) <;> simp_all <;> omega

theorem size_twoLeaf {E : List Edge} {m g1 g2 u v : Nat} (hE : Graceful E m) :
    (twoLeaf g1 g2 u v E).length = m + 2 := by
  simp [twoLeaf, shift2, hE.size]

theorem num_twoLeaf {E : List Edge} {m : Nat} (hE : Graceful E m) (g1 g2 u v k : Nat) :
    num (fun e => len e = k) (twoLeaf g1 g2 u v E)
      = (if len (leafX g1 g2 u) = k then 1 else 0) + (if len (leafY g1 g2 v) = k then 1 else 0)
        + num (fun e => len e + stretch g1 g2 e = k) E := by
  simp only [twoLeaf, num]; rw [num_shift2 hE]; omega

/-- stretched old lengths lie in 1..m+2 -/
theorem stretched_range {E : List Edge} {m : Nat} (hE : Graceful E m) (g1 g2 : Nat) :
    ∀ e ∈ E, 1 ≤ len e + stretch g1 g2 e ∧ len e + stretch g1 g2 e ≤ m + 2 := by
  intro e he
  have := hE.ends e he; have := stretch_le g1 g2 e
  simp only [len]; omega

theorem leaf_range {E : List Edge} {m g1 g2 u v : Nat} (hE : Graceful E m) (h12 : g1 ≤ g2)
    (h2 : g2 ≤ m + 1) (hu : u ≤ m) (hv : v ≤ m) :
    (1 ≤ len (leafX g1 g2 u) ∧ len (leafX g1 g2 u) ≤ m + 2) ∧
    (1 ≤ len (leafY g1 g2 v) ∧ len (leafY g1 g2 v) ≤ m + 2) := by
  have h := ends_twoLeaf hE h12 h2 hu hv
  have hX := h (leafX g1 g2 u) List.mem_cons_self
  have hY := h (leafY g1 g2 v) (List.mem_cons_of_mem _ List.mem_cons_self)
  simp only [len]; omega

/-! ### Theorem (main) -/

/-- **Two-leaf rule (Lemma IC2 (c)).**  For a graceful placement E with labels 0..m, gaps g1 ≤ g2 ≤ m+1 and
    old vertices u, v ≤ m: adding new points at the two gaps, joined to u and to v, gives a graceful placement
    with labels 0..m+2  iff
    * the stretched old lengths (len + stretch) are pairwise distinct: each value is taken at most once;
    * the two new edges have different lengths;
    * a value k in 1..m+2 is taken by no stretched old length exactly when k is one of the two new lengths. -/
theorem two_leaf_iff {E : List Edge} {m g1 g2 u v : Nat} (hE : Graceful E m) (h12 : g1 ≤ g2)
    (h2 : g2 ≤ m + 1) (hu : u ≤ m) (hv : v ≤ m) :
    Graceful (twoLeaf g1 g2 u v E) (m + 2) ↔
      (∀ k, num (fun e => len e + stretch g1 g2 e = k) E ≤ 1) ∧
      len (leafX g1 g2 u) ≠ len (leafY g1 g2 v) ∧
      (∀ k, 1 ≤ k → k ≤ m + 2 →
        (num (fun e => len e + stretch g1 g2 e = k) E = 0 ↔
          (k = len (leafX g1 g2 u) ∨ k = len (leafY g1 g2 v)))) := by
  have hR := stretched_range hE g1 g2
  have hL := leaf_range hE h12 h2 hu hv
  -- outside 1..m+2 no stretched old length
  have hout : ∀ k, ¬ (1 ≤ k ∧ k ≤ m + 2) → num (fun e => len e + stretch g1 g2 e = k) E = 0 :=
    fun k hk => num_zero E (fun e he h => hk (h ▸ hR e he))
  constructor
  · intro hG
    have c := fun k (h1 : 1 ≤ k) (h2 : k ≤ m + 2) => (num_twoLeaf hE g1 g2 u v k).symm.trans (hG.once k h1 h2)
    refine ⟨?_, ?_, ?_⟩
    · intro k
      by_cases hk : 1 ≤ k ∧ k ≤ m + 2
      · have := c k hk.1 hk.2; omega
      · rw [hout k hk]; exact Nat.zero_le 1
    · intro heq
      have := c _ hL.1.1 hL.1.2
      simp only [heq, ↓reduceIte] at this; omega
    · intro k h1 h2
      have := c k h1 h2
      constructor
      · intro h0
        rw [h0] at this
        by_cases hx : len (leafX g1 g2 u) = k
        · exact Or.inl hx.symm
        · simp only [hx, ↓reduceIte] at this
          by_cases hy : len (leafY g1 g2 v) = k
          · exact Or.inr hy.symm
          · simp only [hy, ↓reduceIte] at this; omega
      · intro hk
        rcases hk with rfl | rfl <;> simp only [↓reduceIte] at this <;> omega
  · rintro ⟨hd, hne, hz⟩
    refine ⟨size_twoLeaf hE, ends_twoLeaf hE h12 h2 hu hv, ?_⟩
    intro k h1 h2
    rw [num_twoLeaf hE]
    have hk := hz k h1 h2
    have hdk := hd k
    by_cases hx : len (leafX g1 g2 u) = k
    · have hy : ¬ len (leafY g1 g2 v) = k := fun h => hne (hx.trans h.symm)
      have := hk.mpr (Or.inl hx.symm)
      simp only [hx, hy, ↓reduceIte]; omega
    · by_cases hy : len (leafY g1 g2 v) = k
      · have := hk.mpr (Or.inr hy.symm)
        simp only [hx, hy, ↓reduceIte]; omega
      · have : num (fun e => len e + stretch g1 g2 e = k) E ≠ 0 := fun h0 =>
          (hk.mp h0).elim (fun h => hx h.symm) (fun h => hy h.symm)
        simp only [hx, hy, ↓reduceIte]; omega

/-! ### Counting form: "the two values not taken" -/

/-- sum of the counts of lengths 1..N -/
def tot (L : List Edge) : Nat → Nat
  | 0 => 0
  | N + 1 => tot L N + num (fun e => len e = N + 1) L

theorem tot_nil : ∀ N, tot [] N = 0
  | 0 => rfl
  | N + 1 => by simp only [tot, num]; rw [tot_nil N]

theorem tot_cons (e : Edge) (L : List Edge) :
    ∀ N, tot (e :: L) N = (if 1 ≤ len e ∧ len e ≤ N then 1 else 0) + tot L N
  | 0 => by simp only [tot]; rw [ite_eq_right (by omega)]
  | N + 1 => by
    simp only [tot, num]; rw [tot_cons e L N]
    by_cases h1 : len e = N + 1
    · have h3 : ¬ (1 ≤ len e ∧ len e ≤ N) := by omega
      have h4 : 1 ≤ len e ∧ len e ≤ N + 1 := by omega
      rw [ite_eq_left h1, ite_eq_right h3, ite_eq_left h4]; omega
    · by_cases h2 : 1 ≤ len e ∧ len e ≤ N
      · have h4 : 1 ≤ len e ∧ len e ≤ N + 1 := by omega
        rw [ite_eq_right h1, ite_eq_left h2, ite_eq_left h4]; omega
      · have h4 : ¬ (1 ≤ len e ∧ len e ≤ N + 1) := by omega
        rw [ite_eq_right h1, ite_eq_right h2, ite_eq_right h4]; omega

theorem tot_length (N : Nat) : ∀ (L : List Edge), (∀ e ∈ L, 1 ≤ len e ∧ len e ≤ N) → tot L N = L.length
  | [], _ => tot_nil N
  | e :: L, h => by
    rw [tot_cons, tot_length N L (fun x hx => h x (List.mem_cons_of_mem _ hx)),
      ite_eq_left (h e List.mem_cons_self), List.length_cons]; omega

/-- pigeonhole: if no length 1..N is used twice and the counts add up to N, every length is used once -/
theorem all_once (L : List Edge) : ∀ N, (∀ k, 1 ≤ k → k ≤ N → num (fun e => len e = k) L ≤ 1) →
    tot L N = N → ∀ k, 1 ≤ k → k ≤ N → num (fun e => len e = k) L = 1
  | 0, _, _, k, h1, h2 => by omega
  | N + 1, hle, ht, k, h1, h2 => by
    have hle' : ∀ k, 1 ≤ k → k ≤ N → num (fun e => len e = k) L ≤ 1 := fun k a b => hle k a (by omega)
    have tle : ∀ M, M ≤ N → tot L M ≤ M := by
      intro M; induction M with
      | zero => intro _; exact Nat.le_refl 0
      | succ M ih => intro hM; simp only [tot]; have := hle' (M + 1) (by omega) hM; have := ih (by omega); omega
    have := tle N (Nat.le_refl N)
    have hc := hle (N + 1) (by omega) (Nat.le_refl _)
    simp only [tot] at ht
    by_cases hk : k = N + 1
    · subst hk; omega
    · exact all_once L N hle' (by omega) k h1 (by omega)

/-- **Two-leaf rule, counting form.**  Same hypotheses: the new placement is graceful iff the stretched old
    lengths are pairwise distinct, the two new lengths differ, and no stretched old edge takes either of them
    (they are then exactly the two values of 1..m+2 left free). -/
theorem two_leaf_iff' {E : List Edge} {m g1 g2 u v : Nat} (hE : Graceful E m) (h12 : g1 ≤ g2)
    (h2 : g2 ≤ m + 1) (hu : u ≤ m) (hv : v ≤ m) :
    Graceful (twoLeaf g1 g2 u v E) (m + 2) ↔
      (∀ k, num (fun e => len e + stretch g1 g2 e = k) E ≤ 1) ∧
      len (leafX g1 g2 u) ≠ len (leafY g1 g2 v) ∧
      num (fun e => len e + stretch g1 g2 e = len (leafX g1 g2 u)) E = 0 ∧
      num (fun e => len e + stretch g1 g2 e = len (leafY g1 g2 v)) E = 0 := by
  have hL := leaf_range hE h12 h2 hu hv
  constructor
  · intro hG
    obtain ⟨hd, hne, hz⟩ := (two_leaf_iff hE h12 h2 hu hv).mp hG
    exact ⟨hd, hne, (hz _ hL.1.1 hL.1.2).mpr (Or.inl rfl), (hz _ hL.2.1 hL.2.2).mpr (Or.inr rfl)⟩
  · rintro ⟨hd, hne, hx0, hy0⟩
    have hends := ends_twoLeaf hE h12 h2 hu hv
    have hle : ∀ k, 1 ≤ k → k ≤ m + 2 → num (fun e => len e = k) (twoLeaf g1 g2 u v E) ≤ 1 := by
      intro k _ _
      rw [num_twoLeaf hE]
      have := hd k
      by_cases hx : len (leafX g1 g2 u) = k
      · have hy : ¬ len (leafY g1 g2 v) = k := fun h => hne (hx.trans h.symm)
        rw [hx] at hx0; simp only [hx, hy, ↓reduceIte]; omega
      · by_cases hy : len (leafY g1 g2 v) = k
        · rw [hy] at hy0; simp only [hx, hy, ↓reduceIte]; omega
        · simp only [hx, hy, ↓reduceIte]; omega
    have ht : tot (twoLeaf g1 g2 u v E) (m + 2) = m + 2 := by
      rw [tot_length (m + 2) _ (fun e he => by have := hends e he; simp only [len]; omega)]
      exact size_twoLeaf hE
    exact ⟨size_twoLeaf hE, hends, all_once _ (m + 2) hle ht⟩

/-! ### The stretch patterns (Lemma IC2 (a), (b)) -/

/-- the edges that can have stretched length k: length k with stretch 0, k−1 with 1, or k−2 with 2 -/
theorem num_stretched (E : List Edge) (g1 g2 k : Nat) :
    num (fun e => len e + stretch g1 g2 e = k) E =
      num (fun e => len e = k ∧ stretch g1 g2 e = 0) E
      + num (fun e => len e + 1 = k ∧ stretch g1 g2 e = 1) E
      + num (fun e => len e + 2 = k ∧ stretch g1 g2 e = 2) E := by
  apply num_three
  intro e _
  have := stretch_le g1 g2 e
  generalize stretch g1 g2 e = s at *
  (repeat' split) <;> omega

/-- `Bad E g1 g2`: two old edges e, f whose stretched lengths collide:
    len f = len e + 1 with stretches (1,0) or (2,1), or len f = len e + 2 with stretches (2,0) -/
def Bad (E : List Edge) (g1 g2 : Nat) : Prop :=
  ∃ e ∈ E, ∃ f ∈ E,
    (len f = len e + 1 ∧ ((stretch g1 g2 e = 1 ∧ stretch g1 g2 f = 0) ∨
                          (stretch g1 g2 e = 2 ∧ stretch g1 g2 f = 1))) ∨
    (len f = len e + 2 ∧ stretch g1 g2 e = 2 ∧ stretch g1 g2 f = 0)

/-- **Patterns (Lemma IC2 (a)).**  For a graceful E, the stretched lengths are pairwise distinct iff no
    length d has (c_d, c_{d+1}) = (1,0) or (2,1) and no d has (c_d, c_{d+2}) = (2,0). -/
theorem distinct_iff_patterns {E : List Edge} {m : Nat} (hE : Graceful E m) (g1 g2 : Nat) :
    (∀ k, num (fun e => len e + stretch g1 g2 e = k) E ≤ 1) ↔ ¬ Bad E g1 g2 := by
  constructor
  · rintro hd ⟨e, he, f, hf, h⟩
    -- e and f have the same stretched length k, and they are counted in different parts of `num_stretched`
    have hle := hd (len f + stretch g1 g2 f)
    rw [num_stretched] at hle
    rcases h with ⟨hl, ⟨hse, hsf⟩ | ⟨hse, hsf⟩⟩ | ⟨hl, hse, hsf⟩
    · have := num_pos (p := fun x => len x = len f + stretch g1 g2 f ∧ stretch g1 g2 x = 0) hf ⟨by omega, hsf⟩
      have := num_pos (p := fun x => len x + 1 = len f + stretch g1 g2 f ∧ stretch g1 g2 x = 1) he ⟨by omega, hse⟩
      omega
    · have := num_pos (p := fun x => len x + 1 = len f + stretch g1 g2 f ∧ stretch g1 g2 x = 1) hf ⟨by omega, hsf⟩
      have := num_pos (p := fun x => len x + 2 = len f + stretch g1 g2 f ∧ stretch g1 g2 x = 2) he ⟨by omega, hse⟩
      omega
    · have := num_pos (p := fun x => len x = len f + stretch g1 g2 f ∧ stretch g1 g2 x = 0) hf ⟨by omega, hsf⟩
      have := num_pos (p := fun x => len x + 2 = len f + stretch g1 g2 f ∧ stretch g1 g2 x = 2) he ⟨by omega, hse⟩
      omega
  · intro hnb k
    rw [num_stretched]
    -- each part is at most 1 (one edge per length); two nonzero parts would give a bad pair
    have hA := num_le_one_of_once hE (fun e => stretch g1 g2 e = 0) k
    have hB : num (fun e => len e + 1 = k ∧ stretch g1 g2 e = 1) E ≤ 1 := by
      rw [num_congr E (q := fun e => len e = k - 1 ∧ stretch g1 g2 e = 1) (fun e he => by
        have := hE.ends e he; simp only [len] at *; omega)]
      exact num_le_one_of_once hE _ _
    have hC : num (fun e => len e + 2 = k ∧ stretch g1 g2 e = 2) E ≤ 1 := by
      rw [num_congr E (q := fun e => len e = k - 2 ∧ stretch g1 g2 e = 2) (fun e he => by
        have := hE.ends e he; simp only [len] at *; omega)]
      exact num_le_one_of_once hE _ _
    apply Decidable.byContradiction
    intro hgt
    apply hnb
    by_cases a : 1 ≤ num (fun e => len e = k ∧ stretch g1 g2 e = 0) E
    · obtain ⟨f, hf, hf1, hf2⟩ := exists_of_num a
      by_cases b : 1 ≤ num (fun e => len e + 1 = k ∧ stretch g1 g2 e = 1) E
      · obtain ⟨e, he, he1, he2⟩ := exists_of_num b
        exact ⟨e, he, f, hf, Or.inl ⟨by omega, Or.inl ⟨he2, hf2⟩⟩⟩
      · have c : 1 ≤ num (fun e => len e + 2 = k ∧ stretch g1 g2 e = 2) E := by omega
        obtain ⟨e, he, he1, he2⟩ := exists_of_num c
        exact ⟨e, he, f, hf, Or.inr ⟨by omega, he2, hf2⟩⟩
    · have b : 1 ≤ num (fun e => len e + 1 = k ∧ stretch g1 g2 e = 1) E := by omega
      have c : 1 ≤ num (fun e => len e + 2 = k ∧ stretch g1 g2 e = 2) E := by omega
      obtain ⟨f, hf, hf1, hf2⟩ := exists_of_num b
      obtain ⟨e, he, he1, he2⟩ := exists_of_num c
      exact ⟨e, he, f, hf, Or.inl ⟨by omega, Or.inr ⟨he2, hf2⟩⟩⟩

/-- **Free length a+1 (Lemma IC2 (b)).**  If every old edge of length ≤ a has stretch 0 (a leading 0s)
    and no edge of length a+1 has stretch 0, then no stretched old length equals a+1. -/
theorem free_left (E : List Edge) (g1 g2 a : Nat)
    (h0 : ∀ e ∈ E, len e ≤ a → stretch g1 g2 e = 0)
    (h1 : ∀ e ∈ E, len e = a + 1 → stretch g1 g2 e ≠ 0) :
    num (fun e => len e + stretch g1 g2 e = a + 1) E = 0 :=
  num_zero E (fun e he h => by
    have := stretch_le g1 g2 e
    by_cases hl : len e ≤ a
    · have := h0 e he hl; omega
    · have := h1 e he (by omega); omega)

/-- **Free length m−b+2 (Lemma IC2 (b)).**  If every old edge of length ≥ m−b+1 has stretch 2 (b trailing 2s),
    no edge of length m−b has stretch 2, and all lengths are ≤ m, then no stretched old length equals m−b+2. -/
theorem free_right (E : List Edge) (g1 g2 m b : Nat)
    (hm : ∀ e ∈ E, len e ≤ m)
    (h2 : ∀ e ∈ E, m - b + 1 ≤ len e → stretch g1 g2 e = 2)
    (h1 : ∀ e ∈ E, len e = m - b → stretch g1 g2 e ≠ 2) :
    num (fun e => len e + stretch g1 g2 e = m - b + 2) E = 0 :=
  num_zero E (fun e he h => by
    have := stretch_le g1 g2 e
    have := hm e he
    by_cases hl : m - b + 1 ≤ len e
    · have := h2 e he hl; omega
    · have := h1 e he (by omega); omega)

/-! ### Example: a non-splittable D move (draw_m12_1_D.out, second move, "D gaps 1/1")

  Before (m = 3), labels 0..3 carry tree vertices 1 6 0 2; edges (0,2) (0,3) (1,2).
  Both points at gap 1 (g1 = g2 = 1: X = 1, Y = 2); X hangs on old label 1, Y on old label 3.
  After (m = 5), labels 0..5 carry 1 7 3 6 0 2; new edges 3–1 (length 2) and 5–2 (length 3).
  Stretch word c_1 c_2 c_3 = 0 2 2 (a = 1, b = 2): free lengths a+1 = 2 and m−b+2 = 3. -/

def exE : List Edge := [(0, 2), (0, 3), (1, 2)]

theorem example_before : Graceful exE 3 := by
  refine ⟨rfl, ?_, ?_⟩
  · intro e he
    simp only [exE, List.mem_cons, List.not_mem_nil, or_false] at he
    rcases he with rfl | rfl | rfl <;> decide
  · intro k h1 h2
    have : k = 1 ∨ k = 2 ∨ k = 3 := by omega
    rcases this with rfl | rfl | rfl <;> decide

theorem example_after_edges : twoLeaf 1 1 1 3 exE = [(1, 3), (2, 5), (0, 4), (0, 5), (3, 4)] := by decide

theorem example_after : Graceful (twoLeaf 1 1 1 3 exE) 5 := by
  rw [example_after_edges]
  refine ⟨rfl, ?_, ?_⟩
  · intro e he
    simp only [List.mem_cons, List.not_mem_nil, or_false] at he
    rcases he with rfl | rfl | rfl | rfl | rfl <;> decide
  · intro k h1 h2
    have : k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4 ∨ k = 5 := by omega
    rcases this with rfl | rfl | rfl | rfl | rfl <;> decide

/-- the stretch word is 0 2 2 (edges listed by length 1, 2, 3) -/
theorem example_word : [stretch 1 1 (1, 2), stretch 1 1 (0, 2), stretch 1 1 (0, 3)] = [0, 2, 2] := by decide

/-- not splittable, X first: X alone at gap 1 on old label 1 (single insertion, `leafEdge 1 1`) is not
    graceful: length 1 is used twice -/
theorem example_X_alone_fails : ¬ Graceful (leafEdge 1 1 :: shift 1 exE) 4 := by
  intro h
  have := h.once 1 (by omega) (by omega)
  revert this; decide

/-- not splittable, Y first: Y alone (at gap g2 = 1 of the old placement) on old label 3 is not graceful:
    length 3 is used twice -/
theorem example_Y_alone_fails : ¬ Graceful (leafEdge 1 3 :: shift 1 exE) 4 := by
  intro h
  have := h.once 3 (by omega) (by omega)
  revert this; decide

end TwoLeaf

#print axioms TwoLeaf.len_shift2
#print axioms TwoLeaf.two_leaf_iff
#print axioms TwoLeaf.two_leaf_iff'
#print axioms TwoLeaf.distinct_iff_patterns
#print axioms TwoLeaf.free_left
#print axioms TwoLeaf.free_right
#print axioms TwoLeaf.example_after
#print axioms TwoLeaf.example_X_alone_fails
#print axioms TwoLeaf.example_Y_alone_fails
