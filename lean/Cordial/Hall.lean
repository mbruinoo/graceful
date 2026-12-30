import Mathlib
import Cordial.EGZ

/-!
# Three combinatorial tools: Hall's theorem, the swap lemma, zero-sum blocks
-/

open Finset

namespace Cordial

section Hall

variable {A ι : Type} [AddCommGroup A] [Fintype A] [DecidableEq A] [Fintype ι] [DecidableEq ι]

/-- `z` is realised: numbers `y`, all different, such that the differences `y - z` are all different. -/
def Realised (z : ι → A) : Prop :=
  ∃ y : ι → A, Function.Injective y ∧ Function.Injective fun i => y i - z i

omit [Fintype A] [DecidableEq A] [Fintype ι] in
/-- The end of the exchange: the active index `a` takes `c`, the spare index `v` takes `o`. -/
theorem realised_of_fit (z : ι → A) (v a : ι) (hav : a ≠ v) (f : ι → A) (c o q s : A)
    (finj : ∀ i j, i ≠ a → i ≠ v → j ≠ a → j ≠ v → f i = f j → i = j)
    (dinj : ∀ i j, i ≠ a → i ≠ v → j ≠ a → j ≠ v → f i - z i = f j - z j → i = j)
    (cf : ∀ i, i ≠ a → i ≠ v → f i ≠ c) (of' : ∀ i, i ≠ a → i ≠ v → f i ≠ o) (co : c ≠ o)
    (qf : ∀ i, i ≠ a → i ≠ v → f i - z i ≠ q) (sf : ∀ i, i ≠ a → i ≠ v → f i - z i ≠ s) (qs : q ≠ s)
    (sum : c + o = z a + z v + q + s) (fit : c - z a = q) : Realised z := by
  have dv : o - z v = s := by
    have : o = z a + z v + q + s - c := by rw [← sum]; abel
    rw [this, ← fit]; abel
  refine ⟨fun i => if i = a then c else if i = v then o else f i, ?_, ?_⟩
  · intro i j h
    dsimp only at h
    split_ifs at h with h1 h2 h3 h4 h5 h6 h7
    all_goals try (subst_vars; rfl)
    all_goals try exact absurd h co
    all_goals try exact absurd h.symm co
    all_goals try exact absurd h (cf _ (by assumption) (by assumption)).symm
    all_goals try exact absurd h (cf _ (by assumption) (by assumption))
    all_goals try exact absurd h (of' _ (by assumption) (by assumption)).symm
    all_goals try exact absurd h (of' _ (by assumption) (by assumption))
    all_goals exact finj i j (by assumption) (by assumption) (by assumption) (by assumption) h
  · intro i j h
    have key : ∀ i, (if i = a then c else if i = v then o else f i) - z i
        = if i = a then q else if i = v then s else f i - z i := by
      intro i
      split_ifs with h1 h2
      · rw [h1, fit]
      · rw [h2, dv]
      · rfl
    dsimp only at h
    rw [key, key] at h
    split_ifs at h with h1 h2 h3 h4 h5 h6 h7
    all_goals try (subst_vars; rfl)
    all_goals try exact absurd h qs
    all_goals try exact absurd h.symm qs
    all_goals try exact absurd h (qf _ (by assumption) (by assumption)).symm
    all_goals try exact absurd h (qf _ (by assumption) (by assumption))
    all_goals try exact absurd h (sf _ (by assumption) (by assumption)).symm
    all_goals try exact absurd h (sf _ (by assumption) (by assumption))
    all_goals exact dinj i j (by assumption) (by assumption) (by assumption) (by assumption) h

/-- **The exchange.**  `T` is the set of indices that have already moved.  `c` is the number the active index `a`
tries, `o` the other free number, `q`, `s` the two free differences. -/
theorem exchange (z : ι → A) (v : ι) (hcard : Fintype.card ι = Fintype.card A) (q s : A) (n : ℕ) :
    ∀ (T : Finset ι) (a : ι) (f : ι → A) (c o : A), (univ \ T).card = n → a ≠ v →
    (∀ i j, i ≠ a → i ≠ v → j ≠ a → j ≠ v → f i = f j → i = j) →
    (∀ i j, i ≠ a → i ≠ v → j ≠ a → j ≠ v → f i - z i = f j - z j → i = j) →
    (∀ i, i ≠ a → i ≠ v → f i ≠ c) → (∀ i, i ≠ a → i ≠ v → f i ≠ o) → c ≠ o →
    (∀ i, i ≠ a → i ≠ v → f i - z i ≠ q) → (∀ i, i ≠ a → i ≠ v → f i - z i ≠ s) → q ≠ s →
    c + o = z a + z v + q + s →
    (∀ b ∈ T, z b + z v + q + s - f b ≠ o) →
    (∀ b ∈ T, ∀ i, i ≠ a → i ≠ v → i ∉ T → z b + z v + q + s - f b ≠ f i) →
    a ∉ T → (∀ b ∈ T, b ≠ v) → Realised z := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro T a f c o hn hav finj dinj cf of' co qf sf qs sum I1 I2 haT hTv
    by_cases fq : c - z a = q
    · exact realised_of_fit z v a hav f c o q s finj dinj cf of' co qf sf qs sum fq
    by_cases fs : c - z a = s
    · exact realised_of_fit z v a hav f c o s q finj dinj cf of' co sf qf qs.symm
        (by rw [sum]; abel) fs
    -- the difference `c - z a` is used: find its holder `j`
    have : ∃ j, j ≠ a ∧ j ≠ v ∧ f j - z j = c - z a := by
      by_contra hcon
      push Not at hcon
      -- otherwise there would be too many differences
      let S : Finset ι := (univ.erase a).erase v
      have hS : S.card + 2 = Fintype.card ι := by
        have h1 : v ∈ univ.erase a := mem_erase.2 ⟨hav.symm, mem_univ _⟩
        have h2 := card_erase_add_one h1
        have h3 := card_erase_add_one (mem_univ a)
        rw [card_univ] at h3
        change ((univ.erase a).erase v).card + 2 = _
        omega
      have hmem : ∀ i, i ∈ S ↔ i ≠ a ∧ i ≠ v := fun i => by simp [S, and_comm]
      have hinj : Set.InjOn (fun i => f i - z i) S := fun i hi j hj h =>
        dinj i j ((hmem i).1 hi).1 ((hmem i).1 hi).2 ((hmem j).1 hj).1 ((hmem j).1 hj).2 h
      have hsub : S.image (fun i => f i - z i) ⊆ ((univ.erase q).erase s).erase (c - z a) := by
        intro x hx
        obtain ⟨i, hi, rfl⟩ := mem_image.1 hx
        have h := (hmem i).1 hi
        simp only [mem_erase, mem_univ, and_true]
        exact ⟨hcon i h.1 h.2, sf i h.1 h.2, qf i h.1 h.2⟩
      have := card_le_card hsub
      rw [card_image_of_injOn hinj] at this
      have h1 : c - z a ∈ (univ.erase q).erase s := by simp [fs, fq]
      have h2 : s ∈ univ.erase q := by simp [qs.symm]
      have h3 := card_erase_add_one h1
      have h4 := card_erase_add_one h2
      have h5 := card_erase_add_one (mem_univ q)
      rw [card_univ] at h5
      omega
    obtain ⟨j, hja, hjv, hj⟩ := this
    have fj : f j = z j + c - z a := by
      have : f j = (f j - z j) + z j := by abel
      rw [this, hj]; abel
    have sum' : o + f j = z j + z v + q + s := by
      have : o = z a + z v + q + s - c := by rw [← sum]; abel
      rw [fj, this]; abel
    have hjT : j ∉ T := by
      intro h
      apply I1 j h
      rw [← sum']; abel
    let f' : ι → A := Function.update f a c
    have f'a : f' a = c := by simp [f']
    have f'ne : ∀ i, i ≠ a → f' i = f i := fun i h => by simp [f', h]
    have hfj : f j ≠ o := of' j hja hjv
    refine ih (univ \ insert a T).card ?_ (insert a T) j f' o (f j) rfl hjv ?_ ?_ ?_ ?_ hfj.symm ?_ ?_ qs sum'
      ?_ ?_ ?_ ?_
    · rw [← hn]
      apply card_lt_card
      refine ⟨sdiff_subset_sdiff Subset.rfl (subset_insert _ _), fun h => ?_⟩
      have := h (show a ∈ univ \ T by simp [haT])
      simp at this
    · intro i k hij hiv hkj hkv h
      by_cases hi : i = a <;> by_cases hk : k = a
      · rw [hi, hk]
      · rw [hi, f'a, f'ne k hk] at h
        exact absurd h.symm (cf k hk hkv)
      · rw [hk, f'a, f'ne i hi] at h
        exact absurd h (cf i hi hiv)
      · rw [f'ne i hi, f'ne k hk] at h
        exact finj i k hi hiv hk hkv h
    · intro i k hij hiv hkj hkv h
      by_cases hi : i = a <;> by_cases hk : k = a
      · rw [hi, hk]
      · rw [hi, f'a, f'ne k hk, ← hj] at h
        exact absurd (dinj j k hja hjv hk hkv h).symm hkj
      · rw [hk, f'a, f'ne i hi, ← hj] at h
        exact absurd (dinj i j hi hiv hja hjv h) hij
      · rw [f'ne i hi, f'ne k hk] at h
        exact dinj i k hi hiv hk hkv h
    · intro i hij hiv
      by_cases hi : i = a
      · rw [hi, f'a]; exact co
      · rw [f'ne i hi]; exact of' i hi hiv
    · intro i hij hiv h
      by_cases hi : i = a
      · rw [hi, f'a] at h
        exact cf j hja hjv h.symm
      · rw [f'ne i hi] at h
        exact hij (finj i j hi hiv hja hjv h)
    · intro i hij hiv
      by_cases hi : i = a
      · rw [hi, f'a]; exact fq
      · rw [f'ne i hi]; exact qf i hi hiv
    · intro i hij hiv
      by_cases hi : i = a
      · rw [hi, f'a]; exact fs
      · rw [f'ne i hi]; exact sf i hi hiv
    · intro b hb
      rcases mem_insert.1 hb with rfl | hb
      · rw [f'a]
        have : z b + z v + q + s - c = o := by rw [← sum]; abel
        rw [this]; exact hfj.symm
      · have hba : b ≠ a := fun h => haT (h ▸ hb)
        rw [f'ne b hba]
        exact I2 b hb j hja hjv hjT
    · intro b hb i hij hiv hiT
      have hia : i ≠ a := fun h => hiT (h ▸ mem_insert_self _ _)
      have hiT' : i ∉ T := fun h => hiT (mem_insert_of_mem h)
      rw [f'ne i hia]
      rcases mem_insert.1 hb with rfl | hb
      · rw [f'a]
        have : z b + z v + q + s - c = o := by rw [← sum]; abel
        rw [this]; exact (of' i hia hiv).symm
      · have hba : b ≠ a := fun h => haT (h ▸ hb)
        rw [f'ne b hba]
        exact I2 b hb i hia hiv hiT'
    · rw [mem_insert]; exact not_or.2 ⟨hja, hjT⟩
    · intro b hb
      rcases mem_insert.1 hb with rfl | hb
      · exact hav
      · exact hTv b hb

/-- Changing a realised list at two places, without changing its sum, keeps it realised. -/
theorem realised_change (hcard : Fintype.card ι = Fintype.card A) (z z' : ι → A) (u v : ι) (huv : u ≠ v)
    (same : ∀ i, i ≠ u → i ≠ v → z' i = z i) (sum : z' u + z' v = z u + z v) (h : Realised z) : Realised z' := by
  obtain ⟨y, hy, hd⟩ := h
  refine exchange z' v hcard (y u - z u) (y v - z v) _ ∅ u y (y v) (y u) rfl huv
    (fun i j _ _ _ _ h => hy h) ?_ ?_ ?_ (fun h => huv (hy h).symm) ?_ ?_ (fun h => huv (hd h)) ?_
    (by simp) (by simp) (by simp) (by simp)
  · intro i j hi hiv hj hjv h
    rw [same i hi hiv, same j hj hjv] at h
    exact hd h
  · exact fun i _ hiv h => hiv (hy h)
  · exact fun i hiu _ h => hiu (hy h)
  · intro i hi hiv h
    rw [same i hi hiv] at h
    exact hi (hd h)
  · intro i hi hiv h
    rw [same i hi hiv] at h
    exact hiv (hd h)
  · rw [sum]; abel

/-- **Hall's theorem (1952).**  If the `z i`, `|A|` of them, add to `0`, there are numbers `y i`, all different,
with all differences `y i - z i` different. -/
theorem hall (hcard : Fintype.card ι = Fintype.card A) (z : ι → A) (hz : ∑ i, z i = 0) : Realised z := by
  have : Nonempty ι := Fintype.card_pos_iff.1 (hcard ▸ Fintype.card_pos)
  obtain ⟨v⟩ := this
  have key : ∀ S : Finset ι, v ∉ S → Realised (fun i => if i ∈ S then z i else
      if i = v then - ∑ j ∈ S, z j else 0) := by
    intro S
    induction S using Finset.induction with
    | empty =>
      intro _
      have e : ι ≃ A := Fintype.equivOfCardEq hcard
      refine ⟨e, e.injective, fun i j h => e.injective ?_⟩
      simpa using h
    | insert u S hu ih =>
      intro hv
      rw [mem_insert, not_or] at hv
      have huv : u ≠ v := Ne.symm hv.1
      refine realised_change hcard _ _ u v huv ?_ ?_ (ih hv.2)
      · intro i hiu hiv
        simp [mem_insert, hiu, hiv]
      · simp only [mem_insert_self, if_true, if_neg hu, if_neg huv, mem_insert, Ne.symm huv, hv.2, or_self,
          if_false, sum_insert hu]
        abel
  have := key (univ.erase v) (by simp)
  have e : (fun i => if i ∈ univ.erase v then z i else
      if i = v then - ∑ j ∈ univ.erase v, z j else 0) = z := by
    funext i
    by_cases h : i = v
    · subst h
      simp only [mem_erase, ne_eq, not_true_eq_false, false_and, if_false, if_true]
      rw [← add_sum_erase _ _ (mem_univ i)] at hz
      exact (eq_neg_of_add_eq_zero_left hz).symm
    · simp [h]
  rwa [e] at this

/-- Hall in the form used: `y` and `y + z` both take every value once. -/
theorem hall_sum (hcard : Fintype.card ι = Fintype.card A) (z : ι → A) (hz : ∑ i, z i = 0) :
    ∃ y : ι → A, Function.Bijective y ∧ Function.Bijective fun i => y i + z i := by
  obtain ⟨y, hy, hd⟩ := hall hcard (fun i => - z i) (by rw [sum_neg_distrib, hz, neg_zero])
  have hd' : Function.Injective fun i => y i + z i := by simpa only [sub_neg_eq_add] using hd
  exact ⟨y, (Fintype.bijective_iff_injective_and_card _).2 ⟨hy, hcard⟩,
    (Fintype.bijective_iff_injective_and_card _).2 ⟨hd', hcard⟩⟩

end Hall

end Cordial
