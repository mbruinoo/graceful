import ThreeSteps.Defs

/-!
# The ring join (note §4)
-/

namespace ThreeSteps

open List

/-! ## Basic facts -/

theorem owns_append (b : Bool) (s t : Stretch) :
    owns b (s ++ t) = owns b s ++ owns (b ^^ (s.length % 2 == 1)) t := by
  induction s generalizing b with
  | nil => simp [owns]
  | cons v s ih =>
    simp only [cons_append, owns, ih, append_assoc, length_cons]
    congr 3
    have : ((s.length + 1) % 2 == 1) = !(s.length % 2 == 1) := by
      rcases Nat.mod_two_eq_zero_or_one s.length with h | h <;> simp [h, Nat.add_mod]
    rw [this]; cases b <;> cases (s.length % 2 == 1) <;> rfl

theorem sums_append (s t : Stretch) (a b : Nd) (hs : s.getLast? = some a) (ht : t.head? = some b) :
    sums (s ++ t) = sums s ++ (a.x + b.x) :: sums t := by
  induction s with
  | nil => simp at hs
  | cons v s ih =>
    cases s with
    | nil =>
      simp at hs; subst hs
      cases t with
      | nil => simp at ht
      | cons w t => simp at ht; subst ht; simp [sums]
    | cons u s =>
      rw [getLast?_cons_cons] at hs
      have := ih hs
      simp only [cons_append, sums] at this ⊢
      simp [this]

/-- Add `a` to the own numbers of the first colour and `b` to those of the other. -/
def shiftCh (a b : Nat) (c : Ch) : Ch := ⟨c.x + a, c.ls.map (· + b)⟩

def shiftBr (a b : Nat) (r : Br) : Br := ⟨r.x + b, r.ls.map (shiftCh a b)⟩

def shiftNd (a b : Nat) (v : Nd) : Nd := ⟨v.x + a, v.brs.map (shiftBr a b)⟩

def shift (a b : Nat) : Stretch → Stretch
  | [] => []
  | v :: vs => shiftNd a b v :: shift b a vs

theorem own_shiftNd (a b : Nat) (c : Bool) (v : Nd) :
    own c (shiftNd a b v) = (own c v).map (· + if c then b else a) := by
  cases c
  · simp [own, shiftNd, shiftBr, shiftCh, map_flatMap, flatMap_map, List.map_map, Function.comp_def]
  · simp [own, shiftNd, shiftBr, shiftCh, map_flatMap, flatMap_map, Function.comp_def]

theorem owns_shift (a b : Nat) (c : Bool) (s : Stretch) :
    owns c (shift a b s) = (owns c s).map (· + if c then b else a) := by
  induction s generalizing a b c with
  | nil => simp [shift, owns]
  | cons v s ih =>
    simp only [shift, owns, own_shiftNd, ih, map_append]
    congr 1
    cases c <;> rfl

theorem bsums_shift (a b x : Nat) (r : Br) :
    bsums (x + a) (shiftBr a b r) = (bsums x r).map (· + (a + b)) := by
  simp only [bsums, shiftBr, flatMap_map, map_flatMap, map_cons]
  congr 1
  · omega
  · congr 1; funext c
    simp only [shiftCh, map_cons, map_map]
    congr 1
    · omega
    · apply map_congr_left; intro y _; simp; omega

theorem nsums_shiftNd (a b : Nat) (v : Nd) : nsums (shiftNd a b v) = (nsums v).map (· + (a + b)) := by
  simp only [nsums, shiftNd, flatMap_map, map_flatMap]
  congr 1; funext r
  exact bsums_shift a b v.x r

theorem sums_shift (a b : Nat) (s : Stretch) : sums (shift a b s) = (sums s).map (· + (a + b)) := by
  induction s generalizing a b with
  | nil => simp [shift, sums]
  | cons v s ih =>
    cases s with
    | nil => simp [shift, sums, nsums_shiftNd]
    | cons w s =>
      have := ih b a
      simp only [shift, sums, map_append, map_cons] at this ⊢
      rw [this, nsums_shiftNd, Nat.add_comm b a]
      simp only [shiftNd]
      congr 2; omega

theorem length_shift (a b : Nat) (s : Stretch) : (shift a b s).length = s.length := by
  induction s generalizing a b with
  | nil => rfl
  | cons v s ih => simp [shift, ih]

