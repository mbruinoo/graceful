/-
  Lemma IC of README §15 ("where a leaf can go in"), in general.  Core Lean 4 only.

  A labelling is a list of edges; an edge is a pair (smaller label, larger label); a vertex IS its label.
  Inserting a new leaf at gap g: every old label ≥ g moves up by one (`shift`), the new vertex gets label g,
  and it is joined to the old vertex u (`leafEdge g u`, which is (u, g) if u < g and (g, u+1) if u ≥ g).

  Main results (all gaps 0 ≤ g ≤ m+1, all old vertices u ≤ m):
    `insert_iff`      : the new labelling is graceful  ↔  `Usable E g (len (leafEdge g u))`
    `len_leafEdge`    : len (leafEdge g u) = r  ↔  1 ≤ r ∧ ((r ≤ g ∧ u = g - r) ∨ u = g + r - 1)
                        (the two receivers: old labels g − r and g + r − 1)
    `receiver_exists` : if gap g is usable with 1 ≤ r ≤ m+1, at least one receiver exists
    `exists_insert`   : hence every usable gap takes a new leaf on some old vertex
    `usable_iff_counts`: `Usable` agrees with the counting wording "crossing lengths are exactly r..m"
    `end_gaps`        : gaps 0 and m+1 are usable with r = m+1
    `two_pointer`     : PROOF.txt (band2) Lemma 2.1: after the insertion both gaps g and g+1 are usable,
                        with the lengths of the table there.

  `Usable E g r` says: an edge crosses gap g iff its length is at least r.  For a graceful E (lengths 1..m,
  each once) this is the same as the README's "the brackets crossing g have exactly the lengths r..m".
-/
namespace LeafInsert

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

/-- make room at gap g: every label ≥ g moves up by one -/
def up (g x : Nat) : Nat := if g ≤ x then x + 1 else x
def shift (g : Nat) (E : List Edge) : List Edge := E.map (fun e => (up g e.1, up g e.2))

/-- the new edge: new vertex (label g) joined to old vertex u (new label `up g u`) -/
def leafEdge (g u : Nat) : Edge := if u < g then (u, g) else (g, u + 1)

/-- gap g is usable with length r: an edge crosses g exactly when its length is at least r -/
def Usable (E : List Edge) (g r : Nat) : Prop := ∀ e ∈ E, Crosses g e ↔ r ≤ len e

/-! ### counting -/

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

theorem num_split (p q : Edge → Prop) [DecidablePred p] [DecidablePred q] :
    ∀ (E : List Edge), num p E = num (fun e => p e ∧ q e) E + num (fun e => p e ∧ ¬ q e) E
  | [] => rfl
  | e :: E => by
    simp only [num]
    have := num_split p q E
    by_cases hp : p e <;> by_cases hq : q e <;> simp [hp, hq] <;> omega

/-! ### what the shift does to one edge -/

theorem len_shift (g : Nat) (e : Edge) (h : e.1 < e.2) :
    len (up g e.1, up g e.2) = if Crosses g e then len e + 1 else len e := by
  by_cases h3 : Crosses g e
  · simp only [h3, ↓reduceIte]; unfold Crosses at h3; simp only [len, up]
    by_cases h1 : g ≤ e.1 <;> by_cases h2 : g ≤ e.2 <;> simp only [h1, h2, ↓reduceIte] <;> omega
  · simp only [h3, ↓reduceIte]; unfold Crosses at h3; simp only [len, up]
    by_cases h1 : g ≤ e.1 <;> by_cases h2 : g ≤ e.2 <;> simp only [h1, h2, ↓reduceIte] <;> omega

/-- lengths after the shift: an edge has new length k iff it did not cross and had length k,
    or it crossed and had length k − 1 -/
theorem num_shift (g k : Nat) :
    ∀ (E : List Edge), (∀ e ∈ E, e.1 < e.2) →
    num (fun e => len e = k) (shift g E)
      = num (fun e => len e = k ∧ ¬ Crosses g e) E + num (fun e => len e + 1 = k ∧ Crosses g e) E
  | [], _ => rfl
  | e :: E, h => by
    have ih := num_shift g k E (fun x hx => h x (List.mem_cons_of_mem _ hx))
    have hl := len_shift g e (h e List.mem_cons_self)
    show num _ ((up g e.1, up g e.2) :: shift g E) = _
    simp only [num]
    rw [ih]
    simp only [hl]
    by_cases hc : Crosses g e <;> simp [hc] <;> omega

