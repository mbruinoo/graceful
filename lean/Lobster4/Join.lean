import Lobster4.Defs

/-!
# The two joins (note §4): ring join and shared-node join
-/

namespace Lobster4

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
def shiftNd (a b : Nat) (v : Nd) : Nd :=
  ⟨v.x + a, v.brs.map (fun r => ⟨r.x + b, r.ls.map (· + a)⟩)⟩

def shift (a b : Nat) : Stretch → Stretch
  | [] => []
  | v :: vs => shiftNd a b v :: shift b a vs

theorem own_shiftNd (a b : Nat) (c : Bool) (v : Nd) :
    own c (shiftNd a b v) = (own c v).map (· + if c then b else a) := by
  cases c
  · simp [own, shiftNd, map_flatMap, flatMap_map]
  · simp [own, shiftNd, Function.comp_def]

theorem owns_shift (a b : Nat) (c : Bool) (s : Stretch) :
    owns c (shift a b s) = (owns c s).map (· + if c then b else a) := by
  induction s generalizing a b c with
  | nil => simp [shift, owns]
  | cons v s ih =>
    simp only [shift, owns, own_shiftNd, ih, map_append]
    congr 1
    cases c <;> rfl

theorem nsums_shiftNd (a b : Nat) (v : Nd) : nsums (shiftNd a b v) = (nsums v).map (· + (a + b)) := by
  simp only [nsums, shiftNd, flatMap_map, map_flatMap]
  congr 1; funext r
  simp only [map_cons, map_map]
  congr 1
  · omega
  · apply map_congr_left; intro y _; simp; omega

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

theorem shape_shiftNd (a b : Nat) (v : Nd) : shape (shiftNd a b v) = shape v := by
  simp [shape, shiftNd, Function.comp_def]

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

/-! ## The shared-node join -/

