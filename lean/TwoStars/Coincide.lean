import TwoStars.Finish

/-!
# Lemma 2: coincidences

Every number in a repair is linear in `t`; written `2x = c + s·t`.  Two of them are in one fold pair for at most one
`t` each way, unless the formula forces it for all `t`.
-/

open Finset

namespace TwoStars

/-- `q = (c, s)`: the pair `p`, `q` is not in one fold pair for every `t` -/
def Apart (M : ℤ) (p q : ℤ × ℤ) : Prop := (p.2 = q.2 → p.1 ≠ q.1) ∧ (p.2 = -q.2 → p.1 + q.1 ≠ 2 * M)

/-- the at most two values of `t` for which `p` and `q` are in one fold pair -/
def clash (M : ℤ) (p q : ℤ × ℤ) : Finset ℤ := {(q.1 - p.1) / (p.2 - q.2), (2 * M - p.1 - q.1) / (p.2 + q.2)}

theorem mem_clash {M t x y : ℤ} {p q : ℤ × ℤ} (h : Apart M p q) (hx : 2 * x = p.1 + p.2 * t)
    (hy : 2 * y = q.1 + q.2 * t) (e : canon M x = canon M y) : t ∈ clash M p q := by
  unfold clash
  rw [mem_insert, mem_singleton]
  rcases canon_eq.1 e with e | e
  · have k : (p.2 - q.2) * t = q.1 - p.1 := by rw [sub_mul]; omega
    have ne : p.2 - q.2 ≠ 0 := fun z => by
      rw [z, zero_mul] at k
      exact h.1 (by omega) (by omega)
    exact Or.inl (by rw [← k, Int.mul_ediv_cancel_left _ ne])
  · have k : (p.2 + q.2) * t = 2 * M - p.1 - q.1 := by rw [add_mul]; omega
    have ne : p.2 + q.2 ≠ 0 := fun z => by
      rw [z, zero_mul] at k
      exact h.2 (by omega) (by omega)
    exact Or.inr (by rw [← k, Int.mul_ediv_cancel_left _ ne])

theorem card_clash (M : ℤ) (p q : ℤ × ℤ) : (clash M p q).card ≤ 2 := card_le_two

/-- all the `t` for which some two of the list are in one fold pair -/
def clashes (M : ℤ) : List (ℤ × ℤ) → Finset ℤ
  | [] => ∅
  | p :: l => (l.toFinset.biUnion (clash M p)) ∪ clashes M l

theorem card_clashes (M : ℤ) (l : List (ℤ × ℤ)) : (clashes M l).card ≤ l.length * l.length := by
  induction l with
  | nil => simp [clashes]
  | cons p l ih =>
    refine (card_union_le _ _).trans ?_
    have h1 : (l.toFinset.biUnion (clash M p)).card ≤ l.length * 2 :=
      card_biUnion_le.trans ((sum_le_card_nsmul _ _ 2 fun q _ => card_clash M p q).trans
        (Nat.mul_le_mul (List.toFinset_card_le _) le_rfl))
    rw [List.length_cons]
    nlinarith

/-- outside `clashes`, numbers with these formulas lie in different fold pairs -/
theorem nodup_of_not_clash {M t : ℤ} {l : List (ℤ × ℤ)} (ap : l.Pairwise (Apart M)) {xs : List ℤ}
    (f : List.Forall₂ (fun x (p : ℤ × ℤ) => 2 * x = p.1 + p.2 * t) xs l) (nt : t ∉ clashes M l) :
    (xs.map (canon M)).Nodup := by
  induction f with
  | nil => exact List.nodup_nil
  | @cons x p xs l h f ih =>
    rw [List.pairwise_cons] at ap
    simp only [clashes, mem_union, not_or] at nt
    rw [List.map_cons, List.nodup_cons]
    refine ⟨fun c => ?_, ih ap.2 nt.2⟩
    obtain ⟨y, hy, e⟩ := List.mem_map.1 c
    have : ∃ q ∈ l, 2 * y = q.1 + q.2 * t := by
      clear ih ap nt c
      induction f with
      | nil => cases hy
      | @cons a b as bs hab _ ih =>
        rcases List.mem_cons.1 hy with rfl | hy
        · exact ⟨b, List.mem_cons_self, hab⟩
        · obtain ⟨q, hq, e⟩ := ih hy
          exact ⟨q, List.mem_cons_of_mem _ hq, e⟩
    obtain ⟨q, hq, ey⟩ := this
    exact nt.1 (mem_biUnion.2 ⟨q, List.mem_toFinset.2 hq, mem_clash (ap.1 q hq) h ey e.symm⟩)