theorem getLast?_shift (a b : Nat) (s : Stretch) (v : Nd) (h : s.getLast? = some v) :
    (shift a b s).getLast? = some (if lastCol s then shiftNd b a v else shiftNd a b v) := by
  induction s generalizing a b with
  | nil => simp at h
  | cons u s ih =>
    cases s with
    | nil => simp at h; subst h; simp [shift, lastCol]
    | cons w s =>
      rw [getLast?_cons_cons] at h
      have := ih b a h
      simp only [shift] at this ⊢
      rw [getLast?_cons_cons, this]
      have : lastCol (u :: w :: s) = !lastCol (w :: s) := by
        simp only [lastCol, length_cons]
        rcases Nat.mod_two_eq_zero_or_one s.length with h | h <;> simp [Nat.add_mod, h]
      rw [this]; cases lastCol (w :: s) <;> rfl

theorem brShape_shift (a b : Nat) (r : Br) : brShape (shiftBr a b r) = brShape r := by
  simp [brShape, shiftBr, shiftCh, Function.comp_def]

theorem shape_shiftNd (a b : Nat) (v : Nd) : shape (shiftNd a b v) = shape v := by
  simp only [shape, shiftNd, map_map]
  apply map_congr_left; intro r _; exact brShape_shift a b r

theorem spells_shift (L : Letters) (a b : Nat) (s : Stretch) (w : List Nat) (h : Spells L s w) :
    Spells L (shift a b s) w := by
  induction s generalizing a b w with
  | nil => cases w <;> simp_all [shift, Spells]
  | cons v s ih =>
    cases w with
    | nil => simp [Spells] at h
    | cons l w =>
      obtain ⟨h1, h2⟩ := h
      exact ⟨by rw [shape_shiftNd]; exact h1, ih _ _ _ h2⟩

