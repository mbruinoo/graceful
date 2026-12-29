import Lobster4.Walk

/-!
# Parity words have no labelling (Lemmas 3 and 4)

For letter sets in which every letter of the odd colour (`isY`) has one branch (true of the eight letters):
if `kind v = 3` then the tree of `v e` has no sum labelling.
-/

namespace Lobster4

open List

/-- Every letter that can stand in the odd colour has exactly one branch. -/
def paritySafe (L : Letters) : Bool := L.all fun b => !isY b || b.length == 1

theorem sum_range_add4 (n : Nat) : (range (n + 4)).sum % 2 = (range n).sum % 2 := by
  simp only [range_succ, sum_append, sum_cons, sum_nil]; omega

theorem sum_range_mod (n j : Nat) : (range (n + 4 * j)).sum % 2 = (range n).sum % 2 := by
  induction j with
  | zero => rfl
  | succ j ih => rw [show n + 4 * (j + 1) = (n + 4 * j) + 4 by omega, sum_range_add4, ih]

theorem sum_range_shift2 (l : Nat) (h : l % 2 = 0) : (range (l + 2)).sum % 2 ≠ (range l).sum % 2 := by
  simp only [range_succ, sum_append, sum_cons, sum_nil]; omega

/-- A spine node of the even colour: its edges' sums add up (mod 2) to the numbers of its branch nodes. -/
theorem node_X (v : Nd) (h : isX (shape v) = true) :
    (nsums v).sum % 2 = (own true v).sum % 2 ∧ (own false v).length = 1 ∧ (own true v).length % 2 = 0 := by
  obtain ⟨x, brs⟩ := v
  simp only [isX, shape, Bool.and_eq_true, all_map, all_eq_true, Function.comp_apply, beq_iff_eq,
    length_map] at h
  obtain ⟨h0, hlen⟩ := h
  have key : ∀ bs : List Br, (∀ r ∈ bs, r.ls.length = 0) →
      (nsums ⟨x, bs⟩).sum = bs.length * x + (bs.map (·.x)).sum ∧ bs.flatMap (·.ls) = [] := by
    intro bs
    induction bs with
    | nil => intro _; simp [nsums]
    | cons r bs ih =>
      intro hr
      have hr0 : r.ls = [] := length_eq_zero_iff.1 (hr r mem_cons_self)
      obtain ⟨i1, i2⟩ := ih (fun r' h' => hr r' (mem_cons_of_mem _ h'))
      refine ⟨?_, by simp [hr0, i2]⟩
      simp only [nsums, flatMap_cons] at i1 ⊢
      rw [sum_append, i1]
      simp [hr0, Nat.add_mul]; omega
  obtain ⟨k1, k2⟩ := key brs h0
  refine ⟨?_, by simp [own, k2], by simpa [own] using hlen⟩
  have : brs.length * x % 2 = 0 := by rw [Nat.mul_mod, hlen]; simp
  simp only [own, if_true]
  omega

/-- A spine node of the odd colour with one branch with an odd number of leaves. -/
theorem node_Y (v : Nd) (h : isY (shape v) = true) (h1 : (shape v).length = 1) :
    (nsums v).sum % 2 = (own false v).sum % 2 ∧ (own true v).length = 1 ∧ (own false v).length % 2 = 0 := by
  obtain ⟨x, brs⟩ := v
  simp only [shape, length_map] at h1
  obtain ⟨r, rfl⟩ := length_eq_one_iff.1 h1
  simp only [isY, shape, map_cons, map_nil, all_cons, all_nil, Bool.and_true, Bool.and_eq_true,
    beq_iff_eq] at h
  obtain ⟨h, -⟩ := h
  have key : ∀ ls : List Nat, (ls.map (r.x + ·)).sum = ls.length * r.x + ls.sum := by
    intro ls
    induction ls with
    | nil => simp
    | cons y ls ih => simp [ih, Nat.add_mul]; omega
  refine ⟨?_, by simp [own], by simp [own]; omega⟩
  have : (r.ls.length + 1) * r.x % 2 = 0 := by
    rw [Nat.mul_mod]
    have : (r.ls.length + 1) % 2 = 0 := by omega
    rw [this]; simp
  rw [Nat.add_mul, Nat.one_mul] at this
  simp [nsums, own, key]
  omega

