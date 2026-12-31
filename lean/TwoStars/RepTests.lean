import TwoStars.Rep
import TwoStars.Greedy

/-!
# The three kinds of repair test of the page
-/

open Finset

namespace TwoStars

variable (B : Start)

/-- the data of a family of values: the numbers of each `t` and the linear forms they follow -/
structure Forms where
  Ts : Finset ℤ
  zs : ℤ → List ℤ
  a : ℤ → ℤ
  b : ℤ → ℤ
  FL : List (List (ℤ × ℤ))

namespace Forms

variable (D : Forms)

def all (t : ℤ) : List ℤ := D.zs t ++ [D.a t, D.b t]

def bad : Finset ℤ := D.FL.toFinset.biUnion (fun f => clashes B.M f)

def good : Finset ℤ := D.Ts.filter fun t => t ∉ D.bad B ∧ ∀ y ∈ D.all t, y ∈ B.Xn

def spec : RepSpec where
  J := (D.good B).image Int.toNat
  zs t := D.zs t
  a t := D.a t
  b t := D.b t

structure Ok : Prop where
  pos : ∀ t ∈ D.Ts, 0 ≤ t
  rng : ∀ t ∈ D.Ts, ∀ y ∈ D.all t, 0 ≤ y ∧ y < B.M
  len : ∀ t ∈ D.Ts, (D.zs t).length ≤ 4
  fl : D.FL.length ≤ 2
  six : ∀ f ∈ D.FL, f.length ≤ 6
  slope : ∀ f ∈ D.FL, ∀ p ∈ f, p.2 ≠ 0
  apart : ∀ f ∈ D.FL, f.Pairwise (Apart B.M)
  forms : ∀ t ∈ D.Ts, ∃ f ∈ D.FL, List.Forall₂ (fun x (p : ℤ × ℤ) => 2 * x = p.1 + p.2 * t) (D.all t) f

variable {B D}

/-- all the forms together -/
def P (D : Forms) : Finset (ℤ × ℤ) := D.FL.toFinset.biUnion List.toFinset

theorem card_P (O : D.Ok B) : D.P.card ≤ 12 := by
  unfold P
  refine card_biUnion_le.trans ?_
  refine (sum_le_card_nsmul _ _ 6 fun f hf => ?_).trans ?_
  · exact (List.toFinset_card_le _).trans (O.six f (List.mem_toFinset.1 hf))
  · rw [smul_eq_mul]
    have := (List.toFinset_card_le D.FL).trans O.fl
    omega

theorem forall2_mem {α β : Type} {R : α → β → Prop} {l : List α} {f : List β} (F : List.Forall₂ R l f) :
    ∀ y ∈ l, ∃ p ∈ f, R y p := by
  induction F with
  | nil => intro y h; cases h
  | cons hab _ ih =>
    intro y hy
    rcases List.mem_cons.1 hy with rfl | hy
    · exact ⟨_, List.mem_cons_self, hab⟩
    · obtain ⟨q, hq, e⟩ := ih y hy
      exact ⟨q, List.mem_cons_of_mem _ hq, e⟩

theorem form_of (O : D.Ok B) {t : ℤ} (ht : t ∈ D.Ts) {y : ℤ} (hy : y ∈ D.all t) :
    ∃ p ∈ D.P, p.2 ≠ 0 ∧ 2 * y = p.1 + p.2 * t := by
  obtain ⟨f, hf, F⟩ := O.forms t ht
  have : ∃ p ∈ f, 2 * y = p.1 + p.2 * t :=
    forall2_mem (R := fun x (p : ℤ × ℤ) => 2 * x = p.1 + p.2 * t) F y hy
  obtain ⟨p, hp, e⟩ := this
  exact ⟨p, mem_biUnion.2 ⟨f, List.mem_toFinset.2 hf, List.mem_toFinset.2 hp⟩, O.slope f hf p hp, e⟩

