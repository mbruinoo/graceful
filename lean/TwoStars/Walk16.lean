import TwoStars.Walk15

/-!
# One tree: the good placement exists
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

namespace Ctx

include X

theorem good : Nonempty (TwoStars.Good G u v (γ/16) c) := by
  obtain ⟨ω, F⟩ := X.exists_start
  obtain ⟨f, Gf⟩ := X.goodS F
  obtain ⟨D⟩ := X.done F Gf
  have n0 : (0:ℝ) < X.nV := X.large.n0
  have X0 := X.large.X0
  have even := X.D.F.even
  have lo := X.D.F.lo
  have hi := X.D.F.hi
  have M := X.M_big
  have h100 : (100:ℤ) ≤ 10^50 := by norm_num
  have e := X.large.eps_eq
  have e0 : 0 < eps c X.nV := by rw [e]; exact inv_pos.2 X0
  have e1 : eps c X.nV ≤ 1/1000 := by
    rw [e, one_div]
    exact inv_anti₀ (by norm_num) (le_trans (by norm_num) X.large.X_le)
  set Z := Zset X.B ω with hZ
  have Zfn : Z ⊆ freeNums (X.WW D) (X.f0 D) := fun z hz => (X.free_nums D F Gf z).2 (Or.inr hz)
  have Zfl : Z ⊆ freeLens G (X.WW D) (X.f0 D) := fun z hz => X.Z_free_len D F Gf hz
  have split : ∀ (s t : Finset ℤ), t ⊆ s → s.val = (s \ t).val + t.val := by
    intro s t h
    rw [sdiff_val, tsub_add_cancel_of_le]
    exact (Finset.val_le_iff.2 h)
  -- the left-over numbers are the available ones
  have Y0 : freeNums (X.WW D) (X.f0 D) \ Z = D.sf.avN := by
    ext y
    rw [Finset.mem_sdiff, X.free_nums D F Gf]
    constructor
    · rintro ⟨h | h, n⟩
      exacts [h, absurd h n]
    · exact fun h => ⟨Or.inl h, X.avN_Z D h⟩
  have D0r : ∀ d ∈ freeLens G (X.WW D) (X.f0 D) \ Z, d ∈ D.sf.avL ∨ d = 2 := by
    intro d hd
    obtain ⟨h, n⟩ := Finset.mem_sdiff.1 hd
    by_cases c2 : d = 2
    · exact Or.inr c2
    exact Or.inl (X.free_avL D F Gf h n c2)
  have zsmall : zP c X.nV < X.D.F.M - 2 := by
    have zw := X.reg.2.ok.room.zw
    have wM := X.reg.2.ok.room.wM
    change zP c X.nV < wP c X.nV at zw
    change 2 * wP c X.nV ≤ X.D.F.M at wM
    have : 0 ≤ wP c X.nV := by
      unfold wP
      exact Int.ceil_nonneg (mul_nonneg (pow_nonneg e0.le _) n0.le)
    omega
  have far : ∀ d ∈ freeLens G (X.WW D) (X.f0 D) \ Z, zP c X.nV < X.D.F.M - d := by
    intro d hd
    rcases D0r d hd with h | h
    · exact (X.avL_free D F Gf h).2.2.2
    · rw [h]; exact zsmall
  have Yr : ∀ y ∈ D.sf.avN, 0 < y ∧ y < X.D.F.M := fun y hy =>
    X.Xn_range ((X.avN_iff D y).1 hy).1
  have Dr : ∀ d ∈ freeLens G (X.WW D) (X.f0 D) \ Z, 0 < d ∧ d < X.D.F.M := by
    intro d hd
    rcases D0r d hd with h | h
    · exact X.Xn_range (X.avL_free D F Gf h).2.2.1
    · omega
  -- the leaves at `u` and `v`
  have many : ∀ (w : V) (k : Fin 4) (e : Fin X.B.H → V), (k = 1 ∨ k = 2) → (∀ j ∈ X.cj ω k, e j ∈ lvs G w \ X.D.F.Sp)
      → (leaves G w : ℝ) - 3 * wP c X.nV - 8
        ≤ (((lvs G w \ X.D.F.Sp) \ (X.cj ω k).image e).card : ℝ) := by
    intro w k e' k12 mem
    have h1 : (leaves G w) ≤ (lvs G w \ X.D.F.Sp).card + 8 := by
      have h := card_le_card_sdiff_add_card (s := lvs G w) (t := X.D.F.Sp)
      have := X.D.F.cS
      rw [leaves_eq]
      omega
    have h2 : (lvs G w \ X.D.F.Sp).card ≤ ((lvs G w \ X.D.F.Sp) \ (X.cj ω k).image e').card + (X.cj ω k).card := by
      refine (card_le_card_sdiff_add_card (t := (X.cj ω k).image e')).trans ?_
      exact Nat.add_le_add_left card_image_le _
    have h3 : ((X.cj ω k).card : ℝ) ≤ 3 * wP c X.nV := by
      have h4 : ((X.cj ω k).card : ℝ) ≤ TwoStars.corner X.B ω := by
        have e2 : TwoStars.corner X.B ω = ((univ.filter fun j : Fin X.B.H => ω j = 1 ∨ ω j = 2).card : ℝ) := by
          unfold TwoStars.corner
          rw [sum_boole]
        rw [e2]
        refine Nat.cast_le.2 (card_le_card fun j hj => ?_)
        have h := (mem_filter.1 hj).2
        refine mem_filter.2 ⟨mem_univ _, ?_⟩
        rcases k12 with e | e <;> rw [e] at h
        exacts [Or.inl h, Or.inr h]
      exact h4.trans F.corner
    have h5 : (leaves G w : ℝ)
        ≤ (((lvs G w \ X.D.F.Sp) \ (X.cj ω k).image e').card : ℝ) + (X.cj ω k).card + 8 := by
      exact_mod_cast h1.trans (Nat.add_le_add_right h2 8)
    linarith
  have dj : Disjoint (X.Wu D) (X.Wv D) := by
    refine disjoint_left.2 fun w a b => ?_
    have a' := (Finset.mem_sdiff.1 (Finset.mem_sdiff.1 a).1).1
    have b' := (Finset.mem_sdiff.1 (Finset.mem_sdiff.1 b).1).1
    exact disjoint_left.1 X.lvs_disj a' b'
  have WuK : ∀ w ∈ X.Wu D, w ∈ lvs G u := fun w h => (Finset.mem_sdiff.1 (Finset.mem_sdiff.1 h).1).1
  have WvK : ∀ w ∈ X.Wv D, w ∈ lvs G v := fun w h => (Finset.mem_sdiff.1 (Finset.mem_sdiff.1 h).1).1
  have leaf_p : ∀ w a : V, G.degree w = 1 → G.Adj w a → pnb G w = a := fun w a d ad => pnb_leaf d ad
  have pu : ∀ w ∈ lvs G u, pnb G w = u := fun w h =>
    leaf_p w u ((mem_lvs G).1 h).2 ((mem_lvs G).1 h).1.symm
  have pv : ∀ w ∈ lvs G v, pnb G w = v := fun w h =>
    leaf_p w v ((mem_lvs G).1 h).2 ((mem_lvs G).1 h).1.symm
  have pK : ∀ a ∈ X.D.Cn, ∀ w ∈ X.D.two a, pnb G w = a := by
    intro a ac w hw
    have l := (mem_lvs G).1 (X.D.twol a ac hw)
    exact leaf_p w a l.2 l.1.symm
  have Kp : ∀ w ∈ X.Kl, pnb G w ∈ X.D.Cn := by
    intro w hw
    obtain ⟨a, ac, h⟩ := mem_biUnion.1 hw
    rw [pK a ac w h]; exact ac
  have Wleaf : ∀ w ∈ X.WW D, G.degree w = 1 := by
    intro w hw
    rcases mem_union.1 hw with h | h
    · rcases mem_union.1 h with h | h
      exacts [((mem_lvs G).1 (WuK w h)).2, ((mem_lvs G).1 (WvK w h)).2]
    · obtain ⟨_, _, _, d⟩ := X.Kl_leaf h
      exact d
  have deg2 : ∀ a ∈ X.D.Cn, G.degree a ≠ 1 := by
    intro a ac d
    have two := X.D.twoc a ac
    obtain ⟨x, y, xy, e⟩ := card_eq_two.1 two
    have lx := (mem_lvs G).1 (X.D.twol a ac (e ▸ mem_insert_self x {y}))
    have ly := (mem_lvs G).1 (X.D.twol a ac (e ▸ mem_insert_of_mem (mem_singleton_self y)))
    exact xy (deg_one_only G d lx.1 ly.1)
  have uX : ∀ w ∈ X.Sc, w ∉ X.Xl := fun w h c => disjoint_left.1 X.D.cut.dis c h
  have Cnm : ∀ a ∈ X.D.Cn, a ∈ X.PN := fun a ac => X.cherry_PN ac
  have PNX : ∀ a ∈ X.PN, a ∉ X.Xl := fun a h c => X.PN_S' h (mem_union_right _ c)
  have part : Partial G (X.WW D) (pnb G) (X.f0 D) := by
    refine
      { leaf := fun w hw x => ?_, par := fun w hw hc => ?_, range := fun x hx => ?_,
        inj := X.vals_inj D F Gf, lens := X.lens_inj D F Gf }
    · have d := Wleaf w hw
      have h : ∃ y, G.Adj w y := by
        have : 0 < G.degree w := by rw [d]; exact Nat.one_pos
        exact (G.degree_pos_iff_exists_adj w).1 this
      obtain ⟨y, wy⟩ := h
      rw [leaf_p w y d wy]
      exact ⟨fun wx => deg_one_only G d wx wy, fun e => e ▸ wy⟩
    · have nl : G.degree (pnb G w) ≠ 1 := by
        rcases mem_union.1 hw with h | h
        · rcases mem_union.1 h with h | h
          · rw [pu w (WuK w h)]
            intro d
            have m : u ∈ X.Xl := by
              have := (mem_lvs G).1 (WuK w h)
              exact (X.D.cut.leaf u |> fun _ => by
                exfalso
                have two := X.lu
                have : leaves G u ≤ 1 := by
                  unfold leaves
                  rw [← d, ← card_neighborFinset_eq_degree]
                  exact card_filter_le _ _
                have h2 : (2:ℝ) ≤ (Fintype.card V : ℝ) ^ (1 - c) := by
                  change (2:ℝ) ≤ (X.nV:ℝ) ^ (1 - c)
                  rw [X.rpow_lv, le_div_iff₀ X0]
                  have t := X.large.X_le
                  have s := X.large.X_n 2 (by norm_num)
                  have : 2 * Xp c X.nV ≤ Xp c X.nV ^ 2 := by
                    rw [sq]
                    exact mul_le_mul_of_nonneg_right (le_trans (by norm_num) t) X0.le
                  exact this.trans s
                have h3 : (leaves G u : ℝ) ≤ 1 := by exact_mod_cast this
                linarith)
            exact uX u X.u_Sc m
          · rw [pv w (WvK w h)]
            intro d
            have h1 : leaves G v ≤ 1 := by
              unfold leaves
              rw [← d, ← card_neighborFinset_eq_degree]
              exact card_filter_le _ _
            have h2 : (2:ℝ) ≤ (Fintype.card V : ℝ) ^ (1 - c) := by
              change (2:ℝ) ≤ (X.nV:ℝ) ^ (1 - c)
              rw [X.rpow_lv, le_div_iff₀ X0]
              have t := X.large.X_le
              have s := X.large.X_n 2 (by norm_num)
              have : 2 * Xp c X.nV ≤ Xp c X.nV ^ 2 := by
                rw [sq]
                exact mul_le_mul_of_nonneg_right (le_trans (by norm_num) t) X0.le
              exact this.trans s
            have h3 : (leaves G v : ℝ) ≤ 1 := by exact_mod_cast h1
            have := X.lv
            linarith
        · exact deg2 _ (Kp w h)
      exact nl (Wleaf _ hc)
    · have hx' : x ∉ X.WW D := hx
      have rng : ∀ y ∈ (X.WW D)ᶜ.image (X.f0 D), 0 ≤ y ∧ y < (Fintype.card V : ℤ) := by
        intro y hy
        have Xr : y ∈ X.B.Xn → 0 ≤ y ∧ y < (Fintype.card V : ℤ) := fun h => by
          have := X.Xn_range h
          omega
        rcases (X.mem_nimg D y).1 hy with h | ⟨i, hi', j, rfl⟩ | ⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩
        · obtain ⟨w, hw, rfl⟩ := mem_image.1 h
          by_cases s : w ∈ X.D.F.Sp
          · have m : f w ∈ X.D.F.Sp.image X.D.F.g := mem_image.2 ⟨w, s, (Gf.g w s).symm⟩
            rw [X.D.F.nums] at m
            rcases mem_union.1 m with m | m
            · rcases mem_union.1 m with m | m
              · simp only [mem_insert, mem_singleton] at m
                omega
              · have := mem_Ico.1 m; omega
            · rcases X.D.F.O2 with o | o <;> rw [o] at m
              · exact absurd m (notMem_empty _)
              · simp only [mem_insert, mem_singleton] at m
                omega
          · have wS : w ∈ X.Sc := (mem_union.1 hw).resolve_left s
            have := mem_midR (Gf.mid w wS (fun c => s (X.D.F.ES c))).1
            omega
        · exact Xr (X.piece_start D i hi' j).1
        · exact Xr (X.pair_Xn F j (Or.inl (mem_filter.1 hj).2) _ (Or.inr rfl))
        · exact Xr (X.pair_Xn F j (Or.inr (mem_filter.1 hj).2) _ (Or.inl rfl))
      exact rng _ (mem_image_of_mem _ (mem_compl.2 hx'))
  have evenS : ∀ w ∈ X.Sc, (2:ℤ) ∣ f w := by
    intro w wS
    by_cases s : w ∈ X.D.F.E
    · rw [Gf.g w (X.D.F.ES s)]; exact X.D.F.evenE w s
    · exact Int.dvd_of_emod_eq_zero (Gf.mid w wS s).2.2
  have cherPN : X.D.Cn.image (X.f0 D) = D.sf.cher := (X.cher_eq D).symm
  refine ⟨{
    M := X.D.F.M, W := X.WW D, Wu := X.Wu D, Wv := X.Wv D, K := X.Kl, Cn := X.D.Cn, R := X.Xlᶜ,
    p := pnb G, f0 := X.f0 D, Y0 := freeNums (X.WW D) (X.f0 D) \ Z,
    D0 := freeLens G (X.WW D) (X.f0 D) \ Z, D := D.sf.avL, Z := Z, m := X.m, k := X.kk,
    Meven := even, Mlo := lo, Mhi := hi, part := part, split := rfl, uv := dj, uK := ?_, vK := ?_,
    pu := fun w h => pu w (WuK w h), pv := fun w h => pv w (WvK w h), pK := Kp, two := ?_,
    fu := X.f0_u D Gf, fv := X.f0_v D Gf, manyu := ?_, manyv := ?_, evenu := ?_, cherries := X.D.cCn,
    CnR := ?_, RW := ?_, out := ?_, star := ?_, nums := split _ _ Zfn, lens := split _ _ Zfl,
    Yr := by rw [Y0]; exact Yr, Dr := Dr, Cr := ?_, zone := ?_, far := far, DD := ?_, D1 := ?_,
    km := X.kk_le, mn := ?_, kn := ?_, testR := ?_, testD := ?_, even := ?_, first := ?_, second := ?_,
    cherry := ?_ }⟩
  · exact disjoint_left.2 fun w a b => (X.Kl_nuv b).1 (WuK w a)
  · exact disjoint_left.2 fun w a b => (X.Kl_nuv b).2 (WvK w a)
  · intro a ac
    have : X.Kl.filter (fun w => pnb G w = a) = X.D.two a := by
      ext w
      rw [mem_filter]
      constructor
      · rintro ⟨h, pa⟩
        obtain ⟨b, bc, hb⟩ := mem_biUnion.1 h
        rw [pK b bc w hb] at pa
        exact pa ▸ hb
      · exact fun h => ⟨mem_biUnion.2 ⟨a, ac, h⟩, pK a ac w h⟩
    rw [this]; exact X.D.twoc a ac
  · exact many u 1 D.eu (Or.inl rfl) D.eu_mem
  · exact many v 2 D.ev (Or.inr rfl) D.ev_mem
  · have p := F.parity
    change (X.uc + (X.cj ω 1).card) % 2 = 0 at p
    have sub : (X.cj ω 1).image D.eu ⊆ lvs G u \ X.D.F.Sp := by
      intro w hw
      obtain ⟨j, hj, rfl⟩ := mem_image.1 hw
      exact D.eu_mem j hj
    have c : (X.Wu D).card = X.uc - (X.cj ω 1).card := by
      unfold Wu uc
      rw [card_sdiff_of_subset sub, card_image_of_injOn D.eu_inj]
    have le : (X.cj ω 1).card ≤ X.uc := (card_image_of_injOn D.eu_inj) ▸ card_le_card sub
    rw [c, Nat.even_iff]
    omega
  · intro a ac
    exact mem_compl.2 (PNX a (Cnm a ac))
  · refine disjoint_left.2 fun w a b => mem_compl.1 a ?_
    rcases mem_union.1 b with h | h
    · rcases mem_union.1 h with h | h
      · exact mem_union_left _ (mem_union_left _ (WuK w h))
      · exact mem_union_left _ (mem_union_right _ (WvK w h))
    · exact mem_union_right _ h
  · intro l lR lW
    have lX : l ∈ X.Xl := by
      by_contra h
      exact lR (mem_compl.2 h)
    have uvR : u ∈ X.Xlᶜ ∧ v ∈ X.Xlᶜ := ⟨mem_compl.2 (uX u X.u_Sc), mem_compl.2 (uX v X.v_Sc)⟩
    have key : ∀ y : V, l ∈ lvs G y → y ∈ X.Xlᶜ → ((X.f0 D y : ℤ) : ZMod 2) = 0 →
        (∀ x, G.Adj l x ↔ x = pnb G l) ∧ pnb G l ∈ X.Xlᶜ ∧ ((X.f0 D (pnb G l) : ℤ) : ZMod 2) = 0 := by
      intro y ly yR ev
      obtain ⟨la, ld⟩ := (mem_lvs G).1 ly
      have pl : pnb G l = y := leaf_p l y ld la.symm
      rw [pl]
      exact ⟨fun x => ⟨fun h => deg_one_only G ld h la.symm, fun h => h ▸ la.symm⟩, yR, ev⟩
    rcases mem_union.1 lX with h | h
    swap
    · exact absurd (mem_union_right _ h) lW
    rcases mem_union.1 h with h | h
    · refine key u h uvR.1 ?_
      rw [X.f0_u D Gf, Int.cast_zero]
    · refine key v h uvR.2 ?_
      rw [X.f0_v D Gf]
      exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 2).2 (by exact_mod_cast even)
  · have R : X.Xlᶜ = X.Sc ∪ X.PN := by
      ext w
      rw [mem_compl, mem_union]
      constructor
      · intro h
        rcases X.cover w with a | a | a
        exacts [Or.inl a, absurd a h, Or.inr a]
      · rintro (h | h)
        exacts [uX w h, PNX w h]
    have dis : Disjoint X.Sc X.PN := disjoint_left.2 fun w a b => X.PN_S' b (mem_union_left _ a)
    rw [R, sum_union dis]
    have s1 : ∑ s ∈ X.Sc, (1 + (G.degree s : ZMod 2)) * ((X.f0 D s : ℤ) : ZMod 2) = 0 := by
      refine sum_eq_zero fun w hw => ?_
      rw [X.f0_S D (mem_union_right _ hw), (ZMod.intCast_zmod_eq_zero_iff_dvd (f w) 2).2
        (by exact_mod_cast evenS w hw), mul_zero]
    have PNe : X.PN = (univ : Finset (Fin X.len)).biUnion fun i =>
        (univ : Finset (Fin (X.Cs f i.1).size)).image (X.node f i.1 i.2) := by
      ext w
      rw [X.mem_PN (f := f), mem_biUnion]
      constructor
      · rintro ⟨i, hi', j, rfl⟩
        exact ⟨⟨i, hi'⟩, mem_univ _, mem_image.2 ⟨j, mem_univ _, rfl⟩⟩
      · rintro ⟨i, _, h⟩
        obtain ⟨j, _, rfl⟩ := mem_image.1 h
        exact ⟨i.1, i.2, j, rfl⟩
    have s2 : ∑ s ∈ X.PN, (1 + (G.degree s : ZMod 2)) * ((X.f0 D s : ℤ) : ZMod 2)
        = ((∑ i ∈ range X.len, X.par f i (D.o i) : ℤ) : ZMod 2) := by
      rw [PNe, sum_biUnion, ← Fin.sum_univ_eq_sum_range (fun i => X.par f i (D.o i)), Int.cast_sum]
      · refine sum_congr rfl fun i _ => ?_
        have inj : Function.Injective (X.node f i.1 i.2) := fun a b h =>
          Fin.ext (X.node_inj f i.2 i.2 a b h).2
        rw [sum_image fun a _ b _ h => inj h]
        unfold par
        rw [dif_pos i.2, Int.cast_sum]
        refine sum_congr rfl fun j _ => ?_
        rw [X.f0_piece D i.1 i.2 j]
        push_cast
        ring
      · intro i _ i' _ ne
        rw [Function.onFun, Finset.disjoint_left]
        intro w a b
        obtain ⟨j, _, rfl⟩ := mem_image.1 a
        obtain ⟨j', _, h⟩ := mem_image.1 b
        exact ne (Fin.ext (X.node_inj f i'.2 i.2 j' j h).1.symm)
    rw [s1, s2, zero_add]
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 2).2 (by exact_mod_cast D.star)
  · intro a ac
    obtain ⟨i, hi', j, rfl⟩ := (X.mem_PN (f := f)).1 (Cnm a ac)
    rw [X.f0_piece D i hi' j]
    exact X.Xn_range (X.piece_start D i hi' j).1
  · have mirror : ∀ z ∈ X.B.Xn, X.D.F.M - z ∈ X.B.Xn ∧ X.B.at' ω (X.D.F.M - z) = X.B.at' ω z := by
      intro z hz
      obtain ⟨a, b', c'⟩ := mem_filter.1 hz
      have r := X.Xn_range hz
      have fd : X.B.fold (X.D.F.M - z) = X.B.fold z := by
        unfold Start.fold
        change min (X.D.F.M - z) (X.D.F.M - (X.D.F.M - z)) = min z (X.D.F.M - z)
        rw [sub_sub_cancel, min_comm]
      refine ⟨mem_filter.2 ⟨?_, fd ▸ b', ?_⟩, ?_⟩
      · change X.D.F.M - z ∈ Ioo 0 X.D.F.M
        rw [mem_Ioo]; omega
      · change 2 * z ≠ X.D.F.M at c'
        change 2 * (X.D.F.M - z) ≠ X.D.F.M
        omega
      · unfold Start.at'
        rw [fd]
    refine { range := fun z hz => X.Xn_range ((X.Zset_iff z).1 hz).1, mirror := fun z hz => ?_, mid := fun z hz => ?_ }
    · obtain ⟨a, b'⟩ := (X.Zset_iff z).1 hz
      obtain ⟨m1, m2⟩ := mirror z a
      exact (X.Zset_iff _).2 ⟨m1, m2.trans b'⟩
    · exact (mem_filter.1 ((X.Zset_iff z).1 hz).1).2.2
  · intro d hd
    obtain ⟨a, b', _⟩ := X.avL_free D F Gf hd
    exact Finset.mem_sdiff.2 ⟨a, b'⟩
  · refine (card_le_card (t := {2}) fun d hd => ?_).trans (le_of_eq (card_singleton _))
    obtain ⟨h, n⟩ := Finset.mem_sdiff.1 hd
    exact mem_singleton.2 ((D0r d h).resolve_left n)
  · have h := X.m_le
    have en : X.nV / Xp c X.nV = eps c X.nV * X.nV := by rw [e]; ring
    rw [en] at h
    exact h
  · have h1 : (X.kk:ℝ) ≤ X.Sc.card := by
      exact_mod_cast card_le_card (sdiff_subset (s := X.Sc) (t := X.D.F.E))
    have h2 := X.S_small
    have en : eps c X.nV ^ 12 * X.nV = X.nV / Xp c X.nV ^ 12 := by rw [e, inv_pow]; ring
    change (X.kk:ℝ) ≤ eps c X.nV ^ 12 * X.nV
    rw [en, le_div_iff₀ (pow_pos X0 _)]
    refine le_trans ?_ h2
    exact mul_le_mul h1 (pow_le_pow_right₀ X.large.X1 (by norm_num)) (pow_nonneg X0.le _) (Nat.cast_nonneg _)
  · rw [Y0]
    have h := X.test_R D Gf
    have av : ∀ y ∈ D.sf.avN, TwoStars.h X.D.F.M (wP c X.nV) (zP c X.nV) y / X.n' / D.sf.A y
        = TwoStars.h X.D.F.M (wP c X.nV) (zP c X.nV) y / X.n'
          / (av X.D.F.M c X.nV X.m y - ((X.m:ℝ) - X.kk) * TwoStars.h X.D.F.M (wP c X.nV) (zP c X.nV) y / X.n') := by
      intro y _
      have e2 : D.sf.A y = av X.D.F.M c X.nV X.m y
          - ((X.m:ℝ) - X.kk) * TwoStars.h X.D.F.M (wP c X.nV) (zP c X.nV) y / X.n' := by
        rw [D.A]
        have A0 : (X.S0 ω f).A y = av X.D.F.M c X.nV X.m y := by
          show TwoStars.A0 X.B (false, y) = _
          unfold TwoStars.A0 av Start.cy Start.fold
          rw [if_neg (by simp)]
          show ((X.m:ℝ) + eps c X.nV ^ 12 * X.nV) / nP X.D.F.M c X.nV
              * (1 - (1 - b X.D.F.M (wP c X.nV) (zP c X.nV) (X.D.F.M - min y (X.D.F.M - y))) / 2) = _
          ring
        have s0 : (X.S0 ω f).s = ((X.m:ℝ) + eps c X.nV ^ 12 * X.nV) / X.n' := rfl
        rw [A0, s0, D.s]
        show _ - (_ - _) * TwoStars.h X.D.F.M (wP c X.nV) (zP c X.nV) y = _
        ring
      rw [e2]
    rw [sum_congr rfl av] at h
    exact h
  · intro z z0
    exact X.test_D D z z0
  all_goals
    have rep : ∀ y0 ∈ freeNums (X.WW D) (X.f0 D) \ Z, ∀ d0 ∈ freeLens G (X.WW D) (X.f0 D) \ Z,
        y0 + d0 ≠ X.D.F.M → Rep0 X.B X.Nr y0 d0 := by
      intro y0 hy d0 hd ne
      rw [Y0] at hy
      have r := Yr y0 hy
      have r' := Dr d0 hd
      refine { Me := even, NM := ?_, y00 := r.1, y0M := r.2, d00 := r'.1, d0M := r'.2, ne := ne }
      change 4 * ((X.nV / 8 : ℕ) : ℤ) ≤ X.D.F.M
      change (Fintype.card V : ℤ) ≤ X.D.F.M + 4 at lo
      have : (10:ℤ)^50 ≤ X.D.F.M := M
      have : (100:ℤ) ≤ (10:ℤ)^50 := by norm_num
      unfold nV
      omega
    have one : (1:ℤ) ∈ TwoStars.X X.D.F.M := mem_Ioo.2 ⟨one_pos, by omega⟩
  · intro y0 hy d0 hd ne par
    have R := rep y0 hy d0 hd ne
    have h := X.rep_count D F 0 y0 d0 1 ⟨R, fun _ => par, fun h => absurd h (by decide)⟩ one (far d0 hd)
    refine h.trans (Nat.cast_le.2 (card_le_card fun t ht => ?_))
    obtain ⟨tJ, z, a, b'⟩ := mem_filter.1 ht
    have tT : t ∈ Tset X.D.F.M X.Nr d0 := (mem_filter.1 tJ).1
    refine mem_filter.2 ⟨tT, z t (by exact List.mem_cons_self), z _ ?_, z _ ?_, cherPN ▸ a, cherPN ▸ b'⟩
    · exact List.mem_cons_of_mem _ List.mem_cons_self
    · exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ List.mem_cons_self)
  · intro y0 hy d0 hd ne _
    have R := rep y0 hy d0 hd ne
    have h := X.rep_count D F 1 y0 d0 1 ⟨R, fun h => absurd h (by decide), fun h => absurd h (by decide)⟩ one
      (far d0 hd)
    refine h.trans (Nat.cast_le.2 (card_le_card fun t ht => ?_))
    obtain ⟨tJ, z, a, b'⟩ := mem_filter.1 ht
    have tT : t ∈ Tset X.D.F.M X.Nr d0 := (mem_filter.1 tJ).1
    refine mem_filter.2 ⟨tT, z t (by exact List.mem_cons_self), z _ ?_, cherPN ▸ a, cherPN ▸ b'⟩
    exact List.mem_cons_of_mem _ List.mem_cons_self
  · intro y0 hy d0 hd ne par x hx odd nbad
    have R := rep y0 hy d0 hd ne
    have xX : x ∈ X.B.Xn := X.cherry_range D hx
    have r := X.Xn_range xX
    have h := X.rep_count D F 2 y0 d0 x ⟨R, fun h => absurd h (by decide),
      fun _ => ⟨par, r.1, r.2, odd, nbad⟩⟩ (mem_Ioo.2 r) (far d0 hd)
    refine h.trans (Nat.cast_le.2 (card_le_card fun t ht => ?_))
    obtain ⟨tJ, z, a, b'⟩ := mem_filter.1 ht
    have tT : t ∈ Tset X.D.F.M X.Nr d0 := (mem_filter.1 tJ).1
    refine mem_filter.2 ⟨tT, z t (by exact List.mem_cons_self), z _ ?_, z _ ?_, z _ ?_, cherPN ▸ a, cherPN ▸ b'⟩
    · exact List.mem_cons_of_mem _ List.mem_cons_self
    · exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ List.mem_cons_self)
    · exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ List.mem_cons_self))
  · intro a ha
    have aX : a ∈ X.B.Xn := X.cherry_range D ha
    have r := X.Xn_range aX
    have h := F.cherry a r.1 r.2
    refine le_trans ?_ h
    have xi := X.one_xi
    have h1 : eps c X.nV ^ 2 ≤ (1 - X.B.ξ)^2 := pow_le_pow_left₀ e0.le xi 2
    have h2 : (X.nV:ℝ) / 5 * 2 ≤ (X.B.M:ℝ)/2 - 51 := by
      have c1 : (X.nV:ℝ) ≤ (X.D.F.M:ℝ) + 4 := by
        have : (Fintype.card V : ℤ) ≤ X.D.F.M + 4 := lo
        exact_mod_cast this
      have c2 : (10:ℝ)^60 ≤ X.nV := X.large.n_big
      have c3 : (10:ℝ)^3 ≤ 10^60 := pow_le_pow_right₀ (by norm_num) (by norm_num)
      have c4 : (1000:ℝ) ≤ X.nV := le_trans (by norm_num) (c3.trans c2)
      change _ ≤ (X.D.F.M:ℝ)/2 - 51
      linarith
    have h3 := mul_le_mul h1 h2 (by positivity) (sq_nonneg _)
    change eps c X.nV ^ 2 * X.nV / 5 ≤ _
    linarith

end Ctx

end TwoStars
