import Mathlib
import Cordial.Fill

/-!
# Free nodes with two neighbours (section 6 of `notes/proofs/short_B_30dec.md`)

Here `A = Π i, ZMod (d i)` and `e i` is the `i`-th generator.  A free node of class `none` numbered `y` makes the
value `y + z` twice; one of class `some i` makes `y + z` and `y + z + e i`.  A **pair** `(i, t)` is the two values
`t`, `t + e i`.
-/

open Finset

namespace Cordial

variable {g : ℕ} {d : Fin g → ℕ} [∀ i, NeZero (d i)]

/-- The generators. -/
def gen (d : Fin g → ℕ) (i : Fin g) : Π j, ZMod (d j) := Pi.single i 1

/-- The shift of a class. -/
def shift (d : Fin g → ℕ) : Option (Fin g) → Π j, ZMod (d j)
  | none => 0
  | some i => gen d i

/-! ## Multisets of pairs -/

/-- How often the value `l` is used by the pairs `Q`. -/
def usage (Q : Multiset (Fin g × Π j, ZMod (d j))) (l : Π j, ZMod (d j)) : ℕ :=
  Q.countP (fun p => p.2 = l) + Q.countP (fun p => p.2 + gen d p.1 = l)

/-- How many pairs have type `i`. -/
def types (Q : Multiset (Fin g × Π j, ZMod (d j))) (i : Fin g) : ℕ := Q.countP (fun p => p.1 = i)

/-- The sum of the lower values. -/
def tops (Q : Multiset (Fin g × Π j, ZMod (d j))) : Π j, ZMod (d j) := (Q.map Prod.snd).sum

@[simp] theorem usage_zero (l : Π j, ZMod (d j)) : usage (0 : Multiset (Fin g × _)) l = 0 := by simp [usage]
@[simp] theorem types_zero (i : Fin g) : types (d := d) 0 i = 0 := by simp [types]
@[simp] theorem tops_zero : tops (d := d) (0 : Multiset (Fin g × _)) = 0 := by simp [tops]

theorem usage_add (P Q : Multiset (Fin g × Π j, ZMod (d j))) (l) : usage (P + Q) l = usage P l + usage Q l := by
  simp only [usage, Multiset.countP_add]; omega
theorem types_add (P Q : Multiset (Fin g × Π j, ZMod (d j))) (i) : types (P + Q) i = types P i + types Q i := by
  simp [types]
theorem tops_add (P Q : Multiset (Fin g × Π j, ZMod (d j))) : tops (P + Q) = tops P + tops Q := by
  simp [tops]

theorem usage_sum {ι : Type} (s : Finset ι) (f : ι → Multiset (Fin g × Π j, ZMod (d j))) (l) :
    usage (∑ a ∈ s, f a) l = ∑ a ∈ s, usage (f a) l := by
  classical
  induction s using Finset.induction with
  | empty => simp
  | insert a s ha ih => rw [sum_insert ha, sum_insert ha, usage_add, ih]
theorem types_sum {ι : Type} (s : Finset ι) (f : ι → Multiset (Fin g × Π j, ZMod (d j))) (i) :
    types (∑ a ∈ s, f a) i = ∑ a ∈ s, types (f a) i := by
  classical
  induction s using Finset.induction with
  | empty => simp
  | insert a s ha ih => rw [sum_insert ha, sum_insert ha, types_add, ih]
theorem tops_sum {ι : Type} (s : Finset ι) (f : ι → Multiset (Fin g × Π j, ZMod (d j))) :
    tops (∑ a ∈ s, f a) = ∑ a ∈ s, tops (f a) := by
  classical
  induction s using Finset.induction with
  | empty => simp
  | insert a s ha ih => rw [sum_insert ha, sum_insert ha, tops_add, ih]

theorem usage_le (Q : Multiset (Fin g × Π j, ZMod (d j))) (l) : usage Q l ≤ 2 * Q.card := by
  have h1 := Multiset.countP_le_card (fun p : Fin g × Π j, ZMod (d j) => p.2 = l) Q
  have h2 := Multiset.countP_le_card (fun p : Fin g × Π j, ZMod (d j) => p.2 + gen d p.1 = l) Q
  simp only [usage]; omega

/-- All values used, added up. -/
theorem sum_usage (Q : Multiset (Fin g × Π j, ZMod (d j))) :
    ∑ l, usage Q l • l = tops Q + tops Q + ∑ i, types Q i • gen d i := by
  induction Q using Multiset.induction with
  | empty => simp
  | cons p Q ih =>
    have u : ∀ l, usage (p ::ₘ Q) l = usage Q l + ((if p.2 = l then 1 else 0) + if p.2 + gen d p.1 = l then 1 else 0) := by
      intro l; simp only [usage, Multiset.countP_cons]; omega
    have t : ∀ i, types (p ::ₘ Q) i = types Q i + if p.1 = i then 1 else 0 := by
      intro i; simp only [types, Multiset.countP_cons]
    have s : tops (p ::ₘ Q) = p.2 + tops Q := by simp [tops]
    have e1 : ∀ v : Π j, ZMod (d j), ∑ l, (if v = l then 1 else 0 : ℕ) • l = v := by
      intro v; simp [ite_smul]
    have e2 : ∑ i, (if p.1 = i then 1 else 0 : ℕ) • gen d i = gen d p.1 := by simp [ite_smul]
    simp only [u, t, s, add_smul, sum_add_distrib, ih, e1, e2]
    abel

/-! ## Paths from 0, cycles, half cycles -/

/-- The pairs met walking from `t` along the generators in `L`. -/
def walk (d : Fin g → ℕ) : List (Fin g) → (Π j, ZMod (d j)) → Multiset (Fin g × Π j, ZMod (d j))
  | [], _ => 0
  | i :: L, t => (i, t) ::ₘ walk d L (t + gen d i)

theorem walk_card (L : List (Fin g)) (t) : (walk d L t).card = L.length := by
  induction L generalizing t with
  | nil => simp [walk]
  | cons i L ih => simp [walk, ih]

theorem walk_usage (L : List (Fin g)) (t l : Π j, ZMod (d j)) :
    (usage (walk d L t) l : ZMod 2) = (if t = l then 1 else 0) + if t + (L.map (gen d)).sum = l then 1 else 0 := by
  induction L generalizing t with
  | nil =>
    simp only [walk, usage_zero, List.map_nil, List.sum_nil, add_zero, Nat.cast_zero]
    exact (CharTwo.add_self_eq_zero _).symm
  | cons i L ih =>
    have u : usage (walk d (i :: L) t) l
        = usage (walk d L (t + gen d i)) l + ((if t = l then 1 else 0) + if t + gen d i = l then 1 else 0) := by
      simp only [walk, usage, Multiset.countP_cons]; omega
    rw [u]
    push_cast
    rw [ih, List.map_cons, List.sum_cons, ← add_assoc t]
    have h2 : ∀ x y z : ZMod 2, x + y + (z + x) = z + y := by decide
    exact h2 _ _ _

/-- A list of generators that adds to `a`. -/
def word (d : Fin g → ℕ) (a : Π j, ZMod (d j)) : List (Fin g) :=
  (List.finRange g).flatMap fun i => List.replicate (a i).val i

theorem word_sum (a : Π j, ZMod (d j)) : ((word d a).map (gen d)).sum = a := by
  have h : ((word d a).map (gen d)).sum = ∑ i, (a i).val • gen d i := by
    rw [Fin.sum_univ_def, word, List.map_flatMap]
    induction List.finRange g with
    | nil => simp
    | cons i L ih =>
      simp only [List.flatMap_cons, List.sum_append, List.map_replicate, List.sum_replicate, List.map_cons,
        List.sum_cons] at ih ⊢
      rw [ih]
  rw [h]
  have : ∀ i, (a i).val • gen d i = Pi.single i (a i) := by
    intro i
    rw [gen, ← Pi.single_smul, nsmul_one, ZMod.natCast_zmod_val]
  simp only [this]
  exact univ_sum_single a

