import Mathlib
import SmallPower.Choice

/-!
# The plan (section 5 of `small_power_B_31dec.md`): definitions

The sets in families form `W`.  Families are numbered `1, …, m`; the first `mi` have something below them (*inner*).
`p w` is the parent set, `none` when it is in `U*`.  A *level* is a list of intervals `0, …, J i - 1` of `[0, n']`,
each with a parent in the level before; a *clock* is one list of lengths of the finest intervals.
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W]

structure Data (W : Type) [Fintype W] [DecidableEq W] where
  /-- number of families -/
  m : ℕ
  /-- number of inner families -/
  mi : ℕ
  mi_le : mi ≤ m
  fam : W → ℕ
  p : W → Option W
  /-- the number of coordinates of a family -/
  d : ℕ → ℕ
  /-- the coordinates of a set in its own family -/
  u : W → ℕ → ℝ
  s0 : W → ℕ
  s1 : W → ℕ
  e : W → ℕ
  c : W → ℕ
  fam_pos : ∀ w, 1 ≤ fam w ∧ fam w ≤ m
  par_lt : ∀ w v, p w = some v → fam v < fam w ∧ fam v ≤ mi

variable (X : Data W)

namespace Data

/-- number of nodes of a set -/
def s (w : W) : ℕ := X.s0 w + X.s1 w

/-- the family of the parent; `0` for `U*` -/
def cls (w : W) : ℕ := match X.p w with
  | none => 0
  | some v => X.fam v

theorem cls_lt (w : W) : X.cls w < X.fam w := by
  unfold cls
  cases h : X.p w with
  | none => exact (X.fam_pos w).1
  | some v => exact (X.par_lt w v h).1

/-- the sets of family `i` -/
def F (i : ℕ) : Finset W := univ.filter fun w => X.fam w = i

/-- the number of nodes in all sets below `w` -/
noncomputable def mass (w : W) : ℕ :=
  ∑ w' ∈ (univ.filter fun w' => X.p w' = some w).attach, (X.s w'.1 + mass w'.1)
