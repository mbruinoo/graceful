import ThreeSteps.Walk

/-!
# Parity words (Lemmas 3 and 4)

What the parity kind says about the sums of a labelled stretch; `Final.lean` draws the parity property from it
(and with it that a parity word has no labelling).
-/

namespace ThreeSteps

open List

theorem sum_range_add4 (n : Nat) : (range (n + 4)).sum % 2 = (range n).sum % 2 := by
  simp only [range_succ, sum_append, sum_cons, sum_nil]; omega

theorem sum_range_mod (n j : Nat) : (range (n + 4 * j)).sum % 2 = (range n).sum % 2 := by
  induction j with
  | zero => rfl
  | succ j ih => rw [show n + 4 * (j + 1) = (n + 4 * j) + 4 by omega, sum_range_add4, ih]

theorem sum_range_shift2 (l : Nat) (h : l % 2 = 0) : (range (l + 2)).sum % 2 ≠ (range l).sum % 2 := by
  simp only [range_succ, sum_append, sum_cons, sum_nil]; omega

/-- A spine node of the even colour carries nothing. -/
theorem node_X (v : Nd) (h : isX (shape v) = true) :
    (nsums v).sum % 2 = (own true v).sum % 2 ∧ (own false v).length = 1 ∧ (own true v).length % 2 = 0 := by
  obtain ⟨x, brs⟩ := v
  simp only [isX, shape, beq_iff_eq, map_eq_nil_iff] at h
  subst h
  simp [nsums, own]

/-- A spine node of the odd colour carries one branch with one bare child. -/
theorem node_Y (v : Nd) (h : isY (shape v) = true) :
    (nsums v).sum % 2 = (own false v).sum % 2 ∧ (own true v).length = 1 ∧ (own false v).length % 2 = 0 := by
  obtain ⟨x, brs⟩ := v
  simp only [isY, shape, beq_iff_eq] at h
  obtain ⟨r, rfl, hr⟩ := map_eq_singleton_iff.1 h
  obtain ⟨rx, ls⟩ := r
  have hl : ls.map (·.ls.length) = [0] := by
    have := mergeSort_perm (ls.map (·.ls.length)) (fun a b => decide (a ≤ b))
    simp only [brShape] at hr
    rw [hr] at this
    exact this.symm.eq_singleton
  obtain ⟨c, rfl, hc⟩ := map_eq_singleton_iff.1 hl
  obtain ⟨cx, cl⟩ := c
  have : cl = [] := length_eq_zero_iff.1 hc
  subst this
  simp [nsums, bsums, own]
  omega

/-- The colour (relative to the first node of the stretch) that has the odd degrees, when reading in kind `k`. -/
def oddCol (k : Nat) : Bool := decide (k < 2)

theorem parity_walk {L : Letters} (h0 : letter L 0 = []) :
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
            (¬ k < 2 ∧ isY (shape a) = true ∧ kstep L k l = 1 - (k - 2)) := by
          have hX : isX (letter L l) = true → isX (shape a) = true := fun h => by
            simp only [isX, beq_iff_eq] at h ⊢; rw [h] at ha; exact ha.eq_nil
          have hY : isY (letter L l) = true → isY (shape a) = true := fun h => by
            simp only [isY, beq_iff_eq] at h ⊢; rw [h] at ha; exact ha.eq_singleton
          unfold kstep at hk' ⊢
          by_cases h2 : k < 2
          · rw [if_pos h2] at hk' ⊢
            by_cases hx : isX (letter L l) = true
            · rw [if_pos hx]; exact Or.inl ⟨h2, hX hx, rfl⟩
            · rw [if_neg hx] at hk'; omega
          · rw [if_neg h2] at hk' ⊢
            rw [if_pos hk4] at hk' ⊢
            by_cases hy : isY (letter L l) = true
            · rw [if_pos hy]; exact Or.inr ⟨h2, hY hy, rfl⟩
            · rw [if_neg hy] at hk'; omega
        rw [hax, hsum, howns, sum_append, sum_cons, sum_append]
        rcases hxy with ⟨h2, hx, hk2⟩ | ⟨h2, hy, hk2⟩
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
          obtain ⟨n1, n2, n3⟩ := node_Y a hy
          simp only [Bool.not_false, Bool.not_true] at i1 i2 i3 ⊢
          refine ⟨by omega, by simp only [length_cons]; omega, by omega, ?_⟩
          rw [hk2] at i4
          have : k = 2 ∨ k = 3 := by omega
          rcases this with rfl | rfl <;> simp only [length_cons] at i4 ⊢ <;> simp at i4 ⊢ <;> omega

end ThreeSteps
