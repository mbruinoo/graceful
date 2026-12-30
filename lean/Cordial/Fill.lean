import Mathlib
import Cordial.Hall

/-!
# Filling the free nodes

`fill_one` and `fill_two`: given how often each number and each edge value is still wanted, number the free nodes.
(Sections 5 and 6 of `notes/proofs/short_B_30dec.md`.)
-/

open Finset

namespace Cordial

variable {A : Type} [AddCommGroup A] [Fintype A] [DecidableEq A]

/-! ## Three small tools -/

omit [AddCommGroup A] in
/-- A function with prescribed fibre sizes. -/
theorem exists_fibres {P : Type} [Fintype P] (a : A → ℕ) (h : Fintype.card P = ∑ v, a v) :
    ∃ f : P → A, ∀ v, (univ.filter fun p => f p = v).card = a v := by
  have e : P ≃ Σ v : A, Fin (a v) := Fintype.equivOfCardEq (by simp [h])
  refine ⟨fun p => (e p).1, fun v => ?_⟩
  have : (univ.filter fun p => (e p).1 = v) = (univ : Finset (Fin (a v))).map
      ⟨fun i => e.symm ⟨v, i⟩, fun i j h => by
        have := e.symm.injective h
        simpa using this⟩ := by
    ext p
    simp only [mem_filter, mem_univ, true_and, mem_map]
    constructor
    · intro h
      subst h
      exact ⟨(e p).2, e.symm_apply_apply p⟩
    · rintro ⟨i, rfl⟩
      exact congrArg Sigma.fst (e.apply_symm_apply ⟨v, i⟩)
  rw [this]; simp

