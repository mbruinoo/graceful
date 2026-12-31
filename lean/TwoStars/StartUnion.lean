import TwoStars.StartAll

/-!
# One start with everything: the union
-/

open Finset

namespace TwoStars

open Env State

/-- the state from which the forms of the tests are read -/
noncomputable def S00 (B : Start) (n' : ℝ) (q : ℕ) : State := state0 B (fun _ => 3) n' q ∅ ∅

/-- **what one outcome of the start gives** -/
structure StartFacts (B : Start) (G0 Gs : Finset ℤ) (P τ n n' : ℝ) (q : ℕ) (N : ℤ) (ω : B.Ω) : Prop where
  pos : ∀ j : Fin B.H, 0 < B.prob j (ω j)
  core : ∀ c : Tc (S00 B n' q) G0,
    |(coreT (S00 B n' q) G0 c).ev (state0 B ω n' q ∅ ∅) - coreφ (S00 B n' q) G0 c| ≤ eC B P τ
  fol : ∀ t : Fk B G0, folφ B G0 t - τ ≤ (folC B G0 (S00 B n' q) t).ev (state0 B ω n' q ∅ ∅)
  even : ∀ y0 d0 : ℤ, Rep0 B N y0 d0 → 2 ∣ (y0 + d0) →
    repφ B n n' q ((evenD B N y0 d0).spec B) - τ ≤ (((evenD B N y0 d0).spec B).tst B ω n).ev (state0 B ω n' q ∅ ∅)
  first : ∀ y0 d0 : ℤ, Rep0 B N y0 d0 →
    repφ B n n' q ((firstD B N y0 d0).spec B) - τ ≤ (((firstD B N y0 d0).spec B).tst B ω n).ev (state0 B ω n' q ∅ ∅)
  second : ∀ y0 d0 x : ℤ, Rep0 B N y0 d0 → ¬ 2 ∣ (y0 + d0) → 0 < x → x < B.M → ¬ 2 ∣ x → x ∉ badB B.M y0 d0 →
    repφ B n n' q ((secondD B N y0 d0 x).spec B) - τ
      ≤ (((secondD B N y0 d0 x).spec B).tst B ω n).ev (state0 B ω n' q ∅ ∅)
  cherry : ∀ a : ℤ, 0 < a → a < B.M →
    (1 - B.ξ)^2 * ((B.M:ℝ)/2 - 51) / 2 ≤ ((candCherry B.M (Zset B ω) a).card : ℝ)
  corner : corner B ω ≤ 3 * B.w
  some : ∃ j : Fin B.H, ω j = 1 ∨ ω j = 2
  room : ∀ gs : List ℤ, gs.length ≤ 5 → (∀ g ∈ gs, g ∈ Gs) → ∀ r : ℤ, r = 0 ∨ r = 1 →
    (B.ξ / 2)^6 * (n / 8) / 2 ≤ B.count gs (TwoStars.room B gs r) ω

theorem start_one {B : Start} {G0 Gs : Finset ℤ} {P s τ n n' : ℝ} (R : Reg B P s τ n n') (S : Setup1 B G0 P)
    (q : ℕ) (qn : (q:ℝ) ≤ n') (N : ℤ) (total : n' = ∑ x ∈ X B.M, h B.M B.w B.z x)
    (Gsr : ∀ g ∈ Gs, 0 ≤ g ∧ g ≤ B.M + 3) (out : B.out.card ≤ 1) :
    ∃ ω : B.Ω, StartFacts B G0 Gs P τ n n' q N ω := by
  have SS : Setup B G0 P := S.toSetup
  have O := SS.ok
  have np := R.np
  have s0 := R.s0
  have s1 := R.s1
  have Mn := R.Mn
  have nM := R.nM
  have even := O.even
  have wM := O.room.wM
  have w8 := SS.w8
  have big := SS.big
  have wz := SS.wz
  have z1 := SS.z1
  have H0 : 0 < B.H := by unfold Start.H; omega
  have zH : B.z.toNat ≤ B.H := by unfold Start.H; omega
  have zw : B.z < B.w := by omega
  have MH : (B.H:ℝ) ≤ n := by
    have : (B.H:ℤ) ≤ B.M := by unfold Start.H; omega
    have : ((B.H:ℤ):ℝ) ≤ (B.M:ℝ) := by exact_mod_cast this
    push_cast at this
    linarith
  have nbig : (10:ℝ)^96 ≤ n := by
    rw [R.ns]
    exact le_of_eq_of_le (by rw [← pow_mul]) (pow_le_pow_left₀ (by norm_num) s0 8)
  have n6 : (10:ℝ)^6 ≤ n := le_trans (pow_le_pow_right₀ (by norm_num) (by norm_num)) nbig
  -- the members of the families
  set IX := {x // x ∈ X B.M} with hIX
  set Q1 : Tc (S00 B n' q) G0 → B.Ω → Prop := fun c ω =>
    |(coreT (S00 B n' q) G0 c).ev (state0 B ω n' q ∅ ∅) - coreφ (S00 B n' q) G0 c| ≤ eC B P τ with hQ1
  set Q2 : Fk B G0 → B.Ω → Prop := fun t ω =>
    folφ B G0 t - τ ≤ (folC B G0 (S00 B n' q) t).ev (state0 B ω n' q ∅ ∅) with hQ2
  set rep : Forms → B.Ω → Prop := fun D ω =>
    repφ B n n' q (D.spec B) - τ ≤ ((D.spec B).tst B ω n).ev (state0 B ω n' q ∅ ∅) with hrep
  set Q3 : (IX × IX) ⊕ (IX × IX) ⊕ (IX × IX × IX) → B.Ω → Prop := fun t ω =>
    match t with
    | .inl p => Rep0 B N p.1.1 p.2.1 → 2 ∣ (p.1.1 + p.2.1) → rep (evenD B N p.1.1 p.2.1) ω
    | .inr (.inl p) => Rep0 B N p.1.1 p.2.1 → rep (firstD B N p.1.1 p.2.1) ω
    | .inr (.inr p) => Rep0 B N p.1.1 p.2.1.1 → ¬ 2 ∣ (p.1.1 + p.2.1.1) → ¬ 2 ∣ p.2.2.1 →
        p.2.2.1 ∉ badB B.M p.1.1 p.2.1.1 → rep (secondD B N p.1.1 p.2.1.1 p.2.2.1) ω with hQ3
  set Q4 : IX → B.Ω → Prop := fun a ω =>
    (1 - B.ξ)^2 * ((B.M:ℝ)/2 - 51) / 2 ≤ ((candCherry B.M (Zset B ω) a.1).card : ℝ) with hQ4
  set Q5 : Bool → B.Ω → Prop := fun k ω =>
    if k then corner B ω ≤ 3 * B.w else ∃ j : Fin B.H, ω j = 1 ∨ ω j = 2 with hQ5
  set Q6 : Gl Gs × Fin 2 → B.Ω → Prop := fun t ω =>
    (B.ξ / 2)^6 * (n / 8) / 2 ≤ B.count t.1.list (TwoStars.room B t.1.list (t.2.1:ℤ)) ω with hQ6
  set δ : ℝ := 2 * Real.exp (-(s^4)) with hδ
  have δ0 : 0 ≤ δ := by positivity
  have XB : ∀ a : IX, 0 < a.1 ∧ a.1 < B.M := fun a => by
    have := a.2; unfold X at this; exact mem_Ioo.1 this
  -- every one is rare to fail
  have h1 : ∀ c, Whp B δ (Q1 c) := fun c => ev_core R SS q (fun _ => 3) total c
  have h2 : ∀ t, Whp B δ (Q2 t) := fun t => ev_fol R S q (fun _ => 3) total t
  have repW : ∀ D : Forms, D.Ok B → D.Ts.card ≤ B.M.toNat → Whp B δ (rep D) := by
    intro D Ok c
    refine ev_rep R SS q qn D Ok ?_
    have h1 : (D.spec B).J.card ≤ D.Ts.card := card_le_card (filter_subset _ _)
    have h2 : (((D.spec B).J.card : ℕ) : ℤ) ≤ B.M := by omega
    have : (((D.spec B).J.card : ℤ) : ℝ) ≤ (B.M:ℝ) := by exact_mod_cast h2
    push_cast at this
    linarith
  have cT : ∀ d0 : ℤ, 0 < d0 → (Tset B.M N d0).card ≤ B.M.toNat := by
    intro d0 d00
    have sub : Tset B.M N d0 ⊆ Ico 0 B.M := fun t ht => by
      obtain ⟨a, b, _⟩ := Tset_mem ht
      exact mem_Ico.2 ⟨by omega, by omega⟩
    have := card_le_card sub
    rwa [Int.card_Ico, sub_zero] at this
  have h3 : ∀ t, Whp B δ (Q3 t) := by
    have cond : ∀ (C : Prop) (Q : B.Ω → Prop), (C → Whp B δ Q) → Whp B δ (fun ω => C → Q ω) := by
      intro C Q h
      by_cases c : C
      · exact Whp.mono (h c) le_rfl fun ω q _ => q
      · exact Whp.sure O δ0 fun _ h => absurd h c
    rintro (p | p | p)
    · exact cond _ _ fun r => cond _ _ fun par => repW _ (even_ok B r par) (cT _ r.d00)
    · exact cond _ _ fun r => repW _ (first_ok B r) (cT _ r.d00)
    · exact cond _ _ fun r => cond _ _ fun par => cond _ _ fun xo => cond _ _ fun nb =>
        repW _ (second_ok B r par (XB p.2.2).1 (XB p.2.2).2 xo nb) (cT _ r.d00)
  have h4 : ∀ a, Whp B δ (Q4 a) := fun a => ev_cherry R SS (XB a).1 (XB a).2
  have h5 : ∀ k, Whp B δ (Q5 k) := by
    intro k
    cases k
    · exact ev_some R SS zH zw out
    · exact ev_corner R SS MH H0
  have h6 : ∀ t, Whp B δ (Q6 t) := by
    intro t
    refine ev_room R SS n6 t.1.list ?_ (fun g hg => ?_) out big MH (by have := t.2.2; omega)
    · unfold Gl.list; rw [List.length_ofFn]; have := t.1.1.2; omega
    · unfold Gl.list at hg
      obtain ⟨i, e⟩ := List.mem_ofFn.1 hg
      rw [← e]
      exact Gsr _ (t.1.2 i).2
  -- all of them
  set T := Tc (S00 B n' q) G0 ⊕ Fk B G0 ⊕ ((IX × IX) ⊕ (IX × IX) ⊕ (IX × IX × IX)) ⊕ IX ⊕ Bool ⊕ (Gl Gs × Fin 2)
    with hT
  set Q : T → B.Ω → Prop := Sum.elim Q1 (Sum.elim Q2 (Sum.elim Q3 (Sum.elim Q4 (Sum.elim Q5 Q6)))) with hQ
  have hQT : ∀ t, Whp B δ (Q t) := by
    rintro (t | t | t | t | t | t)
    exacts [h1 t, h2 t, h3 t, h4 t, h5 t, h6 t]
  -- how many
  have cX : Fintype.card IX ≤ B.M.toNat := by
    rw [Fintype.card_coe]; unfold X; rw [Int.card_Ioo]; omega
  have G0s : G0.card ≤ B.M.toNat := by
    have sub : G0 ⊆ Ioo 0 B.M := fun g hg => by
      have := SS.G g hg
      exact mem_Ioo.2 (by omega)
    have := card_le_card sub
    rw [Int.card_Ioo] at this
    omega
  have Gsc : Gs.card ≤ B.M.toNat + 4 := by
    have sub : Gs ⊆ Icc 0 (B.M+3) := fun g hg => mem_Icc.2 (Gsr g hg)
    have := card_le_card sub
    rw [Int.card_Icc] at this
    omega
  set m : ℕ := B.M.toNat + 7 with hm
  have copts : ∀ G : Finset ℤ, G.card ≤ m → (opts G).card ≤ 2 * m^2 + 1 := by
    intro G c
    unfold opts
    refine (card_insert_le _ _).trans (Nat.add_le_add_right ?_ 1)
    refine (card_union_le _ _).trans ?_
    have a := (card_image_le (s := G) (f := fun g => [g])).trans c
    have b := card_image_le (s := G.offDiag) (f := fun p : ℤ × ℤ => [p.1, p.2])
    have c' : G.offDiag.card ≤ m^2 := by
      have : G.offDiag ⊆ G ×ˢ G := fun p hp => by
        obtain ⟨x, y, _⟩ := mem_offDiag.1 hp
        exact mem_product.2 ⟨x, y⟩
      have := card_le_card this
      rw [card_product] at this
      rw [sq]
      exact this.trans (Nat.mul_le_mul c c)
    have m1 : m ≤ m^2 := Nat.le_self_pow (by norm_num) m
    omega
  have m7 : 7 ≤ m := by omega
  have cardT : Fintype.card T ≤ m^9 := by
    have e1 : Fintype.card (Tc (S00 B n' q) G0) ≤ (2 * m^2 + 1) * (3 * m + 1) := by
      rw [Fintype.card_prod, Fintype.card_coe, Fintype.card_sum, Fintype.card_sum, Fintype.card_sum,
        Fintype.card_unit]
      refine Nat.mul_le_mul (copts _ (by omega)) ?_
      have : Fintype.card {x // x ∈ X (S00 B n' q).M} ≤ B.M.toNat := cX
      omega
    have e2 : Fintype.card (Fk B G0) ≤ (2 * m^2 + 1) * ((1 + m) * 3) := by
      rw [Fintype.card_prod, Fintype.card_coe, Fintype.card_prod, Fintype.card_sum, Fintype.card_unit,
        Fintype.card_option, Fintype.card_fin]
      refine Nat.mul_le_mul (copts _ ?_) (Nat.mul_le_mul (by have : Fintype.card {x // x ∈ X B.M} ≤ B.M.toNat := cX; omega) le_rfl)
      unfold G1
      refine (card_union_le _ _).trans ?_
      have : ({0, B.M, B.M + 2, 2} : Finset ℤ).card ≤ 4 := by
        refine (card_insert_le _ _).trans (Nat.succ_le_succ ?_)
        refine (card_insert_le _ _).trans (Nat.succ_le_succ ?_)
        exact card_le_two
      omega
    have cXm : Fintype.card IX ≤ m := by omega
    have e3 : Fintype.card ((IX × IX) ⊕ (IX × IX) ⊕ (IX × IX × IX)) ≤ 3 * m^3 := by
      rw [Fintype.card_sum, Fintype.card_sum, Fintype.card_prod, Fintype.card_prod, Fintype.card_prod]
      have a := Nat.mul_le_mul cXm cXm
      have b := Nat.mul_le_mul cXm a
      have c : m * m ≤ m * (m * m) := Nat.le_mul_of_pos_left _ (by omega)
      have e : m^3 = m * (m * m) := by ring
      omega
    have e6 : Fintype.card (Gl Gs × Fin 2) ≤ 12 * m^5 := by
      rw [Fintype.card_prod, Fintype.card_fin, Fintype.card_sigma]
      have each : ∀ k : Fin 6, Fintype.card (Fin k.1 → {g // g ∈ Gs}) ≤ m^5 := by
        intro k
        rw [Fintype.card_fun, Fintype.card_coe, Fintype.card_fin]
        exact (Nat.pow_le_pow_left (by omega) _).trans (Nat.pow_le_pow_right (by omega) (by have := k.2; omega))
      have := sum_le_card_nsmul univ _ (m^5) fun k _ => each k
      rw [card_univ, Fintype.card_fin, smul_eq_mul] at this
      omega
    have tot : Fintype.card T = Fintype.card (Tc (S00 B n' q) G0) + (Fintype.card (Fk B G0)
        + (Fintype.card ((IX × IX) ⊕ (IX × IX) ⊕ (IX × IX × IX)) + (Fintype.card IX
        + (Fintype.card Bool + Fintype.card (Gl Gs × Fin 2))))) := by
      simp only [hT, Fintype.card_sum]
    rw [tot, Fintype.card_bool]
    have p2 : m ≤ m^2 := Nat.le_self_pow (by norm_num) m
    have p3 : m^3 = m^2 * m := by ring
    have s1 : (2 * m^2 + 1) * (3 * m + 1) ≤ 12 * m^3 := by
      have : (2 * m^2 + 1) ≤ 3 * m^2 := by omega
      have := Nat.mul_le_mul this (show 3 * m + 1 ≤ 4 * m by omega)
      calc _ ≤ (3 * m^2) * (4 * m) := this
        _ = 12 * m^3 := by ring
    have s2 : (2 * m^2 + 1) * ((1 + m) * 3) ≤ 18 * m^3 := by
      have : (2 * m^2 + 1) ≤ 3 * m^2 := by omega
      have := Nat.mul_le_mul this (show (1 + m) * 3 ≤ 6 * m by omega)
      calc _ ≤ (3 * m^2) * (6 * m) := this
        _ = 18 * m^3 := by ring
    have q3 : m^3 ≤ m^5 := Nat.pow_le_pow_right (by omega) (by norm_num)
    have q1 : m ≤ m^5 := Nat.le_self_pow (by norm_num) m
    have q9 : 50 * m^5 ≤ m^9 := by
      rw [show m^9 = m^4 * m^5 by ring]
      refine Nat.mul_le_mul_right _ ?_
      have := Nat.pow_le_pow_left m7 4
      omega
    omega
  have msm : (m:ℝ) ≤ s^8 + 7 := by
    have h : ((B.M.toNat : ℕ) : ℤ) = B.M := Int.toNat_of_nonneg (by omega)
    have : ((B.M.toNat : ℕ) : ℝ) = (B.M:ℝ) := by exact_mod_cast h
    rw [hm]; push_cast; rw [this, ← R.ns]; linarith
  have few : (Fintype.card T : ℝ) * δ < 1 := by
    have cR : (Fintype.card T : ℝ) ≤ s^80 := by
      have h1 : (Fintype.card T : ℝ) ≤ (m:ℝ)^9 := by exact_mod_cast cardT
      have h2 : (m:ℝ) ≤ s^8 * 8 := by
        have : (1:ℝ) ≤ s^8 := one_le_pow₀ s1
        linarith
      have h3 := pow_le_pow_left₀ (Nat.cast_nonneg m) h2 9
      refine h1.trans (h3.trans ?_)
      rw [mul_pow, ← pow_mul, show s^80 = s^(8*9) * s^8 by rw [← pow_add]]
      refine mul_le_mul_of_nonneg_left ?_ (pow_nonneg R.sp.le _)
      exact le_trans (by norm_num : (8:ℝ)^9 ≤ (10^12)^8) (pow_le_pow_left₀ (by norm_num) s0 8)
    rcases eq_or_lt_of_le (Nat.cast_nonneg (α := ℝ) (Fintype.card T)) with c | c
    · rw [← c, zero_mul]; exact one_pos
    exact sum_small s0 c cR
  obtain ⟨ω, pos, all⟩ := whp_all O Q δ hQT few
  refine ⟨ω, ⟨pos, fun c => all (.inl c), fun t => all (.inr (.inl t)), ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩⟩
  all_goals have rng : ∀ x : ℤ, 0 < x → x < B.M → x ∈ X B.M := fun x a b => by unfold X; exact mem_Ioo.2 ⟨a, b⟩
  · intro y0 d0 r par
    exact all (.inr (.inr (.inl (.inl (⟨y0, rng _ r.y00 r.y0M⟩, ⟨d0, rng _ r.d00 r.d0M⟩))))) r par
  · intro y0 d0 r
    exact all (.inr (.inr (.inl (.inr (.inl (⟨y0, rng _ r.y00 r.y0M⟩, ⟨d0, rng _ r.d00 r.d0M⟩)))))) r
  · intro y0 d0 x r par x0 xM xo nb
    exact all (.inr (.inr (.inl (.inr (.inr (⟨y0, rng _ r.y00 r.y0M⟩, ⟨d0, rng _ r.d00 r.d0M⟩,
      ⟨x, rng _ x0 xM⟩)))))) r par xo nb
  · intro a a0 aM
    exact all (.inr (.inr (.inr (.inl ⟨a, rng _ a0 aM⟩))))
  · exact all (.inr (.inr (.inr (.inr (.inl true)))))
  · exact all (.inr (.inr (.inr (.inr (.inl false)))))
  · intro gs len mem r r01
    have r2 : r.toNat < 2 := by omega
    have := all (.inr (.inr (.inr (.inr (.inr
      (⟨⟨gs.length, by omega⟩, fun i => ⟨gs[i.1]'i.2, mem _ (List.getElem_mem _)⟩⟩, ⟨r.toNat, r2⟩))))))
    have e : Gl.list (Gs := Gs) ⟨⟨gs.length, by omega⟩, fun i => ⟨gs[i.1]'i.2, mem _ (List.getElem_mem _)⟩⟩ = gs := by
      unfold Gl.list
      exact List.ofFn_getElem
    have re : ((r.toNat : ℕ) : ℤ) = r := Int.toNat_of_nonneg (by omega)
    change (B.ξ / 2)^6 * (n / 8) / 2 ≤ B.count _ (TwoStars.room B _ _) ω at this
    rw [e] at this
    simpa only [re] using this

end TwoStars
