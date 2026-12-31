import TwoStars.StartRF

/-!
# Lemma 4 for `H_ℓ` and `D_z`
-/

open Finset

namespace TwoStars

open Env State

variable {B : Start} {G0 : Finset ℤ} {P : ℝ}

/-- the values of `x` at which a term of `H_ℓ` is degenerate -/
def BadH (B : Start) (l : ℤ) (gs : Finset ℤ) : Finset ℤ :=
  let V := Vb B
  V ∪ V.image (fun v => v - l) ∪ V.image (fun v => v + l) ∪ {(B.M - l) / 2, (B.M + l) / 2}
    ∪ gs.biUnion (fun g => V.image (fun v => g + v) ∪ V.image (fun v => g - v)
      ∪ {(g - l) / 2, (g + l) / 2, (B.M + g - l) / 2, (B.M + g + l) / 2, g / 2, (B.M + g) / 2}
      ∪ {g - l, g + l})
    ∪ gs.biUnion (fun g => gs.biUnion fun g' => {(g + g') / 2, (B.M + g + g') / 2, (g + g' - B.M) / 2})

theorem card_BadH (h : B.out.card ≤ 4) (l : ℤ) (gs : Finset ℤ) (c2 : gs.card ≤ 2) : (BadH B l gs).card ≤ 100 := by
  have v := card_Vb B h
  unfold BadH
  simp only
  have i1 := card_image_le (s := Vb B) (f := fun v => v - l)
  have i2 := card_image_le (s := Vb B) (f := fun v => v + l)
  have two : ({(B.M - l) / 2, (B.M + l) / 2} : Finset ℤ).card ≤ 2 := card_le_two
  have one : ∀ g ∈ gs, (((Vb B).image (fun v => g + v) ∪ (Vb B).image (fun v => g - v)
      ∪ {(g - l) / 2, (g + l) / 2, (B.M + g - l) / 2, (B.M + g + l) / 2, g / 2, (B.M + g) / 2}
      ∪ {g - l, g + l} : Finset ℤ)).card ≤ 28 := by
    intro g _
    have a := card_union_le ((Vb B).image (fun v => g + v) ∪ (Vb B).image (fun v => g - v))
      ({(g - l) / 2, (g + l) / 2, (B.M + g - l) / 2, (B.M + g + l) / 2, g / 2, (B.M + g) / 2} : Finset ℤ)
    have a' := card_union_le ((Vb B).image (fun v => g + v) ∪ (Vb B).image (fun v => g - v)
      ∪ {(g - l) / 2, (g + l) / 2, (B.M + g - l) / 2, (B.M + g + l) / 2, g / 2, (B.M + g) / 2})
      ({g - l, g + l} : Finset ℤ)
    have two' : ({g - l, g + l} : Finset ℤ).card ≤ 2 := card_le_two
    have b := card_union_le ((Vb B).image (fun v => g + v)) ((Vb B).image (fun v => g - v))
    have c : ({(g - l) / 2, (g + l) / 2, (B.M + g - l) / 2, (B.M + g + l) / 2, g / 2, (B.M + g) / 2}
        : Finset ℤ).card ≤ 6 := by
      refine (card_insert_le _ _).trans (Nat.succ_le_succ ((card_insert_le _ _).trans (Nat.succ_le_succ
        ((card_insert_le _ _).trans (Nat.succ_le_succ ((card_insert_le _ _).trans (Nat.succ_le_succ
        card_le_two)))))))
    have d := card_image_le (s := Vb B) (f := fun v => g + v)
    have e := card_image_le (s := Vb B) (f := fun v => g - v)
    omega
  have A : (gs.biUnion (fun g => (Vb B).image (fun v => g + v) ∪ (Vb B).image (fun v => g - v)
      ∪ {(g - l) / 2, (g + l) / 2, (B.M + g - l) / 2, (B.M + g + l) / 2, g / 2, (B.M + g) / 2}
      ∪ {g - l, g + l})).card ≤ 56 := by
    refine card_biUnion_le.trans ((sum_le_card_nsmul _ _ 28 one).trans ?_)
    rw [smul_eq_mul]; omega
  have C : (gs.biUnion (fun g => gs.biUnion fun g' =>
      ({(g + g') / 2, (B.M + g + g') / 2, (g + g' - B.M) / 2} : Finset ℤ))).card ≤ 12 := by
    have inner : ∀ g ∈ gs, (gs.biUnion fun g' =>
        ({(g + g') / 2, (B.M + g + g') / 2, (g + g' - B.M) / 2} : Finset ℤ)).card ≤ 6 := by
      intro g _
      refine card_biUnion_le.trans ((sum_le_card_nsmul _ _ 3 fun _ _ => card_le_three).trans ?_)
      rw [smul_eq_mul]; omega
    refine card_biUnion_le.trans ((sum_le_card_nsmul _ _ 6 inner).trans ?_)
    rw [smul_eq_mul]; omega
  refine le_trans (card_union_le _ _) (le_trans (Nat.add_le_add ?_ C) (by norm_num : 88 + 12 ≤ 100))
  refine le_trans (card_union_le _ _) (le_trans (Nat.add_le_add ?_ A) (by norm_num : 32 + 56 ≤ 88))
  refine le_trans (card_union_le _ _) (le_trans (Nat.add_le_add ?_ two) (by norm_num : 30 + 2 ≤ 32))
  refine le_trans (card_union_le _ _) (Nat.add_le_add ((card_union_le _ _).trans
    (Nat.add_le_add v (i1.trans v))) (i2.trans v))

/-- away from the bad values the elements of an `H` term are in different fold pairs -/
theorem good_H (S : Setup B G0 P) (gs : List ℤ) (gG : ∀ g ∈ gs, g ∈ G0) (l x y : ℤ) (l0 : 0 < l)
    (lz : B.z < B.M - l) (lg : l ∉ gs) (lg' : B.M - l ∉ gs) (gnd : gs.Nodup) (x0 : 0 < x) (xM : x < B.M) (y0 : 0 < y) (yM : y < B.M)
    (d : y = x + l ∨ y = x - l) (nb : x ∉ BadH B l gs.toFinset) :
    (∀ el ∈ insert ((false, x) : Elem) (insert (false, y) (lenEls gs x)),
        el.2 ∈ B.Xn ∧ (el.1 = true → B.z < B.M - el.2))
      ∧ (∀ el ∈ insert ((false, x) : Elem) (insert (false, y) (lenEls gs x)),
          ∀ el' ∈ insert ((false, x) : Elem) (insert (false, y) (lenEls gs x)),
          B.fold el.2 = B.fold el'.2 → el = el')
      ∧ (Env.lens gs x).Nodup ∧ l ∉ Env.lens gs x := by
  unfold BadH at nb
  simp only at nb
  rw [mem_union, mem_union, mem_union, mem_union, mem_union] at nb
  push Not at nb
  obtain ⟨⟨⟨⟨⟨xV, xl⟩, xr⟩, xm⟩, one⟩, two⟩ := nb
  have big := S.big
  have w8 := S.w8
  have even := S.ok.even
  have G : ∀ g ∈ gs, B.M ≤ 4 * g ∧ 4 * g ≤ 3 * B.M := fun g hg => S.G g (gG g hg)
  have yV : y ∉ Vb B := by
    intro c
    rcases d with e | e
    · exact xl (mem_image.2 ⟨y, c, by omega⟩)
    · exact xr (mem_image.2 ⟨y, c, by omega⟩)
  rw [mem_insert, mem_singleton, not_or] at xm
  have one' : ∀ g ∈ gs, |x - g| ∉ Vb B ∧ x ≠ (g - l) / 2 ∧ x ≠ (g + l) / 2 ∧ x ≠ (B.M + g - l) / 2
      ∧ x ≠ (B.M + g + l) / 2 ∧ x ≠ g / 2 ∧ x ≠ (B.M + g) / 2 ∧ x ≠ g - l ∧ x ≠ g + l := by
    intro g hg
    have : x ∉ ((Vb B).image (fun v => g + v) ∪ (Vb B).image (fun v => g - v)
        ∪ {(g - l) / 2, (g + l) / 2, (B.M + g - l) / 2, (B.M + g + l) / 2, g / 2, (B.M + g) / 2}
        ∪ {g - l, g + l} : Finset ℤ) :=
      fun q => one (mem_biUnion.2 ⟨g, List.mem_toFinset.2 hg, q⟩)
    rw [mem_union, mem_union, mem_union] at this
    push Not at this
    obtain ⟨⟨⟨a, b'⟩, c⟩, c'⟩ := this
    simp only [mem_insert, mem_singleton, not_or] at c c'
    refine ⟨fun q => ?_, c.1, c.2.1, c.2.2.1, c.2.2.2.1, c.2.2.2.2.1, c.2.2.2.2.2, c'.1, c'.2⟩
    rcases abs_cases (x - g) with ⟨e, _⟩ | ⟨e, _⟩
    · exact a (mem_image.2 ⟨_, q, by omega⟩)
    · exact b' (mem_image.2 ⟨_, q, by omega⟩)
  have two' : ∀ g ∈ gs, ∀ g' ∈ gs, x ≠ (g + g') / 2 ∧ x ≠ (B.M + g + g') / 2 ∧ x ≠ (g + g' - B.M) / 2 := by
    intro g hg g' hg'
    have : x ∉ ({(g + g') / 2, (B.M + g + g') / 2, (g + g' - B.M) / 2} : Finset ℤ) := fun q =>
      two (mem_biUnion.2 ⟨g, List.mem_toFinset.2 hg, mem_biUnion.2 ⟨g', List.mem_toFinset.2 hg', q⟩⟩)
    simpa only [mem_insert, mem_singleton, not_or] using this
  have len : ∀ el ∈ lenEls gs x, el.1 = true ∧ ∃ g ∈ gs, el.2 = |x - g| := by
    intro el h
    unfold lenEls at h
    obtain ⟨g, hg, rfl⟩ := List.mem_map.1 (List.mem_toFinset.1 h)
    exact ⟨rfl, g, hg, rfl⟩
  have lenX : ∀ g ∈ gs, |x - g| ∈ B.Xn ∧ B.z < B.M - |x - g| := by
    intro g hg
    have gr := G g hg
    have l0' := abs_nonneg (x - g)
    have lM : |x - g| < B.M := by rw [abs_lt]; omega
    refine ⟨(in_Xn S l0' lM (one' g hg).1).1, ?_⟩
    have := G_far S (gG g hg) x0 xM
    exact this
  -- the numbers against the lengths
  have vs : ∀ g ∈ gs, x ≠ |x - g| ∧ x + |x - g| ≠ B.M ∧ y ≠ |x - g| ∧ y + |x - g| ≠ B.M := by
    intro g hg
    have gr := G g hg
    have o := one' g hg
    have n1 : g ≠ l := fun q => lg (q ▸ hg)
    have n2 : g ≠ B.M - l := fun q => lg' (q ▸ hg)
    have := n1; have := n2
    rcases abs_cases (x - g) with ⟨e, _⟩ | ⟨e, _⟩ <;> rw [e] <;> rcases d with a | a <;> omega
  refine ⟨fun el h => ?_, fun el h el' h' e => ?_, ?_, ?_⟩
  · rcases mem_insert.1 h with h | h
    · subst h; exact ⟨(in_Xn S x0.le xM xV).1, fun c => Bool.noConfusion c⟩
    rcases mem_insert.1 h with h | h
    · subst h; exact ⟨(in_Xn S y0.le yM yV).1, fun c => Bool.noConfusion c⟩
    obtain ⟨_, g, hg, v⟩ := len el h
    rw [v]; exact ⟨(lenX g hg).1, fun _ => (lenX g hg).2⟩
  · have ee := fold_eq e
    have xy : x ≠ y ∧ x + y ≠ B.M := by
      rcases d with a | a <;> omega
    have cls : ∀ el ∈ insert ((false, x) : Elem) (insert (false, y) (lenEls gs x)),
        el = (false, x) ∨ el = (false, y) ∨ (el.1 = true ∧ ∃ g ∈ gs, el.2 = |x - g|) := by
      intro el h
      rcases mem_insert.1 h with h | h
      · exact Or.inl h
      rcases mem_insert.1 h with h | h
      · exact Or.inr (Or.inl h)
      exact Or.inr (Or.inr (len el h))
    rcases cls el h with a | a | ⟨a1, g, hg, a2⟩ <;> rcases cls el' h' with c | c | ⟨c1, g', hg', c2⟩
    · rw [a, c]
    · rw [a, c] at ee
      simp only at ee
      rcases ee with q | q
      · exact absurd q xy.1
      · exact absurd q xy.2
    · rw [a, c2] at ee
      simp only at ee
      rcases ee with q | q
      · exact absurd q (vs g' hg').1
      · exact absurd q (vs g' hg').2.1
    · rw [a, c] at ee
      simp only at ee
      rcases ee with q | q
      · exact absurd q.symm xy.1
      · exact absurd ((add_comm _ _).trans q) xy.2
    · rw [a, c]
    · rw [a, c2] at ee
      simp only at ee
      rcases ee with q | q
      · exact absurd q (vs g' hg').2.2.1
      · exact absurd q (vs g' hg').2.2.2
    · rw [a2, c] at ee
      simp only at ee
      rcases ee with q | q
      · exact absurd q.symm (vs g hg).1
      · exact absurd ((add_comm _ _).trans q) (vs g hg).2.1
    · rw [a2, c] at ee
      simp only at ee
      rcases ee with q | q
      · exact absurd q.symm (vs g hg).2.2.1
      · exact absurd ((add_comm _ _).trans q) (vs g hg).2.2.2
    · rw [a2, c2] at ee
      by_cases gg : g = g'
      · exact Prod.ext (a1.trans c1.symm) (by rw [a2, c2, gg])
      have t := two' g hg g' hg'
      have gr := G g hg
      have gr' := G g' hg'
      rcases abs_cases (x - g) with ⟨u, _⟩ | ⟨u, _⟩ <;> rcases abs_cases (x - g') with ⟨u', _⟩ | ⟨u', _⟩ <;>
        rw [u, u'] at ee <;> omega
  · refine (List.nodup_map_iff_inj_on gnd).2 fun g hg g' hg' e => ?_
    by_contra ne
    have t := two' g hg g' hg'
    have gr := G g hg
    have gr' := G g' hg'
    have : x - g = x - g' ∨ x - g = -(x - g') := abs_eq_abs.1 e
    omega
  · intro h
    obtain ⟨g, hg, e⟩ := List.mem_map.1 h
    have gr := G g hg
    have o := one' g hg
    have := o.2.2.2.2.2.2.2
    rcases (abs_eq l0.le).1 e with a | a <;> omega

/-! ## `H_ℓ` and `D_z` at the start -/

theorem k_symm' (M w z x y : ℤ) : k M w z x y = k M w z y x := by
  have : Adj M w z x y ↔ Adj M w z y x := by
    unfold Adj
    rw [add_comm x y, abs_sub_comm x y]
    exact and_congr_left' ne_comm
  unfold k
  simp only [this]

/-- the ordered pairs at distance `l` weigh twice `b l` -/
theorem sum_pairs (M w z l : ℤ) (l0 : 0 < l) :
    ∑ x ∈ X M, ∑ y ∈ X M, (if |x - y| = l then k M w z x y else 0) = 2 * b M w z l := by
  have split : ∀ x y : ℤ, (if |x - y| = l then k M w z x y else 0)
      = (if y = x + l then k M w z x y else 0) + (if x = y + l then k M w z x y else 0) := by
    intro x y
    have e : |x - y| = l ↔ y = x + l ∨ x = y + l := by
      rw [abs_eq l0.le]; omega
    by_cases a : y = x + l
    · rw [if_pos (e.2 (Or.inl a)), if_pos a, if_neg (by omega), add_zero]
    by_cases c : x = y + l
    · rw [if_pos (e.2 (Or.inr c)), if_neg a, if_pos c, zero_add]
    rw [if_neg fun q => (e.1 q).elim a c, if_neg a, if_neg c, add_zero]
  have one : ∑ x ∈ X M, ∑ y ∈ X M, (if y = x + l then k M w z x y else 0) = b M w z l := by
    unfold b
    rw [sum_filter]
    refine sum_congr rfl fun x _ => ?_
    rw [sum_ite_eq' (X M) (x + l) (fun y => k M w z x y)]
  simp only [split, sum_add_distrib]
  rw [one, two_mul]
  congr 1
  rw [sum_comm, ← one]
  exact sum_congr rfl fun y _ => sum_congr rfl fun x _ => by rw [k_symm' M w z x y]

noncomputable def e1 (B : Start) (P t : ℝ) : ℝ :=
  t + 96 / (B.w:ℝ) + 206 * ((1 / (B.z:ℝ)) * (P^4 + 1)) + 206 * (1 / (B.z:ℝ))

theorem start_H (S : Setup B G0 P) (n' : ℝ) (q : ℕ) (ω0 : B.Ω) (zn : (B.z:ℝ) ≤ n')
    (gs : {gs // gs ∈ opts G0}) (l : ℤ) (lX : l ∈ X B.M) (lg : l ∉ gs.1) (lg' : B.M - l ∉ gs.1)
    (lz : B.z < B.M - l) (t : ℝ) (t0 : 0 ≤ t) :
    Near0 B n' q (testH (state0 B ω0 n' q ∅ ∅) l gs.1) 2 t 3 P (e1 B P t) := by
  classical
  set S0 := state0 B ω0 n' q ∅ ∅ with hS0
  have R : Room S0.M S0.w S0.z := S.ok.room
  have z1 : 1 ≤ S0.z := S.z1
  have zr : (0:ℝ) < B.z := by exact_mod_cast (show 0 < B.z by have := S.z1; omega)
  have w0 : (0:ℝ) < B.w := by exact_mod_cast (show 0 < B.w by have := S.w8; omega)
  obtain ⟨len2, gnd, gG⟩ := opts_len G0 gs.2
  have l0 : 0 < l := by unfold X at lX; exact (mem_Ioo.1 lX).1
  have bpos : 0 < b B.M B.w B.z l := lt_of_lt_of_le (div_pos zr w0) (b_ge S.ok.room l0 lz)
  have H : Shape (testH S0 l gs.1) (1 / (B.z:ℝ)) := by
    have := coreShape S0 G0 R z1 zn (gs, .inr (.inr (.inl ⟨l, lX⟩)))
    have n : ¬ (l ∈ gs.1 ∨ S0.M - l ∈ gs.1 ∨ S0.M - l ≤ S0.z) := by
      rintro (c | c | c)
      exacts [lg c, lg' c, absurd c (not_le.2 lz)]
    have e : coreT S0 G0 (gs, .inr (.inr (.inl ⟨l, lX⟩))) = testH S0 l gs.1 := if_neg n
    rwa [e] at this
  set Φ := testH S0 l gs.1 with hΦ
  have β0 : (0:ℝ) < 1 / (B.z:ℝ) := by positivity
  have kn : ∀ x y, 0 ≤ k B.M B.w B.z x y := fun x y => by
    unfold k; split
    · exact div_nonneg zero_le_one w0.le
    · exact le_rfl
  have κval : ∀ p, Φ.κ p = k B.M B.w B.z p.1 p.2 / b B.M B.w B.z l := fun _ => rfl
  have κnn : ∀ p, 0 ≤ Φ.κ p := fun p => by rw [κval]; exact div_nonneg (kn _ _) bpos.le
  have κle1 : ∀ p, Φ.κ p ≤ 1 / (B.z:ℝ) := by
    intro p
    rw [κval, div_le_iff₀ bpos]
    have k1 : k B.M B.w B.z p.1 p.2 ≤ 1 / (B.w:ℝ) := k_le_w S0 (show 0 < B.w by have := S.w8; omega) _ _
    refine k1.trans ?_
    have := mul_le_mul_of_nonneg_left (b_ge S.ok.room l0 lz) β0.le
    refine le_trans (le_of_eq ?_) this
    field_simp
  have prop : ∀ p ∈ Φ.J, (0 < p.1 ∧ p.1 < B.M) ∧ (0 < p.2 ∧ p.2 < B.M) ∧ (p.2 = p.1 + l ∨ p.2 = p.1 - l) := by
    intro p hp
    obtain ⟨pX, d, _⟩ := mem_filter.1 hp
    obtain ⟨a, c⟩ := mem_product.1 pX
    have a' : p.1 ∈ X B.M := a
    have c' : p.2 ∈ X B.M := c
    unfold X at a' c'
    refine ⟨mem_Ioo.1 a', mem_Ioo.1 c', ?_⟩
    rcases (abs_eq l0.le).1 d with e | e
    · right; omega
    · left; omega
  set good := Φ.J.filter (fun p => p.1 ∉ BadH B l gs.1.toFinset) with hgood
  have cb := card_BadH S.outc l gs.1.toFinset ((List.toFinset_card_le _).trans len2)
  set T : Finset (ℤ × ℤ) := (BadH B l gs.1.toFinset).biUnion (fun x => ({x} : Finset ℤ) ×ˢ {x + l, x - l})
    with hT
  have cT : T.card ≤ 200 := by
    refine card_biUnion_le.trans ?_
    refine (sum_le_card_nsmul _ _ 2 fun a _ => ?_).trans (by rw [smul_eq_mul]; omega)
    rw [card_product, card_singleton, one_mul]; exact card_le_two
  have inT : ∀ p ∈ Φ.J, p.1 ∈ BadH B l gs.1.toFinset → p ∈ T := by
    intro p hp c
    refine mem_biUnion.2 ⟨p.1, c, mem_product.2 ⟨mem_singleton_self _, ?_⟩⟩
    rw [mem_insert, mem_singleton]
    exact (prop p hp).2.2
  have el : ∀ p ∈ good, (∀ el ∈ Φ.F p, el.2 ∈ B.Xn ∧ (el.1 = true → B.z < B.M - el.2))
      ∧ (∀ el ∈ Φ.F p, ∀ el' ∈ Φ.F p, B.fold el.2 = B.fold el'.2 → el = el') := by
    intro p hp
    obtain ⟨pJ, nb⟩ := mem_filter.1 hp
    obtain ⟨a, c, d⟩ := prop p pJ
    have g := good_H S gs.1 gG l p.1 p.2 l0 lz lg lg' gnd a.1 a.2 c.1 c.2 d nb
    exact ⟨g.1, g.2.1⟩
  have JX : Φ.J ⊆ X B.M ×ˢ X B.M := filter_subset _ _
  have total : ∑ p ∈ (X B.M ×ˢ X B.M).filter (fun p => |p.1 - p.2| = l), Φ.κ p = 2 := by
    rw [sum_filter, sum_product]
    have e : ∀ x y : ℤ, (if |x - y| = l then Φ.κ (x, y) else 0)
        = (if |x - y| = l then k B.M B.w B.z x y else 0) / b B.M B.w B.z l := by
      intro x y
      split
      · rfl
      · rw [zero_div]
    simp only [e, ← sum_div]
    rw [sum_pairs _ _ _ _ l0]
    field_simp
  have Jsub : Φ.J ⊆ (X B.M ×ˢ X B.M).filter (fun p => |p.1 - p.2| = l) := by
    intro p hp
    obtain ⟨a, d, _⟩ := mem_filter.1 hp
    exact mem_filter.2 ⟨a, d⟩
  have κle : ∑ p ∈ Φ.J, Φ.κ p ≤ 3 := by
    have := sum_le_sum_of_subset_of_nonneg Jsub (f := Φ.κ) fun p _ _ => κnn p
    rw [total] at this
    linarith
  have κnear : |∑ p ∈ Φ.J, Φ.κ p - 2| ≤ 206 * (1 / (B.z:ℝ)) := by
    set F := (X B.M ×ˢ X B.M).filter (fun p => |p.1 - p.2| = l) with hF
    have split : ∑ p ∈ Φ.J, Φ.κ p + ∑ p ∈ F \ Φ.J, Φ.κ p = 2 := by
      rw [← total, add_comm]
      exact sum_sdiff Jsub
    have sub : F \ Φ.J ⊆ T := by
      intro p hp
      obtain ⟨pF, nJ⟩ := mem_sdiff.1 hp
      obtain ⟨pX, d⟩ := mem_filter.1 pF
      obtain ⟨a, c⟩ := mem_product.1 pX
      have a' : p.1 ∈ X B.M := a
      have c' : p.2 ∈ X B.M := c
      unfold X at a' c'
      have d' : p.2 = p.1 + l ∨ p.2 = p.1 - l := by
        rcases (abs_eq l0.le).1 d with e | e
        · right; omega
        · left; omega
      have bad : p.1 ∈ BadH B l gs.1.toFinset := by
        by_contra nb
        have g := good_H S gs.1 gG l p.1 p.2 l0 lz lg lg' gnd (mem_Ioo.1 a').1 (mem_Ioo.1 a').2
          (mem_Ioo.1 c').1 (mem_Ioo.1 c').2 d' nb
        exact nJ (mem_filter.2 ⟨pX, d, List.nodup_cons.2 ⟨g.2.2.2, g.2.2.1⟩⟩)
      refine mem_biUnion.2 ⟨p.1, bad, mem_product.2 ⟨mem_singleton_self _, ?_⟩⟩
      rw [mem_insert, mem_singleton]
      exact d'
    have le : ∑ p ∈ F \ Φ.J, Φ.κ p ≤ 206 * (1 / (B.z:ℝ)) := by
      refine (sum_le_card_nsmul _ _ _ fun p _ => κle1 p).trans ?_
      rw [nsmul_eq_mul]
      refine mul_le_mul_of_nonneg_right ?_ β0.le
      exact_mod_cast (card_le_card sub).trans (cT.trans (by norm_num))
    have nn : 0 ≤ ∑ p ∈ F \ Φ.J, Φ.κ p := sum_nonneg fun p _ => κnn p
    rw [abs_le]; constructor <;> linarith
  obtain ⟨Bd, inst, pr, near⟩ := start_close B S.ok n' q Φ good (filter_subset _ _) 206
    ⟨T, cT.trans (by norm_num), fun j jJ ng _ => inT j jJ (by
      by_contra c
      exact ng (mem_filter.2 ⟨jJ, c⟩))⟩
    (1 / (B.z:ℝ)) P (32 / (B.w:ℝ)) β0.le S.P1 (by positivity) H
    (fun j hj e he => by
      have := (el j hj).1 e he
      have f := elem_facts S e this.1 this.2
      exact ⟨f.1, f.2.1⟩)
    (fun j hj e he => (el j hj).1 e he)
    (fun j hj => (el j hj).2)
    (fun j hj => ratio_prod S _ (H.c4 j (mem_filter.1 hj).1) (el j hj).1)
    (fun ω e => (state_ι_bounds S ω n' q e).2) (fun ω e => (state_ι_bounds S ω n' q e).1)
    3 (by norm_num) κle t t0 β0
  refine ⟨Bd, inst, pr, fun ω hω => ?_⟩
  have a := near ω hω
  have e : 32 / (B.w:ℝ) * 3 = 96 / B.w := by ring
  rw [e] at a
  have tri := abs_sub_le (Φ.ev (state0 B ω n' q ∅ ∅)) (∑ p ∈ Φ.J, Φ.κ p) 2
  unfold TwoStars.e1
  push_cast at a
  linarith

theorem start_D (S : Setup B G0 P) (n' : ℝ) (q : ℕ) (ω0 : B.Ω) (zn : (B.z:ℝ) ≤ n')
    (total : n' = ∑ x ∈ X B.M, h B.M B.w B.z x) (u : ℤ) (uX : u ∈ X B.M) (t : ℝ) (t0 : 0 ≤ t) :
    Near0 B n' q (testD (state0 B ω0 n' q ∅ ∅) u)
      (∑ l ∈ (X B.M).filter (fun l => B.M - l ≤ u), b B.M B.w B.z l / n') t 3 P (e0 B P t) := by
  classical
  set S0 := state0 B ω0 n' q ∅ ∅ with hS0
  have R : Room S0.M S0.w S0.z := S.ok.room
  have z1 : 1 ≤ S0.z := S.z1
  have zr : (0:ℝ) < B.z := by exact_mod_cast (show 0 < B.z by have := S.z1; omega)
  have w0 : (0:ℝ) < B.w := by exact_mod_cast (show 0 < B.w by have := S.w8; omega)
  have n0 : 0 < n' := lt_of_lt_of_le zr zn
  have H : Shape (testD S0 u) (1 / (B.z:ℝ)) :=
    coreShape S0 G0 R z1 zn (⟨[], mem_insert_self _ _⟩, .inr (.inr (.inr ⟨u, uX⟩)))
  set Φ := testD S0 u with hΦ
  have β0 : (0:ℝ) < 1 / (B.z:ℝ) := by positivity
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one S.P1
  have bn : ∀ l, 0 ≤ b B.M B.w B.z l := fun l => by
    unfold b
    refine sum_nonneg fun x _ => ?_
    unfold k; split
    · exact div_nonneg zero_le_one w0.le
    · exact le_rfl
  have κval : ∀ l, Φ.κ l = b B.M B.w B.z l / n' := fun _ => rfl
  have Jr : ∀ l ∈ Φ.J, 0 < l ∧ l < B.M := fun l hl => by
    have : l ∈ Ioo 0 B.M := (mem_filter.1 hl).1
    exact mem_Ioo.1 this
  set good := Φ.J.filter (fun l => Φ.κ l ≠ 0 ∧ l ∉ Vb B) with hgood
  have el : ∀ l ∈ good, ∀ e ∈ Φ.F l, e.2 ∈ B.Xn ∧ (e.1 = true → B.z < B.M - e.2) := by
    intro l hl e he
    obtain ⟨lJ, k0, nb⟩ := mem_filter.1 hl
    have r := Jr l lJ
    have : e = (true, l) := mem_singleton.1 he
    subst this
    refine ⟨(in_Xn S r.1.le r.2 nb).1, fun _ => ?_⟩
    by_contra c
    exact k0 (by rw [κval, b_zero (not_lt.1 c) r.1, zero_div])
  have φe : ∑ l ∈ Φ.J, Φ.κ l = ∑ l ∈ (X B.M).filter (fun l => B.M - l ≤ u), b B.M B.w B.z l / n' := rfl
  have κle : ∑ l ∈ Φ.J, Φ.κ l ≤ 3 := by
    have sub : Φ.J ⊆ X B.M := filter_subset _ _
    have := sum_le_sum_of_subset_of_nonneg sub (f := fun l => b B.M B.w B.z l / n') fun l _ _ =>
      div_nonneg (bn l) n0.le
    have e : ∑ l ∈ X B.M, b B.M B.w B.z l / n' = 1 := by
      rw [← sum_div, ← sum_h_eq_sum_b, ← total, div_self n0.ne']
    rw [e] at this
    exact this.trans (by norm_num)
  have cv := card_Vb B S.outc
  obtain ⟨Bd, inst, pr, near⟩ := start_close B S.ok n' q Φ good (filter_subset _ _) 103
    ⟨Vb B, cv.trans (by norm_num), fun j jJ ng k0 => by
      by_contra c
      exact ng (mem_filter.2 ⟨jJ, k0, c⟩)⟩
    (1 / (B.z:ℝ)) P (32 / (B.w:ℝ)) β0.le S.P1 (by positivity) H
    (fun j hj e he => by
      have := el j hj e he
      have f := elem_facts S e this.1 this.2
      exact ⟨f.1, f.2.1⟩)
    el
    (fun j _ e he e' he' _ => (mem_singleton.1 he).trans (mem_singleton.1 he').symm)
    (fun j hj => ratio_prod S _ (H.c4 j (mem_filter.1 hj).1) (el j hj))
    (fun ω e => (state_ι_bounds S ω n' q e).2) (fun ω e => (state_ι_bounds S ω n' q e).1)
    3 (by norm_num) κle t t0 β0
  refine ⟨Bd, inst, pr, fun ω hω => ?_⟩
  have a := near ω hω
  have e : 32 / (B.w:ℝ) * 3 = 96 / B.w := by ring
  rw [e, φe] at a
  unfold e0
  push_cast at a
  have : (0:ℝ) ≤ 103 * (1 / (B.z:ℝ)) := by positivity
  linarith

end TwoStars
