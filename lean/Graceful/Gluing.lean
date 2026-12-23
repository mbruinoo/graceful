import Graceful.Joining

/-!
# Gluing two trees at a node (Koh–Tan–Rogers 1979, Theorem 7; Huang–Kotzig–Rosa 1982, Lemma 2.1)
-/

open SimpleGraph Finset

namespace GT

variable {V W : Type} [Fintype V] [Fintype W]

/-- "Inside out" for labels: with the gap after `g`, `x ↦ g - x` on the low side and `n + g - x` on the high side. -/
theorem IsGraceful.insideOut {X : SimpleGraph V} {f : V → ℕ} {g : ℕ} (hX : IsGraceful X f) (hg : Nest.Throat X f g)
    (hgn : g < Fintype.card V) :
    IsGraceful X (fun v => if f v ≤ g then g - f v else Fintype.card V + g - f v) ∧
      Nest.Throat X (fun v => if f v ≤ g then g - f v else Fintype.card V + g - f v) g := by
  obtain ⟨i, l, e⟩ := hX
  refine ⟨⟨fun x y h => i ?_, fun x => ?_, fun a b c d hab hcd hs => e a b c d hab hcd ?_⟩, fun a b hab => ?_⟩
  · have := l x; have := l y; dsimp only at h; split_ifs at h <;> omega
  · have := l x; dsimp only; split_ifs <;> omega
  · have := l a; have := l b; have := l c; have := l d
    have := hg a b hab; have := hg c d hcd
    dsimp only at hs; split_ifs at hs <;> omega
  · have := l a; have := l b; have := hg a b hab
    dsimp only; split_ifs <;> omega

