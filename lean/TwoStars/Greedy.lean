import TwoStars.Pick

/-!
# Section 7: enough candidates, and the finish goes through
-/

open Finset

namespace TwoStars

/-! ## The candidates -/

/-- the sign of `b = y0 ± t`: towards the middle -/
def sg (M y0 : ℤ) : ℤ := if 2 * y0 ≤ M then 1 else -1
def bq (M y0 t : ℤ) : ℤ := y0 + sg M y0 * t
def aq (M d0 t : ℤ) : ℤ := (M - d0 + t) / 2
def y1q (M d0 t : ℤ) : ℤ := (M + d0 + t) / 2

/-- the values `t` of the tests -/
def Tset (M N d0 : ℤ) : Finset ℤ := (Ico 1 (min (M - d0) N)).filter fun t => 2 ∣ (t - d0)

variable (M N : ℤ) (Z C : Finset ℤ)

def candEven (y0 d0 : ℤ) : Finset ℤ := (Tset M N d0).filter fun t =>
  t ∈ Z ∧ y1q M d0 t ∈ Z ∧ bq M y0 t / 2 ∈ Z ∧ aq M d0 t ∈ C ∧ bq M y0 t ∈ C

def candFirst (y0 d0 : ℤ) : Finset ℤ := (Tset M N d0).filter fun t =>
  t ∈ Z ∧ y1q M d0 t ∈ Z ∧ aq M d0 t ∈ C ∧ bq M y0 t ∈ C

def candSecond (y0 d0 b : ℤ) : Finset ℤ := (Tset M N d0).filter fun t =>
  t ∈ Z ∧ y1q M d0 t ∈ Z ∧ (b + bq M y0 t) / 2 ∈ Z ∧ |bq M y0 t - b| / 2 ∈ Z ∧
    aq M d0 t ∈ C ∧ bq M y0 t ∈ C

/-- the number at the other leaf of a cherry -/
def mate (M a y : ℤ) : ℤ := if M ≤ 2 * a then a - y else M + a - y

def candCherry (a : ℤ) : Finset ℤ := Z.filter fun y => mate M a y ∈ Z ∧ y ≠ mate M a y

/-- what the tests give: more candidates than can be spoiled -/
structure Ready (Y0 D0 : Finset ℤ) (α β : ℕ) : Prop where
  Meven : 2 ∣ M
  NM : 2 * N ≤ M
  zone : Zone M Z
  Yr : ∀ y ∈ Y0, 0 < y ∧ y < M
  Dr : ∀ d ∈ D0, 0 < d ∧ d < M
  Cr : ∀ c ∈ C, 0 < c ∧ c < M
  card : Y0.card = D0.card
  notone : Y0.card ≠ 1
  count : α + β + 2 * C.card = Y0.card + Z.card
  αbig : 2 * C.card ≤ α
  βbig : 2 * C.card ≤ β
  αeven : Even α
  parity : 2 ∣ (∑ y ∈ Y0, y) + ∑ d ∈ D0, d
  even : ∀ y0 ∈ Y0, ∀ d0 ∈ D0, y0 + d0 ≠ M → 2 ∣ (y0 + d0) →
    200 * (D0.filter (d0 ≤ ·)).card + 100 < (candEven M N Z C y0 d0).card
  first : ∀ y0 ∈ Y0, ∀ d0 ∈ D0, y0 + d0 ≠ M → ¬ 2 ∣ (y0 + d0) →
    200 * (D0.filter (d0 ≤ ·)).card + 100 < (candFirst M N Z C y0 d0).card
  second : ∀ y0 ∈ Y0, ∀ d0 ∈ D0, y0 + d0 ≠ M → ¬ 2 ∣ (y0 + d0) → ∀ b ∈ C, ¬ 2 ∣ b → b ∉ badB M y0 d0 →
    200 * (D0.filter (d0 ≤ ·)).card + 100 < (candSecond M N Z C y0 d0 b).card
  cherry : ∀ a ∈ C, 100 * C.card + 100 < (candCherry M Z a).card

variable {M N Z C}

/-! ## Facts about one `t` -/

theorem sg_cases (M y0 : ℤ) : sg M y0 = 1 ∨ sg M y0 = -1 := by
  unfold sg; split <;> simp

theorem facts {y0 d0 t : ℤ} (Me : 2 ∣ M) (NM : 2 * N ≤ M) (y00 : 0 < y0) (y0M : y0 < M) (d00 : 0 < d0)
    (ht : t ∈ Tset M N d0) :
    Core M y0 d0 t (aq M d0 t) (y1q M d0 t) (bq M y0 t) ∧ 0 < bq M y0 t ∧ bq M y0 t < M ∧
      (2 ∣ bq M y0 t ↔ 2 ∣ (y0 + d0)) := by
  unfold Tset at ht
  rw [mem_filter, mem_Ico, lt_min_iff] at ht
  obtain ⟨⟨t1, tM, tN⟩, par⟩ := ht
  have b : bq M y0 t = y0 + t ∧ 2 * y0 ≤ M ∨ bq M y0 t = y0 - t ∧ M < 2 * y0 := by
    unfold bq sg
    split
    · next h => exact Or.inl ⟨by ring, h⟩
    · next h => exact Or.inr ⟨by ring, by omega⟩
  refine ⟨⟨?_, ?_, t1, tM, d00, ?_⟩, ?_, ?_, ?_⟩
  · unfold aq; omega
  · unfold y1q; omega
  · rcases b with ⟨e, _⟩ | ⟨e, _⟩
    · exact Or.inl e
    · exact Or.inr e
  · omega
  · omega
  · omega

