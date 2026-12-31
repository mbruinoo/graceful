import TwoStars.Lemma4

/-!
# §3: placing `S` — many good numbers for every choice of the neighbours' numbers
-/

open Finset

namespace TwoStars

namespace Start

variable (B : Start)

/-- the elements used by putting a node on `y` next to the numbers `gs` -/
def els (gs : List ℤ) (y : ℤ) : Finset (Bool × ℤ) := insert (false, y) (gs.map fun g => (true, |y - g|)).toFinset

/-- `y` can be used next to `gs` -/
def usable (gs : List ℤ) (ω : B.Ω) (y : ℤ) : Prop := ∀ el ∈ els gs y, B.avail ω el

instance (gs : List ℤ) (ω : B.Ω) : DecidablePred (B.usable gs ω) := fun y => by unfold usable; infer_instance

/-- how many usable numbers of `Y` there are -/
noncomputable def count (gs : List ℤ) (Y : Finset ℤ) (ω : B.Ω) : ℝ :=
  ∑ y ∈ Y, if B.usable gs ω y then 1 else 0

variable {B}

theorem card_els (gs : List ℤ) (y : ℤ) : (els gs y).card ≤ gs.length + 1 := by
  refine (card_insert_le _ _).trans (Nat.add_le_add_right ?_ 1)
  exact (List.toFinset_card_le _).trans (by simp)

/-- the elements of `y` that lie in the fold pair `i` -/
def Meets (B : Start) (gs : List ℤ) (i : ℕ) (y : ℤ) : Prop := ∃ el ∈ els gs y, (B.fold el.2 - 1).toNat = i

instance (gs : List ℤ) (i : ℕ) : DecidablePred (Meets B gs i) := fun y => by unfold Meets; infer_instance

/-- **a fold pair matters for few `y`** -/
theorem card_meets (O : B.Ok) (gs : List ℤ) (Y : Finset ℤ)
    (hY : ∀ y ∈ Y, ∀ el ∈ els gs y, el.2 ∈ B.Xn) (i : ℕ) :
    (Y.filter (Meets B gs i)).card ≤ 2 + 4 * gs.length := by
  set p : ℤ := (i:ℤ) + 1 with hp
  set T : Finset ℤ := {p, B.M - p} ∪ (gs.toFinset.biUnion fun g => {g + p, g - p, g + (B.M - p), g - (B.M - p)})
    with hT
  have sub : Y.filter (Meets B gs i) ⊆ T := by
    intro y hy
    obtain ⟨yY, el, he, q⟩ := mem_filter.1 hy
    have x := hY y yY el he
    have idx := (fold_idx O x).2
    rw [q] at idx
    have two : el.2 = p ∨ el.2 = B.M - p := by
      have : B.fold el.2 = p := idx.symm
      unfold fold at this
      omega
    rcases mem_insert.1 he with h | h
    · subst h
      refine mem_union_left _ ?_
      simpa using two
    · obtain ⟨g, hg, rfl⟩ := List.mem_map.1 (List.mem_toFinset.1 h)
      refine mem_union_right _ (mem_biUnion.2 ⟨g, List.mem_toFinset.2 hg, ?_⟩)
      simp only [mem_insert, mem_singleton] at two ⊢
      rcases abs_cases (y - g) with ⟨a, _⟩ | ⟨a, _⟩ <;> rw [a] at two <;> omega
  refine (card_le_card sub).trans ((card_union_le _ _).trans (Nat.add_le_add ?_ ?_))
  · exact card_le_two
  · refine card_biUnion_le.trans ?_
    refine (sum_le_card_nsmul _ _ 4 fun g _ => card_le_four).trans ?_
    rw [smul_eq_mul, mul_comm]
    exact Nat.mul_le_mul_left _ (List.toFinset_card_le _)

/-- one fold pair changes the count by little -/
theorem count_diff (O : B.Ok) (gs : List ℤ) (Y : Finset ℤ) (hY : ∀ y ∈ Y, ∀ el ∈ els gs y, el.2 ∈ B.Xn)
    (i : Fin B.H) (ω : B.Ω) (a : Fin 4) :
    |B.count gs Y (Function.update ω i a) - B.count gs Y ω| ≤ 2 + 4 * (gs.length:ℝ) := by
  unfold count
  rw [← sum_sub_distrib]
  have each : ∀ y ∈ Y, |(if B.usable gs (Function.update ω i a) y then (1:ℝ) else 0)
      - (if B.usable gs ω y then 1 else 0)| ≤ if Meets B gs i.1 y then 1 else 0 := by
    intro y yY
    by_cases m : Meets B gs i.1 y
    · rw [if_pos m]
      split <;> split <;> norm_num
    · rw [if_neg m]
      have : B.usable gs (Function.update ω i a) y ↔ B.usable gs ω y := by
        unfold usable
        refine forall₂_congr fun el he => ?_
        have idx := (fold_idx O (hY y yY el he)).1
        have ne : (⟨(B.fold el.2 - 1).toNat, idx⟩ : Fin B.H) ≠ i :=
          fun q => m ⟨el, he, congrArg Fin.val q⟩
        have : B.at' (Function.update ω i a) el.2 = B.at' ω el.2 := by
          unfold at'
          rw [dif_pos idx, dif_pos idx, Function.update_of_ne ne]
        unfold avail
        rw [this]
      simp only [this, sub_self, abs_zero, le_refl]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum each).trans ?_)
  rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
  exact_mod_cast card_meets O gs Y hY i.1

