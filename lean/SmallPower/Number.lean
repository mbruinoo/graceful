import Mathlib
import SmallPower.Total
import Nearly.Order

/-!
# The numbering (end of section 7)

`U*` first, then all other nodes in the order of planned time, each taking the next free number at its end.
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

theorem ptime_range (H : Hyp X P D Q r h) (w : W) : 0 ≤ ptime X P w ∧ ptime X P w < X.total := by
  have i1 := (X.fam_pos w).1
  have im := (X.fam_pos w).2
  have wF : w ∈ X.F (X.fam w) := mem_filter.2 ⟨mem_univ _, rfl⟩
  have I := inv_all H X.mi le_rfl
  set R := run X P X.mi with hR
  have c0 := c0_last H
  rw [← hR] at c0
  by_cases c : X.fam w ≤ X.mi
  · have e : ptime X P w = Start R X.mi (X.fam w) (grp X R w) := if_pos c
    have J : R.J (X.fam w) = (run X P (X.fam w)).J (X.fam w) := ((run_keep X P c).1 _ le_rfl).1
    have gJ : grp X R w < R.J (X.fam w) := by
      rw [hR, (grp_keep (X := X) (P := P) c w le_rfl).1, ← hR, J]
      exact (I.fam _ i1 c).grpJ w wF
    have mono := start_mono R c0 (X.fam w)
    constructor
    · rw [e, ← start_zero R X.mi (X.fam w)]
      exact mono (Nat.zero_le _)
    have len : 0 < Len R X.mi (X.fam w) (grp X R w) := by
      obtain ⟨x, hx, ex⟩ := I.levels.anc_surj X.mi le_rfl _ c _ gJ
      exact sum_pos (fun z hz => I.cpos z (mem_range.1 (mem_filter.1 hz).1)) ⟨x, mem_filter.2 ⟨mem_range.2 hx, ex⟩⟩
    have top : Start R X.mi (X.fam w) (R.J (X.fam w)) = X.total := by
      rw [start_top R I.levels _ c]; exact I.tot
    have := mono (show grp X R w + 1 ≤ R.J (X.fam w) by omega)
    rw [start_succ, top] at this
    rw [e]; linarith
  · have e : ptime X P w = dtime X P (baseSt X P (X.fam w)) (X.fam w) (chs X P (X.fam w)) w := if_neg c
    have O := setOK H i1 im wF
    have C := clockOK H i1 im
    have c0' : ∀ b < (clk X P (X.fam w)).J (X.fam w), 0 ≤ (clk X P (X.fam w)).c b := fun b hb => (C.c0 b hb).le
    have mono := start_mono (clk X P (X.fam w)) c0' (X.cls w)
    have cl : X.cls w ≤ X.fam w := (X.cls_lt w).le
    rw [e]
    constructor
    · have := mono (Nat.zero_le (chs X P (X.fam w) w).2.1)
      rw [start_zero] at this
      exact this.trans O.lo.le
    · refine O.hi.trans_le ((mono O.lt).trans (le_of_eq ?_))
      rw [start_top _ C.lev _ cl, C.tot]

theorem slot_nonneg (H : Hyp X P D Q r h) (w : W) : 0 ≤ slot X P w := by
  have p : 0 ≤ ppar X P w ∧ ppar X P w ≤ X.total := by
    unfold ppar
    cases X.p w with
    | none => exact ⟨le_rfl, Nat.cast_nonneg _⟩
    | some v => exact ⟨(ptime_range H v).1, (ptime_range H v).2.le⟩
  have T := ptime_range H w
  unfold slot
  split
  · linarith [p.1, T.1]
  · have : |ptime X P w - ppar X P w| ≤ X.total := by
      rw [abs_le]; constructor <;> linarith [p.1, p.2, T.1, T.2]
    linarith

/-- The tree as far as the numbering sees it. -/
structure Nodes (X : Data W) (V : Type) [Fintype V] [DecidableEq V] where
  /-- the set of a node; `none` for `U*` -/
  sw : V → Option W
  col : V → Bool
  edges : Finset (Sym2 V)
  kept : Finset (Sym2 V)
  /-- the set an edge counts for, and whether it goes to the parent set -/
  tag : Sym2 V → W × Bool
  kept_sub : kept ⊆ edges
  card_edges : edges.card + 1 = Fintype.card V
  proper : ∀ x y, s(x, y) ∈ edges → col x ≠ col y
  ends : ∀ d ∈ kept, ∃ x y, d = s(x, y) ∧ sw x = some (tag d).1 ∧
    sw y = (if (tag d).2 then X.p (tag d).1 else some (tag d).1)
  s0 : ∀ w, X.s0 w = (univ.filter fun v => sw v = some w ∧ col v = false).card
  s1 : ∀ w, X.s1 w = (univ.filter fun v => sw v = some w ∧ col v = true).card
  e : ∀ w, X.e w = (kept.filter fun d => tag d = (w, false)).card
  c : ∀ w, X.c w = (kept.filter fun d => tag d = (w, true)).card