termination_by X.m + 1 - X.fam w
decreasing_by
  have h := (mem_filter.1 w'.2).2
  have := (X.par_lt _ _ h).1
  have := (X.fam_pos w'.1).2
  omega

theorem mass_eq (w : W) :
    X.mass w = ∑ w' ∈ univ.filter (fun w' => X.p w' = some w), (X.s w' + X.mass w') := by
  rw [mass]
  exact sum_attach _ (fun w' => X.s w' + X.mass w')

/-- the number `n'` of nodes in families -/
def total : ℕ := ∑ w, X.s w

end Data

/-! ## Levels and clocks -/

structure St (W : Type) where
  J : ℕ → ℕ
  up : ℕ → ℕ → ℕ
  /-- lengths of the finest intervals -/
  c : ℕ → ℝ
  /-- orientation of a set -/
  sig : W → Bool
  /-- the stretch of its parent family into which it was drafted -/
  a : W → ℕ
  /-- the cell of that stretch -/
  q : W → ℕ
  /-- the interval of its own level into which it was drafted -/
  dint : W → ℕ
  /-- the share -/
  th : W → ℝ

/-- the ancestor at level `i` of the interval `b` of level `ℓ` -/
def anc (up : ℕ → ℕ → ℕ) : ℕ → ℕ → ℕ → ℕ
  | 0, _, b => b
  | ℓ + 1, i, b => if ℓ + 1 ≤ i then b else anc up ℓ i (up (ℓ + 1) b)

variable {W' : Type}

/-- the length, in the clock of `st` (whose finest level is `ℓ`), of the interval `a` of level `i` -/
def Len (st : St W') (ℓ i a : ℕ) : ℝ := ∑ b ∈ (range (st.J ℓ)).filter (fun b => anc st.up ℓ i b = a), st.c b

/-- the time at which the interval `a` of level `i` begins -/
def Start (st : St W') (ℓ i a : ℕ) : ℝ := ∑ a' ∈ range a, Len st ℓ i a'

/-- the parity of an interval: `false` (orientation +) for even ones -/
def parity (j : ℕ) : Bool := decide (j % 2 = 1)

/-- drafted in the last interval with the orientation that has no group there -/
def extra (X : Data W) (st : St W) (w : W) : Prop :=
  st.sig w ≠ parity (st.dint w) ∧ st.dint w + 1 = st.J (X.fam w)

instance (st : St W) (w : W) : Decidable (extra X st w) := by unfold extra; infer_instance

/-- the moment at which a set is placed -/
def grp (X : Data W) (st : St W) (w : W) : ℕ :=
  if st.sig w = parity (st.dint w) then st.dint w
  else if st.dint w + 1 < st.J (X.fam w) then st.dint w + 1 else st.dint w

/-- the part of the child sets of `v` that goes into the stretch `a` -/
def beta (X : Data W) (st : St W) (v : W) (a : ℕ) : ℝ :=
  if extra X st v then (if a + 1 = st.J (X.fam v) then 1 else 0)
  else (if a = grp X st v then st.th v else 0) + (if a + 1 = grp X st v then 1 - st.th v else 0)

/-- the same for the parent of `w`; the sets of `U*` have one stretch -/
def betaP (X : Data W) (st : St W) (w : W) (a : ℕ) : ℝ :=
  match X.p w with
  | none => if a = 0 then 1 else 0
  | some v => beta X st v a

/-- the chance that `w` is drafted with orientation `σ` into the stretch `a` of its parent family -/
noncomputable def kid (X : Data W) (st : St W) (w : W) (σ : Bool) (a : ℕ) : ℝ :=
  match X.p w with
  | none => if a = 0 then 1 / 2 else 0
  | some v => if a + 1 = st.J (X.fam v) then beta X st v a / 2
      else if σ = st.sig v then beta X st v a else 0

/-- the amount of nodes in the lanes out of the families of level `i`, in their stretch `a`, after step `ℓ` -/
noncomputable def amount (X : Data W) (st : St W) (ℓ i a : ℕ) : ℝ :=
  ∑ w ∈ univ.filter (fun w => X.cls w = i),
    betaP X st w a * ((X.s w : ℝ) + if ℓ < X.fam w then (X.mass w : ℝ) else 0)

/-! ## The new clock -/

/-- Divide the time among the intervals of level 1 in proportion to all they contain, each of these among its
intervals of level 2, and so on. -/
noncomputable def newlen (J : ℕ → ℕ) (up : ℕ → ℕ → ℕ) : ℕ → (ℕ → ℕ → ℝ) → ℕ → ℝ
  | 0, w, b => w 0 b
  | ℓ + 1, w, b =>
      newlen J up ℓ (Function.update w ℓ fun a =>
          w ℓ a + ∑ b' ∈ (range (J (ℓ + 1))).filter (fun b' => up (ℓ + 1) b' = a), w (ℓ + 1) b') (up (ℓ + 1) b)
        * w (ℓ + 1) b / ∑ b' ∈ (range (J (ℓ + 1))).filter (fun b' => up (ℓ + 1) b' = up (ℓ + 1) b), w (ℓ + 1) b'

/-! ## One step -/

/-- the parts an interval is cut into -/
noncomputable def cnt (st : St W') (τ : ℝ) (b : ℕ) : ℕ := max 1 ⌊st.c b / τ⌋₊

/-- the next level: every finest interval cut into equal parts -/
noncomputable def refine_ (st : St W') (ℓ : ℕ) (τ : ℝ) : St W' :=
  let J' : ℕ := ∑ b ∈ range (st.J ℓ), cnt st τ b
  let up' : ℕ → ℕ := fun j => ((range (st.J ℓ)).filter fun b => ∑ b' ∈ range (b + 1), cnt st τ b' ≤ j).card
  { st with
    J := Function.update st.J (ℓ + 1) J'
    up := Function.update st.up (ℓ + 1) up'
    c := fun j => st.c (up' j) / cnt st τ (up' j) }

/-- the time of a draft, in the clock of `st` -/
noncomputable def pos (X : Data W) (st : St W) (ℓ N : ℕ) (w : W) (a q : ℕ) : ℝ :=
  Start st ℓ (X.cls w) a + (q + 1 / 2) / N * Len st ℓ (X.cls w) a

/-- the interval of level `ℓ` in which the time `t` lies -/
noncomputable def locate (st : St W') (ℓ : ℕ) (t : ℝ) : ℕ :=
  ((range (st.J ℓ)).filter fun j => Start st ℓ ℓ j + Len st ℓ ℓ j ≤ t).card

/-- an option: orientation, stretch of the parent family, cell -/
abbrev Opt := Bool × ℕ × ℕ

/-- the options as a finite type -/
abbrev Opts (A N : ℕ) := Bool × Fin A × Fin N

def Opts.val {A N : ℕ} (o : Opts A N) : Opt := (o.1, o.2.1.val, o.2.2.val)

/-- the number of the cell of an option along the line -/
def cellNo (N : ℕ) (o : Opt) : ℕ := o.2.1 * N + o.2.2

/-- what the rows count -/
abbrev Coord (d : ℕ) := Fin d ⊕ (Fin d × Fin d) ⊕ Fin 4

/-- the row values of a set; each of absolute value at most one -/
noncomputable def chi (X : Data W) (S L : ℝ) (d : ℕ) (w : W) : Coord d → ℝ
  | .inl k => X.u w k / Real.sqrt L
  | .inr (.inl (k, l)) => X.u w k * X.u w l / L
  | .inr (.inr k) => ![(X.s0 w : ℝ) / S, (X.s1 w : ℝ) / S, (X.e w : ℝ) / S, (X.c w : ℝ) / 2] k

/-- a row: family of the parent, orientation, same orientation as the parent or not, and what is counted -/
abbrev Row (n d : ℕ) := Fin n × Bool × Bool × Coord d

/-- orientation of the parent; `U*` has orientation `+` -/
def psig (X : Data W) (st : St W) (w : W) : Bool :=
  match X.p w with
  | none => false
  | some v => st.sig v

/-- what an option of `w` adds to a row -/
noncomputable def rowVal (X : Data W) (st : St W) (S L : ℝ) (i : ℕ) (w : W) (o : Opt)
    (r : Row i (X.d i)) : ℝ :=
  if X.cls w = r.1.val ∧ o.1 = r.2.1 ∧ (o.1 == psig X st w) = r.2.2.1 then chi X S L (X.d i) w r.2.2.2 else 0

/-- the bound for the error of a row on every beginning of the line -/
noncomputable def chooseErr (N A d : ℕ) : ℝ := 2 * ((Nat.clog 2 (A * N) : ℝ) + 1) ^ 2 * (d + d * d + 4)

/-- a choice of drafts is good when every row is right on every beginning of the line -/
def Good (X : Data W) (st : St W) (S L : ℝ) (N A i : ℕ) (ch : W → Opt) : Prop :=
  (∀ w ∈ X.F i, ch w |>.2.1 < A) ∧ (∀ w ∈ X.F i, (ch w).2.2 < N) ∧
  (∀ w ∈ X.F i, 0 < kid X st w (ch w).1 (ch w).2.1) ∧
  ∀ r : Row i (X.d i), ∀ t : ℕ,
    |(∑ w ∈ X.F i, if cellNo N (ch w) < t then rowVal X st S L i w (ch w) r else 0)
      - ∑ w ∈ X.F i, ∑ o : Opts A N,
          (if cellNo N o.val < t then rowVal X st S L i w o.val r else 0) * (kid X st w o.1 o.2.1 / N)|
      ≤ chooseErr N A (X.d i)

/-- the parameters of the plan -/
structure Par where
  /-- cells per stretch -/
  N : ℕ
  /-- a bound for the number of intervals -/
  A : ℕ
  /-- the number of sets per group and orientation -/
  M : ℕ → ℝ
  S : ℝ
  L : ℝ

/-- the time unit of a family -/
noncomputable def tau (X : Data W) (P : Par) (i : ℕ) : ℝ := 2 * P.M i * X.total / (X.F i).card

/-- the matrix of the group at the moment `j` -/
noncomputable def Gam (X : Data W) (st : St W) (i j : ℕ) : Matrix (Fin (X.d i)) (Fin (X.d i)) ℝ :=
  Matrix.of fun k l => ∑ w ∈ (X.F i).filter (fun w => ¬ extra X st w ∧ grp X st w = j), X.u w k * X.u w l

/-- the sum of `f` over the sets of family `i` with orientation `σ` drafted before the moment `j` -/
noncomputable def Pm (X : Data W) (st : St W) (i : ℕ) (σ : Bool) (j : ℕ) (f : W → ℝ) : ℝ :=
  ∑ w ∈ (X.F i).filter (fun w => st.sig w = σ ∧ st.dint w < j), f w

/-- what the stretch `j` is to receive -/
noncomputable def xm (X : Data W) (st : St W) (i j : ℕ) (f : W → ℝ) : ℝ :=
  Pm X st i (parity j) (j + 1) f - Pm X st i (!parity j) j f

/-- the share of a set, by the formula of the page, cut off to `[0, 1]` -/
noncomputable def share (X : Data W) (st : St W) (i : ℕ) (v : W) : ℝ :=
  if grp X st v = 0 then 1 else
    let j := grp X st v
    let b := Len st i i j / (Len st i i (j - 1) + Len st i i j)
    let w : Fin (X.d i) → ℝ := fun k => xm X st i j (fun z => X.u z k)
      - b * ∑ z ∈ (X.F i).filter (fun z => ¬ extra X st z ∧ grp X st z = j), X.u z k
    max 0 (min 1 (b + (fun k : Fin (X.d i) => X.u v k) ⬝ᵥ ((Gam X st i j)⁻¹.mulVec w)))

/-- the drafts of family `i` recorded in the state -/
noncomputable def record (X : Data W) (st st' : St W) (i N : ℕ) (ch : W → Opt) : St W :=
  { st' with
    sig := fun w => if X.fam w = i then (ch w).1 else st'.sig w
    a := fun w => if X.fam w = i then (ch w).2.1 else st'.a w
    q := fun w => if X.fam w = i then (ch w).2.2 else st'.q w
    dint := fun w => if X.fam w = i then locate st' i (pos X st (i - 1) N w (ch w).2.1 (ch w).2.2)
      else st'.dint w }

/-- **Step `i`** for an inner family: cut, draft, share, and set the clock anew. -/
noncomputable def step (X : Data W) (P : Par) (i : ℕ) (st : St W) : St W :=
  let ch : W → Opt := Classical.epsilon (Good X st P.S P.L P.N P.A i)
  let st1 := record X st (refine_ st (i - 1) (tau X P i)) i P.N ch
  let st2 : St W := { st1 with th := fun v => if X.fam v = i then share X st1 i v else st1.th v }
  { st2 with c := newlen st2.J st2.up i fun l a => amount X st2 i l a }

/-- before the first step: one interval, `[0, n']` -/
noncomputable def st0 (X : Data W) : St W :=
  { J := fun _ => 1, up := fun _ _ => 0, c := fun _ => X.total, sig := fun _ => false, a := fun _ => 0,
    q := fun _ => 0, dint := fun _ => 0, th := fun _ => 1 }

/-- the state after `k` steps -/
noncomputable def run (X : Data W) (P : Par) : ℕ → St W
  | 0 => st0 X
  | k + 1 => step X P (k + 1) (run X P k)

/-! ## What holds with no estimates -/

/-- **(9)**: if every lane uses its amount evenly over its stretch, the density of nodes is one everywhere. -/
theorem newlen_density (J : ℕ → ℕ) (up : ℕ → ℕ → ℕ) (T : ℝ) (T0 : 0 < T) :
    ∀ ℓ (w : ℕ → ℕ → ℝ), (∀ i < ℓ, ∀ b < J (i + 1), up (i + 1) b < J i) → J 0 = 1 → (∀ i a, 0 ≤ w i a) → (∀ b < J ℓ, 0 < w ℓ b) →
      (∀ i < ℓ, ∀ a < J i, ∃ b < J (i + 1), up (i + 1) b = a) →
      (∑ i ∈ range (ℓ + 1), ∑ a ∈ range (J i), w i a) = T →
      (∀ b < J ℓ, 0 < newlen J up ℓ w b) ∧
      (∀ i ≤ ℓ, ∀ a < J i, 0 < ∑ b ∈ (range (J ℓ)).filter (fun b => anc up ℓ i b = a), newlen J up ℓ w b) ∧
      ∀ b < J ℓ, ∑ i ∈ range (ℓ + 1), w i (anc up ℓ i b) /
          (∑ b' ∈ (range (J ℓ)).filter (fun b' => anc up ℓ i b' = anc up ℓ i b), newlen J up ℓ w b') = 1 := by
  intro ℓ
  induction ℓ with
  | zero =>
    intro w _ J0 w0 wpos _ tot
    have h0 : w 0 0 = T := by simpa [J0] using tot
    have one : ∀ b < J 0, b = 0 := fun b hb => by omega
    have r1 : range (J 0) = {0} := by rw [J0, range_one]
    refine ⟨fun b hb => wpos b hb, fun i hi a ha => ?_, fun b hb => ?_⟩
    · obtain rfl : i = 0 := by omega
      obtain rfl := one a ha
      simp [anc, newlen, r1, filter_singleton, h0, T0]
    · obtain rfl := one b hb
      simp [anc, newlen, r1, filter_singleton, h0, T0.ne']
  | succ ℓ ih =>
    intro w hup J0 w0 wpos surj tot
    set w' := Function.update w ℓ fun a =>
      w ℓ a + ∑ b' ∈ (range (J (ℓ + 1))).filter (fun b' => up (ℓ + 1) b' = a), w (ℓ + 1) b' with hw'
    have w'ℓ : ∀ a, w' ℓ a = w ℓ a + ∑ b' ∈ (range (J (ℓ + 1))).filter (fun b' => up (ℓ + 1) b' = a), w (ℓ + 1) b' :=
      fun a => by rw [hw', Function.update_self]
    have w'ne : ∀ i, i ≠ ℓ → w' i = w i := fun i hi => by rw [hw', Function.update_of_ne hi]
    have w'0 : ∀ i a, 0 ≤ w' i a := by
      intro i a
      by_cases hi : i = ℓ
      · subst hi
        rw [w'ℓ]
        exact add_nonneg (w0 _ _) (sum_nonneg fun _ _ => w0 _ _)
      · rw [w'ne i hi]; exact w0 _ _
    have kidpos : ∀ a < J ℓ, 0 < ∑ b' ∈ (range (J (ℓ + 1))).filter (fun b' => up (ℓ + 1) b' = a), w (ℓ + 1) b' := by
      intro a ha
      obtain ⟨b, hb, e⟩ := surj ℓ (by omega) a ha
      exact sum_pos (fun x hx => wpos x (mem_range.1 (mem_filter.1 hx).1))
        ⟨b, mem_filter.2 ⟨mem_range.2 hb, e⟩⟩
    have wpos' : ∀ b < J ℓ, 0 < w' ℓ b := by
      intro b hb
      rw [w'ℓ]
      exact add_pos_of_nonneg_of_pos (w0 _ _) (kidpos b hb)
    have maps : ∀ b ∈ range (J (ℓ + 1)), up (ℓ + 1) b ∈ range (J ℓ) := fun b hb =>
      mem_range.2 (hup ℓ (by omega) b (mem_range.1 hb))
    have tot' : (∑ i ∈ range (ℓ + 1), ∑ a ∈ range (J i), w' i a) = T := by
      rw [← tot, sum_range_succ _ (ℓ + 1), sum_range_succ _ ℓ, sum_range_succ _ ℓ]
      have h1 : ∑ i ∈ range ℓ, ∑ a ∈ range (J i), w' i a = ∑ i ∈ range ℓ, ∑ a ∈ range (J i), w i a :=
        sum_congr rfl fun i hi => by rw [w'ne i (by have := mem_range.1 hi; omega)]
      have h2 : ∑ a ∈ range (J ℓ), w' ℓ a
          = ∑ a ∈ range (J ℓ), w ℓ a + ∑ b ∈ range (J (ℓ + 1)), w (ℓ + 1) b := by
        rw [sum_congr rfl fun a _ => w'ℓ a, sum_add_distrib,
          sum_fiberwise_of_maps_to maps (fun b => w (ℓ + 1) b)]
      rw [h1, h2]; ring
    obtain ⟨p1, p2, p3⟩ := ih w' (fun i hi => hup i (by omega)) J0 w'0 wpos' (fun i hi => surj i (by omega)) tot'
    -- the new length of an interval of level `ℓ + 1`
    have nl : ∀ b, newlen J up (ℓ + 1) w b = newlen J up ℓ w' (up (ℓ + 1) b) * w (ℓ + 1) b /
        ∑ b' ∈ (range (J (ℓ + 1))).filter (fun b' => up (ℓ + 1) b' = up (ℓ + 1) b), w (ℓ + 1) b' :=
      fun b => by rw [newlen]
    have pos1 : ∀ b < J (ℓ + 1), 0 < newlen J up (ℓ + 1) w b := by
      intro b hb
      rw [nl]
      exact div_pos (mul_pos (p1 _ (hup ℓ (by omega) b hb)) (wpos b hb)) (kidpos _ (hup ℓ (by omega) b hb))
    have sib : ∀ a < J ℓ, ∑ b ∈ (range (J (ℓ + 1))).filter (fun b => up (ℓ + 1) b = a), newlen J up (ℓ + 1) w b
        = newlen J up ℓ w' a := by
      intro a ha
      have : ∀ b ∈ (range (J (ℓ + 1))).filter (fun b => up (ℓ + 1) b = a), newlen J up (ℓ + 1) w b
          = newlen J up ℓ w' a * w (ℓ + 1) b /
            ∑ b' ∈ (range (J (ℓ + 1))).filter (fun b' => up (ℓ + 1) b' = a), w (ℓ + 1) b' := by
        intro b hb
        rw [nl, (mem_filter.1 hb).2]
      rw [sum_congr rfl this, ← sum_div, ← mul_sum, mul_div_assoc, div_self (kidpos a ha).ne', mul_one]
    have ancs : ∀ i ≤ ℓ, ∀ b, anc up (ℓ + 1) i b = anc up ℓ i (up (ℓ + 1) b) := by
      intro i hi b
      rw [anc, if_neg (by omega)]
    have ancr : ∀ i ≤ ℓ, ∀ b < J ℓ, anc up ℓ i b < J i := by
      have : ∀ k ≤ ℓ, ∀ i b, i ≤ k → b < J k → anc up k i b < J i := by
        intro k
        induction k with
        | zero =>
          intro _ i b hi hb
          obtain rfl : i = 0 := by omega
          simpa [anc] using hb
        | succ k ihk =>
          intro hk i b hi hb
          rw [anc]
          split
          · next h =>
            obtain rfl : i = k + 1 := by omega
            exact hb
          · exact ihk (by omega) i _ (by omega) (hup k (by omega) b hb)
      exact fun i hi b hb => this ℓ le_rfl i b hi hb
    have down : ∀ i ≤ ℓ, ∀ a, ∑ b ∈ (range (J (ℓ + 1))).filter (fun b => anc up (ℓ + 1) i b = a),
          newlen J up (ℓ + 1) w b
        = ∑ b ∈ (range (J ℓ)).filter (fun b => anc up ℓ i b = a), newlen J up ℓ w' b := by
      intro i hi a
      rw [sum_filter, sum_filter, ← sum_fiberwise_of_maps_to maps]
      refine sum_congr rfl fun c hc => ?_
      have hc' := mem_range.1 hc
      have : ∀ b ∈ (range (J (ℓ + 1))).filter (fun b => up (ℓ + 1) b = c),
          (if anc up (ℓ + 1) i b = a then newlen J up (ℓ + 1) w b else 0)
            = if anc up ℓ i c = a then newlen J up (ℓ + 1) w b else 0 := by
        intro b hb
        rw [ancs i hi, (mem_filter.1 hb).2]
      rw [sum_congr rfl this]
      split
      · exact sib c hc'
      · exact sum_const_zero
    have self : ∀ b, b < J (ℓ + 1) →
        ∑ b' ∈ (range (J (ℓ + 1))).filter (fun b' => anc up (ℓ + 1) (ℓ + 1) b' = b), newlen J up (ℓ + 1) w b'
          = newlen J up (ℓ + 1) w b := by
      intro b hb
      have : (range (J (ℓ + 1))).filter (fun b' => anc up (ℓ + 1) (ℓ + 1) b' = b) = {b} := by
        ext x
        rw [mem_filter, mem_singleton, mem_range, anc, if_pos le_rfl]
        exact ⟨fun h => h.2, fun h => ⟨h ▸ hb, h⟩⟩
      rw [this, sum_singleton]
    have selfℓ : ∀ b, b < J ℓ → ∑ b' ∈ (range (J ℓ)).filter (fun b' => anc up ℓ ℓ b' = b), newlen J up ℓ w' b'
          = newlen J up ℓ w' b := by
      intro b hb
      have idq : ∀ x, anc up ℓ ℓ x = x := by
        intro x
        cases ℓ with
        | zero => rfl
        | succ k => rw [anc, if_pos le_rfl]
      have : (range (J ℓ)).filter (fun b' => anc up ℓ ℓ b' = b) = {b} := by
        ext x
        rw [mem_filter, mem_singleton, mem_range, idq]
        exact ⟨fun h => h.2, fun h => ⟨h ▸ hb, h⟩⟩
      rw [this, sum_singleton]
    refine ⟨pos1, fun i hi a ha => ?_, fun b hb => ?_⟩
    · rcases Nat.lt_or_ge i (ℓ + 1) with c | c
      · rw [down i (by omega)]; exact p2 i (by omega) a ha
      · obtain rfl : i = ℓ + 1 := by omega
        rw [self a ha]; exact pos1 a ha
    · set c := up (ℓ + 1) b with hc
      have hcJ : c < J ℓ := hup ℓ (by omega) b hb
      have h := p3 c hcJ
      rw [sum_range_succ] at h
      have idq : anc up ℓ ℓ c = c := by
        cases hℓ : ℓ with
        | zero => rfl
        | succ k => rw [anc, if_pos le_rfl]
      rw [idq, selfℓ c hcJ, w'ℓ] at h
      rw [sum_range_succ, sum_range_succ]
      have first : ∑ i ∈ range ℓ, w i (anc up (ℓ + 1) i b) /
            (∑ b' ∈ (range (J (ℓ + 1))).filter (fun b' => anc up (ℓ + 1) i b' = anc up (ℓ + 1) i b),
              newlen J up (ℓ + 1) w b')
          = ∑ i ∈ range ℓ, w' i (anc up ℓ i c) /
            (∑ b' ∈ (range (J ℓ)).filter (fun b' => anc up ℓ i b' = anc up ℓ i c), newlen J up ℓ w' b') := by
        refine sum_congr rfl fun i hi => ?_
        have hi' := mem_range.1 hi
        rw [down i hi'.le, ancs i hi'.le, w'ne i (by omega)]
      have aℓ : anc up (ℓ + 1) ℓ b = c := by rw [ancs ℓ le_rfl, ← hc, idq]
      have aℓ1 : anc up (ℓ + 1) (ℓ + 1) b = b := by rw [anc, if_pos le_rfl]
      rw [first, aℓ, aℓ1, down ℓ le_rfl c, selfℓ c hcJ, self b hb]
      have new : w (ℓ + 1) b / newlen J up (ℓ + 1) w b
          = (∑ b' ∈ (range (J (ℓ + 1))).filter (fun b' => up (ℓ + 1) b' = c), w (ℓ + 1) b')
            / newlen J up ℓ w' c := by
        rw [nl, ← hc]
        have h1 := (wpos b hb).ne'
        have h2 := (p1 c hcJ).ne'
        have h3 := (kidpos c hcJ).ne'
        field_simp
      rw [new, add_assoc, ← add_div]
      exact h

/-- the new lengths depend only on the amounts of the levels there are -/
theorem newlen_congr (J : ℕ → ℕ) (up : ℕ → ℕ → ℕ) :
    ∀ ℓ (w w' : ℕ → ℕ → ℝ), (∀ i < ℓ, ∀ b < J (i + 1), up (i + 1) b < J i) →
      (∀ i ≤ ℓ, ∀ a < J i, w i a = w' i a) → ∀ b < J ℓ, newlen J up ℓ w b = newlen J up ℓ w' b := by
  intro ℓ
  induction ℓ with
  | zero => intro w w' _ e b hb; exact e 0 le_rfl b hb
  | succ ℓ ih =>
    intro w w' hup e b hb
    have top : ∀ x ∈ (range (J (ℓ + 1))).filter (fun b' => up (ℓ + 1) b' = up (ℓ + 1) b),
        w (ℓ + 1) x = w' (ℓ + 1) x := fun x hx => e _ le_rfl x (mem_range.1 (mem_filter.1 hx).1)
    rw [newlen, newlen, sum_congr rfl top, e (ℓ + 1) le_rfl b hb]
    congr 2
    refine ih _ _ (fun i hi => hup i (by omega)) (fun i hi a ha => ?_) _ (hup ℓ (by omega) b hb)
    by_cases c : i = ℓ
    · subst c
      rw [Function.update_self, Function.update_self, e i (by omega) a ha]
      exact congrArg _ (sum_congr rfl fun x hx => e _ le_rfl x (mem_range.1 (mem_filter.1 hx).1))
    · rw [Function.update_of_ne c, Function.update_of_ne c, e i (by omega) a ha]

/-- **(6)**: what the groups receive telescopes. -/
theorem sum_xm (X : Data W) (st : St W) (i : ℕ) (f : W → ℝ) (j : ℕ) :
    ∑ q ∈ range j, xm X st i q f = Pm X st i (!parity j) j f := by
  induction j with
  | zero => simp [Pm]
  | succ j ih =>
    rw [sum_range_succ, ih, xm]
    have : (!parity (j + 1)) = parity j := by
      unfold parity
      rcases Nat.mod_two_eq_zero_or_one j with h | h <;>
        simp [h, Nat.add_mod]
    rw [this]; ring

/-- The sets of a group are those drafted in the two intervals at its moment with its orientation. -/
theorem group_sum (X : Data W) (st : St W) (i j : ℕ) (f : W → ℝ)
    (hd : ∀ w ∈ X.F i, st.dint w < st.J i) (hj : j < st.J i) :
    ∑ w ∈ (X.F i).filter (fun w => ¬ extra X st w ∧ grp X st w = j), f w
      = Pm X st i (parity j) (j + 1) f - Pm X st i (parity j) (j - 1) f := by
  have key : ∀ w ∈ X.F i, (¬ extra X st w ∧ grp X st w = j) ↔
      (st.sig w = parity j ∧ st.dint w < j + 1) ∧ ¬ (st.sig w = parity j ∧ st.dint w < j - 1) := by
    intro w hw
    have fw : X.fam w = i := (mem_filter.1 hw).2
    have d := hd w hw
    have flip : ∀ k, parity (k + 1) = !parity k := by
      intro k
      unfold parity
      rcases Nat.mod_two_eq_zero_or_one k with h | h <;> simp [h, Nat.add_mod]
    unfold extra grp
    rw [fw]
    by_cases hs : st.sig w = parity (st.dint w)
    · rw [if_pos hs]
      constructor
      · rintro ⟨-, h⟩
        refine ⟨⟨by rw [hs, h], by omega⟩, fun c => by omega⟩
      · rintro ⟨⟨h1, h2⟩, h3⟩
        have h4 : ¬ st.dint w < j - 1 := fun h => h3 ⟨h1, h⟩
        refine ⟨fun c => c.1 hs, ?_⟩
        rcases (show st.dint w = j ∨ (st.dint w + 1 = j) by omega) with h | h
        · exact h
        · rw [hs, ← h, flip] at h1
          exact absurd h1 (by cases parity (st.dint w) <;> simp)
    · have hs' : st.sig w = parity (st.dint w + 1) := by
        rw [flip]; revert hs; cases st.sig w <;> cases parity (st.dint w) <;> simp
      rw [if_neg hs]
      simp only [ne_eq, hs, not_false_eq_true, true_and]
      by_cases last : st.dint w + 1 < st.J i
      · rw [if_pos last]
        constructor
        · rintro ⟨-, rfl⟩
          exact ⟨⟨hs', by omega⟩, fun h => by omega⟩
        · rintro ⟨⟨h1, h2⟩, h3⟩
          have h4 : ¬ st.dint w < j - 1 := fun h => h3 ⟨h1, h⟩
          refine ⟨by omega, ?_⟩
          rcases (show st.dint w + 1 = j ∨ st.dint w = j by omega) with h | h
          · exact h
          · rw [h] at hs
            exact absurd h1 hs
      · rw [if_neg last]
        constructor
        · rintro ⟨h, -⟩
          exact absurd (show st.dint w + 1 = st.J i by omega) h
        · rintro ⟨⟨h1, h2⟩, h3⟩
          have h4 : ¬ st.dint w < j - 1 := fun h => h3 ⟨h1, h⟩
          exfalso
          rcases (show st.dint w + 1 = j ∨ st.dint w = j by omega) with h | h
          · omega
          · rw [h] at hs
            exact hs h1
  unfold Pm
  rw [eq_sub_iff_add_eq, ← sum_filter_add_sum_filter_not ((X.F i).filter fun w => st.sig w = parity j ∧ st.dint w < j + 1)
    (fun w => st.sig w = parity j ∧ st.dint w < j - 1) f, add_comm]
  congr 1
  · refine sum_congr ?_ fun _ _ => rfl
    ext w
    simp only [mem_filter]
    exact ⟨fun h => ⟨⟨h.1, h.2.1, by have := h.2.2; omega⟩, h.2⟩, fun h => ⟨h.1.1, h.2⟩⟩
  · refine sum_congr ?_ fun _ _ => rfl
    ext w
    rw [mem_filter, mem_filter, mem_filter]
    constructor
    · rintro ⟨hw, h⟩
      exact ⟨⟨hw, ((key w hw).1 h).1⟩, ((key w hw).1 h).2⟩
    · rintro ⟨⟨hw, h1⟩, h2⟩
      exact ⟨hw, (key w hw).2 ⟨h1, h2⟩⟩

/-- **The nodes are all counted once**: the amounts of the levels `0, …, ℓ` add up to `n'`. -/
theorem total_amount (X : Data W) (st : St W) (ℓ : ℕ)
    (one : ∀ w, X.cls w ≤ ℓ → ∑ a ∈ range (st.J (X.cls w)), betaP X st w a = 1) :
    ∑ i ∈ range (ℓ + 1), ∑ a ∈ range (st.J i), amount X st ℓ i a = X.total := by
  have h1 : ∀ i ∈ range (ℓ + 1), ∑ a ∈ range (st.J i), amount X st ℓ i a
      = ∑ w ∈ univ.filter (fun w => X.cls w = i), ((X.s w : ℝ) + if ℓ < X.fam w then (X.mass w : ℝ) else 0) := by
    intro i hi
    unfold amount
    rw [sum_comm]
    refine sum_congr rfl fun w hw => ?_
    have e := (mem_filter.1 hw).2
    rw [← sum_mul, ← e, one w (by have := mem_range.1 hi; omega), one_mul]
  rw [sum_congr rfl h1]
  have h2 : ∑ i ∈ range (ℓ + 1), ∑ w ∈ univ.filter (fun w => X.cls w = i),
        ((X.s w : ℝ) + if ℓ < X.fam w then (X.mass w : ℝ) else 0)
      = ∑ w, if X.cls w ≤ ℓ then ((X.s w : ℝ) + if ℓ < X.fam w then (X.mass w : ℝ) else 0) else 0 := by
    rw [← sum_filter, ← sum_fiberwise_of_maps_to (g := X.cls) (t := range (ℓ + 1))
      (s := univ.filter fun w => X.cls w ≤ ℓ)
      (fun w hw => mem_range.2 (by have := (mem_filter.1 hw).2; omega))]
    refine sum_congr rfl fun i hi => sum_congr ?_ fun _ _ => rfl
    ext w
    simp only [mem_filter, mem_univ, true_and]
    exact ⟨fun h => ⟨by have := mem_range.1 hi; omega, h⟩, fun h => h.2⟩
  rw [h2]
  -- a set not counted here is in the mass of exactly one which is
  have key : ∑ w, (if X.cls w ≤ ℓ then ((X.s w : ℝ) + if ℓ < X.fam w then (X.mass w : ℝ) else 0) else 0)
      = ∑ w, (X.s w : ℝ) := by
    have m1 : ∑ w, (if ℓ < X.fam w then (X.mass w : ℝ) else 0)
        = ∑ w, if ℓ < X.cls w then ((X.s w : ℝ) + X.mass w) else 0 := by
      have : ∀ w, (if ℓ < X.fam w then (X.mass w : ℝ) else 0)
          = ∑ w', if X.p w' = some w then (if ℓ < X.fam w then ((X.s w' : ℝ) + X.mass w') else 0) else 0 := by
        intro w
        rw [← sum_filter]
        split
        · rw [X.mass_eq w]; push_cast; rfl
        · rw [sum_const_zero]
      simp only [this]
      rw [sum_comm]
      refine sum_congr rfl fun w' _ => ?_
      unfold Data.cls
      cases h : X.p w' with
      | none => simp
      | some v =>
        rw [sum_eq_single v]
        · simp
        · intro x _ ne
          rw [if_neg (by simpa using Ne.symm ne)]
        · simp
    have split : ∀ w, (if X.cls w ≤ ℓ then ((X.s w : ℝ) + if ℓ < X.fam w then (X.mass w : ℝ) else 0) else 0)
          + (if ℓ < X.cls w then ((X.s w : ℝ) + X.mass w) else 0)
        = (X.s w : ℝ) + if ℓ < X.fam w then (X.mass w : ℝ) else 0 := by
      intro w
      by_cases h : X.cls w ≤ ℓ
      · rw [if_pos h, if_neg (show ¬ ℓ < X.cls w by omega), add_zero]
      · have := X.cls_lt w
        rw [if_neg h, if_pos (by omega), if_pos (by omega), zero_add]
    have h3 := sum_congr rfl fun w (_ : w ∈ univ) => split w
    rw [sum_add_distrib, sum_add_distrib, ← m1] at h3
    linarith
  rw [key]
  simp [Data.total]

end SmallPower.Plan
