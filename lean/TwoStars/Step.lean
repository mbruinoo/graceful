import TwoStars.FolRun
import TwoStars.Fol

/-!
# What Lemma 5 needs at a state of the run, from the values of the tests
-/

open Finset

namespace TwoStars

open Env State

variable {S0 : State} {G0 : Finset ℤ} {S : State} {C : Piece} {P e : ℝ} {r : ℕ} [Nonempty (Env.Num S.env)]

/-- the numbers of `S` next to the piece -/
def nbrs (C : Piece) (r : ℕ) : List ℤ := C.tch 0 ++ (if r < C.size then C.tch r else [])

/-- the lengths that would land on an edge to `S` -/
def XcOf (M : ℤ) (C : Piece) (r : ℕ) : Finset ℤ := (nbrs C r).toFinset ∪ (nbrs C r).toFinset.image (fun g => M - g)

structure Shape2 (G0 : Finset ℤ) (C : Piece) (r : ℕ) : Prop where
  tch : ∀ j, C.tch j ∈ opts G0
  size : 0 < C.size
  others : ∀ j, 0 < j → j < C.size → j ≠ r → C.tch j = []
  second : r < C.size → 0 < r ∧ (C.tch 0).length ≤ 1 ∧ (C.tch r).length ≤ 1

theorem card_Xc {M : ℤ} (H : Shape2 G0 C r) : (XcOf M C r).card ≤ 4 := by
  have l : (nbrs C r).length ≤ 2 := by
    unfold nbrs
    rw [List.length_append]
    split
    · next c => have := H.second c; omega
    · have := (opts_len G0 (H.tch 0)).1
      simp only [List.length_nil]
      omega
  have a : (nbrs C r).toFinset.card ≤ 2 := (List.toFinset_card_le _).trans l
  unfold XcOf
  refine (card_union_le _ _).trans ?_
  have := card_image_le (s := (nbrs C r).toFinset) (f := fun g => M - g)
  omega

theorem tch_nbrs (H : Shape2 G0 C r) {p : ℕ} (hp : p < C.size) : C.tch p ∈ opts G0 ∧ ∀ g ∈ C.tch p, g ∈ nbrs C r := by
  refine ⟨H.tch p, fun g hg => ?_⟩
  unfold nbrs
  rw [List.mem_append]
  by_cases p0 : p = 0
  · exact Or.inl (p0 ▸ hg)
  by_cases pr : p = r
  · refine Or.inr ?_
    subst pr
    rw [if_pos hp]; exact hg
  · rw [H.others p (by omega) hp pr] at hg
    cases hg

/-- **the facts at a good time** -/
theorem good5_of (R : Room S0.M S0.w S0.z) (wz : 4 * S0.z + 8 ≤ S0.w) (z1 : 1 ≤ S0.z) (n0 : 0 < S0.n')
    (total : S0.n' = ∑ x ∈ X S0.M, h S0.M S0.w S0.z x) (I : Inv S0 G0 S P)
    (e0 : 0 ≤ e) (e1 : e ≤ 1 / 40000) (P1 : 1 ≤ P) (excl : 16 * P ^ 4 ≤ (4 * e) * S0.z)
    (H : Shape2 G0 C r) (close : ∀ t : Tc S0 G0, |(coreT S0 G0 t).ev S - coreφ S0 G0 t| ≤ e)
    (small : 4 * (C.size:ℝ) ≤ S.n' * S.s) :
    Good5 S C (4 * e) P r (XcOf S.M C r) := by
  have T := time_of S0 G0 S C e P r R wz z1 n0 total I e0 e1 P1 excl (fun j _ => H.tch j) H.tch H.size H.others
    H.second close
  refine
    { time := T
      nd := (opts_len G0 (H.tch 0)).2.1
      avN := I.avN, avL := I.avL, A0 := I.A0, s0 := I.s0
      Xc4 := card_Xc H
      H := fun l lm lx p hp => ?_
      cher := I.cher, hs := I.hs, small := small }
  have a := I.avL l lm
  have hgs := (tch_nbrs H hp).1
  have nx : l ∉ C.tch p ∧ S0.M - l ∉ C.tch p := by
    refine ⟨fun c => lx ?_, fun c => lx ?_⟩
    · exact mem_union_left _ (List.mem_toFinset.2 ((tch_nbrs H hp).2 _ c))
    · refine mem_union_right _ (mem_image.2 ⟨S0.M - l, List.mem_toFinset.2 ((tch_nbrs H hp).2 _ c), ?_⟩)
      rw [I.M]; ring
  have zl : ¬ S0.M - l ≤ S0.z := by rw [← I.M, ← I.z]; exact not_le.2 a.2
  have lX : l ∈ X S0.M := by
    unfold X
    rw [mem_Ioo, ← I.M]
    have z0 : (0:ℤ) ≤ S0.z := R.z0
    rw [← I.z] at z0
    exact ⟨a.1, by have := a.2; omega⟩
  have c := close (⟨C.tch p, hgs⟩, .inr (.inr (.inl ⟨l, lX⟩)))
  have no : ¬ (l ∈ C.tch p ∨ S0.M - l ∈ C.tch p ∨ S0.M - l ≤ S0.z) := by
    rintro (h | h | h)
    exacts [nx.1 h, nx.2 h, zl h]
  have c1 : coreT S0 G0 (⟨C.tch p, hgs⟩, .inr (.inr (.inl ⟨l, lX⟩))) = testH S0 l (C.tch p) := if_neg no
  have c2 : coreφ S0 G0 (⟨C.tch p, hgs⟩, .inr (.inr (.inl ⟨l, lX⟩))) = 2 := if_neg no
  rw [c1, c2, ← (coreT_congr S0 S I.M I.w I.z I.n' _).2.2.1, testH_ev S l a.1] at c
  show |S.env.Ht l (C.tch p) - 2| ≤ 4 * e * 2
  exact c.trans (by linarith)

theorem facts_of {T₁ : Type} {J : T₁ → Type} [∀ t, DecidableEq (J t)] {T₂ : Type}
    (s : State) (i : ℕ) (Cs : ℕ → Piece) (Q σ : ℝ) (e' : ℝ)
    [Nonempty {x : ℤ // x ∈ X s.M}] [Nonempty (Env.Num s.env)]
    (core : (t : T₁) → CTest (J t)) (fol : T₂ → Tst) (r : ℕ)
    (good : Good5 s (Cs i) e' P r (XcOf s.M (Cs i) r))
    (folok : ∀ t, (∀ j ∈ (fol t).J, ∀ f ∈ (fol t).F j, f.2 = true)
      ∨ ∃ Φ : CTest ℤ, fol t = asTst Φ)
    (nb : ℕ) (hnb : 4 ≤ nb) (Sh : Shape2 G0 (Cs i) r) :
    Facts s.M Cs s i core fol e' P Q σ r (XcOf s.M (Cs i) r)
      ((XcOf s.M (Cs i) r).image (fun l => ((true, l) : Elem))) nb := by
  refine
    { good := good
      coreBad := fun t j _ i0 nb' => coreBad_ok s _ _ i0 nb'
      folBad := fun t j hj f hf nb' f2 v => ?_
      bads := card_image_le.trans ((card_Xc Sh).trans hnb) }
  rcases folok t with all | ⟨Φ, eΦ⟩
  · rw [all j hj f hf] at f2
    exact Bool.noConfusion f2
  · rw [eΦ] at hj hf
    exact asTst_bad Φ _ j hj f hf nb' f2 v

end TwoStars