/-- the mean of the count: at least `q` for every `y` whose elements lie in different fold pairs -/
theorem count_mean (O : B.Ok) (gs : List ℤ) (Y good : Finset ℤ) (gY : good ⊆ Y)
    (hY : ∀ y ∈ Y, ∀ el ∈ els gs y, el.2 ∈ B.Xn)
    (inj : ∀ y ∈ good, ∀ el ∈ els gs y, ∀ el' ∈ els gs y, B.fold el.2 = B.fold el'.2 → el = el')
    (q : ℝ) (q0 : 0 ≤ q) (q1 : q ≤ 1) (hq : ∀ y ∈ good, ∀ el ∈ els gs y, q ≤ B.pe el) :
    q ^ (gs.length + 1) * good.card ≤ ex (indep B.prob) B.H (B.count gs Y) := by
  have L := indep_law B.prob B.H (fun j hj a => prob_nn O j hj a) (fun j _ => prob_one j)
  have e : B.count gs Y = fun ω => ∑ y ∈ Y, if B.usable gs ω y then (1:ℝ) else 0 := rfl
  rw [e, ex_sum]
  have each : ∀ y ∈ good, q ^ (gs.length + 1)
      ≤ ex (indep B.prob) B.H (fun ω => if B.usable gs ω y then (1:ℝ) else 0) := by
    intro y yg
    have a := all_free O (els gs y) (hY y (gY yg)) (inj y yg)
    have b' : ex (indep B.prob) B.H (fun ω => if B.usable gs ω y then (1:ℝ) else 0)
        = ∏ el ∈ els gs y, B.pe el := by
      rw [← a]
      refine congrArg _ (funext fun ω => ?_)
      exact if_congr Iff.rfl rfl rfl
    rw [b']
    calc q ^ (gs.length + 1) ≤ q ^ (els gs y).card := pow_le_pow_of_le_one q0 q1 (card_els gs y)
      _ = ∏ el ∈ els gs y, q := (prod_const q).symm
      _ ≤ _ := prod_le_prod₀ (fun _ _ => q0) (hq y yg)
  have h1 := sum_le_sum each
  rw [sum_const, nsmul_eq_mul, mul_comm] at h1
  refine h1.trans (sum_le_sum_of_subset_of_nonneg gY fun y _ _ => ex_nonneg L fun _ => by split <;> norm_num)

/-- **the count is large except with small probability** -/
theorem count_low (O : B.Ok) (gs : List ℤ) (Y good : Finset ℤ) (gY : good ⊆ Y)
    (hY : ∀ y ∈ Y, ∀ el ∈ els gs y, el.2 ∈ B.Xn)
    (inj : ∀ y ∈ good, ∀ el ∈ els gs y, ∀ el' ∈ els gs y, B.fold el.2 = B.fold el'.2 → el = el')
    (q : ℝ) (q0 : 0 ≤ q) (q1 : q ≤ 1) (hq : ∀ y ∈ good, ∀ el ∈ els gs y, q ≤ B.pe el)
    (μ V : ℝ) (μ0 : 0 ≤ μ) (hμ : μ ≤ q ^ (gs.length + 1) * good.card) (V0 : 0 < V)
    (hV : (B.H:ℝ) * (2 + 4 * (gs.length:ℝ)) ^ 2 ≤ V) :
    ex (indep B.prob) B.H (fun ω => if B.count gs Y ω < μ / 2 then 1 else 0)
      ≤ 2 * Real.exp (-((μ/2)^2 / (2 * V))) := by
  have L := indep_law B.prob B.H (fun j hj a => prob_nn O j hj a) (fun j _ => prob_one j)
  have mean := hμ.trans (count_mean O gs Y good gY hY inj q q0 q1 hq)
  have dev := mcdiarmid B.prob B.H (fun _ => 2 + 4 * (gs.length:ℝ)) (B.count gs Y)
    (fun j hj a => prob_nn O j hj a) (fun j _ => prob_one j) (fun _ => by positivity)
    (fun i u a => count_diff O gs Y hY i u a) (μ/2) V (by linarith) V0 (by simpa using hV)
  refine (ex_le L fun ω => ?_).trans dev
  by_cases c : B.count gs Y ω < μ / 2
  · rw [if_pos c, if_pos]
    have := neg_le_abs (B.count gs Y ω - ex (indep B.prob) B.H (B.count gs Y))
    linarith
  · rw [if_neg c]; split <;> norm_num

end Start

/-! ## The greedy placement -/

/-- **place the nodes of a list one after another**: at each step the forbidden values are fewer than the candidates -/
theorem greedy_list {N : Type} [DecidableEq N] (ok : (N → ℤ) → N → ℤ → Prop)
    (local' : ∀ (f g : N → ℤ) (x : N) (y : ℤ), (∀ z, z ≠ x → f z = g z) → ok f x y → ok g x y)
    (P : (N → ℤ) → List N → Prop) (nil : ∀ f, P f [])
    (step : ∀ (f : N → ℤ) (l : List N) (x : N), x ∉ l → P f l → ∃ y, ok f x y ∧ P (Function.update f x y) (x :: l))
    (f0 : N → ℤ) : ∀ l : List N, l.Nodup → ∃ f, P f l ∧ ∀ z, z ∉ l → f z = f0 z := by
  intro l
  induction l with
  | nil => intro _; exact ⟨f0, nil f0, fun z _ => rfl⟩
  | cons x l ih =>
    intro nd
    obtain ⟨xl, nd'⟩ := List.nodup_cons.1 nd
    obtain ⟨f, hf, out⟩ := ih nd'
    obtain ⟨y, _, h⟩ := step f l x xl hf
    refine ⟨_, h, fun z hz => ?_⟩
    have zx : z ≠ x := fun q => hz (q ▸ List.mem_cons_self)
    rw [Function.update_of_ne zx]
    exact out z fun c => hz (List.mem_cons_of_mem _ c)

end TwoStars
