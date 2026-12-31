import Mathlib

/-!
# The counting lemma (section 1 of `small_power_B_31dec.md`)

`N t` = number of edge lengths that are at most `t`.  If `|N t - t| ≤ Δ` for `t = 0, …, n-1`, the `k`-th shortest
length is within `Δ` of `k`.
-/

namespace SmallPower

/-- In a sorted list, at least `i+1` entries are at most the `i`-th one (counting from `0`). -/
theorem succ_le_countP {l : List ℕ} (h : l.Pairwise (· ≤ ·)) (i : ℕ) (hi : i < l.length) :
    i + 1 ≤ l.countP (· ≤ l[i]) := by
  have all : (l.take (i + 1)).countP (· ≤ l[i]) = (l.take (i + 1)).length := by
    rw [List.countP_eq_length]
    intro x hx
    obtain ⟨j, hj, rfl⟩ := List.getElem_of_mem hx
    rw [List.length_take] at hj
    rw [List.getElem_take, decide_eq_true_eq]
    rcases Nat.lt_or_ge j i with c | c
    · exact List.pairwise_iff_getElem.1 h j i (by omega) hi c
    · obtain rfl : j = i := by omega
      exact le_rfl
  have := (List.take_sublist (i + 1) l).countP_le (p := fun x => decide (x ≤ l[i]))
  rw [all, List.length_take] at this
  omega

/-- In a sorted list, at most `i` entries are below the `i`-th one. -/
theorem countP_lt_le {l : List ℕ} (h : l.Pairwise (· ≤ ·)) (i : ℕ) (hi : i < l.length) :
    l.countP (· < l[i]) ≤ i := by
  have none : (l.drop i).countP (· < l[i]) = 0 := by
    rw [List.countP_eq_zero]
    intro x hx
    obtain ⟨j, hj, rfl⟩ := List.getElem_of_mem hx
    rw [List.length_drop] at hj
    rw [List.getElem_drop, decide_eq_true_eq, not_lt]
    rcases Nat.eq_zero_or_pos j with c | c
    · subst c; simp
    · exact List.pairwise_iff_getElem.1 h i (i + j) hi (by omega) (by omega)
  have split : l.countP (· < l[i]) = (l.take i).countP (· < l[i]) + (l.drop i).countP (· < l[i]) := by
    rw [← List.countP_append, List.take_append_drop]
  rw [split, none]
  have := List.countP_le_length (p := fun x => decide (x < l[i])) (l := l.take i)
  rw [List.length_take] at this
  omega

/-- **Counting lemma.**  `s` is the multiset of lengths, all between `1` and `n-1`. -/
theorem count_sorted (s : Multiset ℕ) (n Δ : ℕ) (hs : ∀ x ∈ s, 1 ≤ x ∧ x ≤ n - 1)
    (hN : ∀ t, t ≤ n - 1 → t ≤ s.countP (· ≤ t) + Δ ∧ s.countP (· ≤ t) ≤ t + Δ) :
    ∀ (i : ℕ) (hi : i < (s.sort (· ≤ ·)).length),
      (s.sort (· ≤ ·))[i] ≤ i + 1 + Δ ∧ i + 1 ≤ (s.sort (· ≤ ·))[i] + Δ := by
  intro i hi
  have sorted : (s.sort (· ≤ ·)).Pairwise (· ≤ ·) := s.pairwise_sort _
  have eq : ∀ (p : ℕ → Prop) [DecidablePred p], (s.sort (· ≤ ·)).countP (fun x => decide (p x)) = s.countP p := by
    intro p _
    conv_rhs => rw [← s.sort_eq (· ≤ ·)]
    rw [Multiset.coe_countP]
  set x := (s.sort (· ≤ ·))[i] with hx
  have mem : x ∈ s := (Multiset.mem_sort (· ≤ ·)).1 (List.getElem_mem hi)
  obtain ⟨x1, xn⟩ := hs x mem
  have a := succ_le_countP sorted i hi
  have b := countP_lt_le sorted i hi
  rw [← hx, eq (· ≤ x)] at a
  rw [← hx, eq (· < x)] at b
  constructor
  · have c : s.countP (· ≤ x - 1) = s.countP (· < x) :=
      Multiset.countP_congr rfl fun y _ => by simp only [eq_iff_iff]; omega
    have := (hN (x - 1) (by omega)).1
    omega
  · have := (hN x xn).2
    omega

end SmallPower
