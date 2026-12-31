import TwoStars.Walk

/-!
# What a path of the run puts where
-/

open Finset

namespace TwoStars

open Env State

variable {E : Env} {C : Piece} {P : ℝ} {r : ℕ}

theorem norm_pos_ne [Nonempty (Num E)] {f : Num E → ℝ} {z : Num E} (s : ∑ u, f u ≠ 0) (h : 0 < E.norm f z) :
    f z ≠ 0 := by
  unfold Env.norm at h
  rw [if_neg s] at h
  intro c
  rw [c, zero_div] at h
  exact lt_irrefl _ h

/-- node `j` of an outcome only takes elements that are free -/
structure NodeOk (E : Env) (C : Piece) {n : ℕ} (u : Fin n → Num E) (j : Fin n) : Prop where
  num : E.ιN (u j).1 ≠ 0
  item : ∀ c el, Env.val C j c (pa C u j) (u j).1 = some el → (if el.1 then E.ιL el.2 ≠ 0 else E.ιN el.2 ≠ 0)

/-- outcomes of positive chance use only free elements -/
theorem support (T : E.Floor C P r) [Nonempty (Num E)] (u : Fin C.size → Num E)
    (h : ∀ j : Fin C.size, 0 < E.Q C j (upto u j.1 j.2.le) (u j)) : ∀ j : Fin C.size, NodeOk E C u j := by
  have main : ∀ m, ∀ j : Fin C.size, j.1 = m → NodeOk E C u j := by
    intro m
    induction m using Nat.strong_induction_on with
    | _ m ih => ?_
    intro j jm
    have q := h j
    have prodne : ∀ (gs : List ℤ) (y : ℤ), E.prodS gs y ≠ 0 → ∀ g ∈ gs, E.ιL |y - g| ≠ 0 := by
      intro gs y hp g hg c
      exact hp (List.prod_eq_zero (List.mem_map.2 ⟨|y - g|, List.mem_map.2 ⟨g, hg, rfl⟩, c⟩))
    have tchmem : ∀ (l : List ℤ) (i : ℕ) (g : ℤ), l[i]? = some g → g ∈ l := fun l i g e =>
      List.mem_of_getElem? e
    obtain ⟨jv, jlt⟩ := j
    cases jv with
    | zero =>
      change 0 < E.norm (fun w => E.top (C.tch 0) w.1) (u ⟨0, jlt⟩) at q
      have sum : ∑ w : Num E, E.top (C.tch 0) w.1 = E.Rt (C.tch 0) :=
        sum_coe_sort (X E.M) (fun y => E.top (C.tch 0) y)
      have ne := norm_pos_ne (by rw [sum]; exact (lt_of_lt_of_le (by norm_num) T.R).ne') q
      unfold Env.top at ne
      have n1 : E.ιN (u ⟨0, jlt⟩).1 ≠ 0 := fun c => ne (by rw [c]; ring)
      have n2 : E.prodS (C.tch 0) (u ⟨0, jlt⟩).1 ≠ 0 := fun c => ne (by rw [c]; ring)
      refine ⟨n1, fun c el e => ?_⟩
      match c, e with
      | 0, e =>
        cases e
        exact n1
      | 1, e => simp [Env.val] at e
      | 2, e =>
        obtain ⟨g, hg, rfl⟩ := Option.map_eq_some_iff.1 e
        exact prodne _ _ n2 g (tchmem _ _ _ hg)
      | 3, e =>
        obtain ⟨g, hg, rfl⟩ := Option.map_eq_some_iff.1 e
        exact prodne _ _ n2 g (tchmem _ _ _ hg)
    | succ i =>
      have pl : C.par (i+1) < C.size := (C.lt i).trans jlt
      have P0 := ih (C.par (i+1)) (by have := C.lt i; simp only at jm; omega) ⟨_, pl⟩ rfl
      set x := (u ⟨C.par (i+1), pl⟩).1 with hx
      change 0 < E.norm (fun w => E.child (C.tch (i+1)) x w.1) (u ⟨i+1, jlt⟩) at q
      have xX : x ∈ X E.M := (u ⟨C.par (i+1), pl⟩).2
      have xt : x ∉ C.tch (i+1) := fun c => P0.num (T.used _ x c)
      have sum : ∑ w : Num E, E.child (C.tch (i+1)) x w.1 = E.Ft x (C.tch (i+1)) :=
        sum_coe_sort (X E.M) (fun y => E.child (C.tch (i+1)) x y)
      have ne := norm_pos_ne (by rw [sum]; exact (lt_of_lt_of_le (by norm_num) (T.F _ jlt x xX xt)).ne') q
      unfold Env.child at ne
      have n1 : E.ιN (u ⟨i+1, jlt⟩).1 ≠ 0 := fun c => ne (by rw [c]; ring)
      have n2 : E.prodS (C.tch (i+1)) (u ⟨i+1, jlt⟩).1 ≠ 0 := fun c => ne (by rw [c]; ring)
      have n3 : E.ιL |x - (u ⟨i+1, jlt⟩).1| ≠ 0 := fun c => ne (by rw [c]; ring)
      refine ⟨n1, fun c el e => ?_⟩
      match c, e with
      | 0, e =>
        cases e
        exact n1
      | 1, e =>
        simp only [Env.val, Nat.add_eq_zero_iff, one_ne_zero, and_false, if_false, Option.some.injEq] at e
        subst e
        show E.ιL |(u ⟨i+1, jlt⟩).1 - x| ≠ 0
        rw [abs_sub_comm]; exact n3
      | 2, e =>
        obtain ⟨g, hg, rfl⟩ := Option.map_eq_some_iff.1 e
        exact prodne _ _ n2 g (tchmem _ _ _ hg)
      | 3, e =>
        obtain ⟨g, hg, rfl⟩ := Option.map_eq_some_iff.1 e
        exact prodne _ _ n2 g (tchmem _ _ _ hg)
  exact fun j => main j.1 j rfl

/-! ## The whole path -/

variable (M : ℤ) (Cs : ℕ → Piece) (Kc : (i : ℕ) → Finset (Fin (Cs i).size))

/-- the element taken by the item `q` of piece `i` -/
def itemR (o : (i : ℕ) → Out M Cs i) (i : ℕ) (q : Fin (Cs i).size × Fin 4) : Option Elem :=
  Env.val (Cs i) q.1 q.2
    (match q.1 with
      | ⟨0, _⟩ => 0
      | ⟨j + 1, h⟩ => (o i ⟨(Cs i).par (j+1), ((Cs i).lt j).trans h⟩).1)
    (o i q.1).1

/-- what the pieces of a path have taken -/
structure Placed (s0 : State) (N : ℕ) (o : (i : ℕ) → Out M Cs i) : Prop where
  avail : ∀ i < N, ∀ q el, itemR M Cs o i q = some el → (if el.1 then el.2 ∈ s0.avL else el.2 ∈ s0.avN)
  once : ∀ i < N, ∀ i' < N, ∀ q q' el, itemR M Cs o i q = some el → itemR M Cs o i' q' = some el →
    i = i' ∧ HEq q q'

theorem unpack [Nonempty {x : ℤ // x ∈ X M}] (s0 : State) (s0M : s0.M = M) (p : ℕ → State) (N : ℕ)
    (path : Path (nextR M Cs Kc) (lawR M Cs) s0 p N) (r : ℕ → ℕ)
    (fl : ∀ i < N, (pin M (p i)).env.Floor (Cs i) P (r i)) :
    ∃ o : (i : ℕ) → Out M Cs i, Placed M Cs s0 N o ∧ (∀ i < N, p (i+1) = nextR M Cs Kc i (p i) (o i)) ∧
      ∀ n ≤ N, (p n).M = M ∧
      (p n).avN ⊆ s0.avN ∧ (p n).avL ⊆ s0.avL ∧
      (∀ x ∈ s0.avN, x ∈ (p n).avN ↔ ∀ i < n, ∀ q, itemR M Cs o i q ≠ some (false, x)) ∧
      (∀ l ∈ s0.avL, l ∈ (p n).avL ↔ ∀ i < n, ∀ q, itemR M Cs o i q ≠ some (true, l)) := by
  have ex : ∀ i, ∃ o : Out M Cs i, i < N → 0 < lawR M Cs i (p i) o ∧ p (i+1) = nextR M Cs Kc i (p i) o := by
    intro i
    by_cases c : i < N
    · obtain ⟨o, h⟩ := path.2 i c
      exact ⟨o, fun _ => h⟩
    · exact ⟨fun _ => Classical.choice inferInstance, fun h => absurd h c⟩
  choose o ho using ex
  -- one step
  have step : ∀ i < N, Good6 (E := (pin M (p i)).env) (Cs i) (o i : Fin (Cs i).size → Env.Num (pin M (p i)).env)
      ∧ (∀ q el, itemR M Cs o i q = some el →
          (if el.1 then el.2 ∈ (p i).avL else el.2 ∈ (p i).avN)) := by
    intro i iN
    obtain ⟨lp, _⟩ := ho i iN
    unfold lawR at lp
    split at lp
    swap
    · exact absurd lp (lt_irrefl _)
    next g =>
    refine ⟨g, fun q el e => ?_⟩
    have Tm := fl i iN
    have pos : ∀ j : Fin (Cs i).size, 0 < (pin M (p i)).env.Q (Cs i) j (upto (o i) j.1 j.2.le) (o i j) := by
      intro j
      have nn : ∀ j : Fin (Cs i).size, 0 ≤ (pin M (p i)).env.Q (Cs i) j (upto (o i) j.1 j.2.le) (o i j) :=
        fun j => (isLaw (Cs i) Tm.pos (Cs i).size).nonneg j.1 j.2 _ _
      refine lt_of_le_of_ne (nn j) fun c => ?_
      rw [prod_eq_zero (mem_univ j) c.symm, zero_div] at lp
      exact lt_irrefl _ lp
    have e' : Env.val (Cs i) q.1 q.2 (pa (Cs i) (E := (pin M (p i)).env) (o i) q.1) (o i q.1).1 = some el := by
      obtain ⟨⟨j, hj⟩, c⟩ := q
      cases j <;> exact e
    have ok := (support Tm (o i) pos q.1).item q.2 el e'
    obtain ⟨b, x⟩ := el
    cases b
    · simp only [Bool.false_eq_true, if_false] at ok ⊢
      change (if x ∈ (p i).avN then ((p i).A x)⁻¹ else 0) ≠ 0 at ok
      show x ∈ (p i).avN
      by_contra c
      exact ok (if_neg c)
    · simp only [if_true] at ok ⊢
      change (if x ∈ (p i).avL then (TwoStars.b M (p i).w (p i).z x * (p i).s)⁻¹ else 0) ≠ 0 at ok
      show x ∈ (p i).avL
      by_contra c
      exact ok (if_neg c)
  have inv : ∀ n ≤ N, (p n).M = M ∧ (p n).avN ⊆ s0.avN ∧ (p n).avL ⊆ s0.avL ∧
      (∀ x ∈ s0.avN, x ∈ (p n).avN ↔ ∀ i < n, ∀ q, itemR M Cs o i q ≠ some (false, x)) ∧
      (∀ l ∈ s0.avL, l ∈ (p n).avL ↔ ∀ i < n, ∀ q, itemR M Cs o i q ≠ some (true, l)) := by
    intro n
    induction n with
    | zero =>
      intro _
      rw [path.1]
      exact ⟨s0M, Subset.refl _, Subset.refl _, fun x hx => by simp [hx], fun l hl => by simp [hl]⟩
    | succ n ih =>
      intro nN
      have nlt : n < N := nN
      obtain ⟨hM, sN, sL, iffN, iffL⟩ := ih nlt.le
      obtain ⟨_, e⟩ := ho n nlt
      have ui : ∀ el, Uses (E := (pin M (p n)).env) (Cs n) (o n) el ↔ ∃ q, itemR M Cs o n q = some el := by
        intro el
        refine exists_congr fun q => ?_
        obtain ⟨⟨j, hj⟩, c⟩ := q
        cases j <;> exact Iff.rfl
      have eN : ∀ x, x ∈ (p (n+1)).avN ↔ x ∈ (p n).avN ∧ ¬ ∃ q, itemR M Cs o n q = some (false, x) := by
        intro x
        rw [e, ← ui]
        simp only [nextR, State.after, mem_filter]
      have eL : ∀ x, x ∈ (p (n+1)).avL ↔ x ∈ (p n).avL ∧ ¬ ∃ q, itemR M Cs o n q = some (true, x) := by
        intro x
        rw [e, ← ui]
        simp only [nextR, State.after, mem_filter]
      have split : ∀ (Q : ℕ → Prop), (∀ i < n+1, Q i) ↔ (∀ i < n, Q i) ∧ Q n := fun Q =>
        ⟨fun h => ⟨fun i hi => h i (by omega), h n (by omega)⟩, fun h i hi => by
          rcases Nat.lt_succ_iff_lt_or_eq.1 hi with c | c
          exacts [h.1 i c, c ▸ h.2]⟩
      refine ⟨by rw [e]; rfl, ?_, ?_, fun x hx => ?_, fun l hl => ?_⟩
      · exact fun x hx => sN ((eN x).1 hx).1
      · exact fun x hx => sL ((eL x).1 hx).1
      · rw [eN, iffN x hx, split, not_exists]
      · rw [eL, iffL l hl, split, not_exists]
  refine ⟨o, ⟨fun i iN q el e => ?_, fun i iN i' iN' q q' el e e' => ?_⟩, fun i iN => (ho i iN).2, inv⟩
  · have h := (step i iN).2 q el e
    obtain ⟨_, sN, sL, _, _⟩ := inv i iN.le
    obtain ⟨b, x⟩ := el
    cases b
    · exact sN h
    · exact sL h
  · have later : ∀ i < N, ∀ i' < N, i < i' → ∀ q q' el, itemR M Cs o i q = some el →
        itemR M Cs o i' q' = some el → False := by
      intro i iN i' iN' lt q q' el e e'
      have h' := (step i' iN').2 q' el e'
      obtain ⟨_, _, _, iffN, iffL⟩ := inv i' iN'.le
      obtain ⟨_, sN, sL, _, _⟩ := inv i' iN'.le
      obtain ⟨b, x⟩ := el
      cases b
      · exact (iffN x (sN h')).1 h' i lt q e
      · exact (iffL x (sL h')).1 h' i lt q e
    rcases lt_trichotomy i i' with c | c | c
    · exact (later i iN i' iN' c q q' el e e').elim
    · subst c
      refine ⟨rfl, heq_of_eq ?_⟩
      have g := (step i iN).1
      have ee : ∀ q, itemR M Cs o i q
          = item (E := (pin M (p i)).env) (Cs i) (o i : Fin (Cs i).size → Env.Num (pin M (p i)).env) q := by
        rintro ⟨⟨j, hj⟩, c⟩
        cases j <;> rfl
      exact g q q' (by rw [← ee, ← ee, e, e']) (by rw [← ee, e]; rfl)
    · exact (later i' iN' i iN c q' q el e' e).elim

end TwoStars