/-! ## The two cases of the page -/

/-- the formulas of a repair with `b = y0 + σ t` even: `t, y1, a, b, b/2` -/
def evenForms (M y0 d0 σ : ℤ) : List (ℤ × ℤ) := [(0, 2), (M + d0, 1), (M - d0, 1), (2 * y0, 2 * σ), (y0, σ)]

theorem even_apart {M y0 d0 σ : ℤ} (hσ : σ = 1 ∨ σ = -1) (y00 : 0 < y0) (y0M : y0 < M) (d00 : 0 < d0)
    (d0M : d0 < M) (ne : y0 + d0 ≠ M) : (evenForms M y0 d0 σ).Pairwise (Apart M) := by
  rcases hσ with rfl | rfl <;>
    simp only [evenForms, List.pairwise_cons, List.mem_cons, List.not_mem_nil, or_false, forall_eq_or_imp,
      forall_eq, Apart, List.Pairwise.nil, and_true, IsEmpty.forall_iff, implies_true] <;>
    omega

/-- the formulas of the second of an odd pair, `b` being already chosen: `t', y1', a', b', y3, y4`;
`τ` says on which side of `b` the new `b'` is -/
def oddForms (M y0 d0 σ b τ : ℤ) : List (ℤ × ℤ) :=
  [(0, 2), (M + d0, 1), (M - d0, 1), (2 * y0, 2 * σ), (b + y0, σ), (τ * (y0 - b), τ * σ)]

/-- the values of `b` to avoid -/
def badB (M y0 d0 : ℤ) : Finset ℤ :=
  {M - d0 - y0, M + d0 - y0, y0 - M + d0, y0 - M - d0, M + d0 + y0, M - d0 + y0, d0 + y0 - M, y0 - d0 - M}

theorem card_badB (M y0 d0 : ℤ) : (badB M y0 d0).card ≤ 8 := by
  unfold badB
  refine (card_insert_le _ _).trans (Nat.succ_le_succ ?_)
  refine (card_insert_le _ _).trans (Nat.succ_le_succ ?_)
  refine (card_insert_le _ _).trans (Nat.succ_le_succ ?_)
  refine (card_insert_le _ _).trans (Nat.succ_le_succ ?_)
  refine (card_insert_le _ _).trans (Nat.succ_le_succ ?_)
  refine (card_insert_le _ _).trans (Nat.succ_le_succ ?_)
  refine (card_insert_le _ _).trans (Nat.succ_le_succ ?_)
  simp

theorem odd_apart {M y0 d0 σ b τ : ℤ} (hσ : σ = 1 ∨ σ = -1) (hτ : τ = 1 ∨ τ = -1) (b0 : 0 < b) (bM : b < M)
    (y00 : 0 < y0) (y0M : y0 < M) (d00 : 0 < d0) (d0M : d0 < M) (nb : b ∉ badB M y0 d0) :
    (oddForms M y0 d0 σ b τ).Pairwise (Apart M) := by
  simp only [badB, mem_insert, mem_singleton, not_or] at nb
  rcases hσ with rfl | rfl <;> rcases hτ with rfl | rfl <;>
    simp only [oddForms, List.pairwise_cons, List.mem_cons, List.not_mem_nil, or_false, forall_eq_or_imp,
      forall_eq, Apart, List.Pairwise.nil, and_true, IsEmpty.forall_iff, implies_true] <;>
    omega

end TwoStars