theorem len_leafEdge_pos (g u : Nat) : 1 ≤ len (leafEdge g u) := by
  simp only [leafEdge, len]; split <;> simp <;> omega


/-- the length of the new edge says which old vertex receives the leaf: old label g − r or g + r − 1 -/
theorem len_leafEdge (g u r : Nat) :
    len (leafEdge g u) = r ↔ 1 ≤ r ∧ ((r ≤ g ∧ u = g - r) ∨ u = g + r - 1) := by
  simp only [leafEdge, len]
  by_cases h : u < g <;> simp only [h, ↓reduceIte] <;> omega

/-- the count of new length k: the new edge, plus the old edges as in `num_shift` -/
theorem num_insert (E : List Edge) (g u k : Nat) (hE : ∀ e ∈ E, e.1 < e.2) :
    num (fun e => len e = k) (leafEdge g u :: shift g E)
      = (if len (leafEdge g u) = k then 1 else 0)
        + num (fun e => len e = k ∧ ¬ Crosses g e) E + num (fun e => len e + 1 = k ∧ Crosses g e) E := by
  simp only [num]; rw [num_shift g k E hE]; omega

/-! ### Lemma IC -/

/-- Lemma IC, "if": inserting a leaf at a usable gap on a receiver keeps the labelling graceful -/
theorem insert_graceful {E : List Edge} {m g u : Nat} (hE : Graceful E m) (hg : g ≤ m + 1) (hu : u ≤ m)
    (hU : Usable E g (len (leafEdge g u))) : Graceful (leafEdge g u :: shift g E) (m + 1) where
  size := by simp [shift, hE.size]
  ends := by
    intro e he
    rcases List.mem_cons.mp he with h | h
    · subst h; simp only [leafEdge]
      by_cases hh : u < g
      · simp only [hh, ↓reduceIte, true_and]; omega
      · simp only [hh, ↓reduceIte]; omega
    · simp only [shift, List.mem_map] at h
      obtain ⟨x, hx, rfl⟩ := h
      have := hE.ends x hx
      simp only [up]
      by_cases h1 : g ≤ x.1 <;> by_cases h2 : g ≤ x.2 <;> simp only [h1, h2, ↓reduceIte] <;> omega
  once := by
    intro k hk1 hk2
    have hends : ∀ e ∈ E, e.1 < e.2 := fun e he => (hE.ends e he).1
    rw [num_insert E g u k hends]
    have hrm : len (leafEdge g u) ≤ m + 1 := by
      simp only [leafEdge, len]; by_cases hh : u < g <;> simp only [hh, ↓reduceIte] <;> omega
    generalize hr : len (leafEdge g u) = r at hU hrm
    have hr1 : 1 ≤ r := hr ▸ len_leafEdge_pos g u
    -- old edges that keep length k: those of length k < r
    have hB : num (fun e => len e = k ∧ ¬ Crosses g e) E = if k < r then 1 else 0 := by
      by_cases hkr : k < r
      · rw [num_congr E (q := fun e => len e = k)
          (fun e he => by rw [hU e he]; exact ⟨fun h => h.1, fun h => ⟨h, by omega⟩⟩)]
        simp only [hkr, ↓reduceIte]; exact hE.once k hk1 (by omega)
      · simp only [hkr, ↓reduceIte]
        exact num_zero E (fun e he => by rw [hU e he]; omega)
    -- old edges that grow to length k: those of length k − 1 ≥ r
    have hA : num (fun e => len e + 1 = k ∧ Crosses g e) E = if r < k then 1 else 0 := by
      by_cases hkr : r < k
      · rw [num_congr E (q := fun e => len e = k - 1)
          (fun e he => by rw [hU e he]; exact ⟨fun h => by omega, fun h => ⟨by omega, by omega⟩⟩)]
        simp only [hkr, ↓reduceIte]; exact hE.once (k - 1) (by omega) (by omega)
      · simp only [hkr, ↓reduceIte]
        exact num_zero E (fun e he => by rw [hU e he]; omega)
    rw [hA, hB]
    (repeat' split) <;> omega

/-- Lemma IC, "only if": if the new labelling is graceful, the gap was usable with the new length -/
theorem usable_of_graceful {E : List Edge} {m g u : Nat} (hE : Graceful E m)
    (hE' : Graceful (leafEdge g u :: shift g E) (m + 1)) : Usable E g (len (leafEdge g u)) := by
  have hends : ∀ e ∈ E, e.1 < e.2 := fun e he => (hE.ends e he).1
  generalize hr : len (leafEdge g u) = r
  have hr1 : 1 ≤ r := hr ▸ len_leafEdge_pos g u
  -- a c, b c: edges of length c that cross, resp. do not cross, gap g
  let a := fun c => num (fun e => len e = c ∧ Crosses g e) E
  let b := fun c => num (fun e => len e = c ∧ ¬ Crosses g e) E
  have hab : ∀ c, 1 ≤ c → c ≤ m → a c + b c = 1 := by
    intro c h1 h2
    rw [← hE.once c h1 h2]
    exact (num_split (fun e => len e = c) (Crosses g) E).symm
  have ha0 : a 0 = 0 := num_zero E (fun e he h => by
    have := hends e he; have := h.1; simp only [len] at this; omega)
  have hnew : ∀ c, c + 1 ≤ m + 1 → (if r = c + 1 then 1 else 0) + b (c + 1) + a c = 1 := by
    intro c h
    have h1 := hE'.once (c + 1) (by omega) h
    rw [num_insert E g u (c + 1) hends, hr] at h1
    have h2 : a c = num (fun e => len e + 1 = c + 1 ∧ Crosses g e) E :=
      num_congr E (fun e _ => ⟨fun h => ⟨by omega, h.2⟩, fun h => ⟨by omega, h.2⟩⟩)
    show (if r = c + 1 then 1 else 0) + num (fun e => len e = c + 1 ∧ ¬ Crosses g e) E + a c = 1
    rw [h2]; exact h1
  -- induction along the lengths: an edge of length c crosses iff r ≤ c
  have key : ∀ c, c ≤ m → (a c = 1 ∧ r ≤ c) ∨ (a c = 0 ∧ c < r) := by
    intro c
    induction c with
    | zero => intro _; exact Or.inr ⟨ha0, by omega⟩
    | succ c ih =>
      intro hc
      have h1 := hnew c (by omega)
      have h2 := hab (c + 1) (by omega) hc
      rcases ih (by omega) with ⟨hac, hrc⟩ | ⟨hac, hrc⟩
      · have : ¬ r = c + 1 := by omega
        simp only [this, ↓reduceIte] at h1; omega
      · by_cases h : r = c + 1
        · simp only [h, ↓reduceIte] at h1; omega
        · simp only [h, ↓reduceIte] at h1; omega
  intro e he
  have hl := hE.ends e he
  have hk := key (len e) (by simp only [len]; omega)
  constructor
  · intro hc
    have : 1 ≤ a (len e) := num_pos he ⟨rfl, hc⟩
    omega
  · intro hle
    apply Decidable.byContradiction
    intro hc
    have : 1 ≤ b (len e) := num_pos he ⟨rfl, hc⟩
    have := hab (len e) (by simp only [len]; omega) (by simp only [len]; omega)
    omega

/-- **Lemma IC.** For a graceful labelling with labels 0..m, a gap 0 ≤ g ≤ m+1 and an old vertex u ≤ m:
    the labelling with a new leaf at gap g joined to u is graceful iff the edges crossing g are exactly
    those of length ≥ r, where r is the length of the new edge (so u is old label g − r or g + r − 1,
    by `len_leafEdge`). -/
theorem insert_iff {E : List Edge} {m g u : Nat} (hE : Graceful E m) (hg : g ≤ m + 1) (hu : u ≤ m) :
    Graceful (leafEdge g u :: shift g E) (m + 1) ↔ Usable E g (len (leafEdge g u)) :=
  ⟨usable_of_graceful hE, insert_graceful hE hg hu⟩

/-- `Usable` says the same as the README's wording: for every length k in 1..m, the number of crossing
    edges of length k is 1 if r ≤ k and 0 otherwise (the crossing lengths are exactly r..m) -/
theorem usable_iff_counts {E : List Edge} {m g r : Nat} (hE : Graceful E m) :
    Usable E g r ↔
      ∀ k, 1 ≤ k → k ≤ m → num (fun e => len e = k ∧ Crosses g e) E = if r ≤ k then 1 else 0 := by
  constructor
  · intro hU k hk1 hk2
    by_cases hrk : r ≤ k
    · simp only [hrk, ↓reduceIte]
      rw [← hE.once k hk1 hk2]
      exact num_congr E (fun e he => by rw [hU e he]; exact ⟨fun h => h.1, fun h => ⟨h, by omega⟩⟩)
    · simp only [hrk, ↓reduceIte]
      exact num_zero E (fun e he => by rw [hU e he]; omega)
  · intro hc e he
    have hl := hE.ends e he
    have h1 : 1 ≤ len e := by simp only [len]; omega
    have h2 : len e ≤ m := by simp only [len]; omega
    have hs := num_split (fun x => len x = len e) (Crosses g) E
    rw [hE.once (len e) h1 h2, hc (len e) h1 h2] at hs
    constructor
    · intro hcr
      have := num_pos (p := fun x => len x = len e ∧ ¬ Crosses g x) he
      have h0 : 1 ≤ (if r ≤ len e then 1 else 0) := by
        rw [← hc (len e) h1 h2]; exact num_pos he ⟨rfl, hcr⟩
      by_cases hrk : r ≤ len e
      · exact hrk
      · simp only [hrk, ↓reduceIte] at h0; omega
    · intro hrk
      simp only [hrk, ↓reduceIte] at hs
      apply Decidable.byContradiction
      intro hcr
      have : 1 ≤ num (fun x => len x = len e ∧ ¬ Crosses g x) E := num_pos he ⟨rfl, hcr⟩
      omega

/-- (i) of Lemma IC: the end gaps 0 and m+1 are always usable, with r = m+1 -/
theorem end_gaps {E : List Edge} {m : Nat} (hE : Graceful E m) :
    Usable E 0 (m + 1) ∧ Usable E (m + 1) (m + 1) := by
  constructor <;> intro e he <;> have := hE.ends e he <;> simp only [Crosses, len] <;> omega

/-- "at least one receiver exists": if gap g is usable with 1 ≤ r ≤ m+1, then r ≤ g (old label g − r
    exists) or g + r − 1 ≤ m (old label g + r − 1 exists) -/
theorem receiver_exists {E : List Edge} {m g r : Nat} (hE : Graceful E m)
    (hU : Usable E g r) (hr1 : 1 ≤ r) (hrm : r ≤ m + 1) : r ≤ g ∨ g + r - 1 ≤ m := by
  by_cases h1 : r = 1
  · omega
  · -- the edge of length r − 1 does not cross g, so it lies wholly on one side and makes room
    obtain ⟨e, he, hl⟩ := exists_of_num (E := E) (p := fun e => len e = r - 1)
      (by rw [hE.once (r - 1) (by omega) (by omega)]; exact Nat.le_refl 1)
    have hc := hU e he
    have := hE.ends e he
    simp only [Crosses, len] at hc hl
    omega

/-- so every usable gap (1 ≤ r ≤ m+1) takes a new leaf on some old vertex -/
theorem exists_insert {E : List Edge} {m g r : Nat} (hE : Graceful E m) (hg : g ≤ m + 1)
    (hU : Usable E g r) (hr1 : 1 ≤ r) (hrm : r ≤ m + 1) :
    ∃ u, u ≤ m ∧ len (leafEdge g u) = r ∧ Graceful (leafEdge g u :: shift g E) (m + 1) := by
  have hex : ∃ u, u ≤ m ∧ len (leafEdge g u) = r := by
    rcases receiver_exists hE hU hr1 hrm with h | h
    · exact ⟨g - r, by omega, (len_leafEdge g (g - r) r).mpr ⟨hr1, Or.inl ⟨h, rfl⟩⟩⟩
    · exact ⟨g + r - 1, h, (len_leafEdge g (g + r - 1) r).mpr ⟨hr1, Or.inr rfl⟩⟩
  obtain ⟨u, hu, hl⟩ := hex
  exact ⟨u, hu, hl, insert_graceful hE hg hu (hl ▸ hU)⟩

/-! ### Two-pointer lemma (band2/PROOF.txt §2, Lemma 2.1) -/

theorem crosses_shift (g h : Nat) (e : Edge) (he : e.1 < e.2) (hh : h = g ∨ h = g + 1) :
    Crosses h (up g e.1, up g e.2) ↔ Crosses g e := by
  simp only [Crosses, up]
  by_cases h1 : g ≤ e.1 <;> by_cases h2 : g ≤ e.2 <;> 
    simp only [h1, h2, ↓reduceIte, and_true, and_false] <;>
    constructor <;> intro hx <;> (try constructor) <;> first | omega | contradiction

/-- an old edge, after the shift, is crossed by gap g and by gap g+1 exactly when it is longer than r'
    (for r' = r or r + 1) -/
theorem usable_shift {E : List Edge} {g r r' h : Nat} (hends : ∀ e ∈ E, e.1 < e.2) (hU : Usable E g r)
    (h1 : r ≤ r') (h2 : r' ≤ r + 1) (hh : h = g ∨ h = g + 1) : Usable (shift g E) h r' := by
  intro e he
  simp only [shift, List.mem_map] at he
  obtain ⟨x, hx, rfl⟩ := he
  rw [crosses_shift g h x (hends x hx) hh, len_shift g x (hends x hx)]
  have hux := hU x hx
  by_cases hc : Crosses g x
  · simp only [hc, ↓reduceIte, true_iff]; have := hux.mp hc; omega
  · simp only [hc, ↓reduceIte, false_iff]; have := mt hux.mpr hc; omega

/-- **Two-pointer lemma.**  Insert at gap g, usable with length r, a leaf on a receiver u.
    Fed the left receiver (u < g):  gap g is usable with r,     gap g+1 with r+1.
    Fed the right receiver (g ≤ u): gap g is usable with r+1,   gap g+1 with r.
    (Labels of the new placement; its receivers are then given by `len_leafEdge`.) -/
theorem two_pointer {E : List Edge} {m g u r : Nat} (hE : Graceful E m)
    (hU : Usable E g r) (hr : len (leafEdge g u) = r) :
    (u < g → Usable (leafEdge g u :: shift g E) g r ∧
             Usable (leafEdge g u :: shift g E) (g + 1) (r + 1)) ∧
    (g ≤ u → Usable (leafEdge g u :: shift g E) g (r + 1) ∧
             Usable (leafEdge g u :: shift g E) (g + 1) r) := by
  have hends : ∀ e ∈ E, e.1 < e.2 := fun e he => (hE.ends e he).1
  have cons : ∀ {h r'}, (Crosses h (leafEdge g u) ↔ r' ≤ len (leafEdge g u)) →
      r ≤ r' → r' ≤ r + 1 → (h = g ∨ h = g + 1) → Usable (leafEdge g u :: shift g E) h r' := by
    intro h r' hn h1 h2 hh e he
    rcases List.mem_cons.mp he with he | he
    · subst he; exact hn
    · exact usable_shift hends hU h1 h2 hh e he
  rw [← hr]
  constructor
  · intro hu
    have hl : leafEdge g u = (u, g) := by simp [leafEdge, hu]
    refine ⟨cons ?_ (by omega) (by omega) (Or.inl rfl), cons ?_ (by omega) (by omega) (Or.inr rfl)⟩ <;>
      simp only [hl, Crosses, len] <;> omega
  · intro hu
    have hl : leafEdge g u = (g, u + 1) := by simp [leafEdge]; omega
    refine ⟨cons ?_ (by omega) (by omega) (Or.inl rfl), cons ?_ (by omega) (by omega) (Or.inr rfl)⟩ <;>
      simp only [hl, Crosses, len] <;> omega

/-- the README example: edges 1–2, 1–3, 0–3 are graceful, and a leaf at gap 2 on old label 1 (r = 1)
    gives a graceful labelling.  This only shows that the hypotheses can be met. -/
theorem example_graceful : Graceful [(1, 2), (1, 3), (0, 3)] 3 := by
  refine ⟨rfl, ?_, ?_⟩
  · intro e he
    simp only [List.mem_cons, List.not_mem_nil, or_false] at he
    rcases he with rfl | rfl | rfl <;> decide
  · intro k h1 h2
    have : k = 1 ∨ k = 2 ∨ k = 3 := by omega
    rcases this with rfl | rfl | rfl <;> decide

example : Graceful (leafEdge 2 1 :: shift 2 [(1, 2), (1, 3), (0, 3)]) 4 := by
  refine insert_graceful example_graceful (by omega) (by omega) ?_
  intro e he
  simp only [List.mem_cons, List.not_mem_nil, or_false] at he
  rcases he with rfl | rfl | rfl <;> decide

end LeafInsert

#print axioms LeafInsert.insert_iff
#print axioms LeafInsert.usable_iff_counts
#print axioms LeafInsert.end_gaps
#print axioms LeafInsert.exists_insert
#print axioms LeafInsert.two_pointer