theorem shared_join {L : Letters} {S B : Stretch} {v w : List Nat} {m1 m2 m q' : Nat}
    (hS : IsSum S) (hSw : Spells L S (v ++ [m1])) (hSq : Place S 0)
    (hB : IsSum B) (hBw : Spells L B (m2 :: w)) (hBp : headX B = 0) (hBq : Place B q')
    (hm : (letter L m1 ++ letter L m2).Perm (letter L m)) :
    ∃ R, IsSum R ∧ Spells L R (v ++ m :: w) ∧ Place R q' ∧ headX R = headX S := by
  obtain ⟨x, hx, hxq⟩ := hSq
  obtain ⟨y, hy, hyq⟩ := hBq
  obtain ⟨S0, rfl⟩ : ∃ S0, S = S0 ++ [x] := by
    exact getLast?_eq_some_iff.1 hx
  obtain ⟨f, B', rfl⟩ : ∃ f B', B = f :: B' := by
    cases B with
    | nil => exact absurd rfl hB.ne
    | cons z B' => exact ⟨z, B', rfl⟩
  have hf0 : f.x = 0 := hBp
  -- the colour of the shared node
  let E := lastCol (S0 ++ [x])
  have hE : E = (S0.length % 2 == 1) := by
    simp only [E, lastCol, length_append, length_singleton]
    rcases Nat.mod_two_eq_zero_or_one S0.length with h | h <;> simp [Nat.add_mod, h]
  let a := size E (S0 ++ [x]) - 1
  let b := size (!E) (S0 ++ [x])
  have hxa : x.x = a := by simp only [a, E] at *; omega
  have ha1 : a + 1 = size E (S0 ++ [x]) := by simp only [a, E] at *; omega
  -- the merged node
  let g : Nd := ⟨x.x, x.brs ++ (shiftNd a b f).brs⟩
  let R := S0 ++ g :: shift b a B'
  have hgf : g.x = (shiftNd a b f).x := by simp [g, shiftNd, hf0, hxa]
  -- own numbers
  have hown : ∀ c, (own c g).Perm (own c x ++ (own c (shiftNd a b f)).drop (if c then 0 else 1)) := by
    intro c
    cases c
    · simp [own, g, flatMap_append, shiftNd]
    · simp [own, g]
  have htail : ∀ c, (owns c (shift a b (f :: B'))).drop (if c then 0 else 1) =
      (own c (shiftNd a b f)).drop (if c then 0 else 1) ++ owns (!c) (shift b a B') := by
    intro c
    cases c
    · simp [shift, owns, own]
    · simp [shift, owns]
  have howns : ∀ c, (owns c R).Perm (owns c (S0 ++ [x]) ++
      (owns (c ^^ E) (shift a b (f :: B'))).drop (if (c ^^ E) then 0 else 1)) := by
    intro c
    simp only [R]
    rw [owns_append, owns_append, htail, ← hE]
    simp only [owns, append_nil, append_assoc]
    refine Perm.append_left _ ?_
    refine ((hown (c ^^ E)).append_right _).trans ?_
    rw [append_assoc]
  -- the block: sizes and the kept numbers
  have hBcol : ∀ c, (owns c (f :: B')).Perm (range (size c (f :: B'))) := fun c => by
    cases c; exact hB.col0; exact hB.col1
  have hScol : ∀ c, (owns c (S0 ++ [x])).Perm (range (size c (S0 ++ [x]))) := fun c => by
    cases c; exact hS.col0; exact hS.col1
  have hBpos : 1 ≤ size false (f :: B') := by simp [size, owns, own]
  have hdrop : ∀ c, ((owns (c ^^ E) (shift a b (f :: B'))).drop (if (c ^^ E) then 0 else 1)).Perm
      ((range (size (c ^^ E) (f :: B') - (if (c ^^ E) then 0 else 1))).map (· + size c (S0 ++ [x]))) := by
    intro c
    rw [owns_shift]
    have hoff : (if (c ^^ E) then b else a) = size c (S0 ++ [x]) - (if (c ^^ E) then 0 else 1) := by
      have : (c ^^ E) = false ↔ c = E := by cases c <;> cases E <;> simp
      cases h : (c ^^ E)
      · rw [this.1 h]; simp [a]
      · have : c = !E := by revert h; cases c <;> cases E <;> simp
        rw [this]; simp [b]
    rw [hoff]
    cases h : (c ^^ E)
    · have hc : c = E := by revert h; cases c <;> cases E <;> simp
      subst hc
      simp only [Bool.false_eq_true, if_false]
      -- the first colour of the block: its first entry is the shared node, number `0`
      have h0 : owns false (f :: B') = 0 :: (owns false (f :: B')).tail := by
        simp [owns, own, hf0]
      have hsplit : range (size false (f :: B')) = 0 :: (range (size false (f :: B') - 1)).map (· + 1) := by
        obtain ⟨n, hn⟩ : ∃ n, size false (f :: B') = n + 1 := ⟨size false (f :: B') - 1, by omega⟩
        rw [hn, range_succ_eq_map]; rfl
      have htl : ((owns false (f :: B')).tail).Perm ((range (size false (f :: B') - 1)).map (· + 1)) := by
        have := hBcol false
        rw [h0, hsplit] at this
        exact (Perm.cons_inv this)
      have := (htl.map (· + (size E (S0 ++ [x]) - 1)))
      rw [map_map] at this
      rw [← map_drop, drop_one]
      refine this.trans (Perm.of_eq ?_)
      apply map_congr_left; intro z _; simp only [Function.comp_apply]; omega
    · simp only [if_true, drop_zero, Nat.sub_zero]
      exact (hBcol true).map _
  have hcolR : ∀ c, (owns c R).Perm (range (size c (S0 ++ [x]) +
      (size (c ^^ E) (f :: B') - (if (c ^^ E) then 0 else 1)))) := by
    intro c
    refine (howns c).trans ?_
    rw [← range_append_map]
    exact (hScol c).append (hdrop c)
  have hsize : ∀ c, size c R = size c (S0 ++ [x]) + (size (c ^^ E) (f :: B') - (if (c ^^ E) then 0 else 1)) := by
    intro c; rw [size, (hcolR c).length_eq, length_range]
  have hI : size false (S0 ++ [x]) + size true (S0 ++ [x]) = a + b + 1 := by
    simp only [a, b] at *; cases hEv : E <;> rw [hEv] at ha1 <;> simp <;> omega
  -- edge sums
  have hsums : (sums R).Perm (sums (S0 ++ [x]) ++ sums (shift a b (f :: B'))) := by
    have key : ∀ (T : Stretch), (sums (g :: T)).Perm (nsums x ++ sums (shiftNd a b f :: T)) := by
      intro T
      have hg : nsums g = nsums x ++ nsums (shiftNd a b f) := by
        have : g.x = (shiftNd a b f).x := hgf
        simp only [nsums, g] at this ⊢
        rw [flatMap_append]
        simp only [this]
      cases T with
      | nil => simp [sums, hg]
      | cons t T => simp only [sums, hg, append_assoc, hgf]; exact Perm.refl _
    have : shift a b (f :: B') = shiftNd a b f :: shift b a B' := rfl
    rw [this]
    simp only [R]
    cases h0 : S0.getLast? with
    | none =>
      rw [getLast?_eq_none_iff] at h0; subst h0
      simpa [sums] using key (shift b a B')
    | some z =>
      rw [sums_append S0 (g :: shift b a B') z g h0 rfl, sums_append S0 [x] z x h0 rfl]
      have hgx : g.x = x.x := rfl
      simp only [sums, hgx, append_assoc, cons_append]
      exact Perm.append_left _ (Perm.cons _ (key _))
  refine ⟨R, ⟨by simp [R], ?_, ?_, ?_⟩, ?_, ?_, ?_⟩
  · rw [hsize]; exact hcolR false
  · rw [hsize]; exact hcolR true
  · have hsz : size false R + size true R
        = (a + b) + (size false (f :: B') + size true (f :: B') - 1) + 1 := by
      rw [hsize, hsize]
      cases hEv : E <;> rw [hEv] at ha1 <;> simp [a, b, hEv] <;> omega
    rw [hsz, Nat.add_sub_cancel, ← range_append_map]
    refine hsums.trans ?_
    rw [sums_shift]
    have hSe := hS.edges
    rw [hI, Nat.add_sub_cancel] at hSe
    exact hSe.append (hB.edges.map _)
  · -- the word
    have hlen : S0.length = v.length := by
      have := spells_length hSw; simpa using this
    have split : ∀ (S0 : Stretch) (v : List Nat), S0.length = v.length → Spells L (S0 ++ [x]) (v ++ [m1]) →
        Spells L S0 v ∧ (shape x).Perm (letter L m1) := by
      intro S0
      induction S0 with
      | nil =>
        intro v hl h; cases v with
        | nil => exact ⟨trivial, h.1⟩
        | cons => simp at hl
      | cons u S0 ih =>
        intro v hl h; cases v with
        | nil => simp at hl
        | cons l v =>
          obtain ⟨h1, h2⟩ := h
          obtain ⟨i1, i2⟩ := ih v (by simpa using hl) h2
          exact ⟨⟨h1, i1⟩, i2⟩
    obtain ⟨h1, h2⟩ := split S0 v hlen hSw
    refine spells_append L h1 ⟨?_, spells_shift L _ _ _ _ hBw.2⟩
    have : shape g = shape x ++ shape f := by
      simp [shape, g, shiftNd, Function.comp_def]
    rw [this]
    exact (h2.append hBw.1).trans hm
  · -- the place
    have hlc : lastCol R = (lastCol (f :: B') ^^ E) := by
      rw [hE]
      simp only [R, lastCol, length_append, length_cons, length_shift]
      rcases Nat.mod_two_eq_zero_or_one S0.length with h | h <;>
      rcases Nat.mod_two_eq_zero_or_one B'.length with h' | h' <;> simp [Nat.add_mod, h, h']
    have key : (lastCol R ^^ E) = lastCol (f :: B') := by
      rw [hlc]; cases lastCol (f :: B') <;> cases E <;> rfl
    by_cases hne : B' = []
    · subst hne -- the block is the shared node alone
      have hy' : y = f := by simpa using hy.symm
      have hb : lastCol (f :: ([] : Stretch)) = false := rfl
      refine ⟨g, by simp [R, shift], ?_⟩
      rw [hsize, key, hb]
      have hcol : lastCol R = E := by rw [hlc, hb]; simp
      rw [hcol]
      rw [hb] at hyq
      have : g.x = a := hxa
      simp only [this, Bool.false_eq_true, if_false]
      rw [hy', hf0] at hyq
      omega
    · obtain ⟨u, B'', rfl⟩ : ∃ u B'', B' = u :: B'' := by
        cases B' with
        | nil => exact absurd rfl hne
        | cons u B'' => exact ⟨u, B'', rfl⟩
      rw [getLast?_cons_cons] at hy
      have hlast := getLast?_shift b a (u :: B'') y hy
      refine ⟨if lastCol (u :: B'') then shiftNd a b y else shiftNd b a y, ?_, ?_⟩
      · simp only [R]
        rw [getLast?_append]
        simp only [shift] at hlast ⊢
        rw [getLast?_cons_cons, hlast]; rfl
      · have hfl : lastCol (f :: u :: B'') = !lastCol (u :: B'') := by
          simp only [lastCol, length_cons]
          rcases Nat.mod_two_eq_zero_or_one B''.length with h | h <;> simp [Nat.add_mod, h]
        rw [hsize, key]
        have hx' : (if lastCol (u :: B'') then shiftNd a b y else shiftNd b a y).x
            = y.x + (size (lastCol R) (S0 ++ [x]) - (if lastCol (f :: u :: B'') then 0 else 1)) := by
          rw [hlc, hfl]
          cases hl : lastCol (u :: B'') <;> cases hEv : E <;> simp [shiftNd, a, b, hEv]
        have hle : (if lastCol (f :: u :: B'') then 0 else 1) ≤ size (lastCol (f :: u :: B'')) (f :: u :: B'') := by
          cases h : lastCol (f :: u :: B'')
          · exact hBpos
          · exact Nat.zero_le _
        have hle' : (if lastCol (f :: u :: B'') then 0 else 1) ≤ size (lastCol R) (S0 ++ [x]) := by
          cases h : lastCol (f :: u :: B'')
          · have hc : lastCol R = E := by rw [hlc, h]; simp
            rw [hc]; simp only [Bool.false_eq_true, if_false]; omega
          · exact Nat.zero_le _
        rw [hx']
        omega
  · cases S0 with
    | nil => rfl
    | cons => rfl

end Lobster4
