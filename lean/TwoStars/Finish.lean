import TwoStars.Base

/-!
# The finish (section 1), in numbers only

A parent is known by its number (`u` is `0`, `v` is `M`, a cherry is its number), so what is left to place is a
multiset of pairs (number of the parent, number of the leaf).
-/

open Multiset

namespace TwoStars

variable (M : ℤ)

/-- the numbers used -/
def nums (E : Multiset (ℤ × ℤ)) : Multiset ℤ := E.map Prod.snd
/-- the lengths used -/
def lens (E : Multiset (ℤ × ℤ)) : Multiset ℤ := E.map fun e => |e.2 - e.1|

/-- half pair: the number `y` is used, with the length `y` (type u, `true`) or `M - y` (type v) -/
def hlen (h : ℤ × Bool) : ℤ := if h.2 then h.1 else M - h.1

/-- a step: it uses the numbers `Y` and the lengths `D` of the left-overs, and the half pairs `H` -/
structure Move (E : Multiset (ℤ × ℤ)) (Y D : Multiset ℤ) (H : Multiset (ℤ × Bool)) : Prop where
  nums : nums E = Y + H.map Prod.fst
  lens : lens E = D + H.map (hlen M)

variable {M}

theorem Move.zero : Move M 0 0 0 0 := ⟨rfl, rfl⟩

theorem Move.add {E E' Y Y' D D' H H'} (a : Move M E Y D H) (b : Move M E' Y' D' H') :
    Move M (E + E') (Y + Y') (D + D') (H + H') := by
  constructor
  · have h1 := a.nums
    have h2 := b.nums
    simp only [TwoStars.nums, Multiset.map_add] at *
    rw [h1, h2]; abel
  · have h1 := a.lens
    have h2 := b.lens
    simp only [TwoStars.lens, Multiset.map_add] at *
    rw [h1, h2]; abel

/-- the fold pair of a number -/
def canon (M y : ℤ) : ℤ := min y (M - y)

theorem canon_eq {x y : ℤ} : canon M x = canon M y ↔ x = y ∨ x + y = M := by
  unfold canon; omega

/-! ## The moves -/

/-- a cherry on `a ≥ M/2` -/
theorem cherry_hi {a y : ℤ} (h1 : 0 < y) (h2 : 0 < a - y) :
    Move M {(a, y), (a, a - y)} 0 0 {(y, true), (a - y, true)} := by
  constructor
  · simp [nums]
  · have e1 : |y - a| = a - y := by rw [abs_of_nonpos (by omega)]; omega
    have e2 : |a - y - a| = y := by rw [abs_of_nonpos (by omega)]; omega
    simp [lens, hlen, e1, e2, abs_of_pos h1]
    exact Multiset.pair_comm _ _

/-- a cherry on `a < M/2` -/
theorem cherry_lo {a y1 y2 : ℤ} (h : y1 + y2 = M + a) (h1 : y1 < M) (h2 : y2 < M) :
    Move M {(a, y1), (a, y2)} 0 0 {(y1, false), (y2, false)} := by
  constructor
  · simp [nums]
  · have e1 : |y1 - a| = M - y2 := by rw [abs_of_nonneg (by omega)]; omega
    have e2 : |y2 - a| = M - y1 := by rw [abs_of_nonneg (by omega)]; omega
    simp [lens, hlen, e1, e2]
    exact Multiset.pair_comm _ _

/-- the two edges on `a`, and the edge from `b` to `y0`: what every repair does -/
structure Core (M y0 d0 t a y1 b : ℤ) : Prop where
  a2 : 2 * a = M - d0 + t
  y12 : 2 * y1 = M + d0 + t
  t1 : 1 ≤ t
  td : t < M - d0
  d1 : 1 ≤ d0
  bt : b = y0 + t ∨ b = y0 - t

theorem Core.lens {y0 d0 t a y1 b : ℤ} (c : Core M y0 d0 t a y1 b) :
    |y1 - a| = d0 ∧ |t - a| = M - y1 ∧ |y0 - b| = t := by
  have := c.a2; have := c.y12; have := c.t1; have := c.td; have := c.d1
  refine ⟨?_, ?_, ?_⟩
  · rw [abs_of_nonneg (by omega)]; omega
  · rw [abs_of_nonpos (by omega)]; omega
  · rcases c.bt with h | h <;> subst h
    · rw [abs_of_nonpos (by omega)]; omega
    · rw [abs_of_nonneg (by omega)]; omega

