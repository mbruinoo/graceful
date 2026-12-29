import ThreeSteps.Walk

/-!
# Exhaustive search for a labelling (Machine Lemma B (iv))

`search` tries every own number node by node; `no_hasSum` says that if it returns `false` for the word, the tree
has no sum labelling at all (in any order of the branches).
-/

namespace ThreeSteps

open List

/-- `0`: spine node, `1`: branch node, `2`: child, `3`: leaf. -/
abbrev Item := Nat × Nat

def itemsCh (c : Ch) : List Item := (2, c.x) :: c.ls.map fun y => (3, y)

def itemsBr (r : Br) : List Item := (1, r.x) :: r.ls.flatMap itemsCh

def itemsNd (v : Nd) : List Item := (0, v.x) :: v.brs.flatMap itemsBr

def items (s : Stretch) : List Item := s.flatMap itemsNd

def kindsOfBr (b : List Nat) : List Nat := 1 :: b.flatMap fun k => 2 :: replicate k 3

def kindsOfLetter (L : Letters) (l : Nat) : List Nat := 0 :: (letter L l).flatMap kindsOfBr

/-- What is used so far: colour and number of the current spine node, number of the current branch node, the own
numbers used in each colour, the sums used. -/
structure Used where
  col : Bool
  first : Bool
  sp : Nat
  br : Nat
  ch : Nat
  u0 : List Nat
  u1 : List Nat
  sm : List Nat

def Used.init : Used := ⟨true, true, 0, 0, 0, [], [], []⟩

def Used.put (c : Bool) (x : Nat) (st : Used) : Used :=
  if c then { st with u1 := x :: st.u1 } else { st with u0 := x :: st.u0 }