/-- The label of a node of `C` in the glued graph, `c` itself included. -/
theorem kohTanRogers7 : Classical.KohTanRogers1979_Theorem7 := by
  intro V W _ _ _ X C b c f h g hX hg hgn hb hC hc
  obtain ⟨i1, l1, e1⟩ := hX
  have hC' := hC
  obtain ⟨i2, l2, e2⟩ := hC
  have hW : 0 < Fintype.card W := Fintype.card_pos_iff.2 ⟨c⟩
  have cW : Fintype.card {w : W // w ≠ c} = Fintype.card W - 1 := by
    rw [Fintype.card_subtype_compl, Fintype.card_subtype_eq]
  let π : W → V ⊕ {w : W // w ≠ c} := fun w => if hw : w = c then .inl b else .inr ⟨w, hw⟩
  let F : V ⊕ {w : W // w ≠ c} → ℕ :=
    Sum.elim (fun v => lift g (Fintype.card W - 1) (f v)) (fun w => g + h w.1)
  have Fπ : ∀ w, F (π w) = g + h w := by
    intro w
    by_cases hw : w = c
    · subst hw; simp [π, F, lift, hb, hc]
    · simp [π, F, hw]
  -- every edge of the glued graph comes from `X` or from `C`
  have cl : ∀ x y, (glue X b C c).Adj x y →
      (∃ u v, X.Adj u v ∧ x = .inl u ∧ y = .inl v) ∨ (∃ u v, C.Adj u v ∧ x = π u ∧ y = π v) := by
    rintro (x | x) (y | y) a
    · exact .inl ⟨x, y, a, rfl, rfl⟩
    · obtain ⟨rfl, a⟩ := a; exact .inr ⟨c, y.1, a, by simp [π], by simp [π, y.2]⟩
    · obtain ⟨rfl, a⟩ := a; exact .inr ⟨x.1, c, a.symm, by simp [π, x.2], by simp [π]⟩
    · exact .inr ⟨x.1, y.1, a, by simp [π, x.2], by simp [π, y.2]⟩
  have lX : ∀ u v, X.Adj u v → ((F (.inl u) : ℤ) - F (.inl v)).natAbs =
      ((f u : ℤ) - f v).natAbs + (Fintype.card W - 1) ∧ 0 < ((f u : ℤ) - f v).natAbs := by
    intro u v a
    have := hg u v a
    simp only [F, Sum.elim_inl, lift]; split_ifs <;> omega
  have lC : ∀ u v, ((F (π u) : ℤ) - F (π v)).natAbs = ((h u : ℤ) - h v).natAbs ∧
      ((h u : ℤ) - h v).natAbs ≤ Fintype.card W - 1 := by
    intro u v
    have := l2 u; have := l2 v
    rw [Fπ, Fπ]; omega
  have hF : IsGraceful (glue X b C c) F := by
    refine ⟨?_, ?_, ?_⟩
    · have pos : ∀ w : {w : W // w ≠ c}, 0 < h w.1 := fun w => by
        have : h w.1 ≠ h c := fun e => w.2 (i2 e)
        omega
      rintro (x | x) (y | y) e
      · simp only [F, Sum.elim_inl, lift] at e
        rw [i1 (show f x = f y by split_ifs at e <;> omega)]
      · have := l2 y.1; have := pos y
        simp only [F, Sum.elim_inl, Sum.elim_inr, lift] at e; split_ifs at e <;> omega
      · have := l2 x.1; have := pos x
        simp only [F, Sum.elim_inl, Sum.elim_inr, lift] at e; split_ifs at e <;> omega
      · simp only [F, Sum.elim_inr] at e
        rw [Subtype.ext (i2 (show h x.1 = h y.1 by omega))]
    · rw [Fintype.card_sum, cW]
      rintro (x | x)
      · have := l1 x; simp only [F, Sum.elim_inl, lift]; split_ifs <;> omega
      · have := l2 x.1; simp only [F, Sum.elim_inr]; omega
    · intro x y x' y' ha ha' hs
      rcases cl x y ha with ⟨u, v, a, rfl, rfl⟩ | ⟨u, v, a, rfl, rfl⟩ <;>
      rcases cl x' y' ha' with ⟨u', v', a', rfl, rfl⟩ | ⟨u', v', a', rfl, rfl⟩
      · have := lX u v a; have := lX u' v' a'
        exact congrArg (Sym2.map Sum.inl) (e1 u v u' v' a a' (by omega))
      · have := lX u v a; have := lC u' v'; omega
      · have := lC u v; have := lX u' v' a'; omega
      · have := lC u v; have := lC u' v'
        exact congrArg (Sym2.map π) (e2 u v u' v' a a' (by omega))
  refine ⟨⟨F, hF⟩, ?_⟩
  rintro ⟨-, k, hk⟩
  refine ⟨F, hF, g + min k (Fintype.card W - 1), fun x y ha => ?_⟩
  rcases cl x y ha with ⟨u, v, a, rfl, rfl⟩ | ⟨u, v, a, rfl, rfl⟩
  · have := hg u v a
    simp only [F, Sum.elim_inl, lift]; split_ifs <;> omega
  · have := hk u v a; have := l2 u; have := l2 v
    rw [Fπ, Fπ]; omega

/-- Huang–Kotzig–Rosa 1982, Lemma 2.1: both nodes carry 0.  Turn `X` inside out, then `kohTanRogers7`. -/
theorem huangKotzigRosa21 : Classical.HuangKotzigRosa1982_Lemma21 := by
  intro V W _ _ _ X C b c f h hX hb hc
  obtain ⟨hf, g₀, hg₀⟩ := hX
  have hV : 0 < Fintype.card V := Fintype.card_pos_iff.2 ⟨b⟩
  have hg : Nest.Throat X f (min g₀ (Fintype.card V - 1)) := fun x y a => by
    have := hg₀ x y a; have := hf.2.1 x; have := hf.2.1 y; omega
  have hgn : min g₀ (Fintype.card V - 1) < Fintype.card V := by omega
  obtain ⟨i1, i2⟩ := IsGraceful.insideOut hf hg hgn
  have key := fun hC : IsGraceful C h => kohTanRogers7 V W X C b c _ h _ i1 i2 hgn (by simp [hb]) hC hc
  exact ⟨fun hC => (key hC).1, fun hC => (key hC.1).2 hC⟩

end GT

#print axioms GT.kohTanRogers7
#print axioms GT.huangKotzigRosa21