variable {V : Type} [Fintype V] [DecidableEq V] (T : Nodes X V)

/-- the number of nodes in `U*` -/
def Nodes.u : ℕ := (univ.filter fun v => T.sw v = none).card

theorem Nodes.card_eq : Fintype.card V = X.total + T.u := by
  have := sum_fiberwise_of_maps_to (g := T.sw) (s := (univ : Finset V)) (t := univ) (fun _ _ => mem_univ _)
    (fun _ => (1:ℕ))
  rw [Fintype.sum_option] at this
  simp only [← card_eq_sum_ones, card_univ] at this
  have e : ∀ w, (univ.filter fun v => T.sw v = some w).card = X.s w := by
    intro w
    unfold Data.s
    rw [T.s0, T.s1, ← card_filter_add_card_filter_not (s := univ.filter fun v => T.sw v = some w)
      (fun v => T.col v = false), filter_filter, filter_filter]
    congr 2
    exact filter_congr fun v _ => by simp
  simp only [e] at this
  unfold Data.total Nodes.u
  omega

set_option maxHeartbeats 4000000 in
/-- **The numbering.** -/
theorem numbering (H : Hyp X P D Q r h) {zs u0 : ℝ} (G : Edges X zs u0) (u0u : u0 ≤ T.u) (zs0 : 0 ≤ zs) :
    ∃ f : V ≃ Fin (Fintype.card V), ∀ t ≤ Fintype.card V - 1,
      (t:ℝ) ≤ (T.edges.filter fun d => Nearly.len f d ≤ t).card
          + (2 * T.u + zs + 2 * (2 * P.S * Phis X P r) + delta X P r + 4) ∧
      ((T.edges.filter fun d => Nearly.len f d ≤ t).card : ℝ)
        ≤ t + (2 * T.u + zs + 2 * (2 * P.S * Phis X P r) + delta X P r + 4) := by
  classical
  set n := Fintype.card V with hn
  set β := 2 * P.S * Phis X P r with hβ
  set u := T.u with hu
  have ncard : n = X.total + u := T.card_eq
  have S1 := H.S1
  have Phi0 : 0 ≤ Phis X P r := by
    refine sum_nonneg fun i hi => ?_
    obtain ⟨i1, _⟩ := mem_Icc.1 hi
    unfold Phi slk
    have : (0:ℝ) ≤ 2 * i * (chooseErr P.N P.A r + 1) := by unfold chooseErr; positivity
    split
    · next c =>
      have := (M_big H i1 c).2.1
      have : (0:ℝ) ≤ 30 * i * P.M i := mul_nonneg (by positivity) this.le
      linarith
    · linarith
  have β0 : 0 ≤ β := mul_nonneg (by linarith) Phi0
  -- the two sides
  set side : V → Bool := fun v => match T.sw v with
    | none => T.col v
    | some w => T.col v ^^ orient X P w with hside
  set tm : V → ℝ := fun v => match T.sw v with
    | none => -1
    | some w => ptime X P w with htm
  set key : V → ℝ ×ₗ ℕ := fun v => toLex (tm v, (Fintype.equivFin V v).val) with hkey
  have key_inj : Function.Injective key := by
    intro a b e
    have := congrArg (fun k => (ofLex k).2) e
    exact (Fintype.equivFin V).injective (Fin.val_injective this)
  set rank : V → ℕ := fun v => (univ.filter fun x => side x = side v ∧ key x < key v).card with hrank
  set cnt : Bool → ℕ := fun σ => (univ.filter fun x => side x = σ).card with hcnt
  have cnt_add : cnt false + cnt true = n := by
    have := card_filter_add_card_filter_not (s := (univ : Finset V)) (fun x => side x = false)
    simp only [Bool.not_eq_false, card_univ] at this
    exact this
  have rank_lt : ∀ v, rank v < cnt (side v) := by
    intro v
    refine card_lt_card ⟨fun x hx => ?_, fun c => ?_⟩
    · rw [mem_filter] at hx ⊢; exact ⟨hx.1, hx.2.1⟩
    · have := c (mem_filter.2 ⟨mem_univ v, rfl⟩ : v ∈ univ.filter fun x => side x = side v)
      exact lt_irrefl _ (mem_filter.1 this).2.2
  have rank_mono : ∀ a b, side a = side b → key a < key b → rank a < rank b := by
    intro a b sab kab
    refine card_lt_card ⟨fun x hx => ?_, fun c => ?_⟩
    · rw [mem_filter] at hx ⊢; exact ⟨hx.1, hx.2.1.trans sab, hx.2.2.trans kab⟩
    · have := c (mem_filter.2 ⟨mem_univ a, sab, kab⟩ : a ∈ univ.filter fun x => side x = side b ∧ key x < key b)
      exact lt_irrefl _ (mem_filter.1 this).2.2
  set g : V → ℕ := fun v => if side v = false then rank v else n - 1 - rank v with hg
  have g_lt : ∀ v, g v < n := by
    intro v
    have h1 := rank_lt v
    simp only [hg]
    cases c : side v <;> rw [c] at h1 <;> simp <;> omega
  have g_inj : Function.Injective g := by
    intro a b e
    have la := rank_lt a
    have lb := rank_lt b
    have same : side a = side b → rank a = rank b → a = b := by
      intro s r
      rcases lt_trichotomy (key a) (key b) with c | c | c
      · exact absurd (rank_mono a b s c) (by omega)
      · exact key_inj c
      · exact absurd (rank_mono b a s.symm c) (by omega)
    simp only [hg] at e
    cases ca : side a <;> cases cb : side b <;> rw [ca] at la e <;> rw [cb] at lb e <;> simp at e
    · exact same (by rw [ca, cb]) e
    · omega
    · omega
    · exact same (by rw [ca, cb]) (by omega)
  set f : V ≃ Fin n := Equiv.ofBijective (fun v => ⟨g v, g_lt v⟩)
    ((Fintype.bijective_iff_injective_and_card _).2
      ⟨fun a b e => g_inj (Fin.val_eq_of_eq e), by rw [Fintype.card_fin]⟩) with hf
  have fv : ∀ v, (f v : ℕ) = g v := fun v => rfl
  refine ⟨f, ?_⟩
  -- where a node stands
  set us : Bool → ℕ := fun σ => (univ.filter fun x => T.sw x = none ∧ side x = σ).card with hus
  have us_add : (us false : ℝ) + us true = u := by
    have := card_filter_add_card_filter_not (s := univ.filter fun x => T.sw x = none) (fun x => side x = false)
    simp only [Bool.not_eq_false, filter_filter] at this
    rw [hu]
    unfold Nodes.u
    rw [← this]
    push_cast
    rfl
  have rankU : ∀ v, T.sw v = none → rank v < us (side v) := by
    intro v hv
    have t : tm v = -1 := by simp only [htm, hv]
    refine card_lt_card ⟨fun x hx => ?_, fun c => ?_⟩
    swap
    · have := c (mem_filter.2 ⟨mem_univ v, hv, rfl⟩ : v ∈ univ.filter fun x => T.sw x = none ∧ side x = side v)
      exact lt_irrefl _ (mem_filter.1 this).2.2
    rw [mem_filter] at hx ⊢
    refine ⟨hx.1, ?_, hx.2.1⟩
    cases e : T.sw x with
    | none => rfl
    | some w =>
      have k := hx.2.2
      simp only [hkey, Prod.Lex.toLex_lt_toLex] at k
      have tx : tm x = ptime X P w := by simp only [htm, e]
      rw [t, tx] at k
      rcases k with k | ⟨k, _⟩ <;> linarith [(ptime_range H w).1]
  -- the family nodes of one side planned before a moment
  have fam_count : ∀ (σ : Bool) (p : ℝ → Bool),
      ((univ.filter fun x => (∃ w, T.sw x = some w ∧ p (ptime X P w)) ∧ side x = σ).card : ℝ)
        = ∑ w ∈ univ.filter (fun w => p (ptime X P w)), (scol X (orient X P w ^^ σ) w : ℝ) := by
    intro σ p
    have e : (univ.filter fun x => (∃ w, T.sw x = some w ∧ p (ptime X P w)) ∧ side x = σ)
        = (univ.filter fun w => p (ptime X P w)).biUnion
            (fun w => univ.filter fun x => T.sw x = some w ∧ T.col x = (orient X P w ^^ σ)) := by
      ext x
      simp only [mem_filter, mem_univ, true_and, mem_biUnion]
      constructor
      · rintro ⟨⟨w, e, hp⟩, s⟩
        refine ⟨w, hp, e, ?_⟩
        simp only [hside, e] at s
        rw [← s]
        cases T.col x <;> cases orient X P w <;> rfl
      · rintro ⟨w, hp, e, c⟩
        refine ⟨⟨w, e, hp⟩, ?_⟩
        simp only [hside, e, c]
        cases orient X P w <;> cases σ <;> rfl
    rw [e, card_biUnion]
    · push_cast
      refine sum_congr rfl fun w _ => ?_
      unfold scol
      cases (orient X P w ^^ σ)
      · rw [if_neg Bool.false_ne_true, T.s0]
      · rw [if_pos rfl, T.s1]
    · intro a _ b _ ab
      refine disjoint_left.2 fun x xa xb => ab ?_
      have h1 := (mem_filter.1 xa).2.1
      have h2 := (mem_filter.1 xb).2.1
      rw [h1] at h2
      exact Option.some_injective _ h2
  have rankF : ∀ v w, T.sw v = some w →
      (us (side v) : ℝ) + ptime X P w / 2 - β ≤ rank v ∧ (rank v : ℝ) ≤ us (side v) + ptime X P w / 2 + β := by
    intro v w hv
    set σ := side v with hσ
    set t := ptime X P w with ht
    have t0 := (ptime_range H w).1
    have tT := (ptime_range H w).2
    rw [← ht] at t0 tT
    have tv : tm v = t := by simp only [htm, hv, ht]
    set A := univ.filter fun x => T.sw x = none ∧ side x = σ with hA
    set B := fun p : ℝ → Bool => univ.filter fun x => (∃ w, T.sw x = some w ∧ p (ptime X P w)) ∧ side x = σ with hB
    have dis : ∀ p, Disjoint A (B p) := fun p => disjoint_left.2 fun x xa xb => by
      obtain ⟨w', e, _⟩ := (mem_filter.1 xb).2.1
      rw [(mem_filter.1 xa).2.1] at e
      cases e
    have low : A ∪ B (fun a => decide (a < t)) ⊆ univ.filter fun x => side x = σ ∧ key x < key v := by
      intro x hx
      rw [mem_filter]
      refine ⟨mem_univ _, ?_⟩
      simp only [hkey, Prod.Lex.toLex_lt_toLex, tv]
      rcases mem_union.1 hx with c | c
      · obtain ⟨e, s⟩ := (mem_filter.1 c).2
        refine ⟨s, Or.inl ?_⟩
        have : tm x = -1 := by simp only [htm, e]
        rw [this]; linarith
      · obtain ⟨⟨w', e, lt⟩, s⟩ := (mem_filter.1 c).2
        refine ⟨s, Or.inl ?_⟩
        have : tm x = ptime X P w' := by simp only [htm, e]
        rw [this]; simpa using lt
    have high : (univ.filter fun x => side x = σ ∧ key x < key v) ⊆ A ∪ B (fun a => decide (a ≤ t)) := by
      intro x hx
      obtain ⟨_, s, k⟩ := mem_filter.1 hx
      rw [mem_union]
      cases e : T.sw x with
      | none => exact Or.inl (mem_filter.2 ⟨mem_univ _, e, s⟩)
      | some w' =>
        refine Or.inr (mem_filter.2 ⟨mem_univ _, ⟨w', e, ?_⟩, s⟩)
        simp only [hkey, Prod.Lex.toLex_lt_toLex, tv] at k
        have : tm x = ptime X P w' := by simp only [htm, e]
        rw [this] at k
        simp only [decide_eq_true_eq]
        rcases k with k | ⟨k, _⟩
        · exact k.le
        · exact k.le
    have r1 : A.card + (B fun a => decide (a < t)).card ≤ rank v :=
      le_trans (le_of_eq (card_union_of_disjoint (dis (fun a => decide (a < t)))).symm) (card_le_card low)
    have r2' := (card_le_card high).trans (card_union_le _ _)
    have c1 : ((B fun a => decide (a < t)).card : ℝ)
        = ∑ w ∈ univ.filter (fun w => ptime X P w < t), (scol X (orient X P w ^^ σ) w : ℝ) := by
      refine (fam_count σ fun a => decide (a < t)).trans (sum_congr (filter_congr fun _ _ => by simp) fun _ _ => rfl)
    have n1 := abs_le.1 (node_count H σ t t0 tT.le)
    rw [← c1, ← hβ] at n1
    have c2 : ((B fun a => decide (a ≤ t)).card : ℝ) ≤ t / 2 + β := by
      have est : ∀ y, t < y → y ≤ X.total → (∀ w, t < ptime X P w → y ≤ ptime X P w) →
          ((B fun a => decide (a ≤ t)).card : ℝ) ≤ y / 2 + β := by
        intro y ty yT gap
        have n2 := abs_le.1 (node_count H σ y (by linarith) yT)
        have e : univ.filter (fun w => ptime X P w < y) = univ.filter (fun w => decide (ptime X P w ≤ t) = true) := by
          refine filter_congr fun w _ => ?_
          rw [decide_eq_true_eq]
          constructor
          · intro a
            by_contra c
            have := gap w (not_le.1 c)
            linarith
          · intro a; linarith
        rw [e, ← fam_count σ fun a => decide (a ≤ t), ← hβ] at n2
        linarith [n2.2]
      have ev : ∀ᶠ y in nhdsWithin t (Set.Ioi t),
          ((B fun a => decide (a ≤ t)).card : ℝ) ≤ y / 2 + β := by
        have g1 : ∀ᶠ y in nhdsWithin t (Set.Ioi t), y ≤ (X.total : ℝ) :=
          (eventually_le_nhds tT).filter_mono nhdsWithin_le_nhds
        have g2 : ∀ᶠ y in nhdsWithin t (Set.Ioi t), ∀ w, t < ptime X P w → y ≤ ptime X P w := by
          rw [Filter.eventually_all]
          intro w
          by_cases c : t < ptime X P w
          · exact ((eventually_le_nhds c).filter_mono nhdsWithin_le_nhds).mono fun _ x _ => x
          · exact Filter.Eventually.of_forall fun _ x => absurd x c
        refine ((g1.and g2).and self_mem_nhdsWithin).mono fun y ⟨⟨a, b⟩, c⟩ => est y c a b
      have lim : Filter.Tendsto (fun y : ℝ => y / 2 + β) (nhdsWithin t (Set.Ioi t)) (nhds (t / 2 + β)) :=
        ((continuous_id.div_const 2).add continuous_const).continuousAt.tendsto.mono_left nhdsWithin_le_nhds
      exact ge_of_tendsto lim ev
    have Ac : A.card = us σ := rfl
    rw [Ac] at r1 r2'
    have r1' : (us σ : ℝ) + (B fun a => decide (a < t)).card ≤ rank v := by exact_mod_cast r1
    have r2'' : (rank v : ℝ) ≤ us σ + (B fun a => decide (a ≤ t)).card := by exact_mod_cast r2'
    constructor
    · linarith [n1.1]
    · linarith
  -- the slot of an edge
  set real : Sym2 V → ℝ := fun d => (n:ℝ) - 1 - Nearly.len f d with hreal
  set plan : Sym2 V → ℝ := fun d => if (T.tag d).2 then slot X P (T.tag d).1 else ptime X P (T.tag d).1 with hplan
  have n1 : 1 ≤ n := by have := T.card_edges; omega
  have nR : (n:ℝ) = X.total + u := by exact_mod_cast ncard
  have lenR : ∀ x y, (Nearly.len f s(x, y) : ℝ) = |(g x : ℝ) - g y| := by
    intro x y
    rw [Nearly.len_mk, Nat.dist_eq_max_sub_min, fv, fv]
    rcases le_total (g x) (g y) with c | c
    · rw [max_eq_right c, min_eq_left c, Nat.cast_sub c, abs_sub_comm,
        abs_of_nonneg (by have : (g x : ℝ) ≤ g y := (by exact_mod_cast c); linarith)]
    · rw [max_eq_left c, min_eq_right c, Nat.cast_sub c,
        abs_of_nonneg (by have : (g y : ℝ) ≤ g x := (by exact_mod_cast c); linarith)]
  have gR : ∀ x, (g x : ℝ) = if side x = false then (rank x : ℝ) else (n:ℝ) - 1 - rank x := by
    intro x
    have := rank_lt x
    have c : cnt (side x) ≤ n := by cases side x <;> omega
    simp only [hg]
    split
    · rfl
    · rw [Nat.cast_sub (by omega), Nat.cast_sub n1, Nat.cast_one]
  -- the two shapes of an edge
  have diff : ∀ x y, side x ≠ side y → real s(x, y) = rank x + rank y := by
    intro x y s
    have hx := rank_lt x
    have hy := rank_lt y
    have key : ∀ a b : V, side a = false → side b = true → |(g a : ℝ) - g b| = (n:ℝ) - 1 - rank a - rank b := by
      intro a b sa sb
      have ha := rank_lt a
      have hb := rank_lt b
      rw [sa] at ha
      rw [sb] at hb
      rw [gR, gR, if_pos sa, if_neg (by rw [sb]; decide)]
      have : (rank a : ℝ) + rank b + 1 ≤ n := by exact_mod_cast (show rank a + rank b + 1 ≤ n by omega)
      rw [abs_sub_comm, abs_of_nonneg (by linarith)]
      ring
    simp only [hreal, lenR]
    cases sx : side x <;> cases sy : side y
    · exact absurd (sx.trans sy.symm) s
    · rw [key x y sx sy]; ring
    · rw [abs_sub_comm, key y x sy sx]; ring
    · exact absurd (sx.trans sy.symm) s
  have samesh : ∀ x y, side x = side y → real s(x, y) = (n:ℝ) - 1 - |(rank x : ℝ) - rank y| := by
    intro x y s
    simp only [hreal, lenR, gR, s]
    split
    · rfl
    · rw [show (n:ℝ) - 1 - rank x - ((n:ℝ) - 1 - rank y) = -((rank x : ℝ) - rank y) by ring, abs_neg]
  have slots : ∀ d ∈ T.kept, plan d - (2 * β + 2) ≤ real d ∧ real d ≤ plan d + u + 2 * β + 2 := by
    intro d hd
    obtain ⟨x, y, e, hx, hy⟩ := T.ends d hd
    have col := T.proper x y (e ▸ T.kept_sub hd)
    set w := (T.tag d).1 with hw
    have sx : side x = (T.col x ^^ orient X P w) := by simp only [hside, hx]
    have rx := rankF x w hx
    have u0' : (0:ℝ) ≤ u := Nat.cast_nonneg _
    have usle : ∀ σ, (us σ : ℝ) ≤ u := fun σ => by
      have a := Nat.cast_nonneg (α := ℝ) (us false)
      have b := Nat.cast_nonneg (α := ℝ) (us true)
      cases σ <;> linarith
    have other : ∀ a b : Bool, a ≠ b → (us a : ℝ) + us b = u := by
      intro a b ab
      cases a <;> cases b
      · exact absurd rfl ab
      · exact us_add
      · rw [add_comm]; exact us_add
      · exact absurd rfl ab
    have T0 := (ptime_range H w).1
    have T1 := (ptime_range H w).2
    cases tg : (T.tag d).2
    · have pd : plan d = ptime X P w := by simp only [hplan, tg, ← hw, Bool.false_eq_true, if_false]
      rw [tg, if_neg Bool.false_ne_true] at hy
      have sy : side y = (T.col y ^^ orient X P w) := by simp only [hside, hy]
      have ry := rankF y w hy
      have s : side x ≠ side y := by
        rw [sx, sy]
        intro c
        apply col
        revert c
        cases T.col x <;> cases T.col y <;> cases orient X P w <;> simp
      have o := other _ _ s
      rw [pd, e, diff x y s]
      constructor <;> linarith [rx.1, rx.2, ry.1, ry.2]
    · have pd : plan d = slot X P w := by simp only [hplan, tg, ← hw, if_true]
      rw [tg, if_pos rfl] at hy
      cases pw : X.p w with
      | some v =>
        rw [pw] at hy
        have sy : side y = (T.col y ^^ orient X P v) := by simp only [hside, hy]
        have ry := rankF y v hy
        have po : porr X P w = orient X P v := by unfold porr; rw [pw]
        have pp : ppar X P w = ptime X P v := by unfold ppar; rw [pw]
        by_cases c : orient X P w = porr X P w
        · have s : side x ≠ side y := by
            rw [sx, sy, c, po]
            intro c'
            apply col
            revert c'
            cases T.col x <;> cases T.col y <;> cases orient X P v <;> simp
          have sl : slot X P w = (ptime X P v + ptime X P w) / 2 := by unfold slot; rw [if_pos c, pp]
          have o := other _ _ s
          rw [pd, e, diff x y s, sl]
          constructor <;> linarith [rx.1, rx.2, ry.1, ry.2]
        · have s : side x = side y := by
            rw [sx, sy]
            rw [po] at c
            revert c col
            cases T.col x <;> cases T.col y <;> cases orient X P w <;> cases orient X P v <;> simp
          have sl : slot X P w = X.total - |ptime X P w - ptime X P v| / 2 := by
            unfold slot; rw [if_neg c, pp]
          rw [pd, e, samesh x y s, sl, nR]
          have near : abs (|(rank x : ℝ) - rank y| - |ptime X P w - ptime X P v| / 2) ≤ 2 * β := by
            have h2 : |ptime X P w - ptime X P v| / 2 = |(ptime X P w - ptime X P v) / 2| := by
              rw [abs_div, abs_two]
            rw [h2]
            refine (abs_abs_sub_abs_le_abs_sub _ _).trans ?_
            rw [← s] at ry
            rw [abs_le]
            constructor <;> linarith [rx.1, rx.2, ry.1, ry.2]
          have nn := abs_le.1 near
          constructor <;> linarith [nn.1, nn.2]
      | none =>
        rw [pw] at hy
        have sy : side y = T.col y := by simp only [hside, hy]
        have ry := rankU y hy
        have ry' : (rank y : ℝ) + 1 ≤ us (side y) := by exact_mod_cast ry
        have ry0 : (0:ℝ) ≤ rank y := Nat.cast_nonneg _
        have po : porr X P w = false := by unfold porr; rw [pw]
        have pp : ppar X P w = 0 := by unfold ppar; rw [pw]
        by_cases c : orient X P w = porr X P w
        · have s : side x ≠ side y := by
            rw [sx, sy, c, po, Bool.xor_false]; exact col
          have sl : slot X P w = (0 + ptime X P w) / 2 := by unfold slot; rw [if_pos c, pp]
          have o := other _ _ s
          rw [pd, e, diff x y s, sl]
          constructor <;> linarith [rx.1, rx.2]
        · have s : side x = side y := by
            rw [sx, sy]
            rw [po] at c
            revert c col
            cases T.col x <;> cases T.col y <;> cases orient X P w <;> simp
          have sl : slot X P w = X.total - ptime X P w / 2 := by
            unfold slot
            rw [if_neg c, pp, sub_zero, abs_of_nonneg T0]
          have lt : rank y < rank x := by
            refine rank_mono y x s.symm ?_
            simp only [hkey, Prod.Lex.toLex_lt_toLex]
            have a : tm y = -1 := by simp only [htm, hy]
            have b : tm x = ptime X P w := by simp only [htm, hx]
            rw [a, b]
            exact Or.inl (by linarith)
          have lt' : (rank y : ℝ) ≤ rank x := by exact_mod_cast lt.le
          have le1 := usle (side x)
          rw [← s] at ry'
          rw [pd, e, samesh x y s, sl, nR, abs_of_nonneg (sub_nonneg.2 lt')]
          constructor <;> linarith [rx.1, rx.2]
  -- the planned slots before a moment
  set N : ℝ → ℝ := fun y => ((T.kept.filter fun d => plan d < y).card : ℝ) with hN
  have Ncount : ∀ y, N y = (∑ w ∈ univ.filter (fun w => ptime X P w < y), (X.e w : ℝ))
      + ∑ w ∈ univ.filter (fun w => slot X P w < y), (X.c w : ℝ) := by
    intro y
    have := card_eq_sum_card_fiberwise (f := T.tag) (s := T.kept.filter fun d => plan d < y) (t := univ)
      (fun _ _ => mem_univ _)
    simp only [hN]
    rw [this, Fintype.sum_prod_type, sum_filter, sum_filter, ← sum_add_distrib]
    push_cast
    refine sum_congr rfl fun w _ => ?_
    rw [Fintype.sum_bool, add_comm]
    have one : ∀ b : Bool, (((T.kept.filter fun d => plan d < y).filter fun d => T.tag d = (w, b)).card : ℝ)
        = if (if b then slot X P w else ptime X P w) < y then
            ((T.kept.filter fun d => T.tag d = (w, b)).card : ℝ) else 0 := by
      intro b
      rw [filter_filter]
      by_cases c : (if b then slot X P w else ptime X P w) < y
      · rw [if_pos c]
        have e : (T.kept.filter fun d => plan d < y ∧ T.tag d = (w, b)) = T.kept.filter fun d => T.tag d = (w, b) := by
          ext d
          simp only [mem_filter]
          constructor
          · rintro ⟨k, _, a⟩; exact ⟨k, a⟩
          · rintro ⟨k, a⟩
            refine ⟨k, ?_, a⟩
            simp only [hplan, a]; exact c
        rw [e]
      · rw [if_neg c]
        have e : (T.kept.filter fun d => plan d < y ∧ T.tag d = (w, b)) = ∅ := by
          rw [filter_eq_empty_iff]
          rintro d _ ⟨a, b'⟩
          simp only [hplan, b'] at a
          exact c a
        rw [e, card_empty, Nat.cast_zero]
    rw [one, one, T.e, T.c]
    simp
  have kc : (T.kept.card : ℝ) = ∑ w, ((X.e w : ℝ) + X.c w) := by
    have := card_eq_sum_card_fiberwise (f := T.tag) (s := T.kept) (t := univ) (fun _ _ => mem_univ _)
    rw [this, Fintype.sum_prod_type]
    push_cast
    refine sum_congr rfl fun w _ => ?_
    rw [Fintype.sum_bool, T.e, T.c, add_comm]
  -- the two bounds on the number of kept edges
  have c1 : ∀ w, (0:ℝ) ≤ (X.c w : ℝ) - 1 := fun w => by
    have : (1:ℝ) ≤ X.c w := by exact_mod_cast G.c1 w
    linarith
  have csum : ∑ w, ((X.c w : ℝ) - 1) = (∑ w ∈ univ.filter (fun w => X.p w = none), ((X.c w : ℝ) - 1))
      + ∑ v, ∑ w ∈ univ.filter (fun w => X.p w = some v), ((X.c w : ℝ) - 1) := by
    rw [← sum_fiberwise_of_maps_to (g := X.p) (t := univ) (s := univ) (fun _ _ => mem_univ _),
      Fintype.sum_option]
  have tot : (X.total : ℝ) = ∑ w, (X.s w : ℝ) := by unfold Data.total; push_cast; rfl
  have kept_lo : (X.total : ℝ) - zs ≤ T.kept.card := by
    have z := G.zsum
    simp only [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul, mul_one] at z
    have U : 0 ≤ ∑ w ∈ univ.filter (fun w => X.p w = none), ((X.c w : ℝ) - 1) := sum_nonneg fun w _ => c1 w
    have cs := csum
    simp only [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul, mul_one] at cs U
    rw [kc, tot, sum_add_distrib]
    linarith
  have kept_hi : (T.kept.card : ℝ) ≤ X.total + u0 := by
    have v : ∀ v, (∑ w ∈ univ.filter (fun w => X.p w = some v), ((X.c w : ℝ) - 1)) ≤ X.s v - 1 - X.e v :=
      fun v => by linarith [G.ident v]
    have z := sum_le_sum (s := (univ : Finset W)) fun x _ => v x
    have U := G.usum
    have cs := csum
    simp only [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul, mul_one] at z cs U
    rw [kc, tot, sum_add_distrib]
    linarith
  have d0 : 0 ≤ delta X P r := by
    have D0 : 0 ≤ Delta X P r := by
      refine sum_nonneg fun j hj => ?_
      obtain ⟨j1, jm⟩ := mem_Icc.1 hj
      have M := (M_big H j1 jm).2.1
      have s0 : 0 ≤ slk X P j := by
        unfold slk; rw [if_pos jm]; exact mul_nonneg (by positivity) M.le
      have E0 : 0 ≤ E1 X P r := by
        unfold E1 chooseErr
        have := H.L1
        positivity
      have : 0 ≤ 2 * Real.sqrt r * E1 X P r := mul_nonneg (by positivity) E0
      exact mul_nonneg (by linarith) (by linarith)
    exact add_nonneg D0 (mul_nonneg (by linarith) Phi0)
  have u00 : 0 ≤ u0 := le_trans (sum_nonneg fun w _ => c1 w) G.usum
  have N_le : ∀ y : ℝ, N y ≤ T.kept.card := fun y => by
    simp only [hN]; exact_mod_cast card_filter_le _ _
  have N0 : ∀ y : ℝ, 0 ≤ N y := fun y => by simp only [hN]; positivity
  have N_lo : ∀ y : ℝ, y ≤ X.total → y - zs - delta X P r ≤ N y := by
    intro y yT
    rcases le_or_gt 0 y with c | c
    · rw [Ncount]; exact (slot_count H G y c yT).1
    · linarith [N0 y]
  intro t ht
  set x : ℝ := (n:ℝ) - 1 - t with hx
  have split : ((T.edges.filter fun d => Nearly.len f d ≤ t).card : ℝ) + (T.edges.filter fun d => real d < x).card
      = (n:ℝ) - 1 := by
    have h1 := card_filter_add_card_filter_not (s := T.edges) (fun d => Nearly.len f d ≤ t)
    have e : (T.edges.filter fun d => ¬ Nearly.len f d ≤ t) = T.edges.filter fun d => real d < x := by
      refine filter_congr fun d _ => ?_
      rw [not_le]
      simp only [hreal, hx]
      constructor
      · intro a
        have : (t:ℝ) < Nearly.len f d := by exact_mod_cast a
        linarith
      · intro a
        have : (t:ℝ) < Nearly.len f d := by linarith
        exact_mod_cast this
    rw [e] at h1
    have h2 := T.card_edges
    rw [eq_sub_iff_add_eq]
    exact_mod_cast (show _ + _ + 1 = n by omega)
  have lo : N (x - u - 2 * β - 2) ≤ (T.edges.filter fun d => real d < x).card := by
    simp only [hN]
    refine Nat.cast_le.2 (card_le_card fun d hd => ?_)
    obtain ⟨dk, p⟩ := mem_filter.1 hd
    exact mem_filter.2 ⟨T.kept_sub dk, by linarith [(slots d dk).2]⟩
  have hi : ((T.edges.filter fun d => real d < x).card : ℝ) ≤ N (x + 2 * β + 3) + ((n:ℝ) - 1 - T.kept.card) := by
    have sub : (T.edges.filter fun d => real d < x)
        ⊆ (T.kept.filter fun d => plan d < x + 2 * β + 3) ∪ (T.edges \ T.kept) := by
      intro d hd
      obtain ⟨de, p⟩ := mem_filter.1 hd
      rw [mem_union, mem_filter, mem_sdiff]
      by_cases c : d ∈ T.kept
      · exact Or.inl ⟨c, by linarith [(slots d c).1]⟩
      · exact Or.inr ⟨de, c⟩
    have := (card_le_card sub).trans (card_union_le _ _)
    rw [card_sdiff_of_subset T.kept_sub] at this
    have k := card_le_card T.kept_sub
    have h2 := T.card_edges
    have : (T.edges.filter fun d => real d < x).card + T.kept.card + 1
        ≤ (T.kept.filter fun d => plan d < x + 2 * β + 3).card + n := by omega
    have : ((T.edges.filter fun d => real d < x).card : ℝ) + T.kept.card + 1
        ≤ (T.kept.filter fun d => plan d < x + 2 * β + 3).card + n := by exact_mod_cast this
    simp only [hN]
    linarith
  have tn : (t:ℝ) ≤ (n:ℝ) - 1 := by
    have : (t:ℝ) + 1 ≤ n := by exact_mod_cast (show t + 1 ≤ n by omega)
    linarith
  have t0 : (0:ℝ) ≤ t := Nat.cast_nonneg _
  have u0n : (0:ℝ) ≤ u := Nat.cast_nonneg _
  constructor
  · rcases lt_or_ge (X.total:ℝ) (x + 2 * β + 3) with c | c
    · have : (0:ℝ) ≤ (T.edges.filter fun d => Nearly.len f d ≤ t).card := Nat.cast_nonneg _
      linarith
    rcases le_or_gt 0 (x + 2 * β + 3) with c' | c'
    · have s := (slot_count H G _ c' c).2
      rw [← Ncount] at s
      linarith
    · have z : N (x + 2 * β + 3) = 0 := by
        simp only [hN]
        rw [Nat.cast_eq_zero, card_eq_zero, filter_eq_empty_iff]
        intro d _ lt
        have : 0 ≤ plan d := by
          simp only [hplan]
          split
          · exact slot_nonneg H _
          · exact (ptime_range H _).1
        linarith
      linarith
  · have y1 : x - u - 2 * β - 2 ≤ X.total := by rw [hx, nR]; linarith
    have := N_lo _ y1
    linarith

end SmallPower.Plan