/-- the values of `t` at which some number lies in a given small set -/
theorem card_hit (O : D.Ok B) (V : Finset ℤ) :
    (D.Ts.filter fun t => ∃ y ∈ D.all t, y ∈ V).card ≤ 12 * V.card := by
  have sub : (D.Ts.filter fun t => ∃ y ∈ D.all t, y ∈ V)
      ⊆ (D.P ×ˢ V).image (fun q => (2 * q.2 - q.1.1) / q.1.2) := by
    intro t ht
    obtain ⟨a, y, hy, yV⟩ := mem_filter.1 ht
    obtain ⟨p, hp, s, e⟩ := form_of O a hy
    refine mem_image.2 ⟨(p, y), mem_product.2 ⟨hp, yV⟩, ?_⟩
    show (2 * y - p.1) / p.2 = t
    rw [show 2 * y - p.1 = p.2 * t by omega, Int.mul_ediv_cancel_left _ s]
  refine (card_le_card sub).trans (card_image_le.trans ?_)
  rw [card_product]
  exact Nat.mul_le_mul_right _ (card_P O)

theorem mem_J {n : ℕ} (h : n ∈ (D.spec B).J) (O : D.Ok B) : (n:ℤ) ∈ D.good B := by
  obtain ⟨t, ht, rfl⟩ := mem_image.1 h
  have t0 := O.pos t (mem_filter.1 ht).1
  rwa [Int.toNat_of_nonneg t0]

theorem spec_good (O : D.Ok B) : (D.spec B).Good B 24 := by
  have inj : ∀ t ∈ D.good B, ∀ y ∈ D.all t, y ∈ B.Xn := fun t ht => (mem_filter.1 ht).2.2
  refine
    { zX := fun n hn y hy => inj _ (mem_J hn O) y (List.mem_append_left _ hy)
      aX := fun n hn => inj _ (mem_J hn O) _ (List.mem_append_right _ List.mem_cons_self)
      bX := fun n hn => inj _ (mem_J hn O) _ (List.mem_append_right _ (List.mem_cons_of_mem _ List.mem_cons_self))
      nd := fun n hn => ?_
      len := fun n hn => O.len _ (mem_filter.1 (mem_J hn O)).1
      few := fun i => ?_ }
  · obtain ⟨tT, nb, _⟩ := mem_filter.1 (mem_J hn O)
    obtain ⟨f, hf, F⟩ := O.forms _ tT
    have : (n:ℤ) ∉ clashes B.M f := fun c => nb (mem_biUnion.2 ⟨f, List.mem_toFinset.2 hf, c⟩)
    exact nodup_of_not_clash (O.apart f hf) F this
  · set V : Finset ℤ := {(i:ℤ) + 1, B.M - ((i:ℤ) + 1)} with hV
    have sub : (((D.spec B).J.filter fun t => ∃ y ∈ (D.spec B).zs t ++ [(D.spec B).a t, (D.spec B).b t],
          (B.fold y - 1).toNat = i).image (fun n : ℕ => (n:ℤ)))
        ⊆ D.Ts.filter fun t => ∃ y ∈ D.all t, y ∈ V := by
      intro t ht
      obtain ⟨n, hn, rfl⟩ := mem_image.1 ht
      obtain ⟨hn, y, hy, e⟩ := mem_filter.1 hn
      have g := mem_J hn O
      refine mem_filter.2 ⟨(mem_filter.1 g).1, y, hy, ?_⟩
      have yX := inj _ g y hy
      have r := (mem_filter.1 yX).1
      unfold X at r
      have r' := mem_Ioo.1 r
      unfold Start.fold at e
      rw [hV, mem_insert, mem_singleton]
      omega
    have c := card_le_card sub
    rw [card_image_of_injective _ Nat.cast_injective] at c
    refine c.trans ((card_hit O V).trans ?_)
    have : V.card ≤ 2 := card_le_two
    omega

theorem card_bad (O : D.Ok B) : (D.bad B).card ≤ 72 := by
  unfold bad
  refine card_biUnion_le.trans ?_
  refine (sum_le_card_nsmul _ _ 36 fun f hf => ?_).trans ?_
  · refine (card_clashes _ _).trans ?_
    have := O.six f (List.mem_toFinset.1 hf)
    exact Nat.mul_le_mul this this
  · rw [smul_eq_mul]
    have := (List.toFinset_card_le D.FL).trans O.fl
    omega