/-- The colour (relative to the first node of the stretch) that has the odd degrees, when reading in kind `k`. -/
def oddCol (k : Nat) : Bool := decide (k < 2)

theorem parity_walk {L : Letters} (hL : paritySafe L = true) (h0 : letter L 0 = []) :
    ∀ (v : List Nat) (k : Nat) (s : Stretch), v.foldl (kstep L) k = 3 → k < 4 → (∀ l ∈ v, l < L.length) →
      Spells L s (v ++ [0]) →
      ((sums s).sum + headX s) % 2 = (owns (oddCol k) s).sum % 2 ∧
      size (!oddCol k) s = v.length ∧ size (oddCol k) s % 2 = 1 ∧
      v.length % 4 = (if k = 0 then 3 else if k = 2 then 2 else if k = 1 then 1 else 0) := by
  intro v
  induction v with
  | nil =>
    intro k s hk hk4 _ hs
    simp only [foldl_nil] at hk
    subst hk
    cases s with
    | nil => simp [Spells] at hs
    | cons a s =>
      cases s with
      | cons => simp [Spells] at hs
      | nil =>
        obtain ⟨ha, -⟩ := hs
        rw [h0] at ha
        have : a.brs = [] := by simpa [shape] using ha.eq_nil
        simp [oddCol, sums, nsums, headX, owns, own, size, this]
  | cons l v ih =>
    intro k s hk hk4 hv hs
    cases s with
    | nil => simp [Spells] at hs
    | cons a s =>
      obtain ⟨ha, hs⟩ := hs
      cases s with
      | nil => cases v <;> simp [Spells] at hs
      | cons b s =>
        simp only [foldl_cons] at hk
        have hk' : kstep L k l < 4 := by
          apply Classical.byContradiction; intro h
          have h4 : kstep L k l = 4 := by
            have : kstep L k l ≤ 4 := by unfold kstep; repeat' split
                                         all_goals omega
            omega
          have stuck : ∀ w : List Nat, w.foldl (kstep L) 4 = 4 := by
            intro w; induction w with
            | nil => rfl
            | cons x w ih => simpa [kstep] using ih
          rw [h4, stuck] at hk; omega
        obtain ⟨i1, i2, i3, i4⟩ := ih (kstep L k l) (b :: s) hk hk' (fun x hx => hv x (mem_cons_of_mem _ hx)) hs
        have hsum : sums (a :: b :: s) = nsums a ++ (a.x + b.x) :: sums (b :: s) := rfl
        have howns : ∀ c, owns c (a :: b :: s) = own c a ++ owns (!c) (b :: s) := fun c => rfl
        have hsize : ∀ c, size c (a :: b :: s) = (own c a).length + size (!c) (b :: s) := by
          intro c; simp [size, howns]
        have hbx : headX (b :: s) = b.x := rfl
        have hax : headX (a :: b :: s) = a.x := rfl
        have hxy : (k < 2 ∧ isX (shape a) = true ∧ kstep L k l = k + 2) ∨
            (¬ k < 2 ∧ isY (shape a) = true ∧ (shape a).length = 1 ∧ kstep L k l = 1 - (k - 2)) := by
          have hmem : letter L l ∈ L := by
            have hl := hv l mem_cons_self
            simp [letter, hl]
          have perm_all : ∀ p : Nat → Bool, (shape a).all p = (letter L l).all p := fun p => by
            rw [Bool.eq_iff_iff, all_eq_true, all_eq_true]
            exact ⟨fun h x hx => h x (ha.mem_iff.2 hx), fun h x hx => h x (ha.mem_iff.1 hx)⟩
          have hX : isX (shape a) = isX (letter L l) := by simp [isX, perm_all, ha.length_eq]
          have hY : isY (shape a) = isY (letter L l) := by simp [isY, perm_all, ha.length_eq]
          unfold kstep at hk' ⊢
          by_cases h2 : k < 2
          · rw [if_pos h2] at hk' ⊢
            by_cases hx : isX (letter L l) = true
            · rw [if_pos hx]; exact Or.inl ⟨h2, hX ▸ hx, rfl⟩
            · rw [if_neg hx] at hk'; omega
          · rw [if_neg h2] at hk' ⊢
            rw [if_pos hk4] at hk' ⊢
            by_cases hy : isY (letter L l) = true
            · rw [if_pos hy]
              have := (all_eq_true.1 hL) _ hmem
              rw [hy] at this
              simp at this
              exact Or.inr ⟨h2, hY ▸ hy, ha.length_eq ▸ this, rfl⟩
            · rw [if_neg hy] at hk'; omega
        rw [hax, hsum, howns, sum_append, sum_cons, sum_append]
        rcases hxy with ⟨h2, hx, hk2⟩ | ⟨h2, hy, h1, hk2⟩
        · have hc : oddCol k = true := by simp [oddCol, h2]
          have hc' : oddCol (kstep L k l) = false := by rw [hk2]; simp [oddCol]
          rw [hc'] at i1 i2 i3
          rw [hc, hsize, hsize]
          rw [hbx] at i1
          obtain ⟨n1, n2, n3⟩ := node_X a hx
          simp only [Bool.not_false, Bool.not_true] at i1 i2 i3 ⊢
          refine ⟨by omega, by simp only [length_cons]; omega, by omega, ?_⟩
          rw [hk2] at i4
          have : k = 0 ∨ k = 1 := by omega
          rcases this with rfl | rfl <;> simp only [length_cons] at i4 ⊢ <;> simp at i4 ⊢ <;> omega
        · have hc : oddCol k = false := by simp [oddCol, h2]
          have hc' : oddCol (kstep L k l) = true := by rw [hk2]; simp [oddCol]; omega
          rw [hc'] at i1 i2 i3
          rw [hc, hsize, hsize]
          rw [hbx] at i1
          obtain ⟨n1, n2, n3⟩ := node_Y a hy h1
          simp only [Bool.not_false, Bool.not_true] at i1 i2 i3 ⊢
          refine ⟨by omega, by simp only [length_cons]; omega, by omega, ?_⟩
          rw [hk2] at i4
          have : k = 2 ∨ k = 3 := by omega
          rcases this with rfl | rfl <;> simp only [length_cons] at i4 ⊢ <;> simp at i4 ⊢ <;> omega

/-- **Lemma 3 with Lemma 4.** A parity word has no labelling. -/
theorem parity_not_hasSum {L : Letters} (hL : paritySafe L = true) (h0 : letter L 0 = [])
    (v : List Nat) (hv : ∀ l ∈ v, l < L.length) (hk : kind L v = 3) : ¬ HasSum L v := by
  rintro ⟨s, hs, hsp⟩
  cases s with
  | nil => exact hs.ne rfl
  | cons a s =>
    obtain ⟨ha, hsp⟩ := hsp
    rw [h0] at ha
    have hbrs : a.brs = [] := by simpa [shape] using ha.eq_nil
    cases s with
    | nil => cases v <;> simp [Spells] at hsp
    | cons b s =>
      obtain ⟨i1, i2, i3, i4⟩ := parity_walk hL h0 v 0 (b :: s) hk (by omega) hv hsp
      have hsum : sums (a :: b :: s) = (a.x + b.x) :: sums (b :: s) := by simp [sums, nsums, hbrs]
      have howns : owns false (a :: b :: s) = a.x :: owns true (b :: s) := by simp [owns, own, hbrs]
      have howns' : owns true (a :: b :: s) = owns false (b :: s) := by simp [owns, own, hbrs]
      have hsz0 : size false (a :: b :: s) = 1 + size true (b :: s) := by simp [size, howns]; omega
      have hsz1 : size true (a :: b :: s) = size false (b :: s) := by simp [size, howns']
      have hc : oddCol 0 = true := rfl
      rw [hc] at i1 i2 i3
      simp only [Bool.not_true] at i2
      have e1 := hs.edges.sum_nat
      have e2 := hs.col0.sum_nat
      rw [hsum, sum_cons] at e1
      rw [howns, sum_cons] at e2
      have hbx : headX (b :: s) = b.x := rfl
      rw [hbx] at i1
      have key : (range (size false (a :: b :: s) + size true (a :: b :: s) - 1)).sum % 2
          = (range (size false (a :: b :: s))).sum % 2 := by
        rw [← e1, ← e2]; omega
      have hv3 : v.length % 4 = 3 := by simpa using i4
      have hm : size false (a :: b :: s) + size true (a :: b :: s) - 1
          = (size false (a :: b :: s) + 2) + 4 * (v.length / 4) := by omega
      rw [hm, sum_range_mod] at key
      exact sum_range_shift2 _ (by omega) key

end Lobster4
