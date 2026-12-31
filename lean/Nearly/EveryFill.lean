import Mathlib
import Nearly.EveryCount

/-!
# Every tree: the choice of sides, and the three counts

`notes/proofs/every_tree_B_31dec.md`, sections 1 to 3.
-/

open SimpleGraph Finset

namespace Nearly

theorem sum_pairs (g : ℕ → ℕ) (κ : ℕ) :
    ∑ i ∈ range (2 * κ), g i = ∑ j ∈ range κ, (g (2 * j) + g (2 * j + 1)) := by
  induction κ with
  | zero => simp
  | succ κ ih =>
    rw [show 2 * (κ + 1) = 2 * κ + 1 + 1 by ring, sum_range_succ, sum_range_succ, ih, sum_range_succ]
    ring

set_option maxHeartbeats 1600000 in
/-- From pieces in a good order to a numbering. -/
theorem fill {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj] {n : ℕ}
    (hn : Fintype.card V = n) (hE : G.edgeFinset.card = n - 1)
    (C : Finset V) (h k M : ℕ) (hM : M + C.card = n) (σ1 : 1 ≤ C.card) (h1 : 1 ≤ h) (k1 : 1 ≤ k)
    (piece : V → ℕ) (hk : ∀ v ∉ C, piece v < k)
    (A : ℕ → ℕ) (hA : ∀ i, A i = (univ.filter fun u => u ∉ C ∧ piece u < i).card)
    (size : ∀ i < k, A i < A (i + 1) ∧ A (i + 1) ≤ A i + h) (size' : ∀ i, k ≤ i → A (i + 1) = A i)
    (order : ∀ i ≤ k, i * M + k ≤ k * A i + M ∧ k * A i + M ≤ i * M + h * k)
    (col : V → Bool) (par : V → V) (I : Finset V)
    (hI : ∀ v ∈ I, G.Adj v (par v) ∧ v ∉ C ∧ par v ∉ C ∧ piece (par v) = piece v ∧ col v ≠ col (par v))
    (Iinj : Set.InjOn (fun v => s(v, par v)) I)
    (Icard : ∀ i ≤ k, (I.filter fun v => piece v < i).card + i = A i)
    (q c : ℕ → V) (hq : ∀ i < k, G.Adj (q i) (c i) ∧ q i ∉ C ∧ c i ∈ C ∧ piece (q i) = i) :
    ∃ f : V ≃ Fin n, ∀ t ≤ n - 1,
      2 * t ≤ 2 * (G.edgeFinset.filter fun d => len f d ≤ t).card + (5 * h + 1 + 2 * C.card) ∧
      2 * (G.edgeFinset.filter fun d => len f d ≤ t).card ≤ 2 * t + (5 * h + 1 + 2 * C.card) := by
  set σ := C.card with hσ
  -- sizes
  have A0 : A 0 = 0 := by
    rw [hA, card_eq_zero]
    exact filter_eq_empty_iff.2 fun u _ h => absurd h.2 (Nat.not_lt_zero _)
  have Ak : A k = M := by
    have : (univ.filter fun u => u ∉ C ∧ piece u < k) = univ \ C := by
      ext u
      rw [mem_filter, mem_sdiff]
      exact ⟨fun h => ⟨h.1, h.2.1⟩, fun h => ⟨h.1, h.2, hk u h.2⟩⟩
    rw [hA, this, card_sdiff_of_subset (subset_univ _), card_univ, hn]
    omega
  have Amono : Monotone A := by
    intro a b hab
    rw [hA, hA]
    refine card_le_card fun u hu => ?_
    rw [mem_filter] at hu ⊢
    exact ⟨hu.1, hu.2.1, lt_of_lt_of_le hu.2.2 hab⟩
  -- the signed excess of the colour of the contact in a piece
  set same : ℕ → ℕ := fun i => (univ.filter fun u => (u ∉ C ∧ piece u = i) ∧ col u = col (q i)).card with hsame
  set other : ℕ → ℕ := fun i => (univ.filter fun u => (u ∉ C ∧ piece u = i) ∧ ¬ col u = col (q i)).card
    with hother
  have step : ∀ (p : V → Prop) [DecidablePred p] (i : ℕ),
      (univ.filter fun u => u ∉ C ∧ p u ∧ piece u < i + 1).card
        = (univ.filter fun u => u ∉ C ∧ p u ∧ piece u < i).card
          + (univ.filter fun u => (u ∉ C ∧ piece u = i) ∧ p u).card := by
    intro p _ i
    rw [count_split univ (fun u => u ∉ C ∧ p u ∧ piece u < i + 1) (fun u => piece u < i)]
    congr 1
    · refine congrArg card (filter_congr fun u _ => ?_)
      constructor
      · rintro ⟨⟨a, b, -⟩, d⟩; exact ⟨a, b, d⟩
      · rintro ⟨a, b, d⟩; exact ⟨⟨a, b, by omega⟩, d⟩
    · refine congrArg card (filter_congr fun u _ => ?_)
      constructor
      · rintro ⟨⟨a, b, d⟩, e⟩; exact ⟨⟨a, by omega⟩, b⟩
      · rintro ⟨⟨a, d⟩, b⟩; exact ⟨⟨a, b, by omega⟩, by omega⟩
  have pieceSize : ∀ i, same i + other i ≤ h := by
    intro i
    have e : same i + other i = (univ.filter fun u => u ∉ C ∧ piece u = i).card := by
      rw [count_split univ (fun u => u ∉ C ∧ piece u = i) (fun u => col u = col (q i))]
    have s := step (fun _ => True) i
    simp only [true_and, and_true] at s
    rw [← hA, ← hA] at s
    rcases lt_or_ge i k with hi | hi
    · have := (size i hi).2
      omega
    · have := size' i hi
      omega
  -- choose the sides pair by pair, keeping the difference small
  set δ : ℕ → ℤ := fun j => ((same (2 * j) : ℤ) - other (2 * j)) - ((same (2 * j + 1) : ℤ) - other (2 * j + 1))
    with hδ
  set D : ℕ → ℤ := fun j => Nat.rec 0 (fun j d => if d * δ j ≤ 0 then d + δ j else d - δ j) j with hD
  have D0 : D 0 = 0 := rfl
  have Ds : ∀ j, D (j + 1) = if D j * δ j ≤ 0 then D j + δ j else D j - δ j := fun _ => rfl
  have δle : ∀ j, -(2 * h : ℤ) ≤ δ j ∧ δ j ≤ 2 * h := by
    intro j
    have a := pieceSize (2 * j)
    have b := pieceSize (2 * j + 1)
    simp only [hδ]
    omega
  have Dle : ∀ j, -(2 * h : ℤ) ≤ D j ∧ D j ≤ 2 * h := by
    intro j
    induction j with
    | zero => rw [D0]; omega
    | succ j ih =>
      have a := δle j
      rw [Ds]
      split_ifs with s
      · rcases mul_nonpos_iff.1 s with s | s <;> omega
      · rcases mul_pos_iff.1 (not_le.1 s) with s | s <;> omega
  set sw : ℕ → Prop := fun j => D j * δ j ≤ 0 with hsw
  set flip : ℕ → Bool := fun i =>
    if i % 2 = 0 then (if sw (i / 2) then col (q i) else !col (q i))
    else (if sw (i / 2) then !col (q i) else col (q i)) with hflip
  have flip0 : ∀ j, flip (2 * j) = if sw j then col (q (2 * j)) else !col (q (2 * j)) := by
    intro j
    simp only [hflip]
    rw [if_pos (by omega), show 2 * j / 2 = j by omega]
  have flip1 : ∀ j, flip (2 * j + 1) = if sw j then !col (q (2 * j + 1)) else col (q (2 * j + 1)) := by
    intro j
    simp only [hflip]
    rw [if_neg (by omega), show (2 * j + 1) / 2 = j by omega]
  set left : V → Prop := fun v => col v = flip (piece v) with hleft
  obtain ⟨f, fC, fL, fR⟩ := both_ends C left piece k hk hn
  refine ⟨f, fun t ht => ?_⟩
  set AL : ℕ → ℕ := fun i => (univ.filter fun u => u ∉ C ∧ left u ∧ piece u < i).card with hAL
  set AR : ℕ → ℕ := fun i => (univ.filter fun u => u ∉ C ∧ ¬ left u ∧ piece u < i).card with hAR
  have ALR : ∀ i, AL i + AR i = A i := by
    intro i
    rw [hA, count_split univ (fun u => u ∉ C ∧ piece u < i) left]
    congr 1 <;> exact congrArg card (filter_congr fun u _ => by tauto)
  have ALm : Monotone AL := fun a b hab => card_le_card fun u hu => by
    rw [mem_filter] at hu ⊢
    exact ⟨hu.1, hu.2.1, hu.2.2.1, lt_of_lt_of_le hu.2.2.2 hab⟩
  have ARm : Monotone AR := fun a b hab => card_le_card fun u hu => by
    rw [mem_filter] at hu ⊢
    exact ⟨hu.1, hu.2.1, hu.2.2.1, lt_of_lt_of_le hu.2.2.2 hab⟩
  -- the left and right parts of one piece
  have lc : ∀ i, (univ.filter fun u => (u ∉ C ∧ piece u = i) ∧ left u).card
      = (univ.filter fun u => (u ∉ C ∧ piece u = i) ∧ col u = flip i).card := by
    intro i
    refine congrArg card (filter_congr fun u _ => and_congr_right fun hu => ?_)
    simp only [hleft, hu.2]
  have rc : ∀ i, (univ.filter fun u => (u ∉ C ∧ piece u = i) ∧ ¬ left u).card
      = (univ.filter fun u => (u ∉ C ∧ piece u = i) ∧ ¬ col u = flip i).card := by
    intro i
    refine congrArg card (filter_congr fun u _ => and_congr_right fun hu => ?_)
    simp only [hleft, hu.2]
  have flipped : ∀ i (b : Bool),
      (univ.filter fun u => (u ∉ C ∧ piece u = i) ∧ col u = !b).card
        = (univ.filter fun u => (u ∉ C ∧ piece u = i) ∧ ¬ col u = b).card ∧
      (univ.filter fun u => (u ∉ C ∧ piece u = i) ∧ ¬ col u = !b).card
        = (univ.filter fun u => (u ∉ C ∧ piece u = i) ∧ col u = b).card := by
    intro i b
    constructor <;> refine congrArg card (filter_congr fun u _ => and_congr_right fun _ => ?_) <;>
      cases col u <;> cases b <;> simp
  have diff : ∀ j, (AL (2 * j) : ℤ) - AR (2 * j) = D j := by
    intro j
    induction j with
    | zero =>
      have := ALR 0
      rw [A0] at this
      rw [D0, Nat.mul_zero]; omega
    | succ j ih =>
      have l1 := step left (2 * j)
      have l2 := step left (2 * j + 1)
      have r1 := step (fun u => ¬ left u) (2 * j)
      have r2 := step (fun u => ¬ left u) (2 * j + 1)
      rw [lc] at l1 l2
      rw [rc] at r1 r2
      rw [flip0] at l1 r1
      rw [flip1] at l2 r2
      change AL (2 * j + 1) = AL (2 * j) + _ at l1
      change AL (2 * j + 1 + 1) = AL (2 * j + 1) + _ at l2
      change AR (2 * j + 1) = AR (2 * j) + _ at r1
      change AR (2 * j + 1 + 1) = AR (2 * j + 1) + _ at r2
      rw [show 2 * (j + 1) = 2 * j + 1 + 1 by ring, Ds]
      have d : δ j = ((same (2 * j) : ℤ) - other (2 * j)) - ((same (2 * j + 1) : ℤ) - other (2 * j + 1)) := rfl
      by_cases s : sw j
      · rw [if_pos s] at l1 r1 l2 r2
        rw [(flipped _ _).1] at l2
        rw [(flipped _ _).2] at r2
        change _ = _ + same (2 * j) at l1
        change _ = _ + other (2 * j) at r1
        change _ = _ + other (2 * j + 1) at l2
        change _ = _ + same (2 * j + 1) at r2
        rw [if_pos (show D j * δ j ≤ 0 from s), d]
        omega
      · rw [if_neg s] at l1 r1 l2 r2
        rw [(flipped _ _).1] at l1
        rw [(flipped _ _).2] at r1
        change _ = _ + other (2 * j) at l1
        change _ = _ + same (2 * j) at r1
        change _ = _ + same (2 * j + 1) at l2
        change _ = _ + other (2 * j + 1) at r2
        rw [if_neg (show ¬ D j * δ j ≤ 0 from s), d]
        omega
  have ALk : AL k + AR k = M := by rw [ALR, Ak]
  -- the lengths of the edges inside pieces
  have inside : ∀ v ∈ I, M + 1 ≤ len f s(v, par v) + A (piece v + 1) ∧ len f s(v, par v) + A (piece v) + 1 ≤ M := by
    intro v hv
    obtain ⟨-, vC, pC, pp, cc⟩ := hI v hv
    have key : ∀ a b : V, a ∉ C → b ∉ C → piece a = piece v → piece b = piece v → left a → ¬ left b →
        M + 1 ≤ Nat.dist (f a) (f b) + A (piece v + 1) ∧ Nat.dist (f a) (f b) + A (piece v) + 1 ≤ M := by
      intro a b aC bC pa pb la lb
      have x := fL a aC la
      have y := fR b bC lb
      rw [pa] at x
      rw [pb] at y
      change σ + AL (piece v) ≤ _ ∧ _ < σ + AL (piece v + 1) at x
      change n ≤ _ + AR (piece v + 1) ∧ _ + AR (piece v) < n at y
      have pk : piece v + 1 ≤ k := hk v vC
      have m1 := ALm pk
      have m2 := ARm pk
      have e1 := ALR (piece v)
      have e2 := ALR (piece v + 1)
      rw [Nat.dist_eq_sub_of_le (by omega)]
      omega
    have ne : left v ↔ ¬ left (par v) := by
      simp only [hleft, pp]
      revert cc
      cases col v <;> cases col (par v) <;> cases flip (piece v) <;> simp
    rw [len_mk]
    by_cases l : left v
    · exact key v (par v) vC pC rfl pp l (ne.1 l)
    · rw [Nat.dist_comm]
      exact key (par v) v pC vC pp rfl (not_not.1 fun h => l (ne.2 h)) l
  -- the lengths of the chosen edges
  have chL : ∀ i < k, left (q i) →
      AL i + 1 ≤ len f s(q i, c i) ∧ len f s(q i, c i) + 1 ≤ σ + AL (i + 1) := by
    intro i hi l
    obtain ⟨-, qC, cC, pq⟩ := hq i hi
    have x := fL _ qC l
    rw [pq] at x
    change σ + AL i ≤ _ ∧ _ < σ + AL (i + 1) at x
    have y := fC _ cC
    rw [len_mk, Nat.dist_comm, Nat.dist_eq_sub_of_le (by omega)]
    omega
  have chR : ∀ i < k, ¬ left (q i) →
      M + 1 ≤ len f s(q i, c i) + AR (i + 1) ∧ len f s(q i, c i) + AR i + 1 ≤ M + σ := by
    intro i hi l
    obtain ⟨-, qC, cC, pq⟩ := hq i hi
    have y := fR _ qC l
    rw [pq] at y
    change n ≤ _ + AR (i + 1) ∧ _ + AR i < n at y
    have x := fC _ cC
    have m := ARm (show i + 1 ≤ k from hi)
    rw [len_mk, Nat.dist_comm, Nat.dist_eq_sub_of_le (by omega)]
    omega
  -- the three kinds of edges
  set N1 := (I.filter fun v => t < len f s(v, par v)).card with hN1
  set N2 := ((range k).filter fun i => t < len f s(q i, c i)).card with hN2
  set L := (G.edgeFinset.filter fun d => len f d ≤ t).card with hL
  have Ic : I.card + k = M := by
    have h := Icard k le_rfl
    rw [filter_true_of_mem fun v hv => hk v (hI v hv).2.1, Ak] at h
    exact h
  have total : L + N1 + N2 ≤ n - 1 ∧ n - 1 ≤ L + N1 + N2 + (σ - 1) := by
    set E1 := I.image fun v => s(v, par v) with hE1
    set E2 := (range k).image fun i => s(q i, c i) with hE2
    have inj2 : Set.InjOn (fun i => s(q i, c i)) (range k) := by
      intro i hi j hj e
      rw [coe_range] at hi hj
      have a := hq i hi
      have b := hq j hj
      rcases Sym2.eq_iff.1 e with e | e
      · rw [← a.2.2.2, ← b.2.2.2, e.1]
      · exact absurd (e.1 ▸ b.2.2.1) a.2.1
    have disj : Disjoint E1 E2 := by
      rw [Finset.disjoint_left]
      intro d d1 d2
      obtain ⟨v, hv, rfl⟩ := mem_image.1 d1
      obtain ⟨i, hi, e⟩ := mem_image.1 d2
      have a := hq i (mem_range.1 hi)
      have b := hI v hv
      rcases Sym2.eq_iff.1 e with e | e
      · exact b.2.2.1 (e.2 ▸ a.2.2.1)
      · exact b.2.1 (e.2 ▸ a.2.2.1)
    have sub : E1 ∪ E2 ⊆ G.edgeFinset := by
      refine union_subset (fun d hd => ?_) (fun d hd => ?_)
      · obtain ⟨v, hv, rfl⟩ := mem_image.1 hd
        rw [mem_edgeFinset, mem_edgeSet]; exact (hI v hv).1
      · obtain ⟨i, hi, rfl⟩ := mem_image.1 hd
        rw [mem_edgeFinset, mem_edgeSet]; exact (hq i (mem_range.1 hi)).1
    set R := G.edgeFinset \ (E1 ∪ E2) with hR
    have cards : R.card + (I.card + k) = n - 1 := by
      have := card_sdiff_add_card_eq_card sub
      rw [card_union_of_disjoint disj, card_image_of_injOn Iinj, card_image_of_injOn inj2, card_range, hE]
        at this
      exact this
    have long : (G.edgeFinset.filter fun d => t < len f d).card
        = N1 + N2 + (R.filter fun d => t < len f d).card := by
      have e : G.edgeFinset = (E1 ∪ E2) ∪ R := (union_sdiff_of_subset sub).symm
      rw [e, filter_union, card_union_of_disjoint (disjoint_filter_filter (disjoint_sdiff_self_right)),
        filter_union, card_union_of_disjoint (disjoint_filter_filter disj)]
      congr 2
      · rw [filter_image, card_image_of_injOn (Iinj.mono (coe_subset.2 (filter_subset _ _)))]
      · rw [filter_image, card_image_of_injOn (inj2.mono (coe_subset.2 (filter_subset _ _)))]
    have both : L + (G.edgeFinset.filter fun d => t < len f d).card = n - 1 := by
      have h := card_filter_add_card_filter_not (s := G.edgeFinset) (fun d => len f d ≤ t)
      rw [hE] at h
      rw [hL, ← h]
      congr 1
      exact congrArg card (filter_congr fun d _ => not_le.symm)
    have r := card_filter_le R (fun d => t < len f d)
    omega
  -- the average size of a piece
  have kR : (0 : ℝ) < k := by exact_mod_cast k1
  set m : ℝ := M / k with hm
  have mk : m * k = M := by rw [hm]; exact div_mul_cancel₀ _ kR.ne'
  have Mk : k ≤ M := by omega
  have m1 : 1 ≤ m := by
    rw [hm, le_div_iff₀ kR, one_mul]; exact_mod_cast Mk
  have mh : m ≤ h := by
    have := (order 0 (Nat.zero_le _)).2
    rw [A0] at this
    rw [hm, div_le_iff₀ kR]
    exact_mod_cast (show M ≤ h * k by omega)
  have m0 : 0 < m := lt_of_lt_of_le one_pos m1
  have ordR : ∀ i ≤ k, (i : ℝ) * m - m + 1 ≤ A i ∧ (A i : ℝ) ≤ i * m + h - m := by
    intro i hi
    obtain ⟨a, b⟩ := order i hi
    have a : (i : ℝ) * M + k ≤ k * A i + M := by exact_mod_cast a
    have b : (k : ℝ) * A i + M ≤ i * M + h * k := by exact_mod_cast b
    rw [← mk] at a b
    constructor
    · exact le_of_mul_le_mul_right (by nlinarith) kR
    · exact le_of_mul_le_mul_right (by nlinarith) kR
  have σR : (1 : ℝ) ≤ σ := by exact_mod_cast σ1
  have hR1 : (1 : ℝ) ≤ h := by exact_mod_cast h1
  set x : ℝ := (M : ℝ) - t with hx
  set g : ℝ := (3 * h - 1) / 2 with hg
  -- (1): both ends fill evenly
  set κ := k / 2 with hκ
  have κ2 : 2 * κ ≤ k := by omega
  have κ3 : k ≤ 2 * κ + 1 := by omega
  have even : ∀ j ≤ κ, ((j : ℝ) * m - g ≤ AL (2 * j) ∧ (AL (2 * j) : ℝ) ≤ j * m + g) ∧
      ((j : ℝ) * m - g ≤ AR (2 * j) ∧ (AR (2 * j) : ℝ) ≤ j * m + g) := by
    intro j hj
    have o := ordR (2 * j) (by omega)
    push_cast at o
    have s : (AL (2 * j) : ℝ) + AR (2 * j) = A (2 * j) := by exact_mod_cast ALR (2 * j)
    have d : (AL (2 * j) : ℝ) - AR (2 * j) = (D j : ℝ) := by exact_mod_cast diff j
    have d1 : (-(2 * h) : ℝ) ≤ D j := by exact_mod_cast (Dle j).1
    have d2 : (D j : ℝ) ≤ 2 * h := by exact_mod_cast (Dle j).2
    refine ⟨⟨?_, ?_⟩, ?_, ?_⟩ <;> rw [hg] <;> linarith [o.1, o.2]
  -- the chosen edges
  set lf : ℕ → ℕ := fun j => if sw j then 2 * j else 2 * j + 1 with hlf
  set rt : ℕ → ℕ := fun j => if sw j then 2 * j + 1 else 2 * j with hrt
  have lfp : ∀ j < κ, lf j < k ∧ 2 * j ≤ lf j ∧ lf j + 1 ≤ 2 * (j + 1) ∧ left (q (lf j)) := by
    intro j hj
    have e : piece (q (lf j)) = lf j ∧ lf j < k ∧ 2 * j ≤ lf j ∧ lf j + 1 ≤ 2 * (j + 1) := by
      have : lf j < k ∧ 2 * j ≤ lf j ∧ lf j + 1 ≤ 2 * (j + 1) := by
        simp only [hlf]; split_ifs <;> omega
      exact ⟨(hq _ this.1).2.2.2, this⟩
    refine ⟨e.2.1, e.2.2.1, e.2.2.2, ?_⟩
    change col (q (lf j)) = flip (piece (q (lf j)))
    rw [e.1]
    simp only [hlf]
    split_ifs with s
    · rw [flip0, if_pos s]
    · rw [flip1, if_neg s]
  have rtp : ∀ j < κ, rt j < k ∧ 2 * j ≤ rt j ∧ rt j + 1 ≤ 2 * (j + 1) ∧ ¬ left (q (rt j)) := by
    intro j hj
    have e : rt j < k ∧ 2 * j ≤ rt j ∧ rt j + 1 ≤ 2 * (j + 1) := by
      simp only [hrt]; split_ifs <;> omega
    refine ⟨e.1, e.2.1, e.2.2, ?_⟩
    change ¬ col (q (rt j)) = flip (piece (q (rt j)))
    rw [(hq _ e.1).2.2.2]
    simp only [hrt]
    split_ifs with s
    · rw [flip1, if_pos s]; cases col (q (2 * j + 1)) <;> simp
    · rw [flip0, if_neg s]; cases col (q (2 * j)) <;> simp
  set long : ℕ → Prop := fun i => t < len f s(q i, c i) with hlong
  set H := ((range κ).filter fun j => long (rt j)).card with hH
  set Gc := ((range κ).filter fun j => ¬ long (lf j)).card with hGc
  have N2e : N2 + Gc = H + κ + ((range k).filter fun i => long i ∧ ¬ i < 2 * κ).card := by
    have a : N2 = ((range (2 * κ)).filter long).card + ((range k).filter fun i => long i ∧ ¬ i < 2 * κ).card := by
      change ((range k).filter long).card = _
      rw [count_split (range k) long (fun i => i < 2 * κ)]
      congr 2
      ext i
      simp only [mem_filter, mem_range]
      exact ⟨fun h => ⟨h.2.2, h.2.1⟩, fun h => ⟨by omega, h.2, h.1⟩⟩
    have b : ((range (2 * κ)).filter long).card
        = H + ((range κ).filter fun j => long (lf j)).card := by
      rw [hH]
      simp only [card_filter]
      rw [sum_pairs, ← sum_add_distrib]
      refine sum_congr rfl fun j _ => ?_
      by_cases s : sw j
      · simp only [hlf, hrt, if_pos s]; exact Nat.add_comm _ _
      · simp only [hlf, hrt, if_neg s]
    have d : ((range κ).filter fun j => long (lf j)).card + Gc = κ := by
      have := card_filter_add_card_filter_not (s := range κ) (fun j => long (lf j))
      rwa [card_range] at this
    omega
  have extra : ((range k).filter fun i => long i ∧ ¬ i < 2 * κ).card + 2 * κ ≤ k := by
    have h1 : ((range k).filter fun i => long i ∧ ¬ i < 2 * κ) ⊆ Ico (2 * κ) k := by
      intro i hi
      rw [mem_filter, mem_range] at hi
      rw [mem_Ico]; omega
    have := card_le_card h1
    rw [Nat.card_Ico] at this
    omega
  have Hlo : min (κ : ℝ) ((x - g) / m - 1) ≤ H := by
    refine count_ge κ _ _ fun j hj hja => ?_
    obtain ⟨a, b, b', d⟩ := rtp j hj
    have e := (chR _ a d).1
    have u := (even (j + 1) hj).2.2
    have v := ARm b'
    rw [le_div_iff₀ m0] at hja
    push_cast at u
    have : (AR (rt j + 1) : ℝ) ≤ x := by
      have : (AR (rt j + 1) : ℝ) ≤ AR (2 * (j + 1)) := by exact_mod_cast v
      linarith
    change t < _
    have e : (M : ℝ) + 1 ≤ len f s(q (rt j), c (rt j)) + AR (rt j + 1) := by exact_mod_cast e
    exact_mod_cast (show (t : ℝ) < len f s(q (rt j), c (rt j)) by rw [hx] at this; linarith)
  have Hhi : -1 ≤ (x + σ + g) / m → (H : ℝ) ≤ (x + σ + g) / m + 1 := by
    intro hb
    refine count_le κ _ _ hb fun j hj hp => ?_
    obtain ⟨a, b, b', d⟩ := rtp j hj
    have e := (chR _ a d).2
    have u := (even j hj.le).2.1
    have v := ARm b
    rw [le_div_iff₀ m0]
    have v : (AR (2 * j) : ℝ) ≤ AR (rt j) := by exact_mod_cast v
    have e : (len f s(q (rt j), c (rt j)) : ℝ) + AR (rt j) + 1 ≤ M + σ := by exact_mod_cast e
    have p : (t : ℝ) + 1 ≤ len f s(q (rt j), c (rt j)) := by exact_mod_cast (show t + 1 ≤ _ from hp)
    rw [hx]; linarith
  have Glo : min (κ : ℝ) (((t : ℝ) - σ - g) / m - 1) ≤ Gc := by
    refine count_ge κ _ _ fun j hj hja => ?_
    obtain ⟨a, b, b', d⟩ := lfp j hj
    have e := (chL _ a d).2
    have u := (even (j + 1) hj).1.2
    have v := ALm b'
    rw [le_div_iff₀ m0] at hja
    push_cast at u
    have v : (AL (lf j + 1) : ℝ) ≤ AL (2 * (j + 1)) := by exact_mod_cast v
    have e : (len f s(q (lf j), c (lf j)) : ℝ) + 1 ≤ σ + AL (lf j + 1) := by exact_mod_cast e
    change ¬ t < _
    rw [not_lt]
    exact_mod_cast (show (len f s(q (lf j), c (lf j)) : ℝ) ≤ t by linarith)
  have Ghi : (Gc : ℝ) ≤ ((t : ℝ) + g) / m + 1 := by
    have g0 : 0 ≤ g := by rw [hg]; linarith
    refine count_le κ _ _ (le_trans (by norm_num) (div_nonneg (by positivity) m0.le)) fun j hj hp => ?_
    obtain ⟨a, b, b', d⟩ := lfp j hj
    have e := (chL _ a d).1
    have u := (even j hj.le).1.1
    have v := ALm b
    rw [le_div_iff₀ m0]
    have v : (AL (2 * j) : ℝ) ≤ AL (lf j) := by exact_mod_cast v
    have e : (AL (lf j) : ℝ) + 1 ≤ len f s(q (lf j), c (lf j)) := by exact_mod_cast e
    have p : (len f s(q (lf j), c (lf j)) : ℝ) ≤ t := by exact_mod_cast (not_lt.1 hp)
    linarith
  -- (3), stated without the case `x < -σ`, which cannot occur
  have xσ : (1 : ℝ) - σ ≤ x := by
    have : (t : ℝ) + 1 ≤ M + σ := by exact_mod_cast (show t + 1 ≤ M + σ by omega)
    rw [hx]; linarith
  have g1 : (1 : ℝ) ≤ g := by rw [hg]; linarith
  have xt : (x + t) / m = k := by
    rw [hx, sub_add_cancel, ← mk, mul_div_cancel_left₀ _ m0.ne']
  have N2R : (N2 : ℝ) + Gc = H + κ + ((range k).filter fun i => long i ∧ ¬ i < 2 * κ).card := by
    exact_mod_cast N2e
  have extraR : (((range k).filter fun i => long i ∧ ¬ i < 2 * κ).card : ℝ) + 2 * κ ≤ k := by
    exact_mod_cast extra
  have extra0 : (0 : ℝ) ≤ ((range k).filter fun i => long i ∧ ¬ i < 2 * κ).card := Nat.cast_nonneg _
  have κ3R : (k : ℝ) ≤ 2 * κ + 1 := by exact_mod_cast κ3
  have pos : 0 ≤ (x + σ + g) / m := div_nonneg (by linarith) m0.le
  have N2hi : (N2 : ℝ) ≤ (x + g + σ) / m + 2 := by
    have e : (x + g + σ) / m = (x + σ + g) / m := by ring_nf
    have h1 := Hhi (le_trans (by norm_num) pos)
    have Hk : (H : ℝ) ≤ κ := by
      exact_mod_cast (le_trans (card_filter_le _ _) (card_range κ).le : H ≤ κ)
    rw [e]
    rcases le_total (κ : ℝ) (((t : ℝ) - σ - g) / m - 1) with c1 | c1
    · rw [min_eq_left c1] at Glo
      linarith
    · rw [min_eq_right c1] at Glo
      have s : (k : ℝ) - ((t : ℝ) - σ - g) / m = (x + σ + g) / m := by rw [← xt]; ring
      linarith
  have N2lo : (x - g) / m - 2 ≤ (N2 : ℝ) := by
    have Gk : (Gc : ℝ) ≤ κ := by
      exact_mod_cast (le_trans (card_filter_le _ _) (card_range κ).le : Gc ≤ κ)
    rcases le_total ((x - g) / m - 1) (κ : ℝ) with c1 | c1
    · rw [min_eq_right c1] at Hlo
      linarith
    · rw [min_eq_left c1] at Hlo
      have s : (k : ℝ) - ((t : ℝ) + g) / m = (x - g) / m := by rw [← xt]; ring
      linarith
  -- (2) and the sum
  have bound : -(g + σ + 1) ≤ (N1 : ℝ) + N2 - x - σ + 1 ∧ (N1 : ℝ) + N2 - x ≤ h + 1 + g / m + σ / m ∨
      -(g + σ + 1) ≤ (N1 : ℝ) + N2 - x - σ + 1 ∧ (N1 : ℝ) + N2 - x ≤ g + σ + 2 := by
    rcases le_or_gt t M with tM | tM
    swap
    · right
      have N10 : N1 = 0 := by
        rw [hN1, card_eq_zero]
        refine filter_eq_empty_iff.2 fun v hv => ?_
        have := (inside v hv).2
        omega
      have xneg : x < 0 := by
        have : (M : ℝ) < t := by exact_mod_cast tM
        rw [hx]; linarith
      have N20 : (0 : ℝ) ≤ N2 := Nat.cast_nonneg _
      refine ⟨by rw [N10, Nat.cast_zero]; linarith, ?_⟩
      rw [N10, Nat.cast_zero]
      have e : (x + g + σ) / m + 2 - x ≤ g + σ + 2 := by
        have : (x + g + σ) / m ≤ g + σ + x := by
          rw [div_le_iff₀ m0]
          nlinarith [mul_nonneg (sub_nonneg.2 m1) (show (0 : ℝ) ≤ g + σ + x by linarith)]
        linarith
      linarith
    left
    have x0 : 0 ≤ x := by
      have : (t : ℝ) ≤ M := by exact_mod_cast tM
      rw [hx]; linarith
    set y := M - t with hy
    have yx : (y : ℝ) = x := by rw [hy, hx, Nat.cast_sub tM]
    set J := Nat.findGreatest (fun i => A i ≤ y) k with hJ
    have Jk : J ≤ k := Nat.findGreatest_le _
    have AJ : A J ≤ y := Nat.findGreatest_spec (P := fun i => A i ≤ y) (Nat.zero_le _) (by rw [A0]; omega)
    have above : J < k → y < A (J + 1) := fun h =>
      not_le.1 (Nat.findGreatest_is_greatest (P := fun i => A i ≤ y) (Nat.lt_succ_self J) h)
    have lower : A J ≤ N1 + J := by
      rw [← Icard J Jk]
      refine Nat.add_le_add_right (card_le_card fun v hv => ?_) _
      rw [mem_filter] at hv ⊢
      refine ⟨hv.1, ?_⟩
      have a := (inside v hv.1).1
      have b := Amono (show piece v + 1 ≤ J by omega)
      omega
    have upper : ∀ i ≤ k, (J < k → i = J + 1) → (J = k → i = k) → N1 + i ≤ A i := by
      intro i ik e1 e2
      rw [← Icard i ik]
      refine Nat.add_le_add_right (card_le_card fun v hv => ?_) _
      rw [mem_filter] at hv ⊢
      refine ⟨hv.1, ?_⟩
      rcases Jk.lt_or_eq with h | h
      swap
      · rw [e2 h]; exact hk v (hI v hv.1).2.1
      rw [e1 h]
      by_contra hp
      have a := (inside v hv.1).2
      have b := Amono (show J + 1 ≤ piece v by omega)
      have c := above h
      omega
    have N1lo : x - x / m - h * (1 - 1 / m) ≤ N1 := by
      have o := (ordR J Jk).1
      have l : (A J : ℝ) ≤ N1 + J := by exact_mod_cast lower
      have low : x - h + 1 ≤ A J := by
        rcases Jk.lt_or_eq with h' | h'
        · have a := above h'
          have b := (size J h').2
          have : y + 1 ≤ A J + h := by omega
          have : (y : ℝ) + 1 ≤ A J + h := by exact_mod_cast this
          rw [yx] at this; linarith
        · rw [h', Ak] at AJ ⊢
          have : (y : ℝ) ≤ M := by exact_mod_cast (show y ≤ M by omega)
          rw [yx] at this
          have a : (M : ℝ) ≤ x := by rw [← yx]; exact_mod_cast AJ
          linarith
      have Jle : (J : ℝ) ≤ (A J + m - 1) / m := by
        rw [le_div_iff₀ m0]; linarith
      have key : (x - h + 1) * (1 - 1 / m) - (1 - 1 / m) ≤ A J - (A J + m - 1) / m := by
        have e : (A J : ℝ) - (A J + m - 1) / m = A J * (1 - 1 / m) - (1 - 1 / m) := by
          field_simp; ring
        have f0 : 0 ≤ 1 - 1 / m := by
          rw [sub_nonneg, div_le_one m0]; exact m1
        rw [e]
        exact sub_le_sub_right (mul_le_mul_of_nonneg_right low f0) _
      have e : (x - h + 1) * (1 - 1 / m) - (1 - 1 / m) = x - x / m - h * (1 - 1 / m) := by
        field_simp; ring
      linarith
    have N1hi : (N1 : ℝ) ≤ x - x / m + h - 1 := by
      rcases Jk.lt_or_eq with h' | h'
      · have u := upper (J + 1) h' (fun _ => rfl) (fun e => absurd e h'.ne)
        have u : (N1 : ℝ) + (J + 1) ≤ A (J + 1) := by exact_mod_cast u
        have o := (ordR (J + 1) h').2
        push_cast at o
        have up : (A (J + 1) : ℝ) ≤ x + h := by
          have := (size J h').2
          have : A (J + 1) ≤ y + h := by omega
          have : (A (J + 1) : ℝ) ≤ y + h := by exact_mod_cast this
          rwa [yx] at this
        have Jge : (A (J + 1) - h + m) / m ≤ (J : ℝ) + 1 := by
          rw [div_le_iff₀ m0]; linarith
        have f0 : 0 ≤ 1 - 1 / m := by
          rw [sub_nonneg, div_le_one m0]; exact m1
        have e : (A (J + 1) : ℝ) - (A (J + 1) - h + m) / m = A (J + 1) * (1 - 1 / m) + h / m - 1 := by
          field_simp; ring
        have e2 : (x + h) * (1 - 1 / m) + h / m - 1 = x - x / m + h - 1 := by
          field_simp; ring
        have := mul_le_mul_of_nonneg_right up f0
        linarith
      · have u := upper k le_rfl (fun h => absurd h' h.ne) (fun _ => rfl)
        rw [Ak] at u
        have yM : y = M := by
          rw [h', Ak] at AJ
          omega
        have xM : x = M := by rw [← yx, yM]
        have u : (N1 : ℝ) + k ≤ M := by exact_mod_cast u
        have e : x / m = k := by rw [xM, ← mk, mul_div_cancel_left₀ _ m0.ne']
        linarith
    refine ⟨?_, ?_⟩
    · have e : x - x / m - h * (1 - 1 / m) + ((x - g) / m - 2) - x - σ + 1 = -(h - h / m + g / m) - σ - 1 := by
        field_simp; ring
      have f : h - h / m + g / m ≤ g := by
        have a : (0 : ℝ) ≤ g - h := by rw [hg]; linarith
        have e : g - (h - h / m + g / m) = (g - h) * (1 - 1 / m) := by
          field_simp; ring
        have f0 : 0 ≤ 1 - 1 / m := by
          rw [sub_nonneg, div_le_one m0]; exact m1
        linarith [mul_nonneg a f0]
      linarith
    · have e : x - x / m + h - 1 + ((x + g + σ) / m + 2) - x = h + 1 + g / m + σ / m := by
        field_simp; ring
      linarith
  have bound' : -(g + σ + 1) ≤ (N1 : ℝ) + N2 - x - σ + 1 ∧ (N1 : ℝ) + N2 - x ≤ g + σ + h + 1 := by
    rcases bound with ⟨a, b⟩ | ⟨a, b⟩
    · refine ⟨a, b.trans ?_⟩
      have g2 : g / m ≤ g := div_le_self (by linarith) m1
      have s2 : (σ : ℝ) / m ≤ σ := div_le_self (by linarith) m1
      linarith
    · exact ⟨a, by linarith⟩
  obtain ⟨lo, hi⟩ := bound'
  obtain ⟨t1, t2⟩ := total
  have t1 : (L : ℝ) + N1 + N2 + 1 ≤ n := by exact_mod_cast (show L + N1 + N2 + 1 ≤ n by omega)
  have t2 : (n : ℝ) ≤ L + N1 + N2 + σ := by exact_mod_cast (show n ≤ L + N1 + N2 + σ by omega)
  have nR : (M : ℝ) + σ = n := by exact_mod_cast hM
  have G : 2 * g + 2 * h + 2 = 5 * h + 1 := by rw [hg]; ring
  constructor
  · exact_mod_cast (show (2 : ℝ) * t ≤ 2 * L + (5 * h + 1 + 2 * σ) by linarith)
  · exact_mod_cast (show (2 : ℝ) * L ≤ 2 * t + (5 * h + 1 + 2 * σ) by linarith)

end Nearly