/-- almost all values of `t` are good -/
theorem card_spec (O : D.Ok B) (h : B.out.card ≤ 4) : D.Ts.card ≤ (D.spec B).J.card + 200 := by
  have e : (D.spec B).J.card = (D.good B).card := by
    refine card_image_of_injOn fun a ha b hb q => ?_
    have a0 := O.pos a (mem_filter.1 ha).1
    have b0 := O.pos b (mem_filter.1 hb).1
    omega
  have sub : D.Ts ⊆ D.good B ∪ (D.bad B ∪ D.Ts.filter fun t => ∃ y ∈ D.all t, y ∈ Vb B) := by
    intro t ht
    rw [mem_union, mem_union]
    by_cases a : t ∈ D.bad B
    · exact Or.inr (Or.inl a)
    by_cases c : ∃ y ∈ D.all t, y ∈ Vb B
    · exact Or.inr (Or.inr (mem_filter.2 ⟨ht, c⟩))
    refine Or.inl (mem_filter.2 ⟨ht, a, fun y hy => ?_⟩)
    have r := O.rng t ht y hy
    have nv : y ∉ Vb B := fun v => c ⟨y, hy, v⟩
    have nv' := nv
    unfold Vb at nv'
    rw [mem_union, mem_union, not_or, not_or] at nv'
    obtain ⟨⟨o1, o2⟩, o3⟩ := nv'
    simp only [mem_insert, mem_singleton, not_or] at o3
    have yX : y ∈ X B.M := by unfold X; exact mem_Ioo.2 ⟨by omega, r.2⟩
    refine mem_filter.2 ⟨yX, fun c => ?_, fun c => o3.2 (by omega)⟩
    unfold Start.fold at c
    rcases min_choice y (B.M - y) with q | q <;> rw [q] at c
    · exact o1 c
    · exact o2 (mem_image.2 ⟨B.M - y, c, by ring⟩)
  have c := card_le_card sub
  have c1 := card_union_le (D.good B) (D.bad B ∪ D.Ts.filter fun t => ∃ y ∈ D.all t, y ∈ Vb B)
  have c2 := card_union_le (D.bad B) (D.Ts.filter fun t => ∃ y ∈ D.all t, y ∈ Vb B)
  have c3 := card_bad O
  have c4 := card_hit O (Vb B)
  have c5 := card_Vb B h
  omega

end Forms

/-! ## The three families -/

variable (M N : ℤ)

def evenD (y0 d0 : ℤ) : Forms where
  Ts := Tset B.M N d0
  zs t := [t, y1q B.M d0 t, bq B.M y0 t / 2]
  a t := aq B.M d0 t
  b t := bq B.M y0 t
  FL := [[(0, 2), (B.M + d0, 1), (y0, sg B.M y0), (B.M - d0, 1), (2 * y0, 2 * sg B.M y0)]]

def firstD (y0 d0 : ℤ) : Forms where
  Ts := Tset B.M N d0
  zs t := [t, y1q B.M d0 t]
  a t := aq B.M d0 t
  b t := bq B.M y0 t
  FL := [[(0, 2), (B.M + d0, 1), (B.M - d0, 1), (2 * y0, 2 * sg B.M y0)]]

def secondD (y0 d0 x : ℤ) : Forms where
  Ts := Tset B.M N d0
  zs t := [t, y1q B.M d0 t, (x + bq B.M y0 t) / 2, |bq B.M y0 t - x| / 2]
  a t := aq B.M d0 t
  b t := bq B.M y0 t
  FL := [[(0, 2), (B.M + d0, 1), (x + y0, sg B.M y0), (1 * (y0 - x), 1 * sg B.M y0), (B.M - d0, 1),
      (2 * y0, 2 * sg B.M y0)],
    [(0, 2), (B.M + d0, 1), (x + y0, sg B.M y0), (-1 * (y0 - x), -1 * sg B.M y0), (B.M - d0, 1),
      (2 * y0, 2 * sg B.M y0)]]

