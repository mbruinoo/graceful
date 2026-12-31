import Mathlib
import Nearly.EveryCut

/-!
# Lemma 1: cutting a part (section 2 of `small_power_B_31dec.md`)

Rooted form: a root `r`, a parent map `par`, a depth `d`.  A *part* is a set with a highest node `h`, closed under
going up to `h`.

One difference from the page: the part is not re-rooted at a node of `Q`, and its highest node is not marked.  The part
of `C \ S` containing `h` simply has no edge leading up.
-/

open Finset

namespace SmallPower

variable {V : Type} [Fintype V] [DecidableEq V]

/-- A rooted tree. -/
structure Rooted (V : Type) where
  r : V
  par : V → V
  d : V → ℕ
  parr : par r = r
  dr : d r = 0
  dpar : ∀ v, v ≠ r → d (par v) + 1 = d v

namespace Rooted

variable (R : Rooted V)

/-- `a` is above `u` or equal to it. -/
def Anc (a u : V) : Prop := ∃ i, R.par^[i] u = a

/-- A part with highest node `h`. -/
structure IsPart (C : Finset V) (h : V) : Prop where
  mem : h ∈ C
  up : ∀ u ∈ C, u ≠ h → u ≠ R.r ∧ R.par u ∈ C
  top : h ≠ R.r → R.par h ∉ C

theorem d_eq_zero {v : V} (h : R.d v = 0) : v = R.r := by
  by_contra ne
  have := R.dpar v ne
  omega

theorem d_par (v : V) : R.d (R.par v) = R.d v - 1 := by
  by_cases hv : v = R.r
  · rw [hv, R.parr, R.dr]
  · have := R.dpar v hv; omega