omit [AddCommGroup A] [Fintype A] [DecidableEq A] in
/-- Send each `p` to its own node `u` of `I` with the same label. -/
theorem exists_matching {P I Z : Type} [Fintype P] [Fintype I] [DecidableEq Z] (f : P → Z) (g : I → Z)
    (h : ∀ p, (univ.filter fun q => f q = f p).card ≤ (univ.filter fun u => g u = f p).card) :
    ∃ φ : P → I, Function.Injective φ ∧ ∀ p, g (φ p) = f p := by
  have emb : ∀ z : Z, Nonempty ({p // f p = z} ↪ {u // g u = z}) := by
    intro z
    by_cases hz : ∃ p, f p = z
    · obtain ⟨p, rfl⟩ := hz
      apply Function.Embedding.nonempty_of_card_le
      rw [Fintype.card_subtype, Fintype.card_subtype]
      exact h p
    · have : IsEmpty {p // f p = z} := ⟨fun p => hz ⟨p.1, p.2⟩⟩
      exact ⟨Function.Embedding.ofIsEmpty⟩
  let E : ∀ z, {p // f p = z} ↪ {u // g u = z} := fun z => Classical.choice (emb z)
  let F : P ↪ I := (Equiv.sigmaFiberEquiv f).symm.toEmbedding.trans
    ((Function.Embedding.sigmaMap (Function.Embedding.refl Z) E).trans (Equiv.sigmaFiberEquiv g).toEmbedding)
  refine ⟨F, F.injective, fun p => ?_⟩
  exact (E (f p) ⟨p, rfl⟩).2

/-- **The swap lemma.**  Reorder `x` so that no difference `x - l` occurs more than `β + β' + 2` times. -/
theorem swap_lemma {P : Type} [Fintype P] [DecidableEq P] (x l : P → A) (β β' : ℕ)
    (hx : ∀ v, (univ.filter fun p => x p = v).card ≤ β) (hl : ∀ v, (univ.filter fun p => l p = v).card ≤ β') :
    ∃ σ : Equiv.Perm P, ∀ v, (univ.filter fun p => x (σ p) - l p = v).card ≤ β + β' + 2 := by
  set K := β + β' + 2 with hK
  let cnt (σ : Equiv.Perm P) (v : A) : ℕ := (univ.filter fun p => x (σ p) - l p = v).card
  let pot (σ : Equiv.Perm P) : ℕ := ∑ v, (cnt σ v - K)
  obtain ⟨σ, -, hmin⟩ := exists_min_image univ pot ⟨1, mem_univ _⟩
  refine ⟨σ, fun z0 => ?_⟩
  by_contra hcon
  have hz0 : K < cnt σ z0 := not_le.1 hcon
  obtain ⟨i, hi⟩ : (univ.filter fun p => x (σ p) - l p = z0).Nonempty := card_pos.1 (show 0 < cnt σ z0 by omega)
  rw [mem_filter] at hi
  let full : Finset A := univ.filter fun v => K - 1 ≤ cnt σ v
  have hfull : full.card * (K - 1) ≤ Fintype.card P := by
    have h1 : ∑ v ∈ full, cnt σ v ≤ Fintype.card P := by
      have h2 := card_eq_sum_card_fiberwise (s := (univ : Finset P)) (t := univ) (f := fun p => x (σ p) - l p)
        (by simp)
      rw [card_univ] at h2
      rw [h2]
      exact sum_le_sum_of_subset (subset_univ _)
    have h3 : full.card • (K - 1) ≤ ∑ v ∈ full, cnt σ v :=
      card_nsmul_le_sum _ _ _ fun v hv => (mem_filter.1 hv).2
    exact le_trans (by simpa using h3) h1
  have good : ∃ j, x (σ j) - l i ∉ full ∧ x (σ i) - l j ∉ full := by
    by_contra h
    push Not at h
    have sub : (univ : Finset P) ⊆ full.biUnion fun f =>
        (univ.filter fun j => x (σ j) = f + l i) ∪ (univ.filter fun j => l j = x (σ i) - f) := by
      intro j _
      rw [mem_biUnion]
      by_cases h1 : x (σ j) - l i ∈ full
      · exact ⟨_, h1, mem_union_left _ (mem_filter.2 ⟨mem_univ _, (sub_add_cancel _ _).symm⟩)⟩
      · exact ⟨_, h j h1, mem_union_right _ (mem_filter.2 ⟨mem_univ _, (sub_sub_cancel _ _).symm⟩)⟩
    have h1 := card_le_card sub
    have h2 : (full.biUnion fun f => (univ.filter fun j => x (σ j) = f + l i) ∪
        (univ.filter fun j => l j = x (σ i) - f)).card ≤ full.card * (β + β') := by
      refine card_biUnion_le_card_mul _ _ _ fun f _ => (card_union_le _ _).trans (add_le_add ?_ (hl _))
      have : (univ.filter fun j => x (σ j) = f + l i).card ≤ (univ.filter fun p => x p = f + l i).card := by
        refine card_le_card_of_injOn σ (fun j hj => ?_) σ.injective.injOn
        simpa using hj
      exact this.trans (hx _)
    rw [card_univ] at h1
    have hP : 0 < Fintype.card P := Fintype.card_pos_iff.2 ⟨i⟩
    have h3 : Fintype.card P ≤ full.card * (β + β') := h1.trans h2
    have h4 : full.card * (K - 1) = full.card * (β + β') + full.card := by
      rw [show K - 1 = (β + β') + 1 by omega, Nat.mul_add, mul_one]
    have h5 : full.card = 0 := by omega
    rw [h5] at h3
    omega
  obtain ⟨j, hj1, hj2⟩ := good
  have z0full : z0 ∈ full := mem_filter.2 ⟨mem_univ _, by omega⟩
  have hij : i ≠ j := by
    intro h
    subst h
    exact hj1 (hi.2 ▸ z0full)
  let σ' : Equiv.Perm P := σ * Equiv.swap i j
  have ci : x (σ' i) - l i = x (σ j) - l i := by simp [σ']
  have cj : x (σ' j) - l j = x (σ i) - l j := by simp [σ']
  have co : ∀ p, p ≠ i → p ≠ j → x (σ' p) - l p = x (σ p) - l p := fun p h1 h2 => by
    simp [σ', Equiv.swap_apply_of_ne_of_ne h1 h2]
  -- counts before and after
  have split : ∀ (τ : Equiv.Perm P) v, cnt τ v =
      (if x (τ i) - l i = v then 1 else 0) + (if x (τ j) - l j = v then 1 else 0) +
      ∑ p ∈ (univ.erase i).erase j, (if x (τ p) - l p = v then 1 else 0) := by
    intro τ v
    change (univ.filter _).card = _
    rw [card_filter, ← add_sum_erase _ _ (mem_univ i),
      ← add_sum_erase _ _ (mem_erase.2 ⟨hij.symm, mem_univ j⟩), add_assoc]
  have after : ∀ v, cnt σ' v + (if x (σ i) - l i = v then 1 else 0) + (if x (σ j) - l j = v then 1 else 0)
      = cnt σ v + (if x (σ j) - l i = v then 1 else 0) + (if x (σ i) - l j = v then 1 else 0) := by
    intro v
    have : ∑ p ∈ (univ.erase i).erase j, (if x (σ' p) - l p = v then 1 else 0)
        = ∑ p ∈ (univ.erase i).erase j, (if x (σ p) - l p = v then 1 else 0) := by
      refine sum_congr rfl fun p hp => ?_
      rw [mem_erase, mem_erase] at hp
      rw [co p hp.2.1 hp.1]
    rw [split σ' v, split σ v, ci, cj, this]
    omega
  have small : ∀ v, v ∉ full → cnt σ v + 2 ≤ K := by
    intro v hv
    have : ¬ K - 1 ≤ cnt σ v := fun h => hv (mem_filter.2 ⟨mem_univ _, h⟩)
    omega
  have le : ∀ v, cnt σ' v - K ≤ cnt σ v - K := by
    intro v
    have h := after v
    by_cases h1 : x (σ j) - l i = v
    · have := small v (h1 ▸ hj1)
      split_ifs at h <;> omega
    by_cases h2 : x (σ i) - l j = v
    · have := small v (h2 ▸ hj2)
      split_ifs at h <;> omega
    rw [if_neg h1, if_neg h2] at h
    omega
  have lt : cnt σ' z0 - K < cnt σ z0 - K := by
    have h := after z0
    have h1 : x (σ j) - l i ≠ z0 := fun e => hj1 (e ▸ z0full)
    have h2 : x (σ i) - l j ≠ z0 := fun e => hj2 (e ▸ z0full)
    rw [if_neg h1, if_neg h2, if_pos hi.2] at h
    omega
  have : pot σ' < pot σ := sum_lt_sum (fun v _ => le v) ⟨z0, mem_univ _, lt⟩
  exact absurd (hmin σ' (mem_univ _)) (not_le.2 this)

/-- **Blocks.**  `m·|A|` nodes whose `z` add to `0` can be numbered so that every number, and every value `y + z`,
is used exactly `m` times. -/
theorem blocks {I : Type} [DecidableEq I] (z : I → A) (m : ℕ) :
    ∀ R : Finset I, R.card = m * Fintype.card A → ∑ u ∈ R, z u = 0 →
      ∃ y : I → A, ∀ a, (R.filter fun u => y u = a).card = m ∧ (R.filter fun u => y u + z u = a).card = m := by
  induction m with
  | zero =>
    intro R hR _
    rw [zero_mul, card_eq_zero] at hR
    exact ⟨0, fun a => by simp [hR]⟩
  | succ m ih =>
    intro R hR hz
    set k := Fintype.card A with hk
    have hk0 : 0 < k := Fintype.card_pos
    obtain ⟨t, htR, htc, htz⟩ : ∃ t ⊆ R, t.card = k ∧ ∑ u ∈ t, z u = 0 := by
      rcases Nat.eq_zero_or_pos m with h | h
      · exact ⟨R, Subset.rfl, by rw [hR, h, zero_add, one_mul], hz⟩
      · apply erdos_ginzburg_ziv_abelian A z R
        have := Nat.mul_le_mul_right k (show 2 ≤ m + 1 by omega)
        omega
    have hrest : (R \ t).card = m * k := by
      rw [card_sdiff_of_subset htR, hR, htc, Nat.add_mul, one_mul]; omega
    have hrz : ∑ u ∈ R \ t, z u = 0 := by
      have := sum_sdiff (f := z) htR
      rw [htz, add_zero, hz] at this
      exact this
    obtain ⟨y', hy'⟩ := ih (R \ t) hrest hrz
    obtain ⟨y1, b1, b2⟩ := hall_sum (ι := t) (A := A) (by rw [Fintype.card_coe, htc]) (fun u => z u.1)
      (by rw [sum_coe_sort t z]; exact htz)
    let y : I → A := fun u => if h : u ∈ t then y1 ⟨u, h⟩ else y' u
    have one : ∀ (g : t → A) (G : I → A), Function.Bijective g → (∀ u : t, G u.1 = g u) → ∀ a,
        (t.filter fun u => G u = a).card = 1 := by
      intro g G hg hG a
      obtain ⟨u, hu⟩ := hg.2 a
      rw [card_eq_one]
      refine ⟨u.1, ?_⟩
      ext w
      rw [mem_filter, mem_singleton]
      constructor
      · rintro ⟨hw, h⟩
        rw [hG ⟨w, hw⟩, ← hu] at h
        exact congrArg Subtype.val (hg.1 h)
      · rintro rfl
        exact ⟨u.2, (hG u).trans hu⟩
    have split : ∀ (F G : I → A), (∀ u ∈ R \ t, F u = G u) → ∀ a,
        (R.filter fun u => F u = a).card = ((R \ t).filter fun u => G u = a).card + (t.filter fun u => F u = a).card := by
      intro F G h a
      have : (R \ t).filter (fun u => G u = a) = (R \ t).filter (fun u => F u = a) :=
        filter_congr fun u hu => by rw [h u hu]
      rw [this, ← card_union_of_disjoint (disjoint_filter_filter sdiff_disjoint), ← filter_union,
        sdiff_union_of_subset htR]
    have yt : ∀ u : t, y u.1 = y1 u := fun u => by simp [y, u.2]
    have yr : ∀ u ∈ R \ t, y u = y' u := fun u hu => by simp [y, (mem_sdiff.1 hu).2]
    refine ⟨y, fun a => ⟨?_, ?_⟩⟩
    · rw [split y y' yr a, (hy' a).1, one y1 y b1 yt a]
    · rw [split (fun u => y u + z u) (fun u => y' u + z u) (fun u hu => by rw [yr u hu]) a, (hy' a).2,
        one _ (fun u => y u + z u) b2 (fun u => by rw [yt]) a]

/-- Counting over `I` as the matched nodes plus the rest. -/
theorem count_split {P I : Type} [Fintype P] [Fintype I] [DecidableEq I] (φ : P → I) (hφ : Function.Injective φ)
    (p : I → Prop) [DecidablePred p] :
    (univ.filter p).card = (univ.filter fun q => p (φ q)).card + ((univ \ univ.image φ).filter p).card := by
  have h1 : (univ.filter fun q => p (φ q)).card = ((univ.image φ).filter p).card := by
    rw [filter_image, card_image_of_injective _ hφ]
  rw [h1, ← card_union_of_disjoint (disjoint_filter_filter disjoint_sdiff), ← filter_union,
    union_sdiff_of_subset (subset_univ _)]

/-! ## Free nodes with one neighbour -/

theorem fill_one {I : Type} [Fintype I] [DecidableEq I] (z : I → A) (N M : A → ℕ)
    (hN : ∑ a, N a = Fintype.card I) (hM : ∑ a, M a = Fintype.card I)
    (hz : ∑ u, z u = ∑ a, M a • a - ∑ a, N a • a)
    (s E : ℕ) (hN1 : ∀ a, s ≤ N a ∧ N a ≤ s + E) (hM1 : ∀ a, s ≤ M a ∧ M a ≤ s + E)
    (pat : ∀ c, 2 * E + 2 ≤ (univ.filter fun u => z u = c).card) :
    ∃ y : I → A, (∀ a, (univ.filter fun u => y u = a).card = N a) ∧
      ∀ a, (univ.filter fun u => y u + z u = a).card = M a := by
  set k := Fintype.card A with hk
  set α : A → ℕ := fun a => N a - s with hα
  set β : A → ℕ := fun a => M a - s with hβ
  have eN : ∀ a, N a = α a + s := fun a => by have := (hN1 a).1; simp only [hα]; omega
  have eM : ∀ a, M a = β a + s := fun a => by have := (hM1 a).1; simp only [hβ]; omega
  have sum_add : ∀ (f g : A → ℕ), (∀ a, f a = g a + s) → ∑ a, f a = (∑ a, g a) + k * s := by
    intro f g h
    rw [sum_congr rfl fun a _ => h a, sum_add_distrib, sum_const, card_univ, smul_eq_mul]
  set D := ∑ a, α a with hD
  have hDN := sum_add N α eN
  have hDM := sum_add M β eM
  have hDβ : ∑ a, β a = D := by omega
  obtain ⟨x, hx⟩ := exists_fibres (P := Fin D) α (by rw [Fintype.card_fin])
  obtain ⟨l, hl⟩ := exists_fibres (P := Fin D) β (by rw [Fintype.card_fin, hDβ])
  have αE : ∀ a, α a ≤ E := fun a => by have := (hN1 a).2; simp only [hα]; omega
  have βE : ∀ a, β a ≤ E := fun a => by have := (hM1 a).2; simp only [hβ]; omega
  obtain ⟨σ, hσ⟩ := swap_lemma l x E E (fun v => (hl v).le.trans (βE v)) (fun v => (hx v).le.trans (αE v))
  obtain ⟨φ, φinj, hφ⟩ := exists_matching (fun p => l (σ p) - x p) z (fun p => by
    refine (hσ _).trans ?_
    have := pat (l (σ p) - x p)
    omega)
  set R := univ \ univ.image φ with hR
  have Rc : R.card = s * k := by
    rw [hR, card_sdiff_of_subset (subset_univ _), card_image_of_injective _ φinj, card_univ, card_univ,
      Fintype.card_fin, ← hN, hDN, Nat.mul_comm]
    omega
  have sumα : ∀ (f : Fin D → A) (c : A → ℕ), (∀ v, (univ.filter fun p => f p = v).card = c v) →
      ∑ p, f p = ∑ v, c v • v := by
    intro f c h
    rw [← sum_fiberwise_of_maps_to (g := f) (t := univ) (by simp)]
    refine sum_congr rfl fun v _ => ?_
    rw [sum_congr rfl fun p hp => (mem_filter.1 hp).2, sum_const, h]
  have Rz : ∑ u ∈ R, z u = 0 := by
    have h1 : ∑ u ∈ R, z u + ∑ p, z (φ p) = ∑ u, z u := by
      have := sum_sdiff (f := z) (subset_univ (univ.image φ))
      rwa [sum_image φinj.injOn] at this
    have h2 : ∑ p, z (φ p) = ∑ v, β v • v - ∑ v, α v • v := by
      rw [sum_congr rfl fun p _ => hφ p, sum_sub_distrib, Equiv.sum_comp σ l, sumα l β hl, sumα x α hx]
    have h3 : ∑ a, M a • a - ∑ a, N a • a = ∑ v, β v • v - ∑ v, α v • v := by
      simp only [eM, eN, add_nsmul, sum_add_distrib]
      abel
    rw [h2, hz, h3] at h1
    exact add_right_cancel (h1.trans (zero_add _).symm)
  obtain ⟨y', hy'⟩ := blocks z s R Rc Rz
  let y : I → A := fun u => if h : ∃ p, φ p = u then x h.choose else y' u
  have yφ : ∀ p, y (φ p) = x p := by
    intro p
    have h : ∃ q, φ q = φ p := ⟨p, rfl⟩
    simp only [y, dite_eq_left h]
    rw [φinj h.choose_spec]
  have yR : ∀ u ∈ R, y u = y' u := by
    intro u hu
    have : ¬ ∃ p, φ p = u := by
      rintro ⟨p, rfl⟩
      exact (mem_sdiff.1 hu).2 (mem_image_of_mem _ (mem_univ _))
    simp only [y, dite_eq_right this]
  refine ⟨y, fun a => ?_, fun a => ?_⟩
  · rw [count_split φ φinj, eN a, ← (hx a), ← (hy' a).1]
    congr 1
    · exact congrArg card (filter_congr fun p _ => by rw [yφ])
    · exact congrArg card (filter_congr fun u hu => by rw [yR u hu])
  · rw [count_split φ φinj, eM a, ← (hl a), ← (hy' a).2]
    congr 1
    · have : (univ.filter fun p => y (φ p) + z (φ p) = a) = univ.filter fun p => l (σ p) = a :=
        filter_congr fun p _ => by rw [yφ, hφ]; simp
      rw [this]
      exact card_bij (fun p _ => σ p) (by simp) (fun _ _ _ _ h => σ.injective h)
        (fun b hb => ⟨σ.symm b, by simpa using hb, by simp⟩)
    · exact congrArg card (filter_congr fun u hu => by rw [yR u hu])

end Cordial