theorem Tset_mem {M N d0 t : ℤ} (h : t ∈ Tset M N d0) : 1 ≤ t ∧ t < M - d0 ∧ t < N ∧ 2 ∣ (t - d0) := by
  unfold Tset at h
  obtain ⟨a, b'⟩ := mem_filter.1 h
  have := mem_Ico.1 a
  omega

/-- what the three families need of `y0`, `d0`, `N` -/
structure Rep0 (B : Start) (N y0 d0 : ℤ) : Prop where
  Me : 2 ∣ B.M
  NM : 4 * N ≤ B.M
  y00 : 0 < y0
  y0M : y0 < B.M
  d00 : 0 < d0
  d0M : d0 < B.M
  ne : y0 + d0 ≠ B.M

theorem base_rng {N y0 d0 t : ℤ} (R : Rep0 B N y0 d0) (h : t ∈ Tset B.M N d0) :
    0 ≤ t ∧ t < B.M ∧ (0 ≤ y1q B.M d0 t ∧ y1q B.M d0 t < B.M) ∧ (0 ≤ aq B.M d0 t ∧ aq B.M d0 t < B.M)
      ∧ (0 < bq B.M y0 t ∧ bq B.M y0 t < B.M) := by
  obtain ⟨a, c, d, _⟩ := Tset_mem h
  have := R.NM; have := R.Me; have := R.y00; have := R.y0M; have := R.d00; have := R.d0M
  unfold y1q aq bq sg
  split <;> omega