theorem d_iter (i : ℕ) (v : V) : R.d (R.par^[i] v) = R.d v - i := by
  induction i with
  | zero => rfl
  | succ i ih => rw [Function.iterate_succ_apply', d_par, ih]; omega

theorem iter_d (v : V) : R.par^[R.d v] v = R.r := R.d_eq_zero (by rw [R.d_iter]; omega)

theorem iter_ge (v : V) {i : ℕ} (h : R.d v ≤ i) : R.par^[i] v = R.r := by
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le h
  rw [Nat.add_comm, Function.iterate_add_apply, R.iter_d]
  exact Function.iterate_fixed R.parr j

theorem anc_refl (a : V) : R.Anc a a := ⟨0, rfl⟩

theorem anc_trans {a b c : V} (h : R.Anc a b) (k : R.Anc b c) : R.Anc a c := by
  obtain ⟨i, hi⟩ := h
  obtain ⟨j, hj⟩ := k
  exact ⟨i + j, by rw [Function.iterate_add_apply, hj, hi]⟩

theorem anc_d {a u : V} (h : R.Anc a u) : R.d a ≤ R.d u := by
  obtain ⟨i, rfl⟩ := h
  rw [R.d_iter]; omega

/-- An ancestor is found by its depth. -/
theorem anc_eq {a u : V} (h : R.Anc a u) : R.par^[R.d u - R.d a] u = a := by
  obtain ⟨i, rfl⟩ := h
  rw [R.d_iter]
  rcases le_or_gt i (R.d u) with c | c
  · rw [show R.d u - (R.d u - i) = i by omega]
  · rw [show R.d u - (R.d u - i) = R.d u by omega, R.iter_d, R.iter_ge u c.le]

theorem anc_chain {a b u : V} (ha : R.Anc a u) (hb : R.Anc b u) (le : R.d a ≤ R.d b) : R.Anc a b := by
  have ea := R.anc_eq ha
  have eb := R.anc_eq hb
  have := R.anc_d hb
  refine ⟨R.d b - R.d a, ?_⟩
  have key : R.par^[R.d b - R.d a] (R.par^[R.d u - R.d b] u) = a := by
    rw [← Function.iterate_add_apply,
      show R.d b - R.d a + (R.d u - R.d b) = R.d u - R.d a by omega, ea]
  rwa [eb] at key

theorem anc_antisymm {a b : V} (h : R.Anc a b) (k : R.Anc b a) : a = b := by
  have h1 := R.anc_d h
  have h2 := R.anc_d k
  have := R.anc_eq h
  rw [show R.d b - R.d a = 0 by omega] at this
  exact this.symm

theorem anc_par {a u : V} (h : R.Anc a u) (ne : a ≠ u) : R.Anc a (R.par u) := by
  obtain ⟨i, hi⟩ := h
  cases i with
  | zero => exact absurd hi.symm ne
  | succ i => exact ⟨i, by rwa [← Function.iterate_succ_apply]⟩

/-! ### The meet of two nodes -/

theorem exists_meet (a b : V) :
    ∃ m, (R.Anc m a ∧ R.Anc m b) ∧ ∀ c, R.Anc c a → R.Anc c b → R.Anc c m := by
  classical
  have root : ∀ v, R.Anc R.r v := fun v => ⟨R.d v, R.iter_d v⟩
  obtain ⟨m, hm, big⟩ := exists_max_image (univ.filter fun c => R.Anc c a ∧ R.Anc c b) R.d
    ⟨R.r, mem_filter.2 ⟨mem_univ _, root a, root b⟩⟩
  rw [mem_filter] at hm
  refine ⟨m, hm.2, fun c ha hb => ?_⟩
  exact R.anc_chain ha hm.2.1 (big c (mem_filter.2 ⟨mem_univ _, ha, hb⟩))

/-- The lowest node above or equal to both. -/
noncomputable def meet (a b : V) : V := (R.exists_meet a b).choose

theorem meet_left (a b : V) : R.Anc (R.meet a b) a := (R.exists_meet a b).choose_spec.1.1
theorem meet_right (a b : V) : R.Anc (R.meet a b) b := (R.exists_meet a b).choose_spec.1.2
theorem anc_meet {a b c : V} (ha : R.Anc c a) (hb : R.Anc c b) : R.Anc c (R.meet a b) :=
  (R.exists_meet a b).choose_spec.2 c ha hb
theorem meet_comm (a b : V) : R.meet a b = R.meet b a :=
  R.anc_antisymm (R.anc_meet (R.meet_right a b) (R.meet_left a b))
    (R.anc_meet (R.meet_right b a) (R.meet_left b a))
theorem meet_self (a : V) : R.meet a a = a :=
  R.anc_antisymm (R.meet_left a a) (R.anc_meet (R.anc_refl a) (R.anc_refl a))

/-- The meets of all pairs. -/
noncomputable def closure (M : Finset V) : Finset V := (M ×ˢ M).image fun p => R.meet p.1 p.2

theorem mem_closure {M : Finset V} {s : V} : s ∈ R.closure M ↔ ∃ a ∈ M, ∃ b ∈ M, R.meet a b = s := by
  simp only [closure, mem_image, mem_product, Prod.exists]
  constructor
  · rintro ⟨a, b, ⟨ha, hb⟩, e⟩; exact ⟨a, ha, b, hb, e⟩
  · rintro ⟨a, ha, b, hb, e⟩; exact ⟨a, b, ⟨ha, hb⟩, e⟩

theorem subset_closure (M : Finset V) : M ⊆ R.closure M :=
  fun a ha => R.mem_closure.2 ⟨a, ha, a, ha, R.meet_self a⟩

theorem card_closure (M : Finset V) (ne : M.Nonempty) : (R.closure M).card + 1 ≤ 2 * M.card := by
  induction M using Finset.induction_on with
  | empty => exact absurd ne (by simp)
  | insert x M hx ih =>
    rw [card_insert_of_notMem hx]
    rcases M.eq_empty_or_nonempty with rfl | neM
    · have : R.closure (insert x ∅) = {x} := by
        ext s
        simp [mem_closure, meet_self, eq_comm]
      rw [this]; simp
    obtain ⟨y0, hy0, big⟩ := exists_max_image M (fun y => R.d (R.meet x y)) neM
    set z := R.meet x y0 with hz
    have new : ∀ y ∈ M, R.meet x y ∈ insert z (R.closure M) := by
      intro y hy
      rw [mem_insert]
      by_cases e : R.meet x y = z
      · exact Or.inl e
      right
      have wz : R.Anc (R.meet x y) z := R.anc_chain (R.meet_left x y) (R.meet_left x y0) (big y hy)
      refine R.mem_closure.2 ⟨y0, hy0, y, hy, ?_⟩
      have wq : R.Anc (R.meet x y) (R.meet y0 y) :=
        R.anc_meet (R.anc_trans wz (R.meet_right x y0)) (R.meet_right x y)
      have lt : R.d (R.meet y0 y) < R.d z := by
        by_contra le
        have zq : R.Anc z (R.meet y0 y) := R.anc_chain (R.meet_right x y0) (R.meet_left y0 y) (by omega)
        have zw : R.Anc z (R.meet x y) :=
          R.anc_meet (R.meet_left x y0) (R.anc_trans zq (R.meet_right y0 y))
        exact e (R.anc_antisymm wz zw)
      have qz : R.Anc (R.meet y0 y) z := R.anc_chain (R.meet_left y0 y) (R.meet_right x y0) lt.le
      have qw : R.Anc (R.meet y0 y) (R.meet x y) :=
        R.anc_meet (R.anc_trans qz (R.meet_left x y0)) (R.meet_right y0 y)
      exact R.anc_antisymm qw wq
    have sub : R.closure (insert x M) ⊆ insert x (insert z (R.closure M)) := by
      intro s hs
      obtain ⟨a, ha, b, hb, rfl⟩ := R.mem_closure.1 hs
      rw [mem_insert] at ha hb
      rcases ha with ha | ha <;> rcases hb with hb | hb
      · rw [ha, hb, meet_self]; exact mem_insert_self _ _
      · rw [ha]; exact mem_insert_of_mem (new b hb)
      · rw [hb, meet_comm]; exact mem_insert_of_mem (new a ha)
      · exact mem_insert_of_mem (mem_insert_of_mem (R.mem_closure.2 ⟨a, ha, b, hb, rfl⟩))
    have h1 := card_le_card sub
    have h2 := card_insert_le x (insert z (R.closure M))
    have h3 := card_insert_le z (R.closure M)
    have := ih neM
    omega

/-! ### Parts -/

theorem part_anc {C : Finset V} {h : V} (P : R.IsPart C h) {u : V} (hu : u ∈ C) : R.Anc h u := by
  induction hn : R.d u using Nat.strong_induction_on generalizing u with
  | _ n ih =>
    by_cases e : u = h
    · exact e ▸ R.anc_refl u
    obtain ⟨ur, pu⟩ := P.up u hu e
    have := R.dpar u ur
    exact R.anc_trans (ih _ (by omega) pu rfl) ⟨1, rfl⟩

theorem part_d {C : Finset V} {h : V} (P : R.IsPart C h) {u : V} (hu : u ∈ C) : R.d h ≤ R.d u :=
  R.anc_d (R.part_anc P hu)

theorem part_between {C : Finset V} {h : V} (P : R.IsPart C h) {a c : V} (ha : a ∈ C) (hc : R.Anc c a)
    (le : R.d h ≤ R.d c) : c ∈ C := by
  have key : ∀ i ≤ R.d a - R.d h, R.par^[i] a ∈ C := by
    intro i
    induction i with
    | zero => intro _; exact ha
    | succ i ih =>
      intro hi
      have mem := ih (by omega)
      have ne : R.par^[i] a ≠ h := by
        intro e
        have := R.d_iter i a
        rw [e] at this
        omega
      rw [Function.iterate_succ_apply']
      exact (P.up _ mem ne).2
  have := key (R.d a - R.d c) (by omega)
  rwa [R.anc_eq hc] at this

/-! ### Lemma 1 -/

/-- **Lemma 1.**  A part `C` of a tree, at most two nodes `Q` of it, `k ≥ 2`.  There is a set `S` of at most `2k+1`
nodes of `C`, with `Q` in it, such that every part of `C \ S` (the nodes with the same `top`) has at most `|C|/k` nodes
and is joined to `S` by one or two edges.  An edge is named by its lower node `u`. -/
theorem cut1 {C : Finset V} {h : V} (P : R.IsPart C h) (Q : Finset V) (hQ : Q ⊆ C) (Q2 : Q.card ≤ 2) (k : ℕ)
    (k2 : 2 ≤ k) :
    ∃ (S : Finset V) (top : V → V), Q ⊆ S ∧ S ⊆ C ∧ S.Nonempty ∧ S.card ≤ 2 * k + 1 ∧
      (∀ u ∈ C \ S, top u ∈ C \ S ∧ top (top u) = top u) ∧
      (∀ u ∈ C \ S, u ≠ h → R.par u ∉ S → top (R.par u) = top u) ∧
      (∀ t ∈ C \ S, top t = t →
        R.IsPart ((C \ S).filter fun u => top u = t) t ∧
        ((C \ S).filter fun u => top u = t).card * k ≤ C.card ∧
        1 ≤ (C.filter fun u => u ≠ h ∧
          ((u ∈ (C \ S).filter (fun u => top u = t) ∧ R.par u ∈ S) ∨
            (u ∈ S ∧ R.par u ∈ (C \ S).filter fun u => top u = t))).card ∧
        (C.filter fun u => u ≠ h ∧
          ((u ∈ (C \ S).filter (fun u => top u = t) ∧ R.par u ∈ S) ∨
            (u ∈ S ∧ R.par u ∈ (C \ S).filter fun u => top u = t))).card ≤ 2) := by
  classical
  set m := C.card with hm
  have mpos : 0 < m := card_pos.2 ⟨h, P.mem⟩
  -- marks by size, from the cutting of the `4√n` theorem
  let r' : C := ⟨h, P.mem⟩
  let par' : C → C := fun x => if hx : x.1 = h then x else ⟨R.par x.1, (P.up x.1 x.2 hx).2⟩
  let d' : C → ℕ := fun x => R.d x.1 - R.d h
  have parr' : par' r' = r' := by simp [par', r']
  have dr' : d' r' = 0 := by simp [d', r']
  have dpar' : ∀ v, v ≠ r' → d' (par' v) + 1 = d' v := by
    intro v hv
    have ne : v.1 ≠ h := fun e => hv (Subtype.ext e)
    obtain ⟨vr, pv⟩ := P.up v.1 v.2 ne
    have := R.dpar v.1 vr
    have := R.part_d P pv
    simp only [d', par', dif_neg ne]
    omega
  have mk : m / k < m := Nat.div_lt_self mpos (by omega)
  obtain ⟨M0, T, M0ne, M0card, -, fib, same, -, -⟩ :=
    Nearly.cut r' par' d' parr' dr' dpar' (m / k) m (by simp [hm]) mk
  have M0k : M0.card < k := by
    by_contra c
    have h1 : k * (m / k + 1) ≤ M0.card * (m / k + 1) := Nat.mul_le_mul_right _ (by omega)
    have h2 := Nat.lt_mul_div_succ m (show 0 < k by omega)
    omega
  set M := M0.image Subtype.val ∪ Q with hM
  set S := R.closure M with hS
  have MC : M ⊆ C := by
    intro x hx
    rcases mem_union.1 hx with hx | hx
    · obtain ⟨y, -, rfl⟩ := mem_image.1 hx; exact y.2
    · exact hQ hx
  have Mne : M.Nonempty := (M0ne.image _).mono subset_union_left
  have SC : S ⊆ C := by
    intro s hs
    obtain ⟨a, ha, b, hb, rfl⟩ := R.mem_closure.1 hs
    exact R.part_between P (MC ha) (R.meet_left a b)
      (R.anc_d (R.anc_meet (R.part_anc P (MC ha)) (R.part_anc P (MC hb))))
  have Sne : S.Nonempty := Mne.mono (R.subset_closure M)
  have Scard : S.card ≤ 2 * k + 1 := by
    have h1 := R.card_closure M Mne
    have h2 := card_union_le (M0.image Subtype.val) Q
    have h3 := card_image_le (s := M0) (f := Subtype.val)
    rw [← hM] at h2
    rw [← hS] at h1
    omega
  -- the highest node of the part of `u`
  have ex : ∀ v, ∃ i, R.par^[i] v = h ∨ R.par^[i + 1] v ∈ S ∨ v ∉ C := by
    intro v
    by_cases hv : v ∈ C
    · exact ⟨_, Or.inl (R.anc_eq (R.part_anc P hv))⟩
    · exact ⟨0, Or.inr (Or.inr hv)⟩
  set top : V → V := fun v => R.par^[Nat.find (ex v)] v with htop
  have walk : ∀ v ∈ C \ S, ∀ j ≤ Nat.find (ex v), R.par^[j] v ∈ C \ S := by
    intro v hv j
    induction j with
    | zero => intro _; exact hv
    | succ j ih =>
      intro hj
      have prev := ih (by omega)
      have no := Nat.find_min (ex v) (show j < Nat.find (ex v) by omega)
      push Not at no
      rw [mem_sdiff] at prev ⊢
      refine ⟨?_, no.2.1⟩
      rw [Function.iterate_succ_apply']
      exact (P.up _ prev.1 no.1).2
  have topmem : ∀ v ∈ C \ S, top v ∈ C \ S := fun v hv => walk v hv _ le_rfl
  have topend : ∀ v ∈ C \ S, top v = h ∨ R.par (top v) ∈ S := by
    intro v hv
    rcases Nat.find_spec (ex v) with a | a | a
    · exact Or.inl a
    · rw [Function.iterate_succ_apply'] at a; exact Or.inr a
    · exact absurd (mem_sdiff.1 hv).1 a
  have topfix : ∀ x, (x = h ∨ R.par x ∈ S) → top x = x := by
    intro x hx
    have : Nat.find (ex x) = 0 := by
      refine (Nat.find_eq_zero (ex x)).2 ?_
      rcases hx with a | a
      · exact Or.inl a
      · exact Or.inr (Or.inl a)
    change R.par^[Nat.find (ex x)] x = x
    rw [this]; rfl
  have step : ∀ u ∈ C \ S, u ≠ h → R.par u ∉ S → top (R.par u) = top u := by
    intro u hu uh pu
    have puC : R.par u ∈ C \ S := mem_sdiff.2 ⟨(P.up u (mem_sdiff.1 hu).1 uh).2, pu⟩
    have eq : Nat.find (ex u) = Nat.find (ex (R.par u)) + 1 := by
      have n0 : ¬ (R.par^[0] u = h ∨ R.par^[0 + 1] u ∈ S ∨ u ∉ C) := by
        rintro (a | a | a)
        · exact uh a
        · exact pu a
        · exact a (mem_sdiff.1 hu).1
      have shift : ∀ j, (R.par^[j + 1] u = h ∨ R.par^[j + 1 + 1] u ∈ S ∨ u ∉ C) ↔
          (R.par^[j] (R.par u) = h ∨ R.par^[j + 1] (R.par u) ∈ S ∨ R.par u ∉ C) := by
        intro j
        simp only [Function.iterate_succ_apply, (mem_sdiff.1 hu).1, (mem_sdiff.1 puC).1]
      refine (Nat.find_eq_iff _).2 ⟨(shift _).2 (Nat.find_spec (ex (R.par u))), fun j hj => ?_⟩
      cases j with
      | zero => exact n0
      | succ j =>
        intro a
        exact Nat.find_min (ex (R.par u)) (show j < Nat.find (ex (R.par u)) by omega) ((shift j).1 a)
    change R.par^[Nat.find (ex (R.par u))] (R.par u) = R.par^[Nat.find (ex u)] u
    rw [eq, Function.iterate_succ_apply]
  refine ⟨S, top, fun q hq => R.subset_closure M (mem_union_right _ hq), SC, Sne, Scard,
    fun u hu => ⟨topmem u hu, topfix _ (topend u hu)⟩, step, fun t ht tt => ?_⟩
  set Pt := (C \ S).filter fun u => top u = t with hPt
  have memPt : ∀ u, u ∈ Pt ↔ u ∈ C \ S ∧ top u = t := fun u => mem_filter
  have part : R.IsPart Pt t := by
    refine ⟨(memPt t).2 ⟨ht, tt⟩, fun u hu ne => ?_, fun _ mem => ?_⟩
    · obtain ⟨uC, ut⟩ := (memPt u).1 hu
      have uh : u ≠ h := fun e => ne (by rw [← ut, topfix u (Or.inl e)])
      have pu : R.par u ∉ S := fun a => ne (by rw [← ut, topfix u (Or.inr a)])
      refine ⟨(P.up u (mem_sdiff.1 uC).1 uh).1, (memPt _).2 ⟨?_, ?_⟩⟩
      · exact mem_sdiff.2 ⟨(P.up u (mem_sdiff.1 uC).1 uh).2, pu⟩
      · rw [step u uC uh pu, ut]
    · have pC := (memPt _).1 mem
      rcases topend t ht with e | e <;> rw [tt] at e
      · by_cases hr : h = R.r
        · rename_i tr
          exact tr (by rw [e, hr])
        · exact P.top hr (e ▸ (mem_sdiff.1 pC.1).1)
      · exact (mem_sdiff.1 pC.1).2 e
  -- size
  have M0S : ∀ x : C, x.1 ∉ S → x ∉ M0 := fun x hx mem =>
    hx (R.subset_closure M (mem_union_left _ (mem_image_of_mem _ mem)))
  have size : Pt.card * k ≤ m := by
    have tC : t ∈ C := (mem_sdiff.1 ht).1
    have T_eq : ∀ u (hu : u ∈ Pt),
        T ⟨u, (mem_sdiff.1 ((memPt u).1 hu).1).1⟩ = T ⟨t, tC⟩ := by
      intro u
      induction hn : R.d u using Nat.strong_induction_on generalizing u with
      | _ n ih =>
        intro hu
        by_cases e : u = t
        · subst e; rfl
        obtain ⟨ur, pu⟩ := part.up u hu e
        have uC := (memPt u).1 hu
        have puC := (memPt _).1 pu
        have uh : u ≠ h := fun a => e (by rw [← uC.2, topfix u (Or.inl a)])
        have := R.dpar u ur
        have val : par' ⟨u, (mem_sdiff.1 uC.1).1⟩ = ⟨R.par u, (mem_sdiff.1 puC.1).1⟩ := by
          simp only [par', dif_neg uh]
        have s := same ⟨u, (mem_sdiff.1 uC.1).1⟩ (M0S _ (mem_sdiff.1 uC.1).2)
          (fun a => uh (congrArg Subtype.val a)) (by rw [val]; exact M0S _ (mem_sdiff.1 puC.1).2)
        rw [s, val]
        exact ih _ (by omega) _ rfl pu
    have le : Pt.card ≤ m / k := by
      refine le_trans ?_ (fib (T ⟨t, tC⟩))
      refine card_le_card_of_injOn (fun u => if hu : u ∈ C then ⟨u, hu⟩ else r') (fun u hu => ?_) ?_
      · have hu' : u ∈ Pt := hu
        have uC := (memPt u).1 hu'
        simp only [dif_pos (mem_sdiff.1 uC.1).1]
        exact mem_filter.2 ⟨mem_univ _, M0S _ (mem_sdiff.1 uC.1).2, T_eq u hu'⟩
      · intro a ha b hb e
        have ha' : a ∈ C := (mem_sdiff.1 ((memPt a).1 ha).1).1
        have hb' : b ∈ C := (mem_sdiff.1 ((memPt b).1 hb).1).1
        simp only [dif_pos ha', dif_pos hb'] at e
        exact congrArg Subtype.val e
    exact le_trans (Nat.mul_le_mul_right k le) (Nat.div_mul_le_self m k)
  -- the edges between this part and `S`
  set E := C.filter fun u => u ≠ h ∧ ((u ∈ Pt ∧ R.par u ∈ S) ∨ (u ∈ S ∧ R.par u ∈ Pt)) with hE
  have notS : ∀ u ∈ Pt, u ∉ S := fun u hu => (mem_sdiff.1 ((memPt u).1 hu).1).2
  have one : 1 ≤ E.card := by
    refine card_pos.2 ?_
    by_cases th : t = h
    · obtain ⟨s, hs, low⟩ := exists_min_image S R.d Sne
      have sh : s ≠ h := fun e => (mem_sdiff.1 ht).2 (th ▸ e ▸ hs)
      obtain ⟨sr, ps⟩ := P.up s (SC hs) sh
      have ds := R.dpar s sr
      have never : ∀ j, R.par^[j] (R.par s) ∉ S := by
        intro j a
        have := low _ a
        rw [R.d_iter] at this
        omega
      have pC : R.par s ∈ C \ S := mem_sdiff.2 ⟨ps, never 0⟩
      have tp : top (R.par s) = t := by
        rcases topend _ pC with a | a
        · rw [a, th]
        · refine absurd a ?_
          change R.par (R.par^[Nat.find (ex (R.par s))] (R.par s)) ∉ S
          rw [← Function.iterate_succ_apply' R.par]
          exact never _
      exact ⟨s, mem_filter.2 ⟨SC hs, sh, Or.inr ⟨hs, (memPt _).2 ⟨pC, tp⟩⟩⟩⟩
    · have pt : R.par t ∈ S := by
        rcases topend t ht with e | e <;> rw [tt] at e
        · exact absurd e th
        · exact e
      exact ⟨t, mem_filter.2 ⟨(mem_sdiff.1 ht).1, th, Or.inl ⟨(memPt t).2 ⟨ht, tt⟩, pt⟩⟩⟩
  -- at most one edge leads down
  have down : ∀ s ∈ S, R.par s ∈ Pt → ∀ s' ∈ S, R.par s' ∈ Pt → s = s' := by
    intro s hs ps s' hs' ps'
    by_contra ne
    have deep : ∀ x ∈ S, R.par x ∈ Pt → R.d t < R.d x := by
      intro x hx px
      have := R.part_d part px
      have xr : x ≠ R.r := fun e => by
        rw [e, R.parr] at px
        exact notS _ px (e ▸ hx)
      have := R.dpar x xr
      omega
    have incomp : ∀ x y : V, x ∈ S → R.par x ∈ Pt → y ∈ S → R.par y ∈ Pt → x ≠ y → ¬ R.Anc x y := by
      intro x y hx px hy py xy a
      have a' := R.anc_par a xy
      exact notS _ (R.part_between part py a' (deep x hx px).le) hx
    obtain ⟨a, ha, b, -, eab⟩ := R.mem_closure.1 hs
    obtain ⟨a', ha', b', -, eab'⟩ := R.mem_closure.1 hs'
    have sa : R.Anc s a := eab ▸ R.meet_left a b
    have sa' : R.Anc s' a' := eab' ▸ R.meet_left a' b'
    set q := R.meet a a' with hq
    have qS : q ∈ S := R.mem_closure.2 ⟨a, ha, a', ha', rfl⟩
    have qs : R.Anc q s := by
      rcases lt_or_ge (R.d q) (R.d s) with c | c
      · exact R.anc_chain (R.meet_left a a') sa c.le
      · have sq : R.Anc s q := R.anc_chain sa (R.meet_left a a') c
        have s_a' : R.Anc s a' := R.anc_trans sq (R.meet_right a a')
        rcases le_total (R.d s) (R.d s') with l | l
        · exact absurd (R.anc_chain s_a' sa' l) (incomp s s' hs ps hs' ps' ne)
        · exact absurd (R.anc_chain sa' s_a' l) (incomp s' s hs' ps' hs ps (Ne.symm ne))
    have tq : R.Anc t q := by
      have t1 : R.Anc t s := R.anc_trans (R.part_anc part ps) ⟨1, rfl⟩
      have t2 : R.Anc t s' := R.anc_trans (R.part_anc part ps') ⟨1, rfl⟩
      exact R.anc_meet (R.anc_trans t1 sa) (R.anc_trans t2 sa')
    have q_ne : q ≠ s := by
      intro e
      have s_a' : R.Anc s a' := e ▸ R.meet_right a a'
      rcases le_total (R.d s) (R.d s') with l | l
      · exact incomp s s' hs ps hs' ps' ne (R.anc_chain s_a' sa' l)
      · exact incomp s' s hs' ps' hs ps (Ne.symm ne) (R.anc_chain sa' s_a' l)
    have qp : R.Anc q (R.par s) := R.anc_par qs q_ne
    exact notS _ (R.part_between part ps qp (R.anc_d tq)) qS
  have two : E.card ≤ 2 := by
    have sub : E ⊆ insert t (S.filter fun s => R.par s ∈ Pt) := by
      intro u hu
      rw [hE, mem_filter] at hu
      rcases hu.2.2 with ⟨a, b⟩ | ⟨a, b⟩
      · refine mem_insert.2 (Or.inl ?_)
        obtain ⟨uC, ut⟩ := (memPt u).1 a
        rw [← ut, topfix u (Or.inr b)]
      · exact mem_insert_of_mem (mem_filter.2 ⟨a, b⟩)
    have le1 : (S.filter fun s => R.par s ∈ Pt).card ≤ 1 := by
      refine card_le_one.2 fun x hx y hy => ?_
      rw [mem_filter] at hx hy
      exact down x hx.1 hx.2 y hy.1 hy.2
    have := card_le_card sub
    have := card_insert_le t (S.filter fun s => R.par s ∈ Pt)
    omega
  exact ⟨part, size, one, two⟩

end Rooted

end SmallPower
