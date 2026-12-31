import TwoStars.Walk6
import TwoStars.Unpack

/-!
# One tree: the last piece, and the parity that makes (★) true
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

theorem Env.Q_sum {E : Env} [Nonempty (Env.Num E)] (C : Piece) (j : ℕ) (w : Fin j → Env.Num E) :
    ∑ z, E.Q C j w z = 1 := by
  cases j <;> exact E.norm_one _

/-- a share of any single draw -/
theorem Env.share {E : Env} {C : Piece} {P : ℝ} {r : ℕ} [Nonempty (Env.Num E)] (T : E.Floor C P r) (j : ℕ)
    (w : Fin j → Env.Num E) (p : ℤ → Prop) [DecidablePred p] (a q : ℝ)
    (total : E.n' = ∑ x ∈ TwoStars.X E.M, h E.M E.w E.z x) (l : (C.tch j).length ≤ 2) (a0 : 0 < a)
    (q0 : q * P ^ 4 * 2 ≤ a)
    (top : j = 0 → a ≤ ∑ y ∈ (TwoStars.X E.M).filter p, E.top (C.tch j) y)
    (child : ∀ (hj : 0 < j), ∀ x : Env.Num E, (∀ h : C.par j < j, x = w ⟨C.par j, h⟩) →
      h E.M E.w E.z x.1 ≤ 1 ∧ a ≤ ∑ y ∈ (TwoStars.X E.M).filter p, E.child (C.tch j) x.1 y) :
    q ≤ ∑ z ∈ univ.filter (fun z : Env.Num E => p z.1), E.Q C j w z := by
  cases j with
  | zero => exact Env.share_top T p a q total l (top rfl) a0 q0 w
  | succ k =>
    obtain ⟨c1, c2⟩ := child (Nat.succ_pos k) (w ⟨C.par (k+1), C.lt k⟩) fun _ => rfl
    exact Env.share_child T k p a q l w (w ⟨C.par (k+1), C.lt k⟩).2 c1 c2 a0 q0

namespace Ctx

include X

/-- what piece `i` contributes to the sum of (★) -/
noncomputable def par (f : V → ℤ) (i : ℕ) (o : Out X.D.F.M (X.Cw f) i) : ℤ :=
  if h : i < X.len then ∑ j, (1 + (G.degree (X.node f i h j) : ℤ)) * (o j).1 else 0

theorem par_even_of_odd (f : V → ℤ) (i : ℕ) (o : Out X.D.F.M (X.Cw f) i)
    (h : ∀ (hi : i < X.len), ¬ X.D.cut.evenP (X.top ⟨i, hi⟩)) : 2 ∣ X.par f i o := by
  unfold par
  split
  swap
  · exact dvd_zero _
  next hi =>
  refine dvd_sum fun j _ => dvd_mul_of_dvd_left ?_ _
  have : ¬ Even (G.degree (X.node f i hi j)) := fun e => h hi ⟨_, X.node_mem f i hi j, e⟩
  obtain ⟨k, hk⟩ := Nat.not_even_iff_odd.1 this
  exact ⟨k + 1, by rw [hk]; push_cast; ring⟩

/-- if no node of even degree is in the last piece, none is in any piece -/
theorem none_even (h : ∀ hN : X.len - 1 < X.len, ¬ X.D.cut.evenP (X.top ⟨X.len - 1, hN⟩))
    (i : ℕ) (hi : i < X.len) : ¬ X.D.cut.evenP (X.top ⟨i, hi⟩) := by
  intro e
  have lp := X.len_pos
  have hN : X.len - 1 < X.len := by omega
  apply h hN
  have m : ∃ t ∈ X.D.cut.order, X.D.cut.evenP t := ⟨_, List.getElem_mem _, e⟩
  have nn : X.D.cut.order ≠ [] := by
    intro c
    have : X.len = 0 := by unfold len; rw [c]; rfl
    omega
  have := X.D.cut.last_even m nn
  rw [List.getLast_eq_getElem] at this
  exact this

set_option maxRecDepth 20000 in
theorem last {ω : X.B.Ω} {f : V → ℤ} (Gf : X.GoodS ω f) (s : State) (Rs : RunState (X.S0 ω f) s)
    (sb : X.β ≤ s.s) (fl : s.env.Floor (X.Cw f (X.len - 1)) (PP c X.nV) (X.rw' (X.len - 1)))
    (low : ∀ t : Fk X.B (X.Gn f), folφ X.B (X.Gn f) t - 3/100 ≤ (folC X.B (X.Gn f) X.Sb t).ev s) (W : ℤ)
    (Wodd : (∀ i (hi : i < X.len), ¬ X.D.cut.evenP (X.top ⟨i, hi⟩)) → 2 ∣ W) :
    ∃ o : Out X.D.F.M (X.Cw f) (X.len - 1), 0 < lawR X.D.F.M (X.Cw f) (X.len - 1) s o
      ∧ 2 ∣ W + X.par f (X.len - 1) o := by
  have S := X.reg.2
  have R := X.reg.1
  have O := S.ok
  have X0 := X.large.X0
  have X30 := X.large.X_le
  have n0 := X.large.n0
  have lp := X.len_pos
  set N := X.len - 1 with hN
  have Nl : N < X.len := by omega
  have b : Base (X.S0 ω f) (X.Gn f) X.β (PP c X.nV) := X.base ω _ _ _ (image_subset_image subset_union_right)
  have I := inv_of b Rs sb
  have sM : s.M = X.D.F.M := I.M
  have ep : pin X.D.F.M s = s := pin_eq X.D.F.M sM
  set E := (pin X.D.F.M s).env with hE
  set C := X.Cw f N with hC
  have ne : Nonempty (Env.Num E) := X.nonemptyX
  have T : E.Floor C (PP c X.nV) (X.rw' N) := by rw [hE, ep]; exact fl
  have Ew : E.w = X.B.w := I.w
  have Ez : E.z = X.B.z := I.z
  have EM : E.M = X.B.M := rfl
  have En : E.n' = X.n' := I.n'
  have P1 := T.P1
  have P0 : (0:ℝ) < PP c X.nV := lt_of_lt_of_le one_pos P1
  have total : E.n' = ∑ x ∈ TwoStars.X E.M, h E.M E.w E.z x := by
    rw [En, EM, Ew, Ez]; rfl
  set q : ℝ := (PP c X.nV ^ 5)⁻¹ with hq
  have q0 : 0 < q := inv_pos.2 (pow_pos P0 _)
  have qP : q * PP c X.nV ^ 4 * 2 = 2 / PP c X.nV := by
    rw [hq, pow_succ (PP c X.nV) 4]
    field_simp
  have P64 : (64:ℝ) ≤ PP c X.nV := le_trans (by norm_num) R.P20
  have small : 2 / PP c X.nV ≤ 1/32 := by
    rw [div_le_div_iff₀ P0 (by norm_num)]; linarith
  have t4 : (HH γ X.nV ^ 4)⁻¹ ≤ 1/100 := by
    rw [one_div]
    exact inv_anti₀ (by norm_num) (le_trans (by norm_num) (X.HH_big.trans (le_self_pow₀
      (le_trans (by norm_num) X.HH_big) (by norm_num))))
  -- the chance of a collision is below the share
  have col : E.Pr C (fun u => ¬ Good6 C u) < q := by
    have nd : (C.tch 0).Nodup := (opts_len _ ((X.shape f _ (Gf.proper.inj.mono (fun x hx => mem_union_right _ hx))
      N fun _ s hs _ => mem_image_of_mem _ hs).tch 0)).2.1
    refine lt_of_le_of_lt (collide T nd) ?_
    have sz := X.size_le f N
    have w2 : (X.nV:ℝ) / Xp c X.nV ^ 2 ≤ X.B.w := X.large.w_lo
    have p2 : (0:ℝ) < (X.nV:ℝ) / Xp c X.nV ^ 2 := div_pos n0 (pow_pos X0 _)
    have wr : (0:ℝ) < X.B.w := lt_of_lt_of_le p2 w2
    have mu : E.mu (PP c X.nV) ≤ 8 * Xp c X.nV ^ 106 / X.nV := by
      unfold Env.mu
      rw [Ew]
      refine (div_le_div_of_nonneg_left (mul_nonneg (by norm_num) (pow_nonneg P0.le _)) p2 w2).trans (le_of_eq ?_)
      have : PP c X.nV ^ 4 = Xp c X.nV ^ 104 := by unfold PP; rw [← pow_mul]
      rw [this, div_div_eq_mul_div, show (106:ℕ) = 104 + 2 from rfl, pow_add]
      ring
    have s2 : ((C.size:ℝ))^2 ≤ (X.nV:ℝ) ^ (1 - 2*γ) := by
      refine (pow_le_pow_left₀ (Nat.cast_nonneg _) sz 2).trans (le_of_eq ?_)
      rw [sq, ← Real.rpow_add n0]; congr 1; ring
    have mu0 : 0 ≤ E.mu (PP c X.nV) := mu_nn T
    refine lt_of_le_of_lt (mul_le_mul (mul_le_mul_of_nonneg_left s2 (by norm_num)) mu mu0
      (mul_nonneg (by norm_num) (Real.rpow_nonneg n0.le _))) ?_
    have e : 32 * (X.nV:ℝ) ^ (1 - 2*γ) * (8 * Xp c X.nV ^ 106 / X.nV)
        = 256 * Xp c X.nV ^ 106 * (X.nV:ℝ) ^ (-(2*γ)) := by
      have : (X.nV:ℝ) ^ (1 - 2*γ) = X.nV * (X.nV:ℝ) ^ (-(2*γ)) := by
        rw [sub_eq_add_neg, Real.rpow_add n0, Real.rpow_one]
      rw [this]
      field_simp
      ring
    have eq : q = (Xp c X.nV ^ 130)⁻¹ := by rw [hq]; unfold PP; rw [← pow_mul]
    rw [e, eq, inv_eq_one_div, lt_div_iff₀ (pow_pos X0 _)]
    have h1 : (256:ℝ) < Xp c X.nV := lt_of_lt_of_le (by norm_num) X30
    have h2 := X.pw 237 (-(2*γ)) 0 (by
      have := X.large.cγ
      have := X.γ0
      push_cast
      linarith)
    rw [Real.rpow_zero] at h2
    have h3 : 256 * Xp c X.nV ^ 236 * (X.nV:ℝ) ^ (-(2*γ)) < Xp c X.nV ^ 237 * (X.nV:ℝ) ^ (-(2*γ)) := by
      refine mul_lt_mul_of_pos_right ?_ (Real.rpow_pos_of_pos n0 _)
      rw [show (237:ℕ) = 236 + 1 from rfl, pow_succ' (Xp c X.nV) 236]
      exact mul_lt_mul_of_pos_right h1 (pow_pos X0 _)
    have e2 : 256 * Xp c X.nV ^ 106 * (X.nV:ℝ) ^ (-(2*γ)) * Xp c X.nV ^ 130
        = 256 * Xp c X.nV ^ 236 * (X.nV:ℝ) ^ (-(2*γ)) := by
      rw [show (236:ℕ) = 106 + 130 from rfl, pow_add]; ring
    rw [e2]
    linarith
  have col1 : E.Pr C (fun u => ¬ Good6 C u) < 1 := by
    refine col.trans_le ?_
    rw [hq]
    exact inv_le_one_of_one_le₀ (one_le_pow₀ P1)
  -- what a draw with positive chances does
  have fin : ∀ o : Out X.D.F.M (X.Cw f) N,
      (∀ j : Fin C.size, 0 < E.Q C j (upto (o : Fin C.size → Env.Num E) j.1 j.2.le) (o j)) →
      Good6 (E := E) C o → 0 < lawR X.D.F.M (X.Cw f) N s o := by
    intro o pos g
    unfold lawR
    rw [if_pos g]
    refine div_pos (prod_pos fun j _ => pos j) ?_
    have law := isLaw (E := E) C T.pos C.size
    have split : (1:ℝ) ≤ E.Pr C (fun u => Good6 C u) + E.Pr C (fun u => ¬ Good6 C u) := by
      unfold Env.Pr
      rw [← ex_add]
      refine le_trans (ex_const law (1:ℝ)).ge (ex_le law fun u => ?_)
      by_cases g : Good6 C u <;> simp [g]
    show 0 < E.Pr C (fun u => Good6 C u)
    linarith
  by_cases ev : ∃ j : Fin C.size, Even (G.degree (X.node f N Nl j))
  swap
  · -- no node of even degree in the last piece: any good draw will do
    have s0 : 0 < C.size := X.size_pos f N
    obtain ⟨o, pos, g, _⟩ := last_choice T ⟨0, s0⟩ (fun _ => univ) q (fun w => by
      rw [Env.Q_sum (E := E) C 0 w]
      exact inv_le_one_of_one_le₀ (one_le_pow₀ P1)) col
    refine ⟨o, fin o pos g, ?_⟩
    have nl : ¬ X.D.cut.evenP (X.top ⟨N, Nl⟩) := by
      rintro ⟨z, zm, e⟩
      obtain ⟨j, hj⟩ := ((X.O ⟨N, Nl⟩).mem z).1 zm
      refine ev ⟨Fin.cast (X.size_eq f Nl).symm j, ?_⟩
      have : X.node f N Nl (Fin.cast (X.size_eq f Nl).symm j) = z := hj ▸ rfl
      rw [this]; exact e
    have all : ∀ i (hi : i < X.len), ¬ X.D.cut.evenP (X.top ⟨i, hi⟩) := by
      intro i hi
      exact X.none_even (fun _ => nl) i hi
    exact dvd_add (Wodd all) (X.par_even_of_odd f N o fun hi => all N hi)
  -- the last node of even degree
  set J := univ.filter (fun j : Fin C.size => Even (G.degree (X.node f N Nl j))) with hJ
  have Jne : J.Nonempty := by
    obtain ⟨j, hj⟩ := ev
    exact ⟨j, mem_filter.2 ⟨mem_univ _, hj⟩⟩
  set t := J.max' Jne with ht
  have te : Even (G.degree (X.node f N Nl t)) := (mem_filter.1 (J.max'_mem Jne)).2
  set cf : Fin C.size → ℤ := fun j => 1 + (G.degree (X.node f N Nl j) : ℤ) with hcf
  set prev : (Fin t.1 → Env.Num E) → ℤ := fun w =>
    W + ∑ i : Fin t.1, cf ⟨i.1, lt_trans i.2 t.2⟩ * (w i).1 with hprev
  have shapeF : Shape2 (X.Gn f) C (X.rr N) :=
    X.shape f _ (Gf.proper.inj.mono (fun x hx => mem_union_right _ hx)) N fun _ s hs _ => mem_image_of_mem _ hs
  -- the parent of the chosen node, if it has one
  set bad : (Fin t.1 → Env.Num E) → Prop := fun w =>
    ∃ h : 0 < t.1, (w ⟨C.par t.1, by
      have := C.lt (t.1 - 1)
      rw [Nat.sub_add_cancel h] at this
      exact this⟩).1 ∈ C.tch t.1 with hbad
  classical
  set A : (Fin t.1 → Env.Num E) → Finset (Env.Num E) := fun w =>
    if bad w then univ else univ.filter (fun z : Env.Num E => 2 ∣ prev w + z.1) with hA
  have share : ∀ w, q ≤ ∑ z ∈ A w, E.Q C t.1 w z := by
    intro w
    rw [hA]
    dsimp only
    split
    · rw [Env.Q_sum (E := E) C t.1 w]
      exact inv_le_one_of_one_le₀ (one_le_pow₀ P1)
    next nb =>
    set r : Fin 2 := ⟨(prev w % 2).toNat, by omega⟩ with hr
    have rv : ((r:ℕ):ℤ) = prev w % 2 := by
      show (((prev w % 2).toNat : ℕ) : ℤ) = _
      omega
    have filt : univ.filter (fun z : Env.Num E => 2 ∣ prev w + z.1)
        = univ.filter (fun z : Env.Num E => parOk (some r) z.1) := by
      refine filter_congr fun z _ => ?_
      unfold parOk
      simp only [Option.mem_def, Option.some.injEq, forall_eq']
      rw [rv]; omega
    rw [filt]
    have cg := fun gs => coreT_congr (X.S0 ω f) (pin X.D.F.M s) rfl I.w I.z I.n' gs
    have low' : ∀ t : Fk X.B (X.Gn f), folφ X.B (X.Gn f) t - 3/100
        ≤ (folC X.B (X.Gn f) X.Sb t).ev (pin X.D.F.M s) := by rw [ep]; exact low
    have hgs : C.tch t.1 ∈ opts (G1 X.B (X.Gn f)) :=
      opts_mono (by unfold G1; exact subset_union_left) (shapeF.tch t.1)
    have len2 := (opts_len _ (shapeF.tch t.1)).1
    refine Env.share T t.1 w (parOk (some r)) (1/32) q total len2 (by norm_num) (by rw [qP]; exact small)
      (fun h0 => ?_) (fun h0 x hx => ?_)
    · have lw := low' (⟨_, hgs⟩, .inl (), some r)
      have φ : folφ X.B (X.Gn f) (⟨_, hgs⟩, .inl (), some r) = 1/16 := rfl
      have e : (folC X.B (X.Gn f) X.Sb (⟨_, hgs⟩, .inl (), some r)).ev (pin X.D.F.M s)
          = ∑ y ∈ (TwoStars.X E.M).filter (parOk (some r)), E.top (C.tch t.1) y := by
        have e1 : testR (pin X.D.F.M s) (C.tch t.1) = testR X.Sb (C.tch t.1) := (cg _).1
        show (⟨(testR X.Sb (C.tch t.1)).J.filter (parOk (some r)), (testR X.Sb (C.tch t.1)).κ,
          (testR X.Sb (C.tch t.1)).F⟩ : CTest ℤ).ev (pin X.D.F.M s) = _
        rw [← e1, testR_ev_filter]
        rfl
      rw [e, φ] at lw
      linarith
    · have hp : C.par t.1 < t.1 := by
        have := C.lt (t.1 - 1)
        rwa [Nat.sub_add_cancel h0] at this
      have xw := hx hp
      have nx : x.1 ∉ C.tch t.1 := by
        intro c
        exact nb ⟨h0, xw ▸ c⟩
      have xX : x.1 ∈ TwoStars.X X.B.M := x.2
      have xr := xX
      unfold TwoStars.X at xr
      refine ⟨by rw [Ew, Ez]; exact h_le_one O.room (mem_Ioo.1 xr).1 (mem_Ioo.1 xr).2, ?_⟩
      have lw := low' (⟨_, hgs⟩, .inr ⟨x.1, xX⟩, some r)
      have φ : folφ X.B (X.Gn f) (⟨_, hgs⟩, .inr ⟨x.1, xX⟩, some r) = 1/4 := if_neg nx
      have e : (folC X.B (X.Gn f) X.Sb (⟨_, hgs⟩, .inr ⟨x.1, xX⟩, some r)).ev (pin X.D.F.M s)
          = ∑ y ∈ (TwoStars.X E.M).filter (parOk (some r)), E.child (C.tch t.1) x.1 y := by
        have e1 : testF (pin X.D.F.M s) x.1 (C.tch t.1) = testF X.Sb x.1 (C.tch t.1) := (cg _).2.1 _
        have bb : folBase X.B X.Sb (C.tch t.1) (.inr ⟨x.1, xX⟩) = testF X.Sb x.1 (C.tch t.1) := if_neg nx
        show (⟨(folBase X.B X.Sb (C.tch t.1) (.inr ⟨x.1, xX⟩)).J.filter (parOk (some r)),
          (folBase X.B X.Sb (C.tch t.1) (.inr ⟨x.1, xX⟩)).κ,
          (folBase X.B X.Sb (C.tch t.1) (.inr ⟨x.1, xX⟩)).F⟩ : CTest ℤ).ev (pin X.D.F.M s) = _
        rw [bb, ← e1, testF_ev_filter]
        rfl
      rw [e, φ] at lw
      linarith
  obtain ⟨o, pos, g, mem⟩ := last_choice T t A q share col
  refine ⟨o, fin o pos g, ?_⟩
  -- the parent of the chosen node does not sit on a number of `S`
  have nb : ¬ bad (upto o t.1 t.2.le) := by
    rintro ⟨h0, c⟩
    have hp : C.par t.1 < t.1 := by
      have := C.lt (t.1 - 1)
      rwa [Nat.sub_add_cancel h0] at this
    set p : Fin C.size := ⟨C.par t.1, hp.trans t.2⟩ with hpp
    have ok := (support T (o : Fin C.size → Env.Num E) pos p).item (0 : Fin 4) (false, (o p).1) (by
      unfold Env.val; rfl)
    change (if (o p).1 ∈ (pin X.D.F.M s).avN then ((pin X.D.F.M s).A (o p).1)⁻¹ else 0) ≠ 0 at ok
    have av : (o p).1 ∈ s.avN := by
      by_contra h
      exact ok (if_neg h)
    exact I.used _ ((opts_len _ (shapeF.tch t.1)).2.2 _ c) av
  have even : 2 ∣ prev (upto o t.1 t.2.le) + (o t).1 := by
    rw [hA] at mem
    dsimp only at mem
    rw [if_neg nb] at mem
    exact (mem_filter.1 mem).2
  -- the whole sum
  have split : X.par f N o = (∑ i : Fin t.1, cf ⟨i.1, lt_trans i.2 t.2⟩ * (o ⟨i.1, lt_trans i.2 t.2⟩).1)
      + cf t * (o t).1 + ∑ j ∈ univ.filter (fun j : Fin C.size => t < j), cf j * (o j).1 := by
    have e : X.par f N o = ∑ j : Fin C.size, cf j * (o j).1 := by
      unfold par
      rw [dif_pos Nl]
    rw [e, ← sum_filter_add_sum_filter_not univ (fun j : Fin C.size => t < j), add_comm]
    congr 1
    have s1 : univ.filter (fun j : Fin C.size => ¬ t < j) = insert t (univ.filter fun j : Fin C.size => j < t) := by
      ext j
      simp only [mem_filter, mem_univ, true_and, mem_insert, not_lt]
      exact le_iff_eq_or_lt
    rw [s1, sum_insert (by simp), add_comm]
    congr 1
    have s2 : univ.filter (fun j : Fin C.size => j < t)
        = univ.image (fun i : Fin t.1 => (⟨i.1, lt_trans i.2 t.2⟩ : Fin C.size)) := by
      ext j
      simp only [mem_filter, mem_univ, true_and, mem_image]
      constructor
      · exact fun h => ⟨⟨j.1, h⟩, rfl⟩
      · rintro ⟨i, rfl⟩; exact i.2
    rw [s2, sum_image fun a _ b _ h => Fin.ext (by simpa using congrArg Fin.val h)]
  have later : 2 ∣ ∑ j ∈ univ.filter (fun j : Fin C.size => t < j), cf j * (o j).1 := by
    refine dvd_sum fun j hj => dvd_mul_of_dvd_left ?_ _
    have tj := (mem_filter.1 hj).2
    have : ¬ Even (G.degree (X.node f N Nl j)) := fun e =>
      absurd (J.le_max' j (mem_filter.2 ⟨mem_univ _, e⟩)) (not_le.2 tj)
    obtain ⟨k, hk⟩ := Nat.not_even_iff_odd.1 this
    exact ⟨k + 1, by rw [hcf]; dsimp only; rw [hk]; push_cast; ring⟩
  have odd : 2 ∣ cf t * (o t).1 - (o t).1 := by
    obtain ⟨k, hk⟩ := te
    refine ⟨k * (o t).1, ?_⟩
    rw [hcf]; dsimp only; rw [hk]; push_cast; ring
  rw [split]
  have pe : prev (upto o t.1 t.2.le)
      = W + ∑ i : Fin t.1, cf ⟨i.1, lt_trans i.2 t.2⟩ * (o ⟨i.1, lt_trans i.2 t.2⟩).1 := rfl
  rw [pe] at even
  omega

end Ctx

end TwoStars