theorem even_ok {N y0 d0 : ℤ} (R : Rep0 B N y0 d0) (par : 2 ∣ (y0 + d0)) : (evenD B N y0 d0).Ok B := by
  have s := sg_cases B.M y0
  refine
    { pos := fun t ht => (base_rng B R ht).1
      rng := fun t ht y hy => ?_
      len := fun _ _ => by show 3 ≤ 4; norm_num
      fl := by show 1 ≤ 2; norm_num
      six := fun f hf => by
        simp only [evenD, List.mem_singleton] at hf; subst hf; show 5 ≤ 6; norm_num
      slope := fun f hf p hp => by
        simp only [evenD, List.mem_singleton] at hf; subst hf
        simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
        rcases hp with rfl | rfl | rfl | rfl | rfl <;> rcases s with s | s <;> simp [s]
      apart := fun f hf => by
        simp only [evenD, List.mem_singleton] at hf; subst hf
        have A := even_apart (M := B.M) s R.y00 R.y0M R.d00 R.d0M R.ne
        refine A.perm (l' := [(0, 2), (B.M + d0, 1), (y0, sg B.M y0), (B.M - d0, 1), (2 * y0, 2 * sg B.M y0)]) ?_
          (fun h => ⟨fun e => (h.1 e.symm).symm, fun e => by
            have := h.2 (by omega)
            omega⟩)
        unfold evenForms
        refine List.Perm.cons _ (List.Perm.cons _ ?_)
        exact (List.perm_append_comm (l₁ := [_, _]) (l₂ := [_]))
      forms := fun t ht => ⟨_, List.mem_singleton_self _, ?_⟩ }
  · have r := base_rng B R ht
    simp only [Forms.all, evenD, List.cons_append, List.nil_append, List.mem_cons, List.not_mem_nil, or_false] at hy
    rcases hy with rfl | rfl | rfl | rfl | rfl <;> omega
  · obtain ⟨a, c, d, e⟩ := Tset_mem ht
    have := R.Me
    have be : 2 ∣ bq B.M y0 t := by unfold bq; rcases s with s | s <;> rw [s] <;> omega
    have v : bq B.M y0 t = y0 + sg B.M y0 * t := rfl
    show List.Forall₂ _ [t, y1q B.M d0 t, bq B.M y0 t / 2, aq B.M d0 t, bq B.M y0 t] _
    refine .cons (by ring) (.cons (by unfold y1q; simp only; omega) (.cons ?_
      (.cons (by unfold aq; simp only; omega) (.cons (by rw [v]; ring) .nil))))
    show 2 * (bq B.M y0 t / 2) = y0 + sg B.M y0 * t
    rw [← v]; omega

theorem first_ok {N y0 d0 : ℤ} (R : Rep0 B N y0 d0) : (firstD B N y0 d0).Ok B := by
  have s := sg_cases B.M y0
  refine
    { pos := fun t ht => (base_rng B R ht).1
      rng := fun t ht y hy => ?_
      len := fun _ _ => by show 2 ≤ 4; norm_num
      fl := by show 1 ≤ 2; norm_num
      six := fun f hf => by
        simp only [firstD, List.mem_singleton] at hf; subst hf; show 4 ≤ 6; norm_num
      slope := fun f hf p hp => by
        simp only [firstD, List.mem_singleton] at hf; subst hf
        simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
        rcases hp with rfl | rfl | rfl | rfl <;> rcases s with s | s <;> simp [s]
      apart := fun f hf => by
        simp only [firstD, List.mem_singleton] at hf; subst hf
        have A := even_apart (M := B.M) s R.y00 R.y0M R.d00 R.d0M R.ne
        refine A.sublist ?_
        unfold evenForms
        exact .cons_cons _ (.cons_cons _ (.cons_cons _ (.cons_cons _ (.cons _ .slnil))))
      forms := fun t ht => ⟨_, List.mem_singleton_self _, ?_⟩ }
  · have r := base_rng B R ht
    simp only [Forms.all, firstD, List.cons_append, List.nil_append, List.mem_cons, List.not_mem_nil, or_false] at hy
    rcases hy with rfl | rfl | rfl | rfl <;> omega
  · obtain ⟨a, c, d, e⟩ := Tset_mem ht
    have := R.Me
    have v : bq B.M y0 t = y0 + sg B.M y0 * t := rfl
    show List.Forall₂ _ [t, y1q B.M d0 t, aq B.M d0 t, bq B.M y0 t] _
    exact .cons (by ring) (.cons (by unfold y1q; simp only; omega)
      (.cons (by unfold aq; simp only; omega) (.cons (by rw [v]; ring) .nil)))

theorem second_ok {N y0 d0 x : ℤ} (R : Rep0 B N y0 d0) (par : ¬ 2 ∣ (y0 + d0)) (x0 : 0 < x) (xM : x < B.M)
    (xo : ¬ 2 ∣ x) (nb : x ∉ badB B.M y0 d0) : (secondD B N y0 d0 x).Ok B := by
  have s := sg_cases B.M y0
  have perm : ∀ τ : ℤ, τ = 1 ∨ τ = -1 →
      [(0, 2), (B.M + d0, 1), (x + y0, sg B.M y0), (τ * (y0 - x), τ * sg B.M y0), (B.M - d0, 1),
        (2 * y0, 2 * sg B.M y0)].Pairwise (Apart B.M) := by
    intro τ hτ
    have A := odd_apart (M := B.M) s hτ x0 xM R.y00 R.y0M R.d00 R.d0M nb
    refine A.perm ?_ (fun h => ⟨fun e => (h.1 e.symm).symm, fun e => by
      have := h.2 (by omega)
      omega⟩)
    unfold oddForms
    refine List.Perm.cons _ (List.Perm.cons _ ?_)
    exact List.perm_append_comm (l₁ := [_, _]) (l₂ := [_, _])
  refine
    { pos := fun t ht => (base_rng B R ht).1
      rng := fun t ht y hy => ?_
      len := fun _ _ => by show 4 ≤ 4; norm_num
      fl := by show 2 ≤ 2; norm_num
      six := fun f hf => by
        simp only [secondD, List.mem_cons, List.not_mem_nil, or_false] at hf
        rcases hf with rfl | rfl <;> (show 6 ≤ 6; norm_num)
      slope := fun f hf p hp => by
        simp only [secondD, List.mem_cons, List.not_mem_nil, or_false] at hf
        rcases hf with rfl | rfl <;>
          (simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
           rcases hp with rfl | rfl | rfl | rfl | rfl | rfl <;> rcases s with s | s <;> simp [s])
      apart := fun f hf => by
        simp only [secondD, List.mem_cons, List.not_mem_nil, or_false] at hf
        rcases hf with rfl | rfl
        exacts [perm 1 (Or.inl rfl), perm (-1) (Or.inr rfl)]
      forms := fun t ht => ?_ }
  · have r := base_rng B R ht
    simp only [Forms.all, secondD, List.cons_append, List.nil_append, List.mem_cons, List.not_mem_nil, or_false] at hy
    rcases hy with rfl | rfl | rfl | rfl | rfl | rfl <;> try omega
    · have h1 : |bq B.M y0 t - x| < B.M := by rw [abs_lt]; omega
      have := abs_nonneg (bq B.M y0 t - x)
      omega
  · obtain ⟨a, c, d, e⟩ := Tset_mem ht
    have := R.Me
    have v : bq B.M y0 t = y0 + sg B.M y0 * t := rfl
    have bo : ¬ 2 ∣ bq B.M y0 t := by unfold bq; rcases s with s | s <;> rw [s] <;> omega
    obtain ⟨τ, hτ, ab⟩ : ∃ τ : ℤ, (τ = 1 ∨ τ = -1) ∧ |bq B.M y0 t - x| = τ * (bq B.M y0 t - x) := by
      rcases abs_choice (bq B.M y0 t - x) with q | q
      · exact ⟨1, Or.inl rfl, by rw [q, one_mul]⟩
      · exact ⟨-1, Or.inr rfl, by rw [q, neg_one_mul]⟩
    have ev : 2 ∣ |bq B.M y0 t - x| := by rw [dvd_abs]; omega
    have F : List.Forall₂ (fun z (p : ℤ × ℤ) => 2 * z = p.1 + p.2 * t)
        ((secondD B N y0 d0 x).all t)
        [(0, 2), (B.M + d0, 1), (x + y0, sg B.M y0), (τ * (y0 - x), τ * sg B.M y0), (B.M - d0, 1),
          (2 * y0, 2 * sg B.M y0)] := by
      show List.Forall₂ _ [t, y1q B.M d0 t, (x + bq B.M y0 t) / 2, |bq B.M y0 t - x| / 2, aq B.M d0 t,
        bq B.M y0 t] _
      refine .cons (by ring) (.cons (by unfold y1q; simp only; omega) (.cons ?_ (.cons ?_
        (.cons (by unfold aq; simp only; omega) (.cons (by rw [v]; ring) .nil)))))
      · show 2 * ((x + bq B.M y0 t) / 2) = x + y0 + sg B.M y0 * t
        have e2 : x + y0 + sg B.M y0 * t = x + bq B.M y0 t := by rw [v]; ring
        rw [e2]; omega
      · show 2 * (|bq B.M y0 t - x| / 2) = τ * (y0 - x) + τ * sg B.M y0 * t
        have e2 : τ * (y0 - x) + τ * sg B.M y0 * t = |bq B.M y0 t - x| := by rw [ab, v]; ring
        rw [e2]; omega
    refine ⟨_, ?_, F⟩
    rcases hτ with rfl | rfl
    · exact List.mem_cons_self
    · exact List.mem_cons_of_mem _ List.mem_cons_self

/-- there are many values of `t` -/
theorem card_Tset (M N d0 : ℤ) : min (M - d0) N - 3 ≤ 2 * ((Tset M N d0).card : ℤ) := by
  have r : (d0 % 2).toNat < 2 := by omega
  have c := card_par 0 (min (M - d0) N) ⟨(d0 % 2).toNat, r⟩
  have sub : ((Ioo 0 (min (M - d0) N)).filter fun y => y % 2 = (((d0 % 2).toNat : ℕ) : ℤ)) ⊆ Tset M N d0 := by
    intro t ht
    obtain ⟨a, b'⟩ := mem_filter.1 ht
    have := mem_Ioo.1 a
    exact mem_filter.2 ⟨mem_Ico.2 ⟨by omega, this.2⟩, by omega⟩
  have := card_le_card sub
  simp only at c
  omega

end TwoStars