/-- a repair with `b` even -/
theorem repair_even {y0 d0 t a y1 b h : ℤ} (c : Core M y0 d0 t a y1 b) (hb : b = 2 * h) (h0 : 0 ≤ h) :
    Move M {(a, y1), (a, t), (b, y0), (b, h)} {y0} {d0} {(y1, false), (t, true), (h, true)} := by
  obtain ⟨e1, e2, e3⟩ := c.lens
  constructor
  · simp only [nums, Multiset.insert_eq_cons, ← Multiset.singleton_add, Multiset.map_add,
      Multiset.map_singleton]
    abel
  · have e4 : |h - b| = h := by rw [abs_of_nonpos (by omega)]; omega
    simp only [TwoStars.lens, hlen, Multiset.insert_eq_cons, ← Multiset.singleton_add, Multiset.map_add,
      Multiset.map_singleton, e1, e2, e3, e4, if_true, Bool.false_eq_true, if_false]

/-- two repairs with `b` odd, `b < b'` -/
theorem repair_odd {y0 d0 t a y1 b y0' d0' t' a' y1' b' y3 y4 : ℤ} (c : Core M y0 d0 t a y1 b)
    (c' : Core M y0' d0' t' a' y1' b') (h3 : 2 * y3 = b + b') (h4 : 2 * y4 = b' - b ∨ 2 * y4 = b - b')
    (y40 : 0 < y4) (b0 : 0 ≤ b) (b0' : 0 ≤ b') :
    Move M ({(a, y1), (a, t), (b, y0), (b, if b < b' then y3 else y4)}
        + {(a', y1'), (a', t'), (b', y0'), (b', if b < b' then y4 else y3)})
      {y0, y0'} {d0, d0'} {(y1, false), (t, true), (y1', false), (t', true), (y3, true), (y4, true)} := by
  obtain ⟨e1, e2, e3⟩ := c.lens
  obtain ⟨f1, f2, f3⟩ := c'.lens
  by_cases o : b < b'
  · have g1 : |y3 - b| = y4 := by rw [abs_of_nonneg (by omega)]; omega
    have g2 : |y4 - b'| = y3 := by rw [abs_of_nonpos (by omega)]; omega
    simp only [if_pos o]
    constructor
    · simp only [nums, Multiset.insert_eq_cons, ← Multiset.singleton_add, Multiset.map_add,
        Multiset.map_singleton]
      abel
    · simp only [TwoStars.lens, hlen, Multiset.insert_eq_cons, ← Multiset.singleton_add, Multiset.map_add,
        Multiset.map_singleton, e1, e2, e3, f1, f2, f3, g1, g2, if_true,
        Bool.false_eq_true, if_false]
      abel
  · have g1 : |y4 - b| = y3 := by rw [abs_of_nonpos (by omega)]; omega
    have g2 : |y3 - b'| = y4 := by rw [abs_of_nonneg (by omega)]; omega
    simp only [if_neg o]
    constructor
    · simp only [nums, Multiset.insert_eq_cons, ← Multiset.singleton_add, Multiset.map_add,
        Multiset.map_singleton]
      abel
    · simp only [TwoStars.lens, hlen, Multiset.insert_eq_cons, ← Multiset.singleton_add, Multiset.map_add,
        Multiset.map_singleton, e1, e2, e3, f1, f2, f3, g1, g2, if_true,
        Bool.false_eq_true, if_false]
      abel

/-! ## Filling up: Lemma 1 -/

/-- the free numbers kept for the finish: whole fold pairs, inside `(0, M)`, without the middle -/
structure Zone (M : ℤ) (Z : Finset ℤ) : Prop where
  range : ∀ z ∈ Z, 0 < z ∧ z < M
  mirror : ∀ z ∈ Z, M - z ∈ Z
  mid : ∀ z ∈ Z, 2 * z ≠ M

/-- **Lemma 1.**  Once the steps have used up the left-overs, with half pairs in different fold pairs, the leaves of
`u` and `v` fill the rest. -/
theorem fill {Z Y0 D0 C : Finset ℤ} (zone : Zone M Z) {E : Multiset (ℤ × ℤ)} {H : Multiset (ℤ × Bool)}
    (mv : Move M E Y0.val D0.val H) (par : E.map Prod.fst = C.val + C.val)
    (HZ : ∀ h ∈ H, h.1 ∈ Z) (nd : (H.map fun h => canon M h.1).Nodup)
    (α β : ℕ) (count : α + β + 2 * C.card = Y0.card + Z.card)
    (hu : H.countP (fun h => h.2 = true) ≤ α) (even : Even (α - H.countP (fun h => h.2 = true)))
    (hv : H.countP (fun h => ¬ h.2 = true) ≤ β) :
    ∃ F : Multiset (ℤ × ℤ), nums F = Y0.val + Z.val ∧ lens F = D0.val + Z.val ∧
      F.map Prod.fst = replicate α 0 + replicate β M + C.val + C.val := by
  classical
  -- one representative of each fold pair
  set reps := Z.filter fun z => z < M - z with hreps
  have Zsplit : Z.val = reps.val + reps.val.map (fun p => M - p) := by
    have e : Z.filter (fun z => ¬ z < M - z) = reps.image (fun p => M - p) := by
      ext z
      simp only [hreps, Finset.mem_filter, Finset.mem_image]
      constructor
      · rintro ⟨hz, c⟩
        have := zone.mid z hz
        exact ⟨M - z, ⟨zone.mirror z hz, by omega⟩, by omega⟩
      · rintro ⟨p, ⟨hp, c⟩, rfl⟩
        exact ⟨zone.mirror p hp, by omega⟩
    have i : (reps.image fun p => M - p).val = reps.val.map (fun p => M - p) :=
      Finset.image_val_of_injOn fun a _ b _ (h : M - a = M - b) => by omega
    rw [← i, ← e, hreps]
    exact (Multiset.filter_add_not (fun z => z < M - z) Z.val).symm
  -- the touched fold pairs
  set T : Finset ℤ := ⟨H.map fun h => canon M h.1, nd⟩ with hT
  have Tsub : T ⊆ reps := by
    intro p hp
    obtain ⟨h, hh, rfl⟩ := Multiset.mem_map.1 hp
    have hz := HZ h hh
    have := zone.mid _ hz
    rw [hreps, Finset.mem_filter]
    unfold canon
    rcases le_total h.1 (M - h.1) with c | c
    · rw [min_eq_left c]; exact ⟨hz, by omega⟩
    · rw [min_eq_right c]; exact ⟨zone.mirror _ hz, by omega⟩
  -- a touched pair is the half pair's number and its mirror
  have both : ∀ K : Multiset (ℤ × Bool),
      K.map Prod.fst + K.map (fun h => M - h.1)
        = K.map (fun h => canon M h.1) + K.map (fun h => M - canon M h.1) := by
    intro K
    induction K using Multiset.induction with
    | empty => rfl
    | cons h K ih =>
      have one : ({h.1} : Multiset ℤ) + {M - h.1} = {canon M h.1} + {M - canon M h.1} := by
        unfold canon
        rcases le_total h.1 (M - h.1) with c | c
        · rw [min_eq_left c]
        · rw [min_eq_right c, show M - (M - h.1) = h.1 by omega, add_comm]
      simp only [← Multiset.singleton_add, Multiset.map_add, Multiset.map_singleton]
      calc {h.1} + K.map Prod.fst + ({M - h.1} + K.map fun h => M - h.1)
          = ({h.1} + {M - h.1}) + (K.map Prod.fst + K.map fun h => M - h.1) := by abel
        _ = ({canon M h.1} + {M - canon M h.1})
            + (K.map (fun h => canon M h.1) + K.map fun h => M - canon M h.1) := by rw [one, ih]
        _ = _ := by abel
  set U := reps \ T with hU
  have repsTU : reps.val = T.val + U.val := by
    have : T.disjUnion U (by rw [hU]; exact Finset.disjoint_sdiff) = reps := by
      rw [Finset.disjUnion_eq_union, hU]
      exact Finset.union_sdiff_of_subset Tsub
    rw [← this]; rfl
  have cardE : E.card = 2 * C.card := by
    have := congrArg Multiset.card par
    simp only [Multiset.card_map, Multiset.card_add, Finset.card_val] at this
    omega
  have cardH : E.card = Y0.card + H.card := by
    have := congrArg Multiset.card mv.nums
    simp only [nums, Multiset.card_map, Multiset.card_add, Finset.card_val] at this
    exact this
  have cardZ : Z.card = 2 * reps.card := by
    have := congrArg Multiset.card Zsplit
    simp only [Multiset.card_add, Multiset.card_map, Finset.card_val] at this
    omega
  have cardT : T.card = H.card := by
    change (H.map fun h => canon M h.1).card = H.card
    exact Multiset.card_map _ _
  have cardU : U.card + H.card = reps.card := by
    rw [← cardT, hU]; exact Finset.card_sdiff_add_card_eq_card Tsub
  have cardHuv : H.card = H.countP (fun h => h.2 = true) + H.countP (fun h => ¬ h.2 = true) :=
    Multiset.card_eq_countP_add_countP _ _
  set a := H.countP (fun h => h.2 = true) with ha
  set b := H.countP (fun h => ¬ h.2 = true) with hb
  obtain ⟨j, hj⟩ := even
  have jU : j ≤ U.card := by omega
  obtain ⟨U1, U1s, U1c⟩ := Finset.exists_subset_card_eq jU
  set U2 := U \ U1 with hU2
  have UU : U.val = U1.val + U2.val := by
    have : U1.disjUnion U2 (by rw [hU2]; exact Finset.disjoint_sdiff) = U := by
      rw [Finset.disjUnion_eq_union, hU2]
      exact Finset.union_sdiff_of_subset U1s
    rw [← this]; rfl
  have U2c : U2.card + j = U.card := by rw [← U1c, hU2]; exact Finset.card_sdiff_add_card_eq_card U1s
  -- the leaves
  set F1 : Multiset (ℤ × ℤ) := H.map fun h => (if h.2 then 0 else M, M - h.1) with hF1
  set F2 : Multiset (ℤ × ℤ) := U1.val.map (fun p => (0, p)) + U1.val.map (fun p => (0, M - p)) with hF2
  set F3 : Multiset (ℤ × ℤ) := U2.val.map (fun p => (M, p)) + U2.val.map (fun p => (M, M - p)) with hF3
  have pos : ∀ p ∈ reps, 0 < p ∧ p < M := fun p hp => zone.range p (Finset.mem_filter.1 hp).1
  have Ureps : ∀ p ∈ U, p ∈ reps := fun p hp => (Finset.mem_sdiff.1 hp).1
  have l1 : lens F1 = H.map (fun h => M - hlen M h) := by
    rw [lens, hF1, Multiset.map_map]
    refine Multiset.map_congr rfl fun h hh => ?_
    have := zone.range _ (HZ h hh)
    cases h2 : h.2
    · simp only [Function.comp, h2, hlen, Bool.false_eq_true, if_false]
      rw [abs_of_nonpos (by omega)]; omega
    · simp only [Function.comp, h2, hlen, if_true]
      rw [abs_of_nonneg (by omega)]; omega
  have l2 : lens F2 = U1.val + U1.val.map (fun p => M - p) := by
    rw [lens, hF2, Multiset.map_add, Multiset.map_map, Multiset.map_map]
    congr 1
    · conv_rhs => rw [← Multiset.map_id U1.val]
      refine Multiset.map_congr rfl fun p hp => ?_
      have := pos p (Ureps p (U1s hp))
      simp only [Function.comp, id]
      rw [abs_of_nonneg (by omega)]; omega
    · refine Multiset.map_congr rfl fun p hp => ?_
      have := pos p (Ureps p (U1s hp))
      simp only [Function.comp]
      rw [abs_of_nonneg (by omega)]; omega
  have l3 : lens F3 = U2.val + U2.val.map (fun p => M - p) := by
    rw [lens, hF3, Multiset.map_add, Multiset.map_map, Multiset.map_map, add_comm]
    congr 1
    · conv_rhs => rw [← Multiset.map_id U2.val]
      refine Multiset.map_congr rfl fun p hp => ?_
      have := pos p (Ureps p (Finset.mem_sdiff.1 (show p ∈ U2 from hp)).1)
      simp only [Function.comp, id]
      rw [abs_of_nonpos (by omega)]; omega
    · refine Multiset.map_congr rfl fun p hp => ?_
      have := pos p (Ureps p (Finset.mem_sdiff.1 (show p ∈ U2 from hp)).1)
      simp only [Function.comp]
      rw [abs_of_nonpos (by omega)]; omega
  have hl : H.map (hlen M) + H.map (fun h => M - hlen M h)
      = H.map Prod.fst + H.map (fun h => M - h.1) := by
    clear_value a b
    induction H using Multiset.induction_on with
    | empty => rfl
    | cons h K _ =>
      have gen : ∀ L : Multiset (ℤ × Bool), L.map (hlen M) + L.map (fun h => M - hlen M h)
          = L.map Prod.fst + L.map (fun h => M - h.1) := by
        intro L
        induction L using Multiset.induction with
        | empty => rfl
        | cons x L ih =>
          have one : ({hlen M x} : Multiset ℤ) + {M - hlen M x} = {x.1} + {M - x.1} := by
            unfold hlen
            cases x.2
            · simp only [Bool.false_eq_true, if_false]
              rw [show M - (M - x.1) = x.1 by omega, add_comm]
            · simp
          simp only [← Multiset.singleton_add, Multiset.map_add, Multiset.map_singleton]
          calc {hlen M x} + L.map (hlen M) + ({M - hlen M x} + L.map fun h => M - hlen M h)
              = ({hlen M x} + {M - hlen M x}) + (L.map (hlen M) + L.map fun h => M - hlen M h) := by abel
            _ = ({x.1} + {M - x.1}) + (L.map Prod.fst + L.map fun h => M - h.1) := by rw [one, ih]
            _ = _ := by abel
      exact gen _
  have Zfinal : Z.val = (H.map Prod.fst + H.map (fun h => M - h.1))
      + (U1.val + U1.val.map (fun p => M - p)) + (U2.val + U2.val.map (fun p => M - p)) := by
    rw [Zsplit, repsTU, UU, both]
    have Tv : T.val = H.map (fun h => canon M h.1) := rfl
    have Tm : T.val.map (fun p => M - p) = H.map (fun h => M - canon M h.1) := by
      rw [Tv, Multiset.map_map]; rfl
    simp only [Multiset.map_add]
    rw [Tm, Tv]
    abel
  have F1n : nums F1 = H.map (fun h => M - h.1) := by rw [nums, hF1, Multiset.map_map]; rfl
  have F2n : nums F2 = U1.val + U1.val.map (fun p => M - p) := by
    rw [nums, hF2, Multiset.map_add, Multiset.map_map, Multiset.map_map]
    exact congrArg₂ (· + ·) (Multiset.map_id _) rfl
  have F3n : nums F3 = U2.val + U2.val.map (fun p => M - p) := by
    rw [nums, hF3, Multiset.map_add, Multiset.map_map, Multiset.map_map]
    exact congrArg₂ (· + ·) (Multiset.map_id _) rfl
  refine ⟨E + F1 + F2 + F3, ?_, ?_, ?_⟩
  · have e : nums (E + F1 + F2 + F3) = nums E + nums F1 + nums F2 + nums F3 := by
      simp only [nums, Multiset.map_add]
    rw [e, mv.nums, F1n, F2n, F3n, Zfinal]
    abel
  · have e : lens (E + F1 + F2 + F3) = lens E + lens F1 + lens F2 + lens F3 := by
      simp only [lens, Multiset.map_add]
    rw [e, mv.lens, l1, l2, l3, Zfinal, ← hl]
    abel
  · have p1 : F1.map Prod.fst = replicate a 0 + replicate b M := by
      have gen : ∀ L : Multiset (ℤ × Bool), L.map (fun h => if h.2 then (0:ℤ) else M)
          = replicate (L.countP (fun h => h.2 = true)) 0 + replicate (L.countP (fun h => ¬ h.2 = true)) M := by
        intro L
        induction L using Multiset.induction with
        | empty => rfl
        | cons x L ih =>
          rw [Multiset.map_cons, ih]
          cases x2 : x.2
          · rw [Multiset.countP_cons_of_neg (p := fun h : ℤ × Bool => h.2 = true) _ (by simp [x2]),
              Multiset.countP_cons_of_pos (p := fun h : ℤ × Bool => ¬ h.2 = true) _ (by simp [x2]),
              Multiset.replicate_succ, Multiset.add_cons]
            rfl
          · rw [Multiset.countP_cons_of_pos (p := fun h : ℤ × Bool => h.2 = true) _ x2,
              Multiset.countP_cons_of_neg (p := fun h : ℤ × Bool => ¬ h.2 = true) _ (by simp [x2]),
              Multiset.replicate_succ, Multiset.cons_add]
            rfl
      rw [hF1, Multiset.map_map]
      exact gen H
    have p2 : F2.map Prod.fst = replicate (2 * j) 0 := by
      rw [hF2, Multiset.map_add, Multiset.map_map, Multiset.map_map]
      simp only [Function.comp_def, Multiset.map_const', Finset.card_val, U1c, two_mul, Multiset.replicate_add]
    have p3 : F3.map Prod.fst = replicate (2 * U2.card) M := by
      rw [hF3, Multiset.map_add, Multiset.map_map, Multiset.map_map]
      simp only [Function.comp_def, Multiset.map_const', Finset.card_val, two_mul, Multiset.replicate_add]
    have αe : α = a + 2 * j := by omega
    have βe : β = b + 2 * U2.card := by omega
    rw [Multiset.map_add, Multiset.map_add, Multiset.map_add, par, p1, p2, p3, αe, βe]
    simp only [Multiset.replicate_add]
    abel

end TwoStars