theorem half_abs_pos (b b' : ℤ) (h : b ≠ b') (h1 : ¬ 2 ∣ b) (h2 : ¬ 2 ∣ b') : 0 < |b' - b| / 2 := by
  have : 2 ≤ |b' - b| := by
    have : b' - b ≠ 0 := by omega
    have := abs_pos.2 this
    rcases abs_cases (b' - b) with ⟨e, _⟩ | ⟨e, _⟩ <;> omega
  omega

/-! ## The state of the repairs -/

/-- the odd repair that has chosen its `t` and waits for its partner -/
structure Wait (M N : ℤ) (Z C : Finset ℤ) (P : Finset ℤ) (H : Multiset (ℤ × Bool)) (Cu : Finset ℤ)
    (rest : List (ℤ × ℤ)) (p : ℤ × ℤ × ℤ) : Prop where
  t : p.2.2 ∈ Tset M N p.2.1
  y : 0 < p.1 ∧ p.1 < M
  d : 0 < p.2.1
  tZ : p.2.2 ∈ Z
  y1Z : y1q M p.2.1 p.2.2 ∈ Z
  aC : aq M p.2.1 p.2.2 ∈ C
  bC : bq M p.1 p.2.2 ∈ C
  podd : ¬ 2 ∣ (p.1 + p.2.1)
  dist : ([p.2.2, y1q M p.2.1 p.2.2, aq M p.2.1 p.2.2, bq M p.1 p.2.2].map (canon M)).Nodup
  inP : ∀ x ∈ [p.2.2, y1q M p.2.1 p.2.2, aq M p.2.1 p.2.2, bq M p.1 p.2.2], canon M x ∈ P
  freshH : ∀ h ∈ H, canon M h.1 ≠ canon M p.2.2 ∧ canon M h.1 ≠ canon M (y1q M p.2.1 p.2.2)
  freshC : aq M p.2.1 p.2.2 ∉ Cu ∧ bq M p.1 p.2.2 ∉ Cu
  partner : ∀ q, rest.find? (fun q => decide (¬ 2 ∣ (q.1 + q.2))) = some q → bq M p.1 p.2.2 ∉ badB M q.1 q.2

/-- what has been built -/
structure Built (M : ℤ) (Z C : Finset ℤ) (E : Multiset (ℤ × ℤ)) (Y D : Multiset ℤ) (H : Multiset (ℤ × Bool))
    (Cu P : Finset ℤ) : Prop where
  mv : Move M E Y D H
  par : E.map Prod.fst = Cu.val + Cu.val
  CuC : Cu ⊆ C
  HZ : ∀ h ∈ H, h.1 ∈ Z
  nd : (H.map fun h => canon M h.1).Nodup
  HP : ∀ h ∈ H, canon M h.1 ∈ P
  CP : ∀ c ∈ Cu, canon M c ∈ P
  even : Even (H.countP fun h => h.2 = true)

/-- adding one step whose half pairs and cherries are new -/
theorem Built.add {E E' Y Y' D D' H H' Cu P Cn P'} (B : Built M Z C E Y D H Cu P)
    (mv : Move M E' Y' D' H') (par : E'.map Prod.fst = Cn.val + Cn.val) (CnC : Cn ⊆ C)
    (disj : Disjoint Cu Cn) (HZ : ∀ h ∈ H', h.1 ∈ Z) (nd : (H'.map fun h => canon M h.1).Nodup)
    (new : ∀ h ∈ H, ∀ h' ∈ H', canon M h.1 ≠ canon M h'.1) (HP : ∀ h ∈ H', canon M h.1 ∈ P')
    (CP : ∀ c ∈ Cn, canon M c ∈ P') (PP : P ⊆ P') (even : Even (H'.countP fun h => h.2 = true)) :
    Built M Z C (E + E') (Y + Y') (D + D') (H + H') (Cu ∪ Cn) P' := by
  refine ⟨B.mv.add mv, ?_, union_subset B.CuC CnC, ?_, ?_, ?_, ?_, ?_⟩
  · have : (Cu ∪ Cn).val = Cu.val + Cn.val := by
      rw [← Finset.disjUnion_eq_union _ _ disj]; rfl
    rw [Multiset.map_add, B.par, par, this]; abel
  · intro h hh
    rcases Multiset.mem_add.1 hh with c | c
    · exact B.HZ h c
    · exact HZ h c
  · rw [Multiset.map_add, Multiset.nodup_add]
    refine ⟨B.nd, nd, Multiset.disjoint_left.2 fun {x} a b => ?_⟩
    obtain ⟨h, hh, rfl⟩ := Multiset.mem_map.1 a
    obtain ⟨h', hh', e⟩ := Multiset.mem_map.1 b
    exact new h hh h' hh' e.symm
  · intro h hh
    rcases Multiset.mem_add.1 hh with c | c
    · exact PP (B.HP h c)
    · exact HP h c
  · intro c hc
    rcases mem_union.1 hc with x | x
    · exact PP (B.CP c x)
    · exact CP c x
  · rw [Multiset.countP_add]; exact B.even.add even

/-! ## The repairs, in order -/

def oddp (q : ℤ × ℤ) : Bool := decide (¬ 2 ∣ (q.1 + q.2))

set_option maxHeartbeats 1000000 in
/-- an even repair -/
theorem step_even {Y0 D0 : Finset ℤ} {α β : ℕ} (R : Ready M N Z C Y0 D0 α β) {E : Multiset (ℤ × ℤ)} {Y D : Multiset ℤ}
    {H : Multiset (ℤ × Bool)} {Cu P : Finset ℤ} (B : Built M Z C E Y D H Cu P) {y0 d0 : ℤ} (y0Y : y0 ∈ Y0)
    (d0D : d0 ∈ D0) (ne : y0 + d0 ≠ M) {n : ℕ} (Pc : P.card ≤ 6 * n) (dl : n + 1 ≤ (D0.filter (d0 ≤ ·)).card)
    (ev : 2 ∣ (y0 + d0)) :
    ∃ E' H' Cu' P', Built M Z C E' (Y + {y0}) (D + {d0}) H' Cu' P' ∧ P'.card ≤ P.card + 5 ∧
      ∀ p rest, Wait M N Z C P H Cu rest p →
        ∀ rest', (∀ q, rest'.find? (fun q => decide (¬ 2 ∣ (q.1 + q.2))) = some q →
          bq M p.1 p.2.2 ∉ badB M q.1 q.2) → Wait M N Z C P' H' Cu' rest' p := by
  obtain ⟨y00, y0M⟩ := R.Yr _ y0Y
  obtain ⟨d00, d0M⟩ := R.Dr _ d0D
  have sgc := sg_cases M y0
  have big := R.even y0 y0Y d0 d0D ne ev
  have ap := even_apart (M := M) (σ := sg M y0) sgc y00 y0M d00 d0M ne
  obtain ⟨t, tG, nc, ns, -⟩ := pick M (evenForms M y0 d0 (sg M y0)) P ∅ (candEven M N Z C y0 d0) (by
    have h1 := card_clashes M (evenForms M y0 d0 (sg M y0))
    have h2 := card_spoiled M (evenForms M y0 d0 (sg M y0)) P
    have len : (evenForms M y0 d0 (sg M y0)).length = 5 := rfl
    rw [len] at h1 h2
    rw [card_empty]
    omega)
  unfold candEven at tG
  rw [mem_filter] at tG
  obtain ⟨tT, tZ, y1Z, hZ, aC, bC⟩ := tG
  obtain ⟨core, b0, bM, bp⟩ := facts R.Meven R.NM y00 y0M d00 tT
  have be : 2 ∣ bq M y0 t := bp.2 ev
  set h := bq M y0 t / 2 with hh
  have bh : bq M y0 t = 2 * h := by omega
  have e1 : 2 * t = 0 + 2 * t := by ring
  have e2 : 2 * y1q M d0 t = M + d0 + 1 * t := by have := core.y12; omega
  have e3 : 2 * aq M d0 t = M - d0 + 1 * t := by have := core.a2; omega
  have e4 : 2 * bq M y0 t = 2 * y0 + 2 * sg M y0 * t := by unfold bq; ring
  have e5 : 2 * h = y0 + sg M y0 * t := by rw [← bh]; rfl
  have nd : ([t, y1q M d0 t, aq M d0 t, bq M y0 t, h].map (canon M)).Nodup :=
    nodup_of_not_clash ap (.cons e1 (.cons e2 (.cons e3 (.cons e4 (.cons e5 .nil))))) nc
  have s0 : sg M y0 ≠ 0 := by omega
  have s1 : 2 * sg M y0 ≠ 0 := by omega
  have f1 : canon M t ∉ P := not_spoiled ns (q := (0, 2)) (by simp [evenForms]) (by norm_num) e1
  have f2 : canon M (y1q M d0 t) ∉ P :=
    not_spoiled ns (q := (M + d0, 1)) (by simp [evenForms]) (by norm_num) e2
  have f3 : canon M (aq M d0 t) ∉ P :=
    not_spoiled ns (q := (M - d0, 1)) (by simp [evenForms]) (by norm_num) e3
  have f4 : canon M (bq M y0 t) ∉ P :=
    not_spoiled ns (q := (2 * y0, 2 * sg M y0)) (by simp [evenForms]) s1 e4
  have f5 : canon M h ∉ P := not_spoiled ns (q := (y0, sg M y0)) (by simp [evenForms]) s0 e5
  simp only [List.map_cons, List.map_nil, List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false,
    not_or, not_false_eq_true, List.nodup_nil, and_true] at nd
  obtain ⟨⟨n12, n13, n14, n15⟩, ⟨n23, n24, n25⟩, ⟨n34, n35⟩, n45⟩ := nd
  have ab : aq M d0 t ≠ bq M y0 t := fun c => n34 (by rw [c])
  set P' := P ∪ {canon M t, canon M (y1q M d0 t), canon M (aq M d0 t), canon M (bq M y0 t), canon M h}
    with hP'
  have B' := B.add (Cn := {aq M d0 t, bq M y0 t}) (P' := P')
    (repair_even core bh (by omega)) (by
      have : ({aq M d0 t, bq M y0 t} : Finset ℤ).val = {aq M d0 t, bq M y0 t} := by
        rw [Finset.insert_val_of_notMem (by simpa using ab)]; rfl
      rw [this]
      simp only [Multiset.insert_eq_cons, Multiset.map_cons, Multiset.map_singleton,
        ← Multiset.singleton_add]
      abel)
    (by
      intro x hx
      rcases mem_insert.1 hx with rfl | hx
      · exact aC
      · rw [mem_singleton] at hx; subst hx; exact bC)
    (disjoint_left.2 fun x xu xn => by
      rcases mem_insert.1 xn with rfl | xn
      · exact f3 (B.CP _ xu)
      · rw [mem_singleton] at xn; subst xn; exact f4 (B.CP _ xu))
    (by
      intro x hx
      simp only [Multiset.insert_eq_cons, Multiset.mem_cons, Multiset.mem_singleton] at hx
      rcases hx with rfl | rfl | rfl
      exacts [y1Z, tZ, hZ])
    (by
      simp only [Multiset.insert_eq_cons, Multiset.map_cons, Multiset.map_singleton, Multiset.nodup_cons,
        Multiset.mem_cons, Multiset.mem_singleton, Multiset.nodup_singleton, and_true, not_or]
      exact ⟨⟨Ne.symm n12, n25⟩, n15⟩)
    (by
      intro x hx y hy
      have := B.HP x hx
      simp only [Multiset.insert_eq_cons, Multiset.mem_cons, Multiset.mem_singleton] at hy
      rcases hy with rfl | rfl | rfl
      · exact fun c => f2 (c ▸ this)
      · exact fun c => f1 (c ▸ this)
      · exact fun c => f5 (c ▸ this))
    (by
      intro x hx
      simp only [Multiset.insert_eq_cons, Multiset.mem_cons, Multiset.mem_singleton] at hx
      rw [hP', mem_union]
      refine Or.inr ?_
      rcases hx with rfl | rfl | rfl <;> simp)
    (by
      intro x hx
      rw [hP', mem_union]
      refine Or.inr ?_
      rcases mem_insert.1 hx with rfl | hx
      · simp
      · rw [mem_singleton] at hx; subst hx; simp)
    (by rw [hP']; exact subset_union_left) (by
      simp [Multiset.insert_eq_cons, ← Multiset.cons_zero, Multiset.countP_cons])
  refine ⟨_, _, _, P', B', ?_, ?_⟩
  · rw [hP']
    exact (card_union_le _ _).trans (Nat.add_le_add_left card_le_five _)
  · intro p rest W rest' part
    have inP := W.inP
    refine ⟨W.t, W.y, W.d, W.tZ, W.y1Z, W.aC, W.bC, W.podd, W.dist,
      fun x hx => by rw [hP']; exact subset_union_left (inP x hx), ?_, ?_, ?_⟩
    · intro x hx
      rcases Multiset.mem_add.1 hx with c | c
      · exact W.freshH x c
      have a1 := inP p.2.2 (by simp)
      have a2 := inP (y1q M p.2.1 p.2.2) (by simp)
      simp only [Multiset.insert_eq_cons, Multiset.mem_cons, Multiset.mem_singleton] at c
      rcases c with rfl | rfl | rfl
      · exact ⟨fun c => f2 (c ▸ a1), fun c => f2 (c ▸ a2)⟩
      · exact ⟨fun c => f1 (c ▸ a1), fun c => f1 (c ▸ a2)⟩
      · exact ⟨fun c => f5 (c ▸ a1), fun c => f5 (c ▸ a2)⟩
    · have a3 := inP (aq M p.2.1 p.2.2) (by simp)
      have a4 := inP (bq M p.1 p.2.2) (by simp)
      have no : ∀ x, canon M x ∈ P → x ∉ Cu → x ∉ Cu ∪ {aq M d0 t, bq M y0 t} := by
        intro x xP xu c
        rcases mem_union.1 c with c | c
        · exact xu c
        rcases mem_insert.1 c with c | c
        · exact f3 (c ▸ xP)
        · rw [mem_singleton] at c; exact f4 (c ▸ xP)
      exact ⟨no _ a3 W.freshC.1, no _ a4 W.freshC.2⟩
    · exact part

set_option maxHeartbeats 1000000 in
/-- the first of an odd pair chooses -/
theorem step_first {Y0 D0 : Finset ℤ} {α β : ℕ} (R : Ready M N Z C Y0 D0 α β) {E : Multiset (ℤ × ℤ)} {Y D : Multiset ℤ}
    {H : Multiset (ℤ × Bool)} {Cu P : Finset ℤ} (B : Built M Z C E Y D H Cu P) {y0 d0 : ℤ} (y0Y : y0 ∈ Y0)
    (d0D : d0 ∈ D0) (ne : y0 + d0 ≠ M) {n : ℕ} (Pc : P.card ≤ 6 * n) (dl : n + 1 ≤ (D0.filter (d0 ≤ ·)).card)
    (ev : ¬ 2 ∣ (y0 + d0)) (q' : ℤ × ℤ) (rest : List (ℤ × ℤ))
    (hq' : rest.find? (fun q => decide (¬ 2 ∣ (q.1 + q.2))) = some q') :
    ∃ t P', Built M Z C E Y D H Cu P' ∧ P'.card ≤ P.card + 4 ∧ Wait M N Z C P' H Cu rest (y0, d0, t) := by
  obtain ⟨y00, y0M⟩ := R.Yr _ y0Y
  obtain ⟨d00, d0M⟩ := R.Dr _ d0D
  have sgc := sg_cases M y0
  have big := R.first y0 y0Y d0 d0D ne ev
  have ap4 : [(0, 2), (M + d0, 1), (M - d0, 1), (2 * y0, 2 * sg M y0)].Pairwise (Apart M) :=
    (even_apart (M := M) (σ := sg M y0) sgc y00 y0M d00 d0M ne).sublist
      (List.sublist_append_left _ [(y0, sg M y0)])
  set l4 : List (ℤ × ℤ) := [(0, 2), (M + d0, 1), (M - d0, 1), (2 * y0, 2 * sg M y0)] with hl4
  set A := (candFirst M N Z C y0 d0).filter fun t => bq M y0 t ∈ badB M q'.1 q'.2 with hA
  have Ac : A.card ≤ 8 := by
    refine le_trans (card_le_card_of_injOn (bq M y0) (fun t ht => (mem_filter.1 ht).2) ?_)
      (card_badB M q'.1 q'.2)
    intro s _ s' _ e
    unfold bq at e
    rcases sgc with c | c <;> rw [c] at e <;> omega
  obtain ⟨t, tG, nc, ns, na⟩ := pick M l4 P A (candFirst M N Z C y0 d0) (by
    have h1 := card_clashes M l4
    have h2 := card_spoiled M l4 P
    have len : l4.length = 4 := rfl
    rw [len] at h1 h2
    omega)
  have nb : bq M y0 t ∉ badB M q'.1 q'.2 := fun c => na (mem_filter.2 ⟨tG, c⟩)
  unfold candFirst at tG
  rw [mem_filter] at tG
  obtain ⟨tT, tZ, y1Z, aC, bC⟩ := tG
  obtain ⟨core, b0, bM, bp⟩ := facts R.Meven R.NM y00 y0M d00 tT
  have e1 : 2 * t = 0 + 2 * t := by ring
  have e2 : 2 * y1q M d0 t = M + d0 + 1 * t := by have := core.y12; omega
  have e3 : 2 * aq M d0 t = M - d0 + 1 * t := by have := core.a2; omega
  have e4 : 2 * bq M y0 t = 2 * y0 + 2 * sg M y0 * t := by unfold bq; ring
  have nd : ([t, y1q M d0 t, aq M d0 t, bq M y0 t].map (canon M)).Nodup :=
    nodup_of_not_clash ap4 (.cons e1 (.cons e2 (.cons e3 (.cons e4 .nil)))) nc
  have s1 : 2 * sg M y0 ≠ 0 := by omega
  have f1 : canon M t ∉ P := not_spoiled ns (q := (0, 2)) (by simp [hl4]) (by norm_num) e1
  have f2 : canon M (y1q M d0 t) ∉ P := not_spoiled ns (q := (M + d0, 1)) (by simp [hl4]) (by norm_num) e2
  have f3 : canon M (aq M d0 t) ∉ P := not_spoiled ns (q := (M - d0, 1)) (by simp [hl4]) (by norm_num) e3
  have f4 : canon M (bq M y0 t) ∉ P := not_spoiled ns (q := (2 * y0, 2 * sg M y0)) (by simp [hl4]) s1 e4
  set P' := P ∪ {canon M t, canon M (y1q M d0 t), canon M (aq M d0 t), canon M (bq M y0 t)} with hP'
  have B' : Built M Z C E Y D H Cu P' :=
    ⟨B.mv, B.par, B.CuC, B.HZ, B.nd, fun h hh => by rw [hP']; exact subset_union_left (B.HP h hh),
      fun c hc => by rw [hP']; exact subset_union_left (B.CP c hc), B.even⟩
  refine ⟨t, P', B', ?_, ?_⟩
  · rw [hP']
    exact (card_union_le _ _).trans (Nat.add_le_add_left card_le_four _)
  · refine ⟨tT, ⟨y00, y0M⟩, d00, tZ, y1Z, aC, bC, ev, nd, ?_, ?_, ⟨fun c => f3 (B.CP _ c),
      fun c => f4 (B.CP _ c)⟩, ?_⟩
    · intro x hx
      rw [hP', mem_union]
      refine Or.inr ?_
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hx
      rcases hx with rfl | rfl | rfl | rfl <;> simp
    · exact fun h hh => ⟨fun c => f1 (c ▸ B.HP h hh), fun c => f2 (c ▸ B.HP h hh)⟩
    · intro q'' hq''
      rw [hq'] at hq''
      rw [← Option.some.inj hq'']
      exact nb

set_option maxHeartbeats 1000000 in
/-- the second of an odd pair chooses, and the two repairs are carried out -/
theorem step_second {Y0 D0 : Finset ℤ} {α β : ℕ} (R : Ready M N Z C Y0 D0 α β) {E : Multiset (ℤ × ℤ)} {Y D : Multiset ℤ}
    {H : Multiset (ℤ × Bool)} {Cu P : Finset ℤ} (B : Built M Z C E Y D H Cu P) {y0 d0 : ℤ} (y0Y : y0 ∈ Y0)
    (d0D : d0 ∈ D0) (ne : y0 + d0 ≠ M) {n : ℕ} (Pc : P.card ≤ 6 * n) (dl : n + 1 ≤ (D0.filter (d0 ≤ ·)).card)
    (ev : ¬ 2 ∣ (y0 + d0)) {rest : List (ℤ × ℤ)} {p : ℤ × ℤ × ℤ} (W : Wait M N Z C P H Cu rest p)
    (nb : bq M p.1 p.2.2 ∉ badB M y0 d0) :
    ∃ E' H' Cu' P', Built M Z C E' (Y + {p.1} + {y0}) (D + {p.2.1} + {d0}) H' Cu' P' ∧ P'.card ≤ P.card + 6 := by
  obtain ⟨y00, y0M⟩ := R.Yr _ y0Y
  obtain ⟨d00, d0M⟩ := R.Dr _ d0D
  have sgc := sg_cases M y0
  obtain ⟨p1, p2, s⟩ := p
  have nb0 : bq M p1 s ∉ badB M y0 d0 := nb
  obtain ⟨core, b0, bM, bp⟩ := facts R.Meven R.NM W.y.1 W.y.2 W.d W.t
  set b := bq M p1 s with hb
  have bodd : ¬ 2 ∣ b := fun c => W.podd (bp.1 c)
  have big := R.second y0 y0Y d0 d0D ne ev b W.bC bodd nb0
  set l1 := oddForms M y0 d0 (sg M y0) b 1 with hl1
  set l2 := oddForms M y0 d0 (sg M y0) b (-1) with hl2
  have ap1 : l1.Pairwise (Apart M) := odd_apart sgc (Or.inl rfl) b0 bM y00 y0M d00 d0M nb0
  have ap2 : l2.Pairwise (Apart M) := odd_apart sgc (Or.inr rfl) b0 bM y00 y0M d00 d0M nb0
  set A := clashes M l2 ∪ spoiled M l2 P with hA
  have Ac : A.card ≤ 36 + 12 * P.card := by
    have h1 := card_clashes M l2
    have h2 := card_spoiled M l2 P
    have len : l2.length = 6 := rfl
    rw [len] at h1 h2
    refine (card_union_le _ _).trans (by omega)
  obtain ⟨t, tG, nc, ns, na⟩ := pick M l1 P A (candSecond M N Z C y0 d0 b) (by
    have h1 := card_clashes M l1
    have h2 := card_spoiled M l1 P
    have len : l1.length = 6 := rfl
    rw [len] at h1 h2
    omega)
  rw [hA, mem_union, not_or] at na
  unfold candSecond at tG
  rw [mem_filter] at tG
  obtain ⟨tT, tZ, y1Z, h3Z, h4Z, aC, bC⟩ := tG
  obtain ⟨core', b0', bM', bp'⟩ := facts R.Meven R.NM y00 y0M d00 tT
  set b' := bq M y0 t with hb'
  have bodd' : ¬ 2 ∣ b' := fun c => ev (bp'.1 c)
  set y3 := (b + b') / 2 with hy3
  set y4 := |b' - b| / 2 with hy4
  have h3 : 2 * y3 = b + b' := by omega
  have h4 : 2 * y4 = b' - b ∨ 2 * y4 = b - b' := by
    rcases abs_cases (b' - b) with ⟨e, _⟩ | ⟨e, _⟩
    · left; omega
    · right; omega
  have e1 : 2 * t = 0 + 2 * t := by ring
  have e2 : 2 * y1q M d0 t = M + d0 + 1 * t := by have := core'.y12; omega
  have e3 : 2 * aq M d0 t = M - d0 + 1 * t := by have := core'.a2; omega
  have e4 : 2 * b' = 2 * y0 + 2 * sg M y0 * t := by rw [hb']; unfold bq; ring
  have e5 : 2 * y3 = b + y0 + sg M y0 * t := by rw [h3, hb']; unfold bq; ring
  -- the side of `b` on which `b'` lies
  have side : ∃ τ, (τ = 1 ∨ τ = -1) ∧ 2 * y4 = τ * (b' - b) := by
    rcases h4 with h | h
    · exact ⟨1, Or.inl rfl, by rw [h]; ring⟩
    · exact ⟨-1, Or.inr rfl, by rw [h]; ring⟩
  obtain ⟨τ, hτ, hy4'⟩ := side
  have e6 : 2 * y4 = τ * (y0 - b) + τ * sg M y0 * t := by rw [hy4', hb']; unfold bq; ring
  have picked : (oddForms M y0 d0 (sg M y0) b τ).Pairwise (Apart M)
      ∧ t ∉ clashes M (oddForms M y0 d0 (sg M y0) b τ)
      ∧ t ∉ spoiled M (oddForms M y0 d0 (sg M y0) b τ) P := by
    rcases hτ with rfl | rfl
    · exact ⟨ap1, nc, ns⟩
    · exact ⟨ap2, na.1, na.2⟩
  obtain ⟨ap, ncτ, nsτ⟩ := picked
  have nd : ([t, y1q M d0 t, aq M d0 t, b', y3, y4].map (canon M)).Nodup :=
    nodup_of_not_clash ap (.cons e1 (.cons e2 (.cons e3 (.cons e4 (.cons e5 (.cons e6 .nil))))))  ncτ
  have τ0 : τ * sg M y0 ≠ 0 := by
    rcases hτ with rfl | rfl <;> rcases sgc with c | c <;> rw [c] <;> norm_num
  have s0 : sg M y0 ≠ 0 := by omega
  have s1 : 2 * sg M y0 ≠ 0 := by omega
  have m : ∀ q, q ∈ [((0:ℤ), (2:ℤ)), (M + d0, 1), (M - d0, 1), (2 * y0, 2 * sg M y0), (b + y0, sg M y0),
      (τ * (y0 - b), τ * sg M y0)] → q ∈ oddForms M y0 d0 (sg M y0) b τ := fun _ h => h
  have f1 : canon M t ∉ P := not_spoiled nsτ (m _ (by simp : ((0:ℤ),(2:ℤ)) ∈ _)) (by norm_num) e1
  have f2 : canon M (y1q M d0 t) ∉ P :=
    not_spoiled nsτ (q := (M + d0, 1)) (m _ (by simp)) (by norm_num) e2
  have f3 : canon M (aq M d0 t) ∉ P :=
    not_spoiled nsτ (q := (M - d0, 1)) (m _ (by simp)) (by norm_num) e3
  have f4 : canon M b' ∉ P := not_spoiled nsτ (q := (2 * y0, 2 * sg M y0)) (m _ (by simp)) s1 e4
  have f5 : canon M y3 ∉ P := not_spoiled nsτ (q := (b + y0, sg M y0)) (m _ (by simp)) s0 e5
  have f6 : canon M y4 ∉ P := not_spoiled nsτ (q := (τ * (y0 - b), τ * sg M y0)) (m _ (by simp)) τ0 e6
  simp only [List.map_cons, List.map_nil, List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false,
    not_or, not_false_eq_true, List.nodup_nil, and_true] at nd
  obtain ⟨⟨n12, n13, n14, n15, n16⟩, ⟨n23, n24, n25, n26⟩, ⟨n34, n35, n36⟩, ⟨n45, n46⟩, n56⟩ := nd
  have wd := W.dist
  have wbC := W.bC
  have wC := W.freshC
  rw [← hb] at wd wbC wC
  have wb' := W.inP (bq M p1 s) (by simp)
  rw [← hb] at wb'
  clear_value b b' y3 y4
  simp only [List.map_cons, List.map_nil, List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false,
    not_or, not_false_eq_true, List.nodup_nil, and_true] at wd
  obtain ⟨⟨w12, w13, w14⟩, ⟨w23, w24⟩, w34⟩ := wd
  have wt := W.inP s (by simp)
  have wy := W.inP (y1q M p2 s) (by simp)
  have wa := W.inP (aq M p2 s) (by simp)
  have wb : canon M b ∈ P := wb'
  have y40 : 0 < y4 := by
    rw [hy4]
    exact half_abs_pos b b' (fun c => f4 (by rw [← c]; exact wb)) bodd bodd'
  have mv := repair_odd (M := M) core core' h3 h4 y40 b0.le b0'.le
  set Cn : Finset ℤ := {aq M p2 s, b, aq M d0 t, b'} with hCn
  have cd : [aq M p2 s, b, aq M d0 t, b'].Nodup := by
    have c1 : aq M p2 s ≠ b := fun c => w34 (by rw [c])
    have c2 : aq M d0 t ≠ b' := fun c => n34 (by rw [c])
    have c3 : aq M p2 s ≠ aq M d0 t := fun c => f3 (by first | (rw [c]; exact wa) | (rw [← c]; exact wa))
    have c4 : aq M p2 s ≠ b' := fun c => f4 (by first | (rw [c]; exact wa) | (rw [← c]; exact wa))
    have c5 : b ≠ aq M d0 t := fun c => f3 (by first | (rw [c]; exact wb) | (rw [← c]; exact wb))
    have c6 : b ≠ b' := fun c => f4 (by first | (rw [c]; exact wb) | (rw [← c]; exact wb))
    simp [c1, c2, c3, c4, c5, c6]
  have Cnv : Cn.val = {aq M p2 s, b, aq M d0 t, b'} := by
    have : Cn = [aq M p2 s, b, aq M d0 t, b'].toFinset := by rw [hCn]; simp
    rw [this, List.toFinset_val, List.dedup_eq_self.2 cd]
    rfl
  set P' := P ∪ {canon M t, canon M (y1q M d0 t), canon M (aq M d0 t), canon M b', canon M y3, canon M y4}
    with hP'
  have CnC : ∀ x ∈ Cn, x ∈ C := by
    intro x hx
    simp only [hCn, mem_insert, mem_singleton] at hx
    rcases hx with rfl | rfl | rfl | rfl
    exacts [W.aC, wbC, aC, bC]
  clear_value P' Cn
  have B' := B.add (Cn := Cn) (P' := P') mv (by
      rw [Cnv]
      simp only [Multiset.insert_eq_cons, Multiset.map_add, Multiset.map_cons, Multiset.map_singleton,
        ← Multiset.singleton_add]
      abel) CnC
    (disjoint_left.2 fun x xu xn => by
      simp only [hCn, mem_insert, mem_singleton] at xn
      rcases xn with rfl | rfl | rfl | rfl
      exacts [wC.1 xu, wC.2 xu, f3 (B.CP _ xu), f4 (B.CP _ xu)])
    (by
      intro x hx
      simp only [Multiset.insert_eq_cons, Multiset.mem_cons, Multiset.mem_singleton] at hx
      rcases hx with rfl | rfl | rfl | rfl | rfl | rfl
      exacts [W.y1Z, W.tZ, y1Z, tZ, h3Z, h4Z])
    (by
      simp only [Multiset.insert_eq_cons, Multiset.map_cons, Multiset.map_singleton, Multiset.nodup_cons,
        Multiset.mem_cons, Multiset.mem_singleton, Multiset.nodup_singleton, and_true, not_or]
      exact ⟨⟨Ne.symm w12, fun c => f2 (by first | (rw [c]; exact wy) | (rw [← c]; exact wy)), fun c => f1 (by first | (rw [c]; exact wy) | (rw [← c]; exact wy)), fun c => f5 (by first | (rw [c]; exact wy) | (rw [← c]; exact wy)),
          fun c => f6 (by first | (rw [c]; exact wy) | (rw [← c]; exact wy))⟩,
        ⟨fun c => f2 (by first | (rw [c]; exact wt) | (rw [← c]; exact wt)), fun c => f1 (by first | (rw [c]; exact wt) | (rw [← c]; exact wt)), fun c => f5 (by first | (rw [c]; exact wt) | (rw [← c]; exact wt)), fun c => f6 (by first | (rw [c]; exact wt) | (rw [← c]; exact wt))⟩,
        ⟨Ne.symm n12, n25, n26⟩, ⟨n15, n16⟩, n56⟩)
    (by
      intro x hx y hy
      have old := B.HP x hx
      have fr := W.freshH x hx
      simp only [Multiset.insert_eq_cons, Multiset.mem_cons, Multiset.mem_singleton] at hy
      rcases hy with rfl | rfl | rfl | rfl | rfl | rfl
      exacts [fr.2, fr.1, fun c => f2 (by first | (rw [c]; exact old) | (rw [← c]; exact old)), fun c => f1 (by first | (rw [c]; exact old) | (rw [← c]; exact old)), fun c => f5 (by first | (rw [c]; exact old) | (rw [← c]; exact old)),
        fun c => f6 (by first | (rw [c]; exact old) | (rw [← c]; exact old))])
    (by
      intro x hx
      simp only [Multiset.insert_eq_cons, Multiset.mem_cons, Multiset.mem_singleton] at hx
      rw [hP', mem_union]
      rcases hx with rfl | rfl | rfl | rfl | rfl | rfl
      exacts [Or.inl wy, Or.inl wt, Or.inr (by simp), Or.inr (by simp), Or.inr (by simp),
        Or.inr (by simp)])
    (by
      intro x hx
      simp only [hCn, mem_insert, mem_singleton] at hx
      rw [hP', mem_union]
      rcases hx with rfl | rfl | rfl | rfl
      exacts [Or.inl wa, Or.inl wb, Or.inr (by simp), Or.inr (by simp)])
    (by rw [hP']; exact subset_union_left) (by
      simp [Multiset.insert_eq_cons, ← Multiset.cons_zero, Multiset.countP_cons]
      try decide)
  have e1 : Y + ({p1, y0} : Multiset ℤ) = Y + {p1} + {y0} := by
    rw [Multiset.insert_eq_cons, ← Multiset.singleton_add, add_assoc]
  have e2 : D + ({p2, d0} : Multiset ℤ) = D + {p2} + {d0} := by
    rw [Multiset.insert_eq_cons, ← Multiset.singleton_add, add_assoc]
  rw [e1, e2] at B'
  refine ⟨_, _, _, P', B', ?_⟩
  rw [hP']
  exact (card_union_le _ _).trans (Nat.add_le_add_left card_le_six _)

theorem repairs {Y0 D0 : Finset ℤ} {α β : ℕ} (R : Ready M N Z C Y0 D0 α β) (l : List (ℤ × ℤ))
    (lY : ∀ q ∈ l, q.1 ∈ Y0) (lD : ∀ q ∈ l, q.2 ∈ D0) (lne : ∀ q ∈ l, q.1 + q.2 ≠ M)
    (sorted : l.Pairwise fun p q => q.2 < p.2) (par : Even (l.countP oddp)) :
    ∃ E H Cu P, Built M Z C E (l.map Prod.fst) (l.map Prod.snd) H Cu P := by
  have main : ∀ (rest done : List (ℤ × ℤ)), l = done ++ rest → ∀ (E : Multiset (ℤ × ℤ)) (Y D : Multiset ℤ)
      (H : Multiset (ℤ × Bool)) (Cu P : Finset ℤ) (w : Option (ℤ × ℤ × ℤ)),
      Built M Z C E Y D H Cu P → P.card ≤ 6 * done.length →
      (∀ p, w = some p → Wait M N Z C P H Cu rest p) →
      ((done.map Prod.fst : List ℤ) : Multiset ℤ) = Y + (w.map fun p => p.1).toList →
      ((done.map Prod.snd : List ℤ) : Multiset ℤ) = D + (w.map fun p => p.2.1).toList →
      (w.isSome ↔ ¬ Even (done.countP oddp)) →
      ∃ E H Cu P, Built M Z C E (l.map Prod.fst) (l.map Prod.snd) H Cu P := by
    intro rest
    induction rest with
    | nil =>
      intro done hl E Y D H Cu P w B _ _ hY hD hw
      rw [List.append_nil] at hl
      subst hl
      cases w with
      | none =>
        simp only [Option.map_none, Option.toList_none, Multiset.coe_nil, add_zero] at hY hD
        exact ⟨E, H, Cu, P, hY ▸ hD ▸ B⟩
      | some p => exact absurd par (hw.1 rfl)
    | cons q rest ih =>
      intro done hl E Y D H Cu P w B Pc hW hY hD hw
      have qm : q ∈ l := by rw [hl]; simp
      obtain ⟨y0, d0⟩ := q
      have y0Y : y0 ∈ Y0 := lY _ qm
      have d0D : d0 ∈ D0 := lD _ qm
      have ne : y0 + d0 ≠ M := lne _ qm
      obtain ⟨y00, y0M⟩ := R.Yr _ y0Y
      obtain ⟨d00, d0M⟩ := R.Dr _ d0D
      have hl' : l = (done ++ [(y0, d0)]) ++ rest := by rw [hl]; simp
      -- what was done before has longer lengths
      have dl : done.length + 1 ≤ (D0.filter (d0 ≤ ·)).card := by
        rw [hl, List.pairwise_append] at sorted
        obtain ⟨s1, _, s3⟩ := sorted
        have nd : (d0 :: done.map Prod.snd).Nodup := by
          refine List.nodup_cons.2 ⟨fun c => ?_, ?_⟩
          · obtain ⟨p, hp, e⟩ := List.mem_map.1 c
            have := s3 p hp (y0, d0) List.mem_cons_self
            simp only at this
            omega
          · exact List.pairwise_map.2 (s1.imp fun h => ne_of_gt h)
        have sub : (d0 :: done.map Prod.snd).toFinset ⊆ D0.filter (d0 ≤ ·) := by
          intro x hx
          rcases List.mem_cons.1 (List.mem_toFinset.1 hx) with rfl | hx
          · exact mem_filter.2 ⟨d0D, le_rfl⟩
          · obtain ⟨p, hp, rfl⟩ := List.mem_map.1 hx
            have := s3 p hp (y0, d0) List.mem_cons_self
            exact mem_filter.2 ⟨lD p (by rw [hl]; exact List.mem_append_left _ hp), this.le⟩
        have := card_le_card sub
        rw [List.toFinset_card_of_nodup nd, List.length_cons, List.length_map] at this
        exact this
      have cnt : (done.countP oddp) + (if oddp (y0, d0) then 1 else 0) = (done ++ [(y0, d0)]).countP oddp := by
        rw [List.countP_append, List.countP_singleton]
      have len : (done ++ [(y0, d0)]).length = done.length + 1 := by simp
      have sY : (((done ++ [(y0, d0)]).map Prod.fst : List ℤ) : Multiset ℤ)
          = ((done.map Prod.fst : List ℤ) : Multiset ℤ) + {y0} := by
        rw [List.map_append, ← Multiset.coe_add]; rfl
      have sD : (((done ++ [(y0, d0)]).map Prod.snd : List ℤ) : Multiset ℤ)
          = ((done.map Prod.snd : List ℤ) : Multiset ℤ) + {d0} := by
        rw [List.map_append, ← Multiset.coe_add]; rfl
      by_cases ev : 2 ∣ (y0 + d0)
      · have odd0 : oddp (y0, d0) = false := by unfold oddp; simpa using ev
        obtain ⟨E', H', Cu', P', B', Pc', fr⟩ := step_even R B y0Y d0D ne Pc dl ev
        refine ih (done ++ [(y0, d0)]) hl' E' _ _ H' Cu' P' w B' (by omega) ?_ ?_ ?_ ?_
        · intro p hp
          refine fr p _ (hW p hp) rest fun q hq => (hW p hp).partner q ?_
          rw [List.find?_cons_of_neg (by simpa using ev)]
          exact hq
        · rw [sY, hY]; abel
        · rw [sD, hD]; abel
        · rw [hw, ← cnt, odd0]; simp
      · have odd1 : oddp (y0, d0) = true := by unfold oddp; simpa using ev
        cases w with
        | none =>
          have evd : Even (done.countP oddp) := by
            by_contra c
            exact Bool.false_ne_true (hw.2 c)
          -- the partner
          have : ∃ q', rest.find? (fun q => decide (¬ 2 ∣ (q.1 + q.2))) = some q' := by
            rw [← Option.isSome_iff_exists, List.find?_isSome]
            by_contra c
            push_neg at c
            have z : rest.countP oddp = 0 := List.countP_eq_zero.2 fun a ha h => by
              unfold oddp at h
              exact (of_decide_eq_true h) (by simpa using c a ha)
            have : l.countP oddp = done.countP oddp + 1 := by
              rw [hl, List.countP_append, List.countP_cons, odd1, z]; simp
            rw [this, Nat.even_add_one] at par
            exact par evd
          obtain ⟨q', hq'⟩ := this
          obtain ⟨t, P', B', Pc', W⟩ := step_first R B y0Y d0D ne Pc dl ev q' rest hq'
          refine ih (done ++ [(y0, d0)]) hl' E _ _ H Cu P' (some (y0, d0, t)) B' (by omega) ?_ ?_ ?_ ?_
          · intro p hp
            rw [← Option.some.inj hp]
            exact W
          · rw [sY, hY]; simp
          · rw [sD, hD]; simp
          · rw [← cnt, odd1]
            simp [Nat.even_add_one, evd]
        | some p =>
          have W := hW p rfl
          have nb : bq M p.1 p.2.2 ∉ badB M y0 d0 := W.partner (y0, d0) (by
            rw [List.find?_cons_of_pos (by simpa using ev)])
          obtain ⟨E', H', Cu', P', B', Pc'⟩ := step_second R B y0Y d0D ne Pc dl ev W nb
          refine ih (done ++ [(y0, d0)]) hl' E' _ _ H' Cu' P' none B' (by omega) (fun p hp => by simp at hp) ?_ ?_ ?_
          · rw [sY, hY]
            simp only [Option.map_some, Option.toList_some, Option.map_none, Option.toList_none,
              Multiset.coe_singleton, Multiset.coe_nil, add_zero]
          · rw [sD, hD]
            simp only [Option.map_some, Option.toList_some, Option.map_none, Option.toList_none,
              Multiset.coe_singleton, Multiset.coe_nil, add_zero]
          · have : ¬ Even (done.countP oddp) := hw.1 rfl
            rw [← cnt, odd1]
            simp [Nat.even_add_one, this]
  exact main l [] rfl 0 0 0 0 ∅ ∅ none
    ⟨Move.zero, rfl, empty_subset _, by simp, by simp, by simp, by simp, by simp⟩ (by simp)
    (fun p hp => by simp at hp) (by simp) (by simp) (by simp)

end TwoStars