def after (st : Used) : Item → Used
  | (0, x) =>
    let c := !st.col
    let st' := st.put c x
    { st' with col := c, first := false, sp := x, sm := if st.first then st.sm else (st.sp + x) :: st.sm }
  | (1, x) => { st.put (!st.col) x with br := x, sm := (st.sp + x) :: st.sm }
  | (2, x) => { st.put st.col x with ch := x, sm := (st.br + x) :: st.sm }
  | (_, x) => { st.put (!st.col) x with sm := (st.ch + x) :: st.sm }

def Used.ok (st : Used) : Bool := decide (st.u0.Nodup) && decide (st.u1.Nodup) && decide (st.sm.Nodup)

/-- The colour the next item of this type gets. -/
def colOf (st : Used) : Nat → Bool
  | 0 => !st.col
  | 1 => !st.col
  | 2 => st.col
  | _ => !st.col

def search (b0 b1 : Nat) : List Nat → Used → Bool
  | [], _ => true
  | t :: ts, st =>
    (range (if colOf st t then b1 else b0)).any fun x =>
      (after st (t, x)).ok && search b0 b1 ts (after st (t, x))

/-! ### The search misses nothing -/

theorem after_suffix (st : Used) (i : Item) :
    st.u0 <:+ (after st i).u0 ∧ st.u1 <:+ (after st i).u1 ∧ st.sm <:+ (after st i).sm := by
  obtain ⟨t, x⟩ := i
  have put : ∀ c, st.u0 <:+ (st.put c x).u0 ∧ st.u1 <:+ (st.put c x).u1 ∧ (st.put c x).sm = st.sm := by
    intro c; cases c <;> simp [Used.put, suffix_cons]
  match t with
  | 0 =>
    refine ⟨(put _).1, (put _).2.1, ?_⟩
    simp only [after]; split
    · exact suffix_refl _
    · exact suffix_cons _ _
  | 1 => exact ⟨(put _).1, (put _).2.1, suffix_cons _ _⟩
  | 2 => exact ⟨(put _).1, (put _).2.1, suffix_cons _ _⟩
  | n + 3 => exact ⟨(put _).1, (put _).2.1, suffix_cons _ _⟩

theorem fold_suffix (is : List Item) (st : Used) :
    st.u0 <:+ (is.foldl after st).u0 ∧ st.u1 <:+ (is.foldl after st).u1 ∧ st.sm <:+ (is.foldl after st).sm := by
  induction is generalizing st with
  | nil => exact ⟨suffix_refl _, suffix_refl _, suffix_refl _⟩
  | cons i is ih =>
    have h1 := after_suffix st i
    have h2 := ih (after st i)
    exact ⟨h1.1.trans h2.1, h1.2.1.trans h2.2.1, h1.2.2.trans h2.2.2⟩

theorem search_complete (b0 b1 : Nat) (is : List Item) (st : Used) (hok : (is.foldl after st).ok = true)
    (hx : ∀ x ∈ (is.foldl after st).u0, x < b0) (hy : ∀ x ∈ (is.foldl after st).u1, x < b1) :
    search b0 b1 (is.map (·.1)) st = true := by
  induction is generalizing st with
  | nil => rfl
  | cons i is ih =>
    obtain ⟨t, x⟩ := i
    simp only [foldl_cons] at hok hx hy
    have hs := fold_suffix is (after st (t, x))
    have hok' : (after st (t, x)).ok = true := by
      simp only [Used.ok, Bool.and_eq_true, decide_eq_true_eq] at hok ⊢
      exact ⟨⟨hok.1.1.sublist hs.1.sublist, hok.1.2.sublist hs.2.1.sublist⟩, hok.2.sublist hs.2.2.sublist⟩
    have hput : x ∈ (if colOf st t then (after st (t, x)).u1 else (after st (t, x)).u0) := by
      have put : ∀ c : Bool, x ∈ (if c then (st.put c x).u1 else (st.put c x).u0) := by
        intro c; cases c <;> simp [Used.put]
      match t with
      | 0 => exact put _
      | 1 => exact put _
      | 2 => exact put _
      | n + 3 => exact put _
    simp only [map_cons, search, any_eq_true, mem_range, Bool.and_eq_true]
    refine ⟨x, ?_, hok', ih _ hok hx hy⟩
    cases h : colOf st t
    · simp only [h, Bool.false_eq_true, if_false] at hput ⊢
      exact hx x (hs.1.subset hput)
    · simp only [h, if_true] at hput ⊢
      exact hy x (hs.2.1.subset hput)

/-! ### Items against `owns` and `sums` -/

def Used.get (c : Bool) (st : Used) : List Nat := if c then st.u1 else st.u0

theorem get_put (c d : Bool) (x : Nat) (st : Used) :
    (st.put d x).get c = if c = d then x :: st.get c else st.get c := by
  cases c <;> cases d <;> simp [Used.put, Used.get]

/-- The leaves of one child. -/
theorem fold_leaves (ls : List Nat) (st : Used) :
    let e := (ls.map fun y => (3, y)).foldl after st
    e.col = st.col ∧ e.first = st.first ∧ e.sp = st.sp ∧ e.br = st.br ∧ e.ch = st.ch ∧
    (e.get (!st.col)).Perm (ls ++ st.get (!st.col)) ∧ e.get st.col = st.get st.col ∧
    e.sm.Perm (ls.map (st.ch + ·) ++ st.sm) := by
  induction ls generalizing st with
  | nil => simp
  | cons y ls ih =>
    simp only [map_cons, foldl_cons]
    have hc : (after st (3, y)).col = st.col := by simp [after, Used.put]; split <;> rfl
    have hf : (after st (3, y)).first = st.first := by simp [after, Used.put]; split <;> rfl
    have hp : (after st (3, y)).sp = st.sp := by simp [after, Used.put]; split <;> rfl
    have hb : (after st (3, y)).br = st.br := by simp [after, Used.put]; split <;> rfl
    have hh : (after st (3, y)).ch = st.ch := by simp [after, Used.put]; split <;> rfl
    have hg : ∀ c, (after st (3, y)).get c = (st.put (!st.col) y).get c := fun c => by
      cases c <;> rfl
    have hsm : (after st (3, y)).sm = (st.ch + y) :: st.sm := rfl
    have := ih (after st (3, y))
    simp only at this
    rw [hc, hf, hp, hb, hh, hg, hg, hsm] at this
    obtain ⟨a, b, c, d, d', e, f, g⟩ := this
    refine ⟨a, b, c, d, d', ?_, ?_, ?_⟩
    · rw [get_put, if_pos rfl] at e
      exact e.trans perm_middle
    · rw [get_put, if_neg (by cases st.col <;> simp)] at f
      exact f
    · exact g.trans perm_middle

/-- The children of one branch node. -/
theorem fold_chs (chs : List Ch) (st : Used) :
    let e := (chs.flatMap itemsCh).foldl after st
    e.col = st.col ∧ e.first = st.first ∧ e.sp = st.sp ∧ e.br = st.br ∧
    (e.get st.col).Perm (chs.map (·.x) ++ st.get st.col) ∧
    (e.get (!st.col)).Perm (chs.flatMap (·.ls) ++ st.get (!st.col)) ∧
    e.sm.Perm (chs.flatMap (fun c => (st.br + c.x) :: c.ls.map (c.x + ·)) ++ st.sm) := by
  induction chs generalizing st with
  | nil => simp
  | cons r chs ih =>
    have e1 : (flatMap itemsCh (r :: chs)) = (2, r.x) :: (r.ls.map fun y => (3, y)) ++ flatMap itemsCh chs := by
      simp [itemsCh]
    simp only [e1, cons_append, foldl_cons, foldl_append]
    have hc : (after st (2, r.x)).col = st.col := by simp [after, Used.put]; split <;> rfl
    have hf : (after st (2, r.x)).first = st.first := by simp [after, Used.put]; split <;> rfl
    have hp : (after st (2, r.x)).sp = st.sp := by simp [after, Used.put]; split <;> rfl
    have hb : (after st (2, r.x)).br = st.br := by simp [after, Used.put]; split <;> rfl
    have hh : (after st (2, r.x)).ch = r.x := rfl
    have hg : ∀ c, (after st (2, r.x)).get c = (st.put st.col r.x).get c := fun c => by
      cases c <;> rfl
    have hsm : (after st (2, r.x)).sm = (st.br + r.x) :: st.sm := rfl
    have hl := fold_leaves r.ls (after st (2, r.x))
    simp only at hl
    rw [hc, hf, hp, hb, hh, hg, hg, hsm, get_put, get_put, if_neg (show (!st.col) ≠ st.col by cases st.col <;> simp),
      if_pos rfl] at hl
    obtain ⟨a, b, c, d, _, e, f, g⟩ := hl
    have := ih ((r.ls.map fun y => (3, y)).foldl after (after st (2, r.x)))
    simp only at this
    rw [a, b, c, d] at this
    obtain ⟨a', b', c', dd, d', e', g'⟩ := this
    refine ⟨a', b', c', dd, ?_, ?_, ?_⟩
    · rw [f] at d'
      exact d'.trans (by simp only [map_cons, cons_append]; exact perm_middle)
    · refine e'.trans ((Perm.append_left _ e).trans ?_)
      simp only [flatMap_cons, append_assoc]
      exact perm_append_comm_assoc _ _ _
    · refine g'.trans ((Perm.append_left _ g).trans ?_)
      simp only [flatMap_cons, cons_append, append_assoc]
      exact (Perm.append_left _ perm_middle).trans (perm_middle.trans (Perm.cons _ (perm_append_comm_assoc _ _ _)))

/-- The branches of one spine node. -/
theorem fold_brs (brs : List Br) (st : Used) :
    let e := (brs.flatMap itemsBr).foldl after st
    e.col = st.col ∧ e.first = st.first ∧ e.sp = st.sp ∧
    (e.get (!st.col)).Perm (brs.flatMap (fun r => r.x :: r.ls.flatMap (·.ls)) ++ st.get (!st.col)) ∧
    (e.get st.col).Perm (brs.flatMap (fun r => r.ls.map (·.x)) ++ st.get st.col) ∧
    e.sm.Perm (brs.flatMap (bsums st.sp) ++ st.sm) := by
  induction brs generalizing st with
  | nil => simp
  | cons r brs ih =>
    have e1 : (flatMap itemsBr (r :: brs)) = (1, r.x) :: (r.ls.flatMap itemsCh) ++ flatMap itemsBr brs := by
      simp [itemsBr]
    simp only [e1, cons_append, foldl_cons, foldl_append]
    have hc : (after st (1, r.x)).col = st.col := by simp [after, Used.put]; split <;> rfl
    have hf : (after st (1, r.x)).first = st.first := by simp [after, Used.put]; split <;> rfl
    have hp : (after st (1, r.x)).sp = st.sp := by simp [after, Used.put]; split <;> rfl
    have hb : (after st (1, r.x)).br = r.x := rfl
    have hg : ∀ c, (after st (1, r.x)).get c = (st.put (!st.col) r.x).get c := fun c => by
      cases c <;> rfl
    have hsm : (after st (1, r.x)).sm = (st.sp + r.x) :: st.sm := rfl
    have hl := fold_chs r.ls (after st (1, r.x))
    simp only at hl
    rw [hc, hf, hp, hb, hg, hg, hsm, get_put, get_put, if_neg (show st.col ≠ !st.col by cases st.col <;> simp),
      if_pos rfl] at hl
    obtain ⟨a, b, c, _, e, f, g⟩ := hl
    have := ih ((r.ls.flatMap itemsCh).foldl after (after st (1, r.x)))
    simp only at this
    rw [a, b, c] at this
    obtain ⟨a', b', c', d', e', g'⟩ := this
    refine ⟨a', b', c', ?_, ?_, ?_⟩
    · refine d'.trans ((Perm.append_left _ f).trans ?_)
      simp only [flatMap_cons, append_assoc, cons_append]
      exact (Perm.append_left _ perm_middle).trans (perm_middle.trans (Perm.cons _ (perm_append_comm_assoc _ _ _)))
    · refine e'.trans ((Perm.append_left _ e).trans ?_)
      simp only [flatMap_cons, append_assoc]
      exact perm_append_comm_assoc _ _ _
    · refine g'.trans ((Perm.append_left _ g).trans ?_)
      simp only [flatMap_cons, bsums, cons_append, append_assoc]
      exact (Perm.append_left _ perm_middle).trans (perm_middle.trans (Perm.cons _ (perm_append_comm_assoc _ _ _)))

theorem fold_nd (v : Nd) (st : Used) :
    let e := (itemsNd v).foldl after st
    e.col = (!st.col) ∧ e.first = false ∧ e.sp = v.x ∧
    (e.get (!st.col)).Perm (own false v ++ st.get (!st.col)) ∧
    (e.get st.col).Perm (own true v ++ st.get st.col) ∧
    e.sm.Perm (nsums v ++ (if st.first then st.sm else (st.sp + v.x) :: st.sm)) := by
  simp only [itemsNd, foldl_cons]
  have hc : (after st (0, v.x)).col = !st.col := rfl
  have hf : (after st (0, v.x)).first = false := rfl
  have hp : (after st (0, v.x)).sp = v.x := rfl
  have hg : ∀ c, (after st (0, v.x)).get c = (st.put (!st.col) v.x).get c := fun c => by
    cases c <;> rfl
  have hsm : (after st (0, v.x)).sm = if st.first then st.sm else (st.sp + v.x) :: st.sm := rfl
  have := fold_brs v.brs (after st (0, v.x))
  simp only at this
  rw [hc, hf, hp, hsm, Bool.not_not, hg, hg, get_put, get_put,
    if_neg (show st.col ≠ !st.col by cases st.col <;> simp), if_pos rfl] at this
  obtain ⟨a, b, c, d, e, g⟩ := this
  refine ⟨a, b, c, ?_, ?_, g⟩
  · refine e.trans ?_
    simp only [own, Bool.false_eq_true, if_false, cons_append]
    exact perm_middle
  · simpa [own] using d

theorem fold_items (s : Stretch) (st : Used) :
    let e := (items s).foldl after st
    (e.get (!st.col)).Perm (owns false s ++ st.get (!st.col)) ∧
    (e.get st.col).Perm (owns true s ++ st.get st.col) ∧
    e.sm.Perm (sums s ++
      (match s with | [] => st.sm | v :: _ => if st.first then st.sm else (st.sp + v.x) :: st.sm)) := by
  induction s generalizing st with
  | nil => simp [items, owns, sums]
  | cons v s ih =>
    have : items (v :: s) = itemsNd v ++ items s := by simp [items]
    simp only [this, foldl_append]
    obtain ⟨a, b, c, d, e, g⟩ := fold_nd v st
    have := ih ((itemsNd v).foldl after st)
    simp only at this
    rw [a, b, c, Bool.not_not] at this
    obtain ⟨i1, i2, i3⟩ := this
    refine ⟨?_, ?_, ?_⟩
    · refine i2.trans ((Perm.append_left _ d).trans ?_)
      simp only [owns, Bool.not_false, append_assoc]
      exact perm_append_comm_assoc _ _ _
    · refine i1.trans ((Perm.append_left _ e).trans ?_)
      simp only [owns, Bool.not_true, append_assoc]
      exact perm_append_comm_assoc _ _ _
    · refine i3.trans ?_
      cases s with
      | nil => simpa [sums] using g
      | cons w s =>
        simp only [sums, Bool.false_eq_true, if_false, append_assoc, cons_append]
        refine (Perm.append_left _ (Perm.cons _ g)).trans ?_
        refine Perm.trans ?_ (perm_middle.symm.trans (Perm.refl _))
        refine perm_middle.trans (Perm.cons _ ?_)
        exact perm_append_comm_assoc _ _ _

/-! ### The order of the branches does not matter -/

theorem exists_perm_map {α β : Type} [DecidableEq α] (f : α → β) (ys : List β) :
    ∀ xs : List α, (xs.map f).Perm ys → ∃ xs' : List α, xs'.Perm xs ∧ xs'.map f = ys := by
  induction ys with
  | nil =>
    intro xs h
    have : xs = [] := by simpa using h.eq_nil
    exact ⟨[], by simp [this], rfl⟩
  | cons y ys ih =>
    intro xs h
    have hy : y ∈ xs.map f := h.mem_iff.2 mem_cons_self
    obtain ⟨x, hx, hfx⟩ := mem_map.1 hy
    have h1 := perm_cons_erase hx
    have h2 : (f x :: (xs.erase x).map f).Perm (y :: ys) := (h1.map f).symm.trans h
    rw [hfx] at h2
    obtain ⟨xs', p, e⟩ := ih _ (Perm.cons_inv h2)
    exact ⟨x :: xs', (p.cons x).trans h1.symm, by simp [hfx, e]⟩

instance : DecidableEq Ch := fun a b =>
  if h : a.x = b.x ∧ a.ls = b.ls then isTrue (by cases a; cases b; simp_all)
  else isFalse (fun e => h (e ▸ ⟨rfl, rfl⟩))

instance : DecidableEq Br := fun a b =>
  if h : a.x = b.x ∧ a.ls = b.ls then isTrue (by cases a; cases b; simp_all)
  else isFalse (fun e => h (e ▸ ⟨rfl, rfl⟩))

theorem brShape_perm (r : Br) : (r.ls.map (·.ls.length)).Perm (brShape r) := (mergeSort_perm _ _).symm

/-- The children of a branch, put in the order of its shape. -/
theorem normalise_br (r : Br) : ∃ r' : Br, r'.x = r.x ∧ r'.ls.Perm r.ls ∧ r'.ls.map (·.ls.length) = brShape r := by
  obtain ⟨ls', p, e⟩ := exists_perm_map (fun c : Ch => c.ls.length) (brShape r) r.ls (brShape_perm r)
  exact ⟨⟨r.x, ls'⟩, rfl, p, e⟩

theorem normalise_brs (brs : List Br) :
    ∃ brs' : List Br, brs'.map (·.ls.map (·.ls.length)) = brs.map brShape ∧
      (brs'.map (·.x)) = brs.map (·.x) ∧ ∀ x : Nat,
      (brs'.flatMap (fun r => r.x :: r.ls.flatMap (·.ls))).Perm (brs.flatMap (fun r => r.x :: r.ls.flatMap (·.ls))) ∧
      (brs'.flatMap (fun r => r.ls.map (·.x))).Perm (brs.flatMap (fun r => r.ls.map (·.x))) ∧
      (brs'.flatMap (bsums x)).Perm (brs.flatMap (bsums x)) := by
  induction brs with
  | nil => exact ⟨[], rfl, rfl, fun _ => by simp⟩
  | cons r brs ih =>
    obtain ⟨r', hx, p, e⟩ := normalise_br r
    obtain ⟨brs', e', ex, h⟩ := ih
    refine ⟨r' :: brs', by simp [e, e'], by simp [hx, ex], fun x => ?_⟩
    obtain ⟨h1, h2, h3⟩ := h x
    simp only [flatMap_cons, bsums, hx]
    exact ⟨(Perm.cons _ (p.flatMap_right _)).append h1, (p.map _).append h2,
      (Perm.cons _ (p.flatMap_right _)).append h3⟩

theorem normalise (L : Letters) (s : Stretch) (w : List Nat) (h : Spells L s w) :
    ∃ s' : Stretch, (∀ c, (owns c s').Perm (owns c s)) ∧ (sums s').Perm (sums s) ∧ headX s' = headX s ∧
      s'.length = s.length ∧ (items s').map (·.1) = w.flatMap (kindsOfLetter L) := by
  induction s generalizing w with
  | nil =>
    cases w with
    | nil => exact ⟨[], by simp, Perm.refl _, rfl, rfl, rfl⟩
    | cons => simp [Spells] at h
  | cons v s ih =>
    cases w with
    | nil => simp [Spells] at h
    | cons l w =>
      obtain ⟨hv, hs⟩ := h
      obtain ⟨s', o, sm, hx, hl, hk⟩ := ih w hs
      obtain ⟨brsS, e1, -, hS⟩ := normalise_brs v.brs
      have hv' : (brsS.map (·.ls.map (·.ls.length))).Perm (letter L l) := by rw [e1]; exact hv
      obtain ⟨brs', p, e⟩ := exists_perm_map (fun r : Br => r.ls.map (·.ls.length)) (letter L l) brsS hv'
      refine ⟨⟨v.x, brs'⟩ :: s', ?_, ?_, rfl, by simp [hl], ?_⟩
      · intro c
        simp only [owns]
        refine Perm.append ?_ (o _)
        cases c
        · simp only [own, Bool.false_eq_true, if_false]
          exact Perm.cons _ ((p.flatMap_right _).trans (hS 0).2.1)
        · simp only [own, if_true]
          exact (p.flatMap_right _).trans (hS 0).1
      · have hn : (nsums ⟨v.x, brs'⟩).Perm (nsums v) := (p.flatMap_right _).trans (hS v.x).2.2
        cases s with
        | nil =>
          have : s' = [] := by simpa using hl
          subst this; simpa [sums] using hn
        | cons u s =>
          cases s' with
          | nil => simp at hl
          | cons u' s' =>
            have hu : u'.x = u.x := by simpa [headX] using hx
            simp only [sums, hu]
            exact hn.append (Perm.cons _ sm)
      · have : items (⟨v.x, brs'⟩ :: s') = itemsNd ⟨v.x, brs'⟩ ++ items s' := by simp [items]
        rw [this, map_append, hk, flatMap_cons]
        congr 1
        simp only [itemsNd, kindsOfLetter, map_cons, map_flatMap, ← e, flatMap_map]
        congr 1
        congr 1; funext r
        have leaves : ∀ c : Ch, (itemsCh c).map (·.1) = 2 :: replicate c.ls.length 3 := by
          intro c
          simp only [itemsCh, map_cons, map_map]
          congr 1; show map (fun _ => 3) c.ls = replicate c.ls.length 3
          induction c.ls with
          | nil => rfl
          | cons _ _ ih => exact congrArg (3 :: ·) ih
        simp only [itemsBr, kindsOfBr, map_cons, map_flatMap, flatMap_map, leaves]

/-- Numbers of nodes of one letter of the same colour as its spine node (`false`) and of the other. -/
def letSize (b : List (List Nat)) : Bool → Nat
  | false => 1 + (b.map (·.length)).sum
  | true => (b.map fun k => 1 + k.sum).sum

/-- Numbers of nodes of the two colours of a word. -/
def colSizes (L : Letters) : Bool → List Nat → Nat
  | _, [] => 0
  | c, l :: w => letSize (letter L l) c + colSizes L (!c) w

theorem size_spells {L : Letters} {s : Stretch} {w : List Nat} (h : Spells L s w) :
    ∀ c, (owns c s).length = colSizes L c w := by
  induction s generalizing w with
  | nil => cases w <;> simp_all [Spells, owns, colSizes]
  | cons v s ih =>
    cases w with
    | nil => simp [Spells] at h
    | cons l w =>
      obtain ⟨hv, hs⟩ := h
      intro c
      simp only [owns, length_append, colSizes, ih hs]
      congr 1
      have key : ∀ (f : List Nat → Nat), (∀ a b : List Nat, a.Perm b → f a = f b) →
          ((letter L l).map f).sum = (v.brs.map fun r => f (r.ls.map (·.ls.length))).sum := by
        intro f hf
        rw [← (hv.map f).sum_nat, shape, map_map]
        congr 1; apply map_congr_left; intro r _
        exact (hf _ _ (brShape_perm r)).symm
      cases c
      · simp only [own, Bool.false_eq_true, if_false, length_cons, length_flatMap, letSize]
        rw [key _ (fun a b h => h.length_eq)]; simp [Nat.add_comm]
      · simp only [own, if_true, length_flatMap, letSize]
        rw [key (fun k => 1 + k.sum) (fun a b h => by rw [h.sum_nat])]
        congr 1; apply map_congr_left; intro r _
        simp [length_flatMap, Nat.add_comm]

/-- The whole search for one word `v`. -/
def searchWord (L : Letters) (v : List Nat) : Bool :=
  let w := 0 :: (v ++ [0])
  search (colSizes L false w) (colSizes L true w) (w.flatMap (kindsOfLetter L)) Used.init

theorem no_hasSum (L : Letters) (v : List Nat) (h : searchWord L v = false) : ¬ HasSum L v := by
  rintro ⟨s, hs, hsp⟩
  obtain ⟨s', o, sm, -, -, hk⟩ := normalise L s _ hsp
  obtain ⟨p0, p1, ps⟩ := fold_items s' Used.init
  have hm : (match s' with
      | [] => Used.init.sm
      | v :: _ => if Used.init.first then Used.init.sm else (Used.init.sp + v.x) :: Used.init.sm) = [] := by
    cases s' <;> rfl
  rw [hm, append_nil] at ps
  have e0 : Used.init.get (!Used.init.col) = [] := rfl
  have e1 : Used.init.get Used.init.col = [] := rfl
  rw [e0, append_nil] at p0
  rw [e1, append_nil] at p1
  have q0 : ((items s').foldl after Used.init).u0.Perm (owns false s) := p0.trans (o false)
  have q1 : ((items s').foldl after Used.init).u1.Perm (owns true s) := p1.trans (o true)
  have qs := ps.trans sm
  have : searchWord L v = true := by
    unfold searchWord
    simp only
    rw [← hk]
    refine search_complete _ _ _ _ ?_ ?_ ?_
    · simp only [Used.ok, Bool.and_eq_true, decide_eq_true_eq]
      exact ⟨⟨(q0.trans hs.col0).nodup_iff.2 nodup_range, (q1.trans hs.col1).nodup_iff.2 nodup_range⟩,
        (qs.trans hs.edges).nodup_iff.2 nodup_range⟩
    · intro x hx
      have := (q0.trans hs.col0).mem_iff.1 hx
      rw [mem_range, size, size_spells hsp] at this; exact this
    · intro x hx
      have := (q1.trans hs.col1).mem_iff.1 hx
      rw [mem_range, size, size_spells hsp] at this; exact this
  rw [h] at this; cases this

/-! ### Testing a given labelling -/

/-- Read the children with `ks` leaves off the front of `xs`. -/
def fillChs : List Nat → List Nat → List Ch × List Nat
  | [], xs => ([], xs)
  | k :: ks, xs =>
    let r := fillChs ks ((xs.drop 1).drop k)
    (⟨xs.headD 0, (xs.drop 1).take k⟩ :: r.1, r.2)

/-- Read the branches `bs` off the front of `xs`. -/
def fillBrs : List (List Nat) → List Nat → List Br × List Nat
  | [], xs => ([], xs)
  | b :: bs, xs =>
    let c := fillChs b (xs.drop 1)
    let r := fillBrs bs c.2
    (⟨xs.headD 0, c.1⟩ :: r.1, r.2)

/-- The stretch with word `w` and the numbers `xs`, in the order of the items. -/
def fill (L : Letters) : List Nat → List Nat → Stretch
  | [], _ => []
  | l :: w, xs =>
    let r := fillBrs (letter L l) (xs.drop 1)
    ⟨xs.headD 0, r.1⟩ :: fill L w r.2

theorem fillChs_spec (ks : List Nat) (xs : List Nat)
    (h : (ks.flatMap fun k => 2 :: replicate k 3).length ≤ xs.length) :
    (fillChs ks xs).1.map (fun c => c.ls.length) = ks ∧
    ((fillChs ks xs).1.flatMap itemsCh).map (·.1) = ks.flatMap (fun k => 2 :: replicate k 3) ∧
    ((fillChs ks xs).1.flatMap itemsCh).map (·.2) = xs.take (ks.flatMap fun k => 2 :: replicate k 3).length ∧
    (fillChs ks xs).2 = xs.drop (ks.flatMap fun k => 2 :: replicate k 3).length := by
  induction ks generalizing xs with
  | nil => simp [fillChs]
  | cons k ks ih =>
    simp only [flatMap_cons, length_append, length_cons, length_replicate] at h
    cases xs with
    | nil => simp at h
    | cons x xs =>
      simp only [length_cons] at h
      obtain ⟨i1, i2, i3, i4⟩ := ih (xs.drop k) (by rw [length_drop]; omega)
      have hk : (xs.take k).length = k := by rw [length_take]; omega
      have leaves : ∀ l : List Nat, (l.map fun y => ((3 : Nat), y)).map (·.1) = replicate l.length 3 ∧
          (l.map fun y => ((3 : Nat), y)).map (·.2) = l := by
        intro l; induction l with
        | nil => simp
        | cons a l ih => exact ⟨congrArg (3 :: ·) ih.1, congrArg (a :: ·) ih.2⟩
      simp only [fillChs, drop_succ_cons, drop_zero, headD_cons]
      refine ⟨by simp only [map_cons, hk, i1], ?_, ?_, ?_⟩
      · simp only [flatMap_cons, itemsCh, map_append, map_cons, cons_append, (leaves _).1, hk]
        exact congrArg _ (congrArg _ i2)
      · simp only [flatMap_cons, itemsCh, map_append, map_cons, cons_append, (leaves _).2, length_append,
          length_cons, length_replicate]
        have : (List.flatMap itemsCh (fillChs ks (xs.drop k)).1).map (·.2)
            = (xs.drop k).take (ks.flatMap fun k => 2 :: replicate k 3).length := i3
        rw [take_succ_cons, take_add]
        exact congrArg (x :: xs.take k ++ ·) this
      · rw [i4, drop_drop]
        simp only [flatMap_cons, length_append, length_cons, length_replicate]
        rw [show k + 1 + (ks.flatMap fun k => 2 :: replicate k 3).length
          = (k + (ks.flatMap fun k => 2 :: replicate k 3).length) + 1 by omega, drop_succ_cons]

theorem fillBrs_spec (bs : List (List Nat)) (xs : List Nat) (hs : ∀ b ∈ bs, b.mergeSort = b)
    (h : (bs.flatMap kindsOfBr).length ≤ xs.length) :
    (fillBrs bs xs).1.map brShape = bs ∧
    ((fillBrs bs xs).1.flatMap itemsBr).map (·.1) = bs.flatMap kindsOfBr ∧
    ((fillBrs bs xs).1.flatMap itemsBr).map (·.2) = xs.take (bs.flatMap kindsOfBr).length ∧
    (fillBrs bs xs).2 = xs.drop (bs.flatMap kindsOfBr).length := by
  induction bs generalizing xs with
  | nil => simp [fillBrs]
  | cons b bs ih =>
    have hb : (kindsOfBr b).length = (b.flatMap fun k => 2 :: replicate k 3).length + 1 := rfl
    rw [flatMap_cons, length_append, hb] at h
    cases xs with
    | nil => simp at h
    | cons x xs =>
      rw [length_cons] at h
      obtain ⟨c1, c2, c3, c4⟩ := fillChs_spec b xs (by omega)
      obtain ⟨i1, i2, i3, i4⟩ := ih (xs.drop (b.flatMap fun k => 2 :: replicate k 3).length)
        (fun b' hb' => hs b' (mem_cons_of_mem _ hb')) (by rw [length_drop]; omega)
      simp only [fillBrs, drop_succ_cons, drop_zero, headD_cons, c4]
      have hsh : brShape ⟨x, (fillChs b xs).1⟩ = b := by
        unfold brShape; rw [c1]; exact hs b mem_cons_self
      refine ⟨by rw [map_cons, hsh, i1], ?_, ?_, ?_⟩
      · simp only [flatMap_cons, itemsBr, kindsOfBr, map_append, map_cons, cons_append, c2]
        exact congrArg _ (congrArg _ i2)
      · have hlen : (flatMap kindsOfBr (b :: bs)).length
            = ((b.flatMap fun k => 2 :: replicate k 3).length + (bs.flatMap kindsOfBr).length) + 1 := by
          rw [flatMap_cons, length_append, hb]; omega
        rw [hlen, take_succ_cons, take_add]
        simp only [flatMap_cons, itemsBr, map_append, map_cons, cons_append, c3]
        exact congrArg _ (congrArg _ i3)
      · rw [i4, drop_drop]
        have hlen : (flatMap kindsOfBr (b :: bs)).length
            = ((b.flatMap fun k => 2 :: replicate k 3).length + (bs.flatMap kindsOfBr).length) + 1 := by
          rw [flatMap_cons, length_append, hb]; omega
        rw [hlen, drop_succ_cons]

/-- Every branch of every letter is written with its numbers of leaves in increasing order. -/
def Sorted (L : Letters) : Prop := ∀ b ∈ L, ∀ br ∈ b, br.mergeSort = br

theorem sorted_letter {L : Letters} (h : Sorted L) (l : Nat) : ∀ br ∈ letter L l, br.mergeSort = br := by
  intro br hbr
  unfold letter at hbr
  rw [getD_eq_getElem?_getD] at hbr
  cases e : L[l]? with
  | none => rw [e] at hbr; cases hbr
  | some b => rw [e] at hbr; exact h b (mem_of_getElem? e) br hbr

theorem fill_spec (L : Letters) (hL : Sorted L) (w xs : List Nat)
    (h : xs.length = (w.flatMap (kindsOfLetter L)).length) :
    Spells L (fill L w xs) w ∧
    (items (fill L w xs)).map (·.1) = w.flatMap (kindsOfLetter L) ∧ (items (fill L w xs)).map (·.2) = xs := by
  induction w generalizing xs with
  | nil => simp at h; simp [h, fill, items, Spells]
  | cons l w ih =>
    rw [flatMap_cons, length_append] at h
    have hl : (kindsOfLetter L l).length = ((letter L l).flatMap kindsOfBr).length + 1 := rfl
    cases xs with
    | nil => simp only [length_nil] at h; omega
    | cons x xs =>
      rw [length_cons] at h
      obtain ⟨i1, i2, i3, i4⟩ := fillBrs_spec (letter L l) xs (sorted_letter hL l) (by omega)
      obtain ⟨j1, j2, j3⟩ := ih (xs.drop ((letter L l).flatMap kindsOfBr).length)
        (by rw [length_drop]; omega)
      have hf : fill L (l :: w) (x :: xs) =
          ⟨x, (fillBrs (letter L l) xs).1⟩ :: fill L w (fillBrs (letter L l) xs).2 := rfl
      have hit : items (fill L (l :: w) (x :: xs)) =
          (0, x) :: ((fillBrs (letter L l) xs).1.flatMap itemsBr) ++
            items (fill L w (fillBrs (letter L l) xs).2) := by rw [hf]; simp [items, itemsNd]
      refine ⟨?_, ?_, ?_⟩
      · rw [hf]
        refine ⟨?_, i4 ▸ j1⟩
        unfold shape; rw [i1]
      · rw [hit, i4]; simp only [map_cons, map_append, cons_append, i2, j2, flatMap_cons, kindsOfLetter]
      · rw [hit, i4]; simp only [map_cons, map_append, cons_append, i3, j3, take_append_drop]

/-- Test the numbers `xs` as a labelling of the tree of `v e`, from the definition. -/
def witness (L : Letters) (v xs : List Nat) : Bool :=
  let w := 0 :: (v ++ [0])
  decide (IsSum (fill L w xs) ∧ Spells L (fill L w xs) w)

theorem witness_sound {L v xs} (h : witness L v xs = true) : HasSum L v := by
  unfold witness at h
  simp only [decide_eq_true_eq] at h
  exact ⟨_, h.1, h.2⟩

end ThreeSteps