theorem spells_append (L : Letters) {s t : Stretch} {v w : List Nat} (h : Spells L s v) (h' : Spells L t w) :
    Spells L (s ++ t) (v ++ w) := by
  induction s generalizing v with
  | nil => cases v with
    | nil => simpa using h'
    | cons => simp [Spells] at h
  | cons x s ih =>
    cases v with
    | nil => simp [Spells] at h
    | cons l v => exact ⟨h.1, ih h.2⟩

theorem spells_length {L : Letters} {s : Stretch} {w : List Nat} (h : Spells L s w) : s.length = w.length := by
  induction s generalizing w with
  | nil => cases w <;> simp_all [Spells]
  | cons v s ih =>
    cases w with
    | nil => simp [Spells] at h
    | cons l w => simp [ih h.2]

/-- `0, …, m-1` followed by `0, …, n-1` moved up by `m`. -/
theorem range_append_map (m n : Nat) : range m ++ (range n).map (· + m) = range (m + n) := by
  rw [range_add]; congr 1; apply map_congr_left; intros; omega

/-! ## The ring join -/

theorem ring_join {L : Letters} {S B : Stretch} {v w : List Nat} {q q' : Nat}
    (hS : IsSum S) (hSw : Spells L S v) (hSq : Place S q)
    (hB : IsSum B) (hBw : Spells L B w) (hBp : headX B = q) (hBq : Place B q') :
    ∃ R, IsSum R ∧ Spells L R (v ++ w) ∧ Place R q' ∧ headX R = headX S := by
  obtain ⟨x, hx, hxq⟩ := hSq
  obtain ⟨y, hy, hyq⟩ := hBq
  let off : Bool → Nat := fun c => size c S
  let a := size (!lastCol S) S
  let b := size (lastCol S) S
  refine ⟨S ++ shift a b B, ?_, spells_append L hSw (spells_shift L _ _ _ _ hBw), ?_, ?_⟩
  rotate_left 2
  · cases S with
    | nil => exact absurd rfl hS.ne
    | cons => rfl
  all_goals
    have hodd : (S.length % 2 == 1) = !lastCol S := by
      simp only [lastCol]
      rcases Nat.mod_two_eq_zero_or_one S.length with h | h <;> simp [h]
    have howns : ∀ c, owns c (S ++ shift a b B) =
        owns c S ++ (owns (c ^^ !lastCol S) B).map (· + size c S) := by
      intro c
      rw [owns_append, owns_shift, hodd]
      congr 1
      apply map_congr_left; intro z _
      have : (if (c ^^ !lastCol S) then b else a) = size c S := by
        simp only [a, b]; cases c <;> cases lastCol S <;> rfl
      omega
    have hsize : ∀ c, size c (S ++ shift a b B) = size c S + size (c ^^ !lastCol S) B := by
      intro c; simp [size, howns]
  · have hS0 := hS.col0
    have hS1 := hS.col1
    have hcol : ∀ c, (owns c S).Perm (range (size c S)) := fun c => by cases c; exact hS0; exact hS1
    have hBcol : ∀ c, (owns c B).Perm (range (size c B)) := fun c => by cases c; exact hB.col0; exact hB.col1
    have hcolR : ∀ c, (owns c (S ++ shift a b B)).Perm (range (size c (S ++ shift a b B))) := by
      intro c
      rw [howns, hsize, ← range_append_map]
      exact (hcol c).append ((hBcol _).map _)
    have hne : S ++ shift a b B ≠ [] := by simp [hS.ne]
    refine ⟨hne, hcolR false, hcolR true, ?_⟩
    have hBne := hB.ne
    obtain ⟨z, B', rfl⟩ : ∃ z B', B = z :: B' := by
      cases B with
      | nil => exact absurd rfl hBne
      | cons z B' => exact ⟨z, B', rfl⟩
    have hhead : (shift a b (z :: B')).head? = some (shiftNd a b z) := rfl
    rw [sums_append S _ x (shiftNd a b z) hx hhead, sums_shift]
    have hI : size false S + size true S = a + b := by
      simp only [a, b]; cases lastCol S <;> simp [Nat.add_comm]
    have hI' : size false (S ++ shift a b (z :: B')) + size true (S ++ shift a b (z :: B'))
        = (a + b) + (size false (z :: B') + size true (z :: B')) := by
      rw [hsize, hsize, ← hI]; cases lastCol S <;> simp <;> omega
    have hxpos : 1 ≤ b := by simp only [b]; omega
    have hedge : x.x + (shiftNd a b z).x = a + b - 1 := by
      have : z.x = q := hBp
      simp only [shiftNd, this]; simp only [b] at *; omega
    have hBpos : 1 ≤ size false (z :: B') + size true (z :: B') := by
      have : 1 ≤ size false (z :: B') := by simp [size, owns, own]
      omega
    rw [hedge, hI']
    have hsplit : range (a + b + (size false (z :: B') + size true (z :: B')) - 1) =
        range (a + b - 1) ++ (a + b - 1) ::
          (range (size false (z :: B') + size true (z :: B') - 1)).map (· + (a + b)) := by
      have h1 : a + b + (size false (z :: B') + size true (z :: B')) - 1 =
          (a + b) + (size false (z :: B') + size true (z :: B') - 1) := by omega
      rw [h1, ← range_append_map]
      have h2 : range (a + b) = range (a + b - 1) ++ [a + b - 1] := by
        rw [← range_succ]; congr 1; omega
      rw [h2]; simp
    rw [hsplit]
    have hSe := hS.edges
    rw [hI] at hSe
    exact hSe.append (Perm.cons _ (hB.edges.map _))
  · have hBne := hB.ne
    have hlc : lastCol (S ++ shift a b B) = (lastCol B ^^ !lastCol S) := by
      simp only [lastCol, length_append, length_shift]
      rcases Nat.mod_two_eq_zero_or_one S.length with h | h <;>
      rcases Nat.mod_two_eq_zero_or_one B.length with h' | h' <;> simp [Nat.add_mod, h, h']
    refine ⟨if lastCol B then shiftNd b a y else shiftNd a b y, ?_, ?_⟩
    · rw [getLast?_append, getLast?_shift a b B y hy]; rfl
    · have key : (lastCol (S ++ shift a b B) ^^ !lastCol S) = lastCol B := by
        rw [hlc]; cases lastCol B <;> cases lastCol S <;> rfl
      rw [hsize, key]
      have hx' : (if lastCol B then shiftNd b a y else shiftNd a b y).x
          = y.x + size (lastCol (S ++ shift a b B)) S := by
        rw [hlc]
        simp only [a, b]
        cases lastCol B <;> cases lastCol S <;> rfl
      omega

end ThreeSteps