theorem word_length (a : Π j, ZMod (d j)) : (word d a).length ≤ ∑ i, d i := by
  rw [Fin.sum_univ_def, word, List.length_flatMap]
  refine List.sum_le_sum fun i _ => ?_
  rw [List.length_replicate]
  exact (ZMod.val_lt _).le

/-- The whole cycle of type `i`. -/
def cyc (d : Fin g → ℕ) (i : Fin g) : Multiset (Fin g × Π j, ZMod (d j)) :=
  (Multiset.range (d i)).map fun j => (i, j • gen d i)

/-- Every second pair of the cycle, twice. -/
def half (d : Fin g → ℕ) (i : Fin g) : Multiset (Fin g × Π j, ZMod (d j)) :=
  2 • (Multiset.range (d i / 2)).map fun j => (i, (2 * j + 1) • gen d i)

theorem d_gen (i : Fin g) : d i • gen d i = 0 := by
  rw [gen, ← Pi.single_smul, nsmul_one, ZMod.natCast_self, Pi.single_zero]

theorem rotate {M : Type} (f : ℕ → M) (n : ℕ) (h : f n = f 0) :
    (Multiset.range n).map (fun j => f (j + 1)) = (Multiset.range n).map f := by
  have h1 : (Multiset.range (n + 1)).map f = f n ::ₘ (Multiset.range n).map f := by
    rw [Multiset.range_succ, Multiset.map_cons]
  have h2 : (Multiset.range (n + 1)).map f = f 0 ::ₘ (Multiset.range n).map (fun j => f (j + 1)) := by
    have : Multiset.range (n + 1) = 0 ::ₘ (Multiset.range n).map Nat.succ := by
      change (↑(List.range (n + 1)) : Multiset ℕ) = 0 ::ₘ ↑((List.range n).map Nat.succ)
      rw [List.range_succ_eq_map]; rfl
    rw [this, Multiset.map_cons, Multiset.map_map]; rfl
  rw [h1, h, Multiset.cons_inj_right] at h2
  exact h2.symm

theorem evens_odds {M : Type} (f : ℕ → M) (n : ℕ) :
    (Multiset.range (2 * n)).map f =
      (Multiset.range n).map (fun j => f (2 * j)) + (Multiset.range n).map (fun j => f (2 * j + 1)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have : 2 * (n + 1) = 2 * n + 1 + 1 := by ring
    rw [this, Multiset.range_succ, Multiset.range_succ, Multiset.range_succ]
    simp only [Multiset.map_cons, ih, Multiset.cons_add, Multiset.add_cons]

theorem usage_map (i : Fin g) (n : ℕ) (f : ℕ → Π j, ZMod (d j)) (l) :
    usage ((Multiset.range n).map fun j => (i, f j)) l
      = ((Multiset.range n).map f).count l + ((Multiset.range n).map fun j => f j + gen d i).count l := by
  simp only [usage, Multiset.count, Multiset.countP_map, eq_comm]

theorem usage_cyc (i : Fin g) (l) : usage (cyc d i) l = 2 * ((Multiset.range (d i)).map fun j => j • gen d i).count l := by
  rw [cyc, usage_map]
  have : (Multiset.range (d i)).map (fun j => j • gen d i + gen d i) = (Multiset.range (d i)).map fun j => j • gen d i := by
    have := rotate (fun j => j • gen d i) (d i) (by simp only [d_gen, zero_smul])
    simpa only [succ_nsmul] using this
  rw [this, two_mul]

theorem usage_nsmul (n : ℕ) (Q : Multiset (Fin g × Π j, ZMod (d j))) (l) : usage (n • Q) l = n * usage Q l := by
  induction n with
  | zero => simp
  | succ n ih => rw [succ_nsmul, usage_add, ih]; ring

theorem usage_half (i : Fin g) (h : 2 ∣ d i) (l) : usage (half d i) l = usage (cyc d i) l := by
  obtain ⟨n, hn⟩ := h
  have hn2 : d i / 2 = n := by omega
  rw [usage_cyc, half, usage_nsmul, usage_map, hn2]
  congr 1
  have h1 := rotate (fun j => j • gen d i) (d i) (by simp only [d_gen, zero_smul])
  rw [← h1, hn, evens_odds (fun j => (j + 1) • gen d i), Multiset.count_add]
  congr 2
  refine Multiset.map_congr rfl fun j _ => ?_
  rw [succ_nsmul (gen d i) (2 * j + 1)]

theorem tops_map (i : Fin g) (n : ℕ) (f : ℕ → Π j, ZMod (d j)) :
    tops ((Multiset.range n).map fun j => (i, f j)) = ∑ j ∈ range n, f j := by
  rw [tops, Multiset.map_map]; rfl

theorem tops_nsmul (n : ℕ) (Q : Multiset (Fin g × Π j, ZMod (d j))) : tops (n • Q) = n • tops Q := by
  induction n with
  | zero => simp
  | succ n ih => rw [succ_nsmul, succ_nsmul, tops_add, ih]

/-- Trading the whole cycle for the half cycle moves the sum by `(d i / 2) • e i`. -/
theorem tops_half (i : Fin g) (h : 2 ∣ d i) : tops (half d i) = tops (cyc d i) + (d i / 2) • gen d i := by
  obtain ⟨n, hn⟩ := h
  have hn2 : d i / 2 = n := by omega
  rw [half, cyc, tops_nsmul, tops_map, tops_map, hn2, hn]
  have gauss : ∀ m, (∑ j ∈ range m, j) * 2 + m = m * m := by
    intro m
    induction m with
    | zero => simp
    | succ m ih => rw [sum_range_succ]; linear_combination ih
  have odd : ∀ m, ∑ j ∈ range m, (2 * j + 1) = m * m := by
    intro m
    rw [sum_add_distrib, sum_const, card_range, smul_eq_mul, mul_one, ← mul_sum, mul_comm, gauss]
  rw [← sum_smul, ← sum_smul, odd, ← mul_smul]
  have key : 2 * (n * n) = ((∑ j ∈ range (2 * n), j) + n) := by
    have := gauss (2 * n)
    have e : 2 * n * (2 * n) = 4 * (n * n) := by ring
    omega
  rw [key, add_smul]

theorem types_cyc (i j : Fin g) : types (cyc d i) j = if i = j then d i else 0 := by
  simp only [types, cyc, Multiset.countP_map]
  split <;> simp [*]

theorem types_half (i j : Fin g) (h : 2 ∣ d i) : types (half d i) j = if i = j then d i else 0 := by
  obtain ⟨n, hn⟩ := h
  have hn2 : d i / 2 = n := by omega
  have : types (half d i) j = 2 * types ((Multiset.range (d i / 2)).map fun m => (i, (2 * m + 1) • gen d i)) j := by
    simp only [half, types]
    rw [two_nsmul, Multiset.countP_add, two_mul]
  rw [this, hn2]
  simp only [types, Multiset.countP_map]
  by_cases h : i = j
  · subst h; simp; omega
  · simp [h]

theorem card_cyc (i : Fin g) : (cyc d i).card = d i := by simp [cyc]
theorem card_half (i : Fin g) : (half d i).card ≤ d i := by
  simp only [half, Multiset.card_nsmul, Multiset.card_map, Multiset.card_range, smul_eq_mul]
  omega

/-! ## The filling -/

theorem countP_coe {β : Type} [DecidableEq β] (Q : Multiset β) (pr : β → Prop) [DecidablePred pr] :
    Q.countP pr = (univ.filter fun x : Q => pr x.1).card := by
  conv_lhs => rw [← Multiset.map_univ_coe Q]
  rw [Multiset.countP_map]
  rfl

/-- The spare room needed: more than the number of pairs that are not doubles. -/
def room (d : Fin g → ℕ) [∀ i, NeZero (d i)] : ℕ :=
  Fintype.card (Π j, ZMod (d j)) * (∑ i, d i) + 2 * (∑ i, d i) + 2 * Fintype.card (Π j, ZMod (d j)) * g + 1

/-- The values that are still wanted can be cut into pairs, with each type as often as the classes ask (mod `|A|`)
and with the right sum. -/
theorem exists_pairs (β α : (Π j, ZMod (d j)) → ℕ) (n : Fin g → ℕ) (Z : Π j, ZMod (d j))
    (βbig : ∀ l, 2 * room d ≤ β l) (D : ℕ) (hβ : ∑ l, β l = 2 * D)
    (cond : ∑ l, β l • l = 2 • Z + 2 • (∑ a, α a • a) + ∑ i, n i • gen d i) :
    ∃ (Q : Multiset (Fin g × Π j, ZMod (d j))) (w : (Π j, ZMod (d j)) → ℕ),
      Q.card ≤ room d ∧ (∀ l, β l = usage Q l + 2 * w l) ∧
      (∀ i, 1 ≤ types Q i ∧ (types Q i : ZMod (Fintype.card (Π j, ZMod (d j)))) = n i) ∧
      tops Q + ∑ l, w l • l = Z + ∑ a, α a • a := by
  set k := Fintype.card (Π j, ZMod (d j)) with hk
  have hk0 : 0 < k := Fintype.card_pos
  have : NeZero k := ⟨hk0.ne'⟩
  set S := ∑ i, d i with hS
  set O : Finset (Π j, ZMod (d j)) := univ.filter (fun a => Odd (β a)) with hO
  set J := ∑ a ∈ O, walk d (word d a) 0 with hJ
  have cast_odd : ∀ m : ℕ, (m : ZMod 2) = if Odd m then 1 else 0 := by
    intro m
    split
    · rename_i h; exact ZMod.natCast_eq_one_iff_odd.2 h
    · rename_i h; exact ZMod.natCast_eq_zero_iff_even.2 (Nat.not_odd_iff_even.1 h)
  have Oeven : (O.card : ZMod 2) = 0 := by
    have h1 : ((∑ l, β l : ℕ) : ZMod 2) = 0 := by
      rw [hβ, Nat.cast_mul]
      have : ((2 : ℕ) : ZMod 2) = 0 := by decide
      rw [this, zero_mul]
    rw [Nat.cast_sum, sum_congr rfl fun l _ => cast_odd (β l), sum_boole] at h1
    exact h1
  have Jpar : ∀ l, (usage J l : ZMod 2) = β l := by
    intro l
    rw [hJ, usage_sum, Nat.cast_sum]
    have : ∀ a ∈ O, (usage (walk d (word d a) 0) l : ZMod 2)
        = (if 0 = l then 1 else 0) + if a = l then 1 else 0 := by
      intro a _
      rw [walk_usage, word_sum, zero_add]
    rw [sum_congr rfl this, sum_add_distrib, sum_const, nsmul_eq_mul, Oeven, zero_mul, zero_add, sum_ite_eq',
      cast_odd]
    simp [hO]
  have Jcard : J.card ≤ k * S := by
    rw [hJ, Multiset.card_sum]
    have : ∀ a ∈ O, (walk d (word d a) 0).card ≤ S := fun a _ => by
      rw [walk_card]; exact word_length a
    refine (sum_le_card_nsmul _ _ _ this).trans ?_
    rw [smul_eq_mul]
    exact Nat.mul_le_mul_right _ (card_le_univ _)
  set Par : Finset (Fin g) := univ.filter (fun i => Odd (d i) ∧ (types J i : ZMod 2) ≠ n i) with hPar
  set Ev : Finset (Fin g) := univ.filter (fun i => Even (d i)) with hEv
  have two_dvd : ∀ i ∈ Ev, 2 ∣ d i := fun i hi => even_iff_two_dvd.1 (mem_filter.1 hi).2
  -- the pairs, with `h` the set of traded cycles and `r` the numbers of moves
  let Q (h : Finset (Fin g)) (r : Fin g → ℕ) : Multiset (Fin g × Π j, ZMod (d j)) :=
    J + (∑ i ∈ Par, cyc d i) + (∑ i ∈ Ev, if i ∈ h then half d i else cyc d i)
      + ∑ i, Multiset.replicate (2 * r i) (i, 0)
  have rep_usage : ∀ (i : Fin g) (m : ℕ) l, usage (d := d) (Multiset.replicate (2 * m) (i, 0)) l
      = 2 * usage (d := d) (Multiset.replicate m (i, 0)) l := by
    intro i m l
    rw [two_mul, Multiset.replicate_add, usage_add, two_mul]
  have Qusage : ∀ h r l, usage (Q h r) l = usage (Q ∅ 0) l
      + 2 * ∑ i, usage (d := d) (Multiset.replicate (r i) (i, 0)) l := by
    intro h r l
    have e : ∀ h : Finset (Fin g), ∑ i ∈ Ev, usage (if i ∈ h then half d i else cyc d i) l
        = ∑ i ∈ Ev, usage (cyc d i) l := by
      intro h
      refine sum_congr rfl fun i hi => ?_
      split
      · exact usage_half i (two_dvd i hi) l
      · rfl
    simp only [Q, usage_add, usage_sum, e, Pi.zero_apply, mul_zero, Multiset.replicate_zero, usage_zero,
      sum_const_zero, add_zero, rep_usage, ← mul_sum]
  have Qtypes : ∀ h r i, types (Q h r) i = types (Q ∅ 0) i + 2 * r i := by
    intro h r i
    have e : ∀ h : Finset (Fin g), ∑ j ∈ Ev, types (if j ∈ h then half d j else cyc d j) i
        = ∑ j ∈ Ev, types (cyc d j) i := by
      intro h
      refine sum_congr rfl fun j hj => ?_
      split
      · rw [types_half j i (two_dvd j hj), types_cyc]
      · rfl
    have rt : ∀ (r : Fin g → ℕ), ∑ j, types (d := d) (Multiset.replicate (2 * r j) (j, 0)) i = 2 * r i := by
      intro r
      have : ∀ j, types (d := d) (Multiset.replicate (2 * r j) (j, 0)) i = if j = i then 2 * r j else 0 := by
        intro j
        simp only [types, Multiset.countP_eq_card_filter]
        split
        · rename_i hji
          rw [Multiset.filter_eq_self.2 fun x hx => by rw [Multiset.eq_of_mem_replicate hx]; exact hji,
            Multiset.card_replicate]
        · rename_i hji
          rw [Multiset.filter_eq_nil.2 fun x hx => by rw [Multiset.eq_of_mem_replicate hx]; exact hji,
            Multiset.card_zero]
      simp [this]
    simp only [Q, types_add, types_sum, e, rt, Pi.zero_apply, mul_zero, Multiset.replicate_zero, types_zero,
      sum_const_zero, add_zero]
  have Qtops : ∀ h r, tops (Q h r) = tops (Q ∅ 0) + ∑ i ∈ Ev, if i ∈ h then (d i / 2) • gen d i else 0 := by
    intro h r
    have rt : ∀ (r : Fin g → ℕ), ∑ j, tops (d := d) (Multiset.replicate (2 * r j) (j, 0)) = 0 := by
      intro r
      refine sum_eq_zero fun j _ => ?_
      simp [tops, Multiset.map_replicate, Multiset.sum_replicate]
    have e : ∑ j ∈ Ev, tops (if j ∈ h then half d j else cyc d j)
        = (∑ j ∈ Ev, tops (cyc d j)) + ∑ i ∈ Ev, if i ∈ h then (d i / 2) • gen d i else 0 := by
      rw [← sum_add_distrib]
      refine sum_congr rfl fun j hj => ?_
      split
      · exact tops_half j (two_dvd j hj)
      · rw [add_zero]
    simp only [Q, tops_add, tops_sum, rt, add_zero, e, notMem_empty, if_false]
    abel
  have Qcard : ∀ h r, (∀ i, r i ≤ k) → (Q h r).card ≤ room d := by
    intro h r hr
    have h1 : (∑ i ∈ Par, cyc d i).card ≤ S := by
      rw [Multiset.card_sum]
      simp only [card_cyc]
      exact sum_le_sum_of_subset (subset_univ _)
    have h2 : (∑ i ∈ Ev, if i ∈ h then half d i else cyc d i).card ≤ S := by
      rw [Multiset.card_sum]
      refine le_trans (sum_le_sum fun i _ => ?_) (sum_le_sum_of_subset (subset_univ Ev))
      split
      · exact card_half i
      · exact (card_cyc i).le
    have h3 : (∑ i, Multiset.replicate (2 * r i) ((i, 0) : Fin g × Π j, ZMod (d j))).card ≤ 2 * k * g := by
      rw [Multiset.card_sum]
      simp only [Multiset.card_replicate]
      refine (sum_le_card_nsmul univ _ (2 * k) fun i _ => Nat.mul_le_mul_left 2 (hr i)).trans ?_
      rw [card_univ, Fintype.card_fin, smul_eq_mul, mul_comm]
    have hr : room d = k * S + 2 * S + 2 * k * g + 1 := rfl
    simp only [Q, Multiset.card_add]
    omega
  have Qle : ∀ h r, (∀ i, r i ≤ k) → ∀ l, usage (Q h r) l ≤ β l := fun h r hr l =>
    (usage_le _ _).trans ((Nat.mul_le_mul_left 2 (Qcard h r hr)).trans (βbig l))
  -- the parity of the usage
  have Bpar : ∀ l, (usage (Q ∅ 0) l : ZMod 2) = β l := by
    intro l
    have cyc0 : ∀ i, (usage (cyc d i) l : ZMod 2) = 0 := by
      intro i
      rw [usage_cyc, Nat.cast_mul]
      have : ((2 : ℕ) : ZMod 2) = 0 := by decide
      rw [this, zero_mul]
    simp only [Q, usage_add, usage_sum, notMem_empty, if_false, Pi.zero_apply, mul_zero, Multiset.replicate_zero,
      usage_zero, sum_const_zero, add_zero, Nat.cast_add, Nat.cast_sum, cyc0, Jpar]
  have split_w : ∀ h r, (∀ i, r i ≤ k) → ∀ l, β l = usage (Q h r) l + 2 * ((β l - usage (Q ∅ 0) l) / 2
      - ∑ i, usage (d := d) (Multiset.replicate (r i) (i, 0)) l) := by
    intro h r hr l
    have h1 := Qle h r hr l
    rw [Qusage] at h1 ⊢
    have h2 := (ZMod.natCast_eq_natCast_iff' _ _ _).1 (Bpar l)
    omega
  -- the identity (★)
  have star : ∀ (P : Multiset (Fin g × Π j, ZMod (d j))) (w : (Π j, ZMod (d j)) → ℕ), (∀ l, β l = usage P l + 2 * w l) →
      2 • (tops P + ∑ l, w l • l) + ∑ i, types P i • gen d i
        = 2 • Z + 2 • (∑ a, α a • a) + ∑ i, n i • gen d i := by
    intro P w h
    rw [← cond]
    have : ∑ l, β l • l = (∑ l, usage P l • l) + 2 • ∑ l, w l • l := by
      rw [smul_sum, ← sum_add_distrib]
      refine sum_congr rfl fun l _ => ?_
      rw [h l, add_smul, mul_smul]
    rw [this, sum_usage, two_nsmul, two_nsmul]
    abel
  -- the parity of the number of pairs of each type
  have Btypes : ∀ i, types (Q ∅ 0) i = types J i + (if i ∈ Par then d i else 0) + (if i ∈ Ev then d i else 0) := by
    intro i
    simp only [Q, types_add, types_sum, notMem_empty, if_false, types_cyc, sum_ite_eq', Pi.zero_apply, mul_zero,
      Multiset.replicate_zero, types_zero, sum_const_zero, add_zero]
  have parity : ∀ i, (types (Q ∅ 0) i : ZMod 2) = n i := by
    intro i
    rcases Nat.even_or_odd (d i) with he | ho
    · have h2 : 2 ∣ d i := even_iff_two_dvd.1 he
      have := star (Q ∅ 0) (fun l => (β l - usage (Q ∅ 0) l) / 2) (fun l => by
        have h1 := split_w ∅ 0 (by simp) l
        simpa using h1)
      have hc := congrArg (fun v : Π j, ZMod (d j) => ZMod.castHom h2 (ZMod 2) (v i)) this
      have coord : ∀ (f : Fin g → ℕ), (∑ j, f j • gen d j) i = (f i : ZMod (d i)) := by
        intro f
        have : ∀ j, f j • gen d j = Pi.single j (f j : ZMod (d j)) := by
          intro j
          rw [gen, ← Pi.single_smul, nsmul_one]
        simp only [this]
        rw [univ_sum_single (fun j => (f j : ZMod (d j)))]
      have two : ∀ x : ZMod 2, 2 • x = 0 := by decide
      simp only [Pi.add_apply, Pi.smul_apply, coord, map_add, map_nsmul, map_natCast, two, zero_add] at hc
      exact hc
    · have hE : i ∉ Ev := fun h => Nat.not_even_iff_odd.2 ho (mem_filter.1 h).2
      rw [Btypes, if_neg hE, add_zero, Nat.cast_add]
      have d1 : (d i : ZMod 2) = 1 := ZMod.natCast_eq_one_iff_odd.2 ho
      have two : ∀ x y : ZMod 2, x ≠ y → x + 1 = y := by decide
      split
      · rename_i h
        rw [d1]
        exact two _ _ (mem_filter.1 h).2.2
      · rename_i h
        rw [Nat.cast_zero, add_zero]
        by_contra hne
        exact h (mem_filter.2 ⟨mem_univ _, ho, hne⟩)
  -- the moves
  have moves : ∀ i, ∃ r : ℕ, 1 ≤ r ∧ r ≤ k ∧ (((types (Q ∅ 0) i + 2 * r : ℕ)) : ZMod k) = n i := by
    intro i
    have half : ∃ m : ZMod k, 2 * m = (n i : ZMod k) - (types (Q ∅ 0) i : ZMod k) := by
      rcases Nat.even_or_odd k with he | ho
      · have h2 : (2 : ℤ) ∣ (n i : ℤ) - types (Q ∅ 0) i := by
          have h1 := (ZMod.natCast_eq_natCast_iff' _ _ _).1 (parity i)
          omega
        obtain ⟨m, hm⟩ := h2
        refine ⟨(m : ZMod k), ?_⟩
        have := congrArg (fun x : ℤ => (x : ZMod k)) hm
        push_cast at this
        exact this.symm
      · obtain ⟨t, ht⟩ := ho
        refine ⟨((n i : ZMod k) - (types (Q ∅ 0) i : ZMod k)) * ((t + 1 : ℕ) : ZMod k), ?_⟩
        have : (2 : ZMod k) * ((t + 1 : ℕ) : ZMod k) = 1 := by
          have e : (2 : ℕ) * (t + 1) = k + 1 := by omega
          have := congrArg (fun x : ℕ => (x : ZMod k)) e
          simpa only [Nat.cast_mul, Nat.cast_add, Nat.cast_ofNat, Nat.cast_one, ZMod.natCast_self, zero_add] using this
        rw [mul_left_comm, this, mul_one]
    obtain ⟨m, hm⟩ := half
    refine ⟨if m.val = 0 then k else m.val, ?_, ?_, ?_⟩
    · split <;> omega
    · split
      · exact le_rfl
      · exact (ZMod.val_lt m).le
    · have : (((if m.val = 0 then k else m.val : ℕ)) : ZMod k) = m := by
        split
        · rename_i h
          rw [ZMod.natCast_self, (ZMod.val_eq_zero m).1 h]
        · exact ZMod.natCast_zmod_val m
      rw [Nat.cast_add, Nat.cast_mul, this, Nat.cast_ofNat, hm]
      abel
  choose r r1 rk rn using moves
  have types_eq : ∀ h i, (types (Q h r) i : ZMod k) = n i := fun h i => by rw [Qtypes]; exact rn i
  have kgen : ∀ i, k • gen d i = 0 := fun i => card_nsmul_eq_zero
  have types_sum_eq : ∀ h, ∑ i, types (Q h r) i • gen d i = ∑ i, n i • gen d i := by
    intro h
    refine sum_congr rfl fun i _ => ?_
    have h1 := (ZMod.natCast_eq_natCast_iff' _ _ _).1 (types_eq h i)
    rw [nsmul_eq_mod_nsmul (types (Q h r) i) (kgen i), nsmul_eq_mod_nsmul (n i) (kgen i), h1]
  -- the sum
  set w : (Π j, ZMod (d j)) → ℕ := fun l => (β l - usage (Q ∅ 0) l) / 2
      - ∑ i, usage (d := d) (Multiset.replicate (r i) (i, 0)) l with hw
  have hw' : ∀ h l, β l = usage (Q h r) l + 2 * w l := fun h l => split_w h r rk l
  set X : Π j, ZMod (d j) := Z + (∑ a, α a • a) - (tops (Q ∅ r) + ∑ l, w l • l) with hX
  have X2 : 2 • X = 0 := by
    have h1 := star (Q ∅ r) w (hw' ∅)
    rw [types_sum_eq] at h1
    have h2 := add_right_cancel h1
    rw [hX, smul_sub, h2, smul_add, sub_self]
  set h : Finset (Fin g) := univ.filter (fun i => Even (d i) ∧ X i ≠ 0) with hh
  have Xsum : ∑ i ∈ Ev, (if i ∈ h then (d i / 2) • gen d i else 0) = X := by
    have coordX : ∀ i, (if i ∈ Ev then (if i ∈ h then (d i / 2) • gen d i else 0) else 0) = Pi.single i (X i) := by
      intro i
      by_cases x0 : X i = 0
      · have : i ∉ h := fun hi => (mem_filter.1 hi).2.2 x0
        simp [this, x0]
      · have x2 : ((2 * (X i).val : ℕ) : ZMod (d i)) = 0 := by
          have := congrFun X2 i
          rw [Pi.smul_apply, nsmul_eq_mul] at this
          rw [Nat.cast_mul, ZMod.natCast_zmod_val]
          exact this
        rw [ZMod.natCast_eq_zero_iff] at x2
        have v0 : (X i).val ≠ 0 := fun e => x0 ((ZMod.val_eq_zero _).1 e)
        have vlt := ZMod.val_lt (X i)
        have dv : 2 * (X i).val = d i := by
          obtain ⟨c, hc⟩ := x2
          have c1 : c = 1 := by
            rcases c with _ | _ | c
            · omega
            · rfl
            · have := Nat.mul_le_mul_left (d i) (show 2 ≤ c + 1 + 1 by omega)
              omega
          rw [c1, mul_one] at hc
          exact hc
        have ev : Even (d i) := ⟨(X i).val, by omega⟩
        have hi : i ∈ h := mem_filter.2 ⟨mem_univ _, ev, x0⟩
        have hiE : i ∈ Ev := mem_filter.2 ⟨mem_univ _, ev⟩
        rw [if_pos hiE, if_pos hi, gen, ← Pi.single_smul, nsmul_one, show d i / 2 = (X i).val by omega,
          ZMod.natCast_zmod_val]
    calc ∑ i ∈ Ev, (if i ∈ h then (d i / 2) • gen d i else 0)
        = ∑ i, (if i ∈ Ev then (if i ∈ h then (d i / 2) • gen d i else 0) else 0) := by
          simp only [sum_ite_mem, univ_inter]
      _ = ∑ i, Pi.single i (X i) := sum_congr rfl fun i _ => coordX i
      _ = X := univ_sum_single X
  refine ⟨Q h r, w, Qcard h r rk, hw' h, fun i => ⟨?_, types_eq h i⟩, ?_⟩
  · have := Qtypes h r i
    have := r1 i
    omega
  · have t : tops (Q h r) = tops (Q ∅ r) + X := by
      rw [Qtops h r, Qtops ∅ r, ← Xsum]
      simp
    rw [t, hX]
    abel

theorem fill_two {I : Type} [Fintype I] [DecidableEq I] (cls : I → Option (Fin g)) (z : I → Π j, ZMod (d j))
    (N M : (Π j, ZMod (d j)) → ℕ) (hN : ∑ a, N a = Fintype.card I) (hM : ∑ a, M a = 2 * Fintype.card I)
    (cond : 2 • ∑ u, z u + ∑ u, shift d (cls u) + 2 • ∑ a, N a • a = ∑ a, M a • a)
    (s E : ℕ) (hN1 : ∀ a, s + room d ≤ N a ∧ N a ≤ s + E)
    (hM1 : ∀ a, 2 * s + 2 * room d ≤ M a ∧ M a ≤ 2 * s + E)
    (pat : ∀ i c, room d ≤ (univ.filter fun u => cls u = some i ∧ z u = c).card)
    (pat0 : ∀ c, 2 * E + 2 ≤ (univ.filter fun u => cls u = none ∧ z u = c).card) :
    ∃ y : I → Π j, ZMod (d j), (∀ a, (univ.filter fun u => y u = a).card = N a) ∧
      ∀ a, (univ.filter fun u => y u + z u = a).card
        + (univ.filter fun u => y u + z u + shift d (cls u) = a).card = M a := by
  set k := Fintype.card (Π j, ZMod (d j)) with hk
  have hk0 : 0 < k := Fintype.card_pos
  have : NeZero k := ⟨hk0.ne'⟩
  set α : (Π j, ZMod (d j)) → ℕ := fun a => N a - s with hα
  set β : (Π j, ZMod (d j)) → ℕ := fun a => M a - 2 * s with hβ
  have eN : ∀ a, N a = α a + s := fun a => by have := (hN1 a).1; simp only [hα]; omega
  have eM : ∀ a, M a = β a + 2 * s := fun a => by have := (hM1 a).1; simp only [hβ]; omega
  have αC : ∀ a, room d ≤ α a := fun a => by have := (hN1 a).1; simp only [hα]; omega
  have αE : ∀ a, α a ≤ E := fun a => by have := (hN1 a).2; simp only [hα]; omega
  have βC : ∀ a, 2 * room d ≤ β a := fun a => by have := (hM1 a).1; simp only [hβ]; omega
  have βE : ∀ a, β a ≤ E := fun a => by have := (hM1 a).2; simp only [hβ]; omega
  set D := ∑ a, α a with hD
  have sN : Fintype.card I = D + k * s := by
    rw [← hN, sum_congr rfl fun a _ => eN a, sum_add_distrib, sum_const, card_univ, smul_eq_mul, ← hk]
  have sM : ∑ a, β a = 2 * D := by
    have h1 : ∑ a, M a = (∑ a, β a) + k * (2 * s) := by
      rw [sum_congr rfl fun a _ => eM a, sum_add_distrib, sum_const, card_univ, smul_eq_mul, ← hk]
    have e : k * (2 * s) = 2 * (k * s) := by ring
    omega
  set n : Fin g → ℕ := fun i => (univ.filter fun u => cls u = some i).card with hn
  have shift_sum : ∑ u, shift d (cls u) = ∑ i, n i • gen d i := by
    rw [← sum_fiberwise_of_maps_to (g := cls) (t := univ) (by simp), Fintype.sum_option]
    have h0 : ∑ u ∈ univ.filter (fun u => cls u = none), shift d (cls u) = 0 :=
      sum_eq_zero fun u hu => by rw [(mem_filter.1 hu).2]; rfl
    rw [h0, zero_add]
    refine sum_congr rfl fun i _ => ?_
    rw [sum_congr rfl fun u hu => by rw [(mem_filter.1 hu).2], sum_const]
    rfl
  have cond' : ∑ l, β l • l = 2 • (∑ u, z u) + 2 • (∑ a, α a • a) + ∑ i, n i • gen d i := by
    have h1 : ∑ a, M a • a = (∑ a, β a • a) + (2 * s) • ∑ a : Π j, ZMod (d j), a := by
      simp only [eM, add_smul, sum_add_distrib, smul_sum]
    have h2 : ∑ a, N a • a = (∑ a, α a • a) + s • ∑ a : Π j, ZMod (d j), a := by
      simp only [eN, add_smul, sum_add_distrib, smul_sum]
    rw [h1, h2, shift_sum, smul_add, ← mul_smul] at cond
    refine add_right_cancel (b := (2 * s) • ∑ a : Π j, ZMod (d j), a) (cond.symm.trans ?_)
    abel
  obtain ⟨Q, w, Qc, Qw, Qt, Qs⟩ := exists_pairs β α n (∑ u, z u) βC D sM cond'
  let ty : Q → Fin g := fun p => p.1.1
  let t : Q → Π j, ZMod (d j) := fun p => p.1.2
  have cardQ : Fintype.card Q = Q.card := Multiset.card_coe Q
  have types_c : ∀ i, types Q i = (univ.filter fun p : Q => ty p = i).card := fun i => countP_coe Q _
  have usage_c : ∀ l, usage Q l = (univ.filter fun p : Q => t p = l).card
      + (univ.filter fun p : Q => t p + gen d (ty p) = l).card := fun l => by
    rw [usage, countP_coe, countP_coe]
  have tops_c : ∑ p : Q, t p = tops Q := by
    have h := Multiset.map_univ_coe Q
    have : ∑ p : Q, t p = (((univ : Finset Q).val.map (fun x : Q => x.1)).map Prod.snd).sum := by
      rw [Multiset.map_map]; rfl
    rw [this, h]; rfl
  have one : ∀ i, ∃ p : Q, ty p = i := by
    intro i
    have := (Qt i).1
    rw [types_c] at this
    obtain ⟨p, hp⟩ := card_pos.1 this
    exact ⟨p, (mem_filter.1 hp).2⟩
  choose pick hpick using one
  have : DecidableEq Q := Classical.decEq _
  set Y : Fin g → Π j, ZMod (d j) := fun i =>
    (∑ p ∈ univ.filter (fun p : Q => ty p = i), t p) - ∑ u ∈ univ.filter (fun u => cls u = some i), z u with hY
  let y1 : Q → Π j, ZMod (d j) := fun p => if p = pick (ty p) then Y (ty p) else 0
  have y1sum : ∀ i, ∑ p ∈ univ.filter (fun p : Q => ty p = i), (t p - y1 p)
      = ∑ u ∈ univ.filter (fun u => cls u = some i), z u := by
    intro i
    have : ∑ p ∈ univ.filter (fun p : Q => ty p = i), y1 p = Y i := by
      have e : ∀ p ∈ univ.filter (fun p : Q => ty p = i), y1 p = if p = pick i then Y i else 0 := by
        intro p hp
        simp only [y1, (mem_filter.1 hp).2]
      rw [sum_congr rfl e, sum_ite_eq']
      simp [hpick i]
    rw [sum_sub_distrib, this, hY]
    exact sub_sub_cancel _ _
  have y1le : ∀ a, (univ.filter fun p => y1 p = a).card ≤ α a := fun a =>
    (card_le_univ _).trans ((cardQ ▸ Qc).trans (αC a))
  set α' : (Π j, ZMod (d j)) → ℕ := fun a => α a - (univ.filter fun p => y1 p = a).card with hα'
  have sum_y1 : ∑ a, (univ.filter fun p => y1 p = a).card = Q.card := by
    rw [← cardQ, ← card_univ, ← card_eq_sum_card_fiberwise (by simp)]
  have sum_usage_card : ∑ l, usage Q l = 2 * Q.card := by
    simp only [usage_c, sum_add_distrib]
    rw [← card_eq_sum_card_fiberwise (by simp), ← card_eq_sum_card_fiberwise (by simp), card_univ, cardQ,
      two_mul]
  have sum_w : ∑ l, w l + Q.card = D := by
    have h1 : ∑ l, β l = ∑ l, usage Q l + 2 * ∑ l, w l := by
      rw [mul_sum, ← sum_add_distrib]
      exact sum_congr rfl fun l _ => Qw l
    omega
  have sum_α' : ∑ a, α' a + Q.card = D := by
    rw [← sum_y1, ← sum_add_distrib]
    refine sum_congr rfl fun a _ => ?_
    have := y1le a
    simp only [hα']
    omega
  let P0 := Σ l : Π j, ZMod (d j), Fin (w l)
  have cardP0 : Fintype.card P0 = ∑ l, w l := by
    simp [P0]
  obtain ⟨y0, hy0⟩ := exists_fibres (P := P0) α' (by rw [cardP0]; omega)
  let l0 : P0 → Π j, ZMod (d j) := Sigma.fst
  have hl0 : ∀ l, (univ.filter fun p => l0 p = l).card = w l := by
    intro l
    have : (univ.filter fun p : P0 => l0 p = l) = (univ : Finset (Fin (w l))).map
        ⟨fun i => (⟨l, i⟩ : P0), fun _ _ h => eq_of_heq (Sigma.mk.inj h).2⟩ := by
      ext ⟨a, i⟩
      simp only [mem_filter, mem_univ, true_and, mem_map, Function.Embedding.coeFn_mk, l0]
      constructor
      · rintro rfl; exact ⟨i, rfl⟩
      · rintro ⟨j, h⟩; exact (congrArg Sigma.fst h).symm
    rw [this]; simp
  have wE : ∀ l, w l ≤ E := fun l => by
    have := Qw l; have := βE l; omega
  have α'E : ∀ a, α' a ≤ E := fun a => (Nat.sub_le _ _).trans (αE a)
  obtain ⟨σ, hσ⟩ := swap_lemma l0 y0 E E (fun v => (hl0 v).le.trans (wE v)) (fun v => (hy0 v).le.trans (α'E v))
  let f : Q ⊕ P0 → Option (Fin g) × (Π j, ZMod (d j)) :=
    Sum.elim (fun p => (some (ty p), t p - y1 p)) (fun p => (none, l0 (σ p) - y0 p))
  have hf : ∀ q, (univ.filter fun q' => f q' = f q).card ≤ (univ.filter fun u => (cls u, z u) = f q).card := by
    rintro (p | p)
    · have h1 : (univ.filter fun q' => f q' = f (.inl p)).card ≤ (univ : Finset Q).card := by
        refine le_trans (card_le_card ?_) (card_map (s := univ) Function.Embedding.inl).le
        rintro (q | q) hq
        · exact mem_map_of_mem _ (mem_univ q)
        · rw [mem_filter] at hq
          exact absurd (congrArg Prod.fst hq.2) (by simp [f])
      refine h1.trans ((cardQ ▸ Qc).trans ((pat (ty p) (t p - y1 p)).trans (card_le_card ?_)))
      intro u hu
      simpa [f] using hu
    · have h1 : (univ.filter fun q' => f q' = f (.inr p)).card
          ≤ (univ.filter fun q : P0 => l0 (σ q) - y0 q = l0 (σ p) - y0 p).card := by
        refine le_trans (card_le_card ?_) (card_map Function.Embedding.inr).le
        rintro (q | q) hq
        · rw [mem_filter] at hq
          exact absurd (congrArg Prod.fst hq.2) (by simp [f])
        · rw [mem_filter] at hq
          exact mem_map_of_mem _ (mem_filter.2 ⟨mem_univ q, congrArg Prod.snd hq.2⟩)
      refine h1.trans ((hσ _).trans ?_)
      have e : E + E + 2 = 2 * E + 2 := by omega
      rw [e]
      refine (pat0 (l0 (σ p) - y0 p)).trans (card_le_card ?_)
      intro u hu
      simpa [f] using hu
  obtain ⟨φ, φinj, hφ⟩ := exists_matching f (fun u => (cls u, z u)) hf
  have clsφ : ∀ q, cls (φ q) = (f q).1 := fun q => congrArg Prod.fst (hφ q)
  have zφ : ∀ q, z (φ q) = (f q).2 := fun q => congrArg Prod.snd (hφ q)
  set R := univ \ univ.image φ with hR
  have Rc : R.card = k * s := by
    rw [hR, card_sdiff_of_subset (subset_univ _), card_image_of_injective _ φinj, card_univ, card_univ,
      Fintype.card_sum, cardQ, cardP0]
    omega
  let Rcl : Option (Fin g) → Finset I := fun c => R.filter fun u => cls u = c
  have Rsum : ∑ c, (Rcl c).card = k * s := by
    rw [← Rc, card_eq_sum_card_fiberwise (f := cls) (s := R) (t := univ) (by simp)]
  have inl_count : ∀ i, (univ.filter fun q => cls (φ q) = some i).card = (univ.filter fun p : Q => ty p = i).card := by
    intro i
    symm
    refine card_bij (fun p _ => .inl p) (fun p hp => ?_) (fun _ _ _ _ h => Sum.inl.inj h) ?_
    · rw [mem_filter] at hp ⊢
      exact ⟨mem_univ _, by rw [clsφ]; simp [f, hp.2]⟩
    · rintro (p | p) hq
      · rw [mem_filter, clsφ] at hq
        exact ⟨p, by simpa [f] using hq, rfl⟩
      · rw [mem_filter, clsφ] at hq
        simp [f] at hq
  have Rsome : ∀ i, k ∣ (Rcl (some i)).card := by
    intro i
    have h1 := count_split φ φinj (fun u => cls u = some i)
    rw [inl_count, ← types_c] at h1
    have h2 : n i = types Q i + (Rcl (some i)).card := h1
    have h3 := (Qt i).2
    have h4 : ((n i : ℕ) : ZMod k) = ((types Q i : ℕ) : ZMod k) + (((Rcl (some i)).card : ℕ) : ZMod k) := by
      rw [h2, Nat.cast_add]
    rw [← h3] at h4
    exact (ZMod.natCast_eq_zero_iff _ _).1 (add_left_cancel (a := ((types Q i : ℕ) : ZMod k))
      (h4.symm.trans (add_zero _).symm))
  have Rall : ∀ c, k ∣ (Rcl c).card := by
    rintro (_ | i)
    · have h1 : k ∣ ∑ c, (Rcl c).card := Rsum ▸ dvd_mul_right k s
      rw [Fintype.sum_option] at h1
      exact (Nat.dvd_add_iff_left (dvd_sum fun i _ => Rsome i)).2 h1
    · exact Rsome i
  choose m hm using Rall
  have msum : ∑ c, m c = s := by
    have : k * ∑ c, m c = k * s := by
      rw [mul_sum, ← Rsum]
      exact sum_congr rfl fun c _ => (hm c).symm
    exact Nat.eq_of_mul_eq_mul_left hk0 this
  have zsome : ∀ i, ∑ u ∈ Rcl (some i), z u = 0 := by
    intro i
    have h1 := sum_sdiff (f := z) (s₁ := (univ.filter fun p : Q => ty p = i).image (fun p => φ (.inl p)))
      (s₂ := univ.filter fun u => cls u = some i) (by
        intro u hu
        obtain ⟨p, hp, rfl⟩ := mem_image.1 hu
        rw [mem_filter] at hp ⊢
        exact ⟨mem_univ _, by rw [clsφ]; simp [f, hp.2]⟩)
    have e : (univ.filter fun u => cls u = some i) \ (univ.filter fun p : Q => ty p = i).image (fun p => φ (.inl p))
        = Rcl (some i) := by
      ext u
      simp only [Rcl, hR, mem_sdiff, mem_filter, mem_univ, true_and, mem_image, not_exists, not_and]
      constructor
      · rintro ⟨hc, h⟩
        refine ⟨?_, hc⟩
        rintro (p | p) rfl
        · rw [clsφ] at hc
          exact h p (by simpa [f] using hc) rfl
        · rw [clsφ] at hc
          simp [f] at hc
      · rintro ⟨h, hc⟩
        exact ⟨hc, fun p _ hp => h _ hp⟩
    have e2 : ∑ u ∈ (univ.filter fun p : Q => ty p = i).image (fun p => φ (.inl p)), z u
        = ∑ u ∈ univ.filter (fun u => cls u = some i), z u := by
      rw [sum_image (fun _ _ _ _ h => Sum.inl.inj (φinj h)), ← y1sum i]
      exact sum_congr rfl fun p _ => by rw [zφ]; rfl
    rw [e, e2] at h1
    exact add_right_cancel (h1.trans (zero_add _).symm)
  have sumfib : ∀ {P : Type} [Fintype P] (h : P → Π j, ZMod (d j)) (c : (Π j, ZMod (d j)) → ℕ),
      (∀ v, (univ.filter fun p => h p = v).card = c v) → ∑ p, h p = ∑ v, c v • v := by
    intro P _ h c hc
    rw [← sum_fiberwise_of_maps_to (g := h) (t := univ) (by simp)]
    refine sum_congr rfl fun v _ => ?_
    rw [sum_congr rfl fun p hp => (mem_filter.1 hp).2, sum_const, hc]
  have Rz : ∑ u ∈ R, z u = 0 := by
    have h1 : ∑ u ∈ R, z u + ∑ q, z (φ q) = ∑ u, z u := by
      have := sum_sdiff (f := z) (subset_univ (univ.image φ))
      rwa [sum_image φinj.injOn] at this
    have h2 : ∑ q, z (φ q) = ∑ u, z u := by
      rw [Fintype.sum_sum_type]
      have a : ∑ p : Q, z (φ (.inl p)) = tops Q - ∑ a, (univ.filter fun p => y1 p = a).card • a := by
        rw [← tops_c, ← sumfib y1 _ (fun v => rfl), ← sum_sub_distrib]
        exact sum_congr rfl fun p _ => by rw [zφ]; rfl
      have b : ∑ p : P0, z (φ (.inr p)) = ∑ l, w l • l - ∑ a, α' a • a := by
        rw [← sumfib l0 w hl0, ← sumfib y0 α' hy0, ← Equiv.sum_comp σ l0, ← sum_sub_distrib]
        exact sum_congr rfl fun p _ => by rw [zφ]; rfl
      have c : ∑ a, α a • a = (∑ a, (univ.filter fun p => y1 p = a).card • a) + ∑ a, α' a • a := by
        rw [← sum_add_distrib]
        refine sum_congr rfl fun a _ => ?_
        rw [← add_smul]
        congr 1
        have := y1le a
        simp only [hα']
        omega
      rw [a, b]
      rw [c] at Qs
      rw [sub_add_sub_comm, Qs]
      abel
    rw [h2] at h1
    exact add_right_cancel (h1.trans (zero_add _).symm)
  have zall : ∀ c, ∑ u ∈ Rcl c, z u = 0 := by
    rintro (_ | i)
    · have h1 : ∑ c, ∑ u ∈ Rcl c, z u = 0 := by
        rw [← Rz, ← sum_fiberwise_of_maps_to (g := cls) (s := R) (t := univ) (by simp)]
      rw [Fintype.sum_option, sum_eq_zero fun i _ => zsome i, add_zero] at h1
      exact h1
    · exact zsome i
  have bl : ∀ c, ∃ y : I → Π j, ZMod (d j), ∀ a, ((Rcl c).filter fun u => y u = a).card = m c
      ∧ ((Rcl c).filter fun u => y u + z u = a).card = m c := fun c =>
    blocks z (m c) (Rcl c) (by rw [hm c, mul_comm]) (zall c)
  choose yc hyc using bl
  let yP : Q ⊕ P0 → Π j, ZMod (d j) := Sum.elim y1 y0
  let y : I → Π j, ZMod (d j) := fun u => if h : ∃ q, φ q = u then yP h.choose else yc (cls u) u
  have yφ : ∀ q, y (φ q) = yP q := by
    intro q
    have h : ∃ q', φ q' = φ q := ⟨q, rfl⟩
    simp only [y, dite_eq_left h]
    rw [φinj h.choose_spec]
  have yR : ∀ c, ∀ u ∈ Rcl c, y u = yc c u := by
    intro c u hu
    rw [mem_filter, hR, mem_sdiff] at hu
    have : ¬ ∃ q, φ q = u := by
      rintro ⟨q, rfl⟩
      exact hu.1.2 (mem_image_of_mem _ (mem_univ _))
    simp only [y, dite_eq_right this, hu.2]
  have overR : ∀ (pr : I → Prop) [DecidablePred pr], (R.filter pr).card = ∑ c, ((Rcl c).filter pr).card := by
    intro pr _
    rw [card_eq_sum_card_fiberwise (f := cls) (s := R.filter pr) (t := univ) (by simp)]
    exact sum_congr rfl fun c _ => by rw [filter_comm]
  have sumP : ∀ (pr : Q ⊕ P0 → Prop) [DecidablePred pr], (univ.filter pr).card
      = (univ.filter fun p => pr (.inl p)).card + (univ.filter fun p => pr (.inr p)).card := by
    intro pr _
    rw [card_filter, card_filter, card_filter, Fintype.sum_sum_type]
  refine ⟨y, fun a => ?_, fun a => ?_⟩
  · rw [count_split φ φinj, ← hR, overR, sumP, eN a, ← msum]
    have h1 : (univ.filter fun p : Q => y (φ (.inl p)) = a) = univ.filter fun p => y1 p = a :=
      filter_congr fun p _ => by rw [yφ]; rfl
    have h2 : (univ.filter fun p : P0 => y (φ (.inr p)) = a) = univ.filter fun p => y0 p = a :=
      filter_congr fun p _ => by rw [yφ]; rfl
    have h3 : ∀ c, ((Rcl c).filter fun u => y u = a).card = m c := fun c => by
      rw [filter_congr fun u hu => by rw [yR c u hu]]
      exact (hyc c a).1
    rw [h1, h2, hy0 a, sum_congr rfl fun c _ => h3 c]
    simp only [hα']
    rw [Nat.add_sub_cancel' (y1le a)]
  · rw [count_split φ φinj (fun u => y u + z u = a), count_split φ φinj (fun u => y u + z u + shift d (cls u) = a),
      ← hR, overR, overR, sumP, sumP, eM a, Qw a, usage_c, ← msum]
    have v1 : ∀ p : Q, y (φ (.inl p)) + z (φ (.inl p)) = t p := fun p => by
      rw [yφ, zφ]; simp [yP, f]
    have v2 : ∀ p : P0, y (φ (.inr p)) + z (φ (.inr p)) = l0 (σ p) := fun p => by
      rw [yφ, zφ]; simp [yP, f]
    have c1 : ∀ p : Q, shift d (cls (φ (.inl p))) = gen d (ty p) := fun p => by rw [clsφ]; rfl
    have c2 : ∀ p : P0, shift d (cls (φ (.inr p))) = 0 := fun p => by rw [clsφ]; rfl
    have h1 : (univ.filter fun p : Q => y (φ (.inl p)) + z (φ (.inl p)) = a) = univ.filter fun p => t p = a :=
      filter_congr fun p _ => by rw [v1]
    have h2 : (univ.filter fun p : Q => y (φ (.inl p)) + z (φ (.inl p)) + shift d (cls (φ (.inl p))) = a)
        = univ.filter fun p => t p + gen d (ty p) = a := filter_congr fun p _ => by rw [v1, c1]
    have sw : (univ.filter fun p : P0 => l0 (σ p) = a).card = w a := by
      rw [← hl0 a]
      exact card_bij (fun p _ => σ p) (by simp) (fun _ _ _ _ h => σ.injective h)
        (fun b hb => ⟨σ.symm b, by simpa using hb, by simp⟩)
    have h3 : (univ.filter fun p : P0 => y (φ (.inr p)) + z (φ (.inr p)) = a) = univ.filter fun p => l0 (σ p) = a :=
      filter_congr fun p _ => by rw [v2]
    have h4 : (univ.filter fun p : P0 => y (φ (.inr p)) + z (φ (.inr p)) + shift d (cls (φ (.inr p))) = a)
        = univ.filter fun p => l0 (σ p) = a := filter_congr fun p _ => by rw [v2, c2, add_zero]
    have r1 : ∀ c, ((Rcl c).filter fun u => y u + z u = a).card = m c := fun c => by
      rw [filter_congr fun u hu => by rw [yR c u hu]]
      exact (hyc c a).2
    have r2 : ∀ c, ((Rcl c).filter fun u => y u + z u + shift d (cls u) = a).card = m c := fun c => by
      have e : ∀ u ∈ Rcl c, (y u + z u + shift d (cls u) = a) ↔ (yc c u + z u = a - shift d c) := by
        intro u hu
        rw [yR c u hu, (mem_filter.1 hu).2, eq_sub_iff_add_eq]
      rw [filter_congr e]
      exact (hyc c _).2
    rw [h1, h2, h3, h4, sw, sum_congr rfl fun c _ => r1 c, sum_congr rfl fun c _ => r2 c]
    have e : (univ.sum m : ℕ) = ∑ c, m c := by congr!
    rw [e]
    omega

end Cordial
