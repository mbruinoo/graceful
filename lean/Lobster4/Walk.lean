import Lobster4.Check

/-!
# The walk over words (note §5): states, one step, covering, and the two certificates

A state says what is known after reading a word `v`: the places `Q` on which the word can already end, and the
automaton nodes `I` (blocks part way through).  `step_valid` is the soundness of one letter (Lemma 5); `checkLong`
and `checkShort` test certificates (Lemma 6 and Machine Lemma B), `long_sound` and `short_sound` say what a
passed test proves.
-/

namespace Lobster4

open List

/-! ## Parity kind (Lemma 4) -/

/-- A spine node of the even colour: all branches single leaves, an even number of them. -/
def isX (b : List Nat) : Bool := b.all (· == 0) && b.length % 2 == 0
/-- A spine node of the odd colour: an odd number of branches, each with an odd number of leaves. -/
def isY (b : List Nat) : Bool := b.all (· % 2 == 1) && b.length % 2 == 1

/-- `0`: X-even, `1`: X-odd, `2`: Y-even, `3`: Y-odd, `4`: never. -/
def kstep (L : Letters) (k l : Nat) : Nat :=
  if k < 2 then (if isX (letter L l) then k + 2 else 4)
  else if k < 4 then (if isY (letter L l) then 1 - (k - 2) else 4)
  else 4

def kind (L : Letters) (v : List Nat) : Nat := v.foldl (kstep L) 0

/-- `1 +` the nodes of the letters of `v`; the tree of `v e` has one node more. -/
def nodes (L : Letters) (v : List Nat) : Nat := 1 + (v.map (wt L)).sum

theorem kind_snoc (L v l) : kind L (v ++ [l]) = kstep L (kind L v) l := by simp [kind, foldl_append]
theorem nodes_snoc (L v l) : nodes L (v ++ [l]) = nodes L v + wt L l := by
  simp [nodes, sum_append] <;> omega

/-! ## One step -/

structure Ctx where
  L : Letters
  A : Auto
  /-- `splits[l]`: pairs of letters that add up to `l` -/
  splits : Array (List (Nat × Nat))
  /-- `subs[l]`: letters that may be part of `l`, fewest branches first -/
  subs : Array (List Nat)

def Ctx.ok (C : Ctx) : Bool :=
  (C.L.head? == some []) &&
  (range C.splits.size).all fun l =>
    (C.splits[l]!).all fun m => (letter C.L m.1 ++ letter C.L m.2).isPerm (letter C.L l)

structure State where
  Q : Nat
  I : List Nat
deriving Inhabited, BEq, Hashable

/-- Every claim of the state is true of the word `v`. -/
def Valid (C : Ctx) (v : List Nat) (s : State) : Prop :=
  (∀ q, s.Q.testBit q = true → Done C.L v q) ∧
  (∀ n ∈ s.I, ∀ z q, Accepts C.A.nodes n z q → Done C.L (v ++ z) q)

def sources (C : Ctx) (s : State) : List Nat :=
  s.I ++ (bits s.Q).filterMap fun p => C.A.roots[p]?

def endsOn0 (C : Ctx) (t m : Nat) : Bool :=
  match child C.A.nodes t m with
  | some c => (fin C.A.nodes c).testBit 0
  | none => false

/-- Add `m` to the letters that can sit on the current spine node with a block ending there on place `0`. -/
def zeroStep (C : Ctx) (src : List Nat) (zs : List Nat) (m : Nat) : List Nat :=
  if zs.contains m then zs
  else if src.any (fun t => endsOn0 C t m) then m :: zs
  else if (C.splits.getD m []).any (fun pr =>
      zs.contains pr.1 && (match C.A.roots[0]? with | some r => endsOn0 C r pr.2 | none => false)) then m :: zs
  else zs

def zeros (C : Ctx) (src : List Nat) (l : Nat) : List Nat :=
  (C.subs.getD l [] ++ C.subs.getD l []).foldl (zeroStep C src) []

def cands (C : Ctx) (s : State) (l : Nat) : List Nat :=
  let src := sources C s
  let zs := zeros C src l
  src.filterMap (fun t => child C.A.nodes t l) ++
  (C.splits.getD l []).filterMap (fun pr =>
    if zs.contains pr.1 then
      match C.A.roots[0]? with | some r => child C.A.nodes r pr.2 | none => none
    else none)

/-- Insert into a strictly increasing list. -/
def ins (x : Nat) : List Nat → List Nat
  | [] => [x]
  | y :: ys => if x < y then x :: y :: ys else if x == y then y :: ys else y :: ins x ys

theorem mem_ins {x y l} (h : y ∈ ins x l) : y = x ∨ y ∈ l := by
  induction l with
  | nil => simp [ins] at h; exact Or.inl h
  | cons a l ih =>
    simp only [ins] at h
    split at h
    · simpa using h
    · split at h
      · exact Or.inr h
      · rcases mem_cons.1 h with h | h
        · exact Or.inr (by simp [h])
        · rcases ih h with h | h
          · exact Or.inl h
          · exact Or.inr (mem_cons_of_mem _ h)

def hasChild (C : Ctx) (n : Nat) : Bool := C.A.nodes[n]!.ch.any (· != 0)

def step (C : Ctx) (s : State) (l : Nat) : State :=
  let cs := cands C s l
  ⟨cs.foldl (fun q c => q ||| fin C.A.nodes c) 0,
   cs.foldl (fun I c => if hasChild C c then ins c I else I) []⟩

/-! ## Soundness of a step (Lemma 5) -/

theorem ctx_splits {C : Ctx} (h : C.ok = true) {l m1 m2} (hm : (m1, m2) ∈ C.splits.getD l []) :
    (letter C.L m1 ++ letter C.L m2).Perm (letter C.L l) := by
  simp only [Ctx.ok, Bool.and_eq_true, all_eq_true, mem_range] at h
  by_cases hl : l < C.splits.size
  · have : C.splits.getD l [] = C.splits[l]! := by simp [Array.getD, hl]
    rw [this] at hm
    exact isPerm_iff.1 (h.2 l hl (m1, m2) hm)
  · simp [Array.getD, hl] at hm

theorem ctx_bare {C : Ctx} (h : C.ok = true) : letter C.L 0 = [] := by
  simp only [Ctx.ok, Bool.and_eq_true, beq_iff_eq] at h
  obtain ⟨h, -⟩ := h
  cases hL : C.L with
  | nil => rfl
  | cons a t => rw [hL] at h; simp at h; simp [letter, h]

theorem src_valid {C : Ctx} (hS : Sound C.L C.A) {v s} (hv : Valid C v s) :
    ∀ t ∈ sources C s, ∀ z q, Accepts C.A.nodes t z q → Done C.L (v ++ z) q := by
  intro t ht z q ha
  simp only [sources, mem_append, mem_filterMap] at ht
  rcases ht with ht | ⟨p, hp, hr⟩
  · exact hv.2 t ht z q ha
  · obtain ⟨hlt, hr⟩ := Array.getElem?_eq_some_iff.1 hr
    have ha' : Accepts C.A.nodes C.A.roots[p]! z q := by
      rw [getElem!_pos C.A.roots p hlt, hr]; exact ha
    obtain ⟨B, hB, hBw, hBp, hBq⟩ := hS.blk p z q hlt ha'
    obtain ⟨S, hSs, hSw, hSq⟩ := hv.1 p (mem_bits.1 hp).2
    obtain ⟨R, hR, hRw, hRq, -⟩ := ring_join hSs hSw hSq hB hBw hBp hBq
    exact ⟨R, hR, hRw, hRq⟩

theorem root0_blk {C : Ctx} (hS : Sound C.L C.A) {r} (hr : C.A.roots[0]? = some r) {z q}
    (ha : Accepts C.A.nodes r z q) : Blk C.L 0 z q := by
  obtain ⟨hlt, hr⟩ := Array.getElem?_eq_some_iff.1 hr
  exact hS.blk 0 z q hlt (by rw [getElem!_pos C.A.roots 0 hlt, hr]; exact ha)

/-- A built word ending on place `0`, and a block on that same spine node: the letters add. -/
theorem done_shared {C : Ctx} {v m1 m2 m w q} (hd : Done C.L (v ++ [m1]) 0) (hb : Blk C.L 0 (m2 :: w) q)
    (hm : (letter C.L m1 ++ letter C.L m2).Perm (letter C.L m)) : Done C.L (v ++ m :: w) q := by
  obtain ⟨S, hS, hSw, hSq⟩ := hd
  obtain ⟨B, hB, hBw, hBp, hBq⟩ := hb
  obtain ⟨R, hR, hRw, hRq, -⟩ :=
    shared_join (v := 0 :: v) hS hSw hSq hB hBw hBp hBq hm
  exact ⟨R, hR, hRw, hRq⟩

theorem zeros_valid {C : Ctx} (hC : C.ok = true) (hS : Sound C.L C.A) {v s} (hv : Valid C v s) (l : Nat) :
    ∀ m ∈ zeros C (sources C s) l, Done C.L (v ++ [m]) 0 := by
  have hsrc := src_valid hS hv
  have step : ∀ zs m, (∀ x ∈ zs, Done C.L (v ++ [x]) 0) →
      ∀ x ∈ zeroStep C (sources C s) zs m, Done C.L (v ++ [x]) 0 := by
    intro zs m h x hx
    unfold zeroStep at hx
    by_cases c0 : zs.contains m = true
    · rw [if_pos c0] at hx; exact h x hx
    rw [if_neg c0] at hx
    by_cases hany : (sources C s).any (fun t => endsOn0 C t m) = true
    · rw [if_pos hany] at hx
      rcases mem_cons.1 hx with e | hx
      · subst e
        obtain ⟨t, ht, he⟩ := any_eq_true.1 hany
        unfold endsOn0 at he
        cases hc : child C.A.nodes t x with
        | none => rw [hc] at he; cases he
        | some c => rw [hc] at he; exact hsrc t ht [x] 0 ⟨c, hc, he⟩
      · exact h x hx
    rw [if_neg hany] at hx
    by_cases hsp : (C.splits.getD m []).any (fun pr =>
        zs.contains pr.1 && (match C.A.roots[0]? with | some r => endsOn0 C r pr.2 | none => false)) = true
    · rw [if_pos hsp] at hx
      rcases mem_cons.1 hx with e | hx
      · subst e
        obtain ⟨pr, hpr, he⟩ := any_eq_true.1 hsp
        rw [Bool.and_eq_true] at he
        obtain ⟨h1, h2⟩ := he
        cases hr : C.A.roots[0]? with
        | none => rw [hr] at h2; cases h2
        | some r =>
          rw [hr] at h2
          simp only [endsOn0] at h2
          cases hc : child C.A.nodes r pr.2 with
          | none => rw [hc] at h2; cases h2
          | some c =>
            rw [hc] at h2
            have hb : Blk C.L 0 [pr.2] 0 := root0_blk hS hr ⟨c, hc, h2⟩
            exact done_shared (h pr.1 (contains_iff_mem.1 h1)) hb (ctx_splits hC hpr)
      · exact h x hx
    rw [if_neg hsp] at hx
    exact h x hx
  have : ∀ (ms zs : List Nat), (∀ x ∈ zs, Done C.L (v ++ [x]) 0) →
      ∀ x ∈ ms.foldl (zeroStep C (sources C s)) zs, Done C.L (v ++ [x]) 0 := by
    intro ms
    induction ms with
    | nil => intro zs h; exact h
    | cons m ms ih => intro zs h; exact ih _ (step zs m h)
  exact this _ [] (by simp)

theorem cands_valid {C : Ctx} (hC : C.ok = true) (hS : Sound C.L C.A) {v s} (hv : Valid C v s) (l : Nat) :
    ∀ c ∈ cands C s l, ∀ z q, Accepts C.A.nodes c z q → Done C.L (v ++ [l] ++ z) q := by
  intro c hc z q ha
  rw [append_assoc]
  simp only [singleton_append]
  unfold cands at hc
  simp only [mem_append, mem_filterMap] at hc
  rcases hc with ⟨t, ht, hc⟩ | ⟨pr, hpr, hc⟩
  · exact src_valid hS hv t ht (l :: z) q ⟨c, hc, ha⟩
  · split at hc
    · rename_i hz
      split at hc
      · rename_i r hr
        have hb : Blk C.L 0 (pr.2 :: z) q := root0_blk hS hr ⟨c, hc, ha⟩
        exact done_shared (zeros_valid hC hS hv l _ (contains_iff_mem.1 hz)) hb (ctx_splits hC hpr)
      · cases hc
    · cases hc

theorem testBit_foldl_or (f : Nat → Nat) (cs : List Nat) (a q : Nat)
    (h : (cs.foldl (fun x c => x ||| f c) a).testBit q = true) :
    a.testBit q = true ∨ ∃ c ∈ cs, (f c).testBit q = true := by
  induction cs generalizing a with
  | nil => exact Or.inl h
  | cons c cs ih =>
    rcases ih _ h with h | ⟨d, hd, h⟩
    · rw [Nat.testBit_or, Bool.or_eq_true] at h
      rcases h with h | h
      · exact Or.inl h
      · exact Or.inr ⟨c, mem_cons_self, h⟩
    · exact Or.inr ⟨d, mem_cons_of_mem _ hd, h⟩

theorem mem_foldl_ins (p : Nat → Bool) (cs I : List Nat) (x : Nat)
    (h : x ∈ cs.foldl (fun I c => if p c then ins c I else I) I) : x ∈ I ∨ x ∈ cs := by
  induction cs generalizing I with
  | nil => exact Or.inl h
  | cons c cs ih =>
    rcases ih _ h with h | h
    · dsimp only at h
      split at h
      · rcases mem_ins h with h | h
        · exact Or.inr (h ▸ mem_cons_self)
        · exact Or.inl h
      · exact Or.inl h
    · exact Or.inr (mem_cons_of_mem _ h)

theorem step_valid {C : Ctx} (hC : C.ok = true) (hS : Sound C.L C.A) {v s} (hv : Valid C v s) (l : Nat) :
    Valid C (v ++ [l]) (step C s l) := by
  have hc := cands_valid hC hS hv l
  constructor
  · intro q hq
    rcases testBit_foldl_or _ _ _ _ hq with h | ⟨c, hm, h⟩
    · simp at h
    · simpa using hc c hm [] q h
  · intro n hn z q ha
    rcases mem_foldl_ins _ _ _ _ hn with h | h
    · simp at h
    · exact hc n h z q ha

def init (C : Ctx) : State := ⟨1, [C.A.troot]⟩

theorem init_valid {C : Ctx} (hC : C.ok = true) (hS : Sound C.L C.A) : Valid C [] (init C) := by
  constructor
  · intro q hq
    have : q = 0 := by
      apply Classical.byContradiction; intro h
      have : (1 : Nat) < 2 ^ q := Nat.one_lt_two_pow h
      simp [init, Nat.testBit_lt_two_pow this] at hq
    subst this
    refine ⟨[⟨0, []⟩], ⟨by simp, ?_, ?_, ?_⟩, ?_, ⟨0, []⟩, rfl, ?_⟩
    · decide
    · decide
    · decide
    · exact ⟨by simp [shape, ctx_bare hC], trivial⟩
    · decide
  · intro n hn z q ha
    simp only [init, mem_singleton] at hn
    subst hn; simpa using hS.done z q ha

/-! ## Covering and the certificates -/

structure Member where
  s : State
  k : Nat
  n : Nat
deriving Inhabited

/-- `m` claims less than the state `s` does. -/
def le (m s : State) : Bool := (m.Q &&& s.Q == m.Q) && m.I.all fun x => s.I.contains x

theorem valid_of_le {C v m s} (h : le m s = true) (hv : Valid C v s) : Valid C v m := by
  simp only [le, Bool.and_eq_true, beq_iff_eq, all_eq_true, contains_iff_mem] at h
  obtain ⟨h1, h2⟩ := h
  refine ⟨fun q hq => hv.1 q ?_, fun n hn => hv.2 n (h2 n hn)⟩
  rw [← h1, Nat.testBit_and, Bool.and_eq_true] at hq
  exact hq.2

/-- Reading `e` gives a place to end. -/
def spells (C : Ctx) (s : State) : Bool := (step C s 0).Q != 0

theorem spells_hasSum {C : Ctx} (hC : C.ok = true) (hS : Sound C.L C.A) {v s} (hv : Valid C v s)
    (h : spells C s = true) : HasSum C.L v := by
  simp only [spells, bne_iff_ne] at h
  obtain ⟨q, hq⟩ := Nat.exists_testBit_of_ne_zero h
  exact Done.hasSum ((step_valid hC hS hv 0).1 q hq)

/-- Lemma 6's test of member `i`. -/
def longAt (C : Ctx) (cert : Array Member) (cover : Nat → Nat → Nat) (i : Nat) : Bool :=
  let m := cert[i]!
  (spells C m.s || decide (m.n ≤ 26) || m.k == 3) &&
  (range C.L.length).all fun l =>
    let j := cover i l
    let c := cert[j]!
    decide (j < cert.size) && le c.s (step C m.s l) &&
    (c.k == kstep C.L m.k l || c.k == 4) && decide (min 28 (m.n + wt C.L l) ≤ c.n)

def checkLong (C : Ctx) (cert : Array Member) (start : Nat) (cover : Nat → Nat → Nat) : Bool :=
  decide (start < cert.size) && le cert[start]!.s (init C) && cert[start]!.k == 0 && decide (1 ≤ cert[start]!.n) &&
  (range cert.size).all (longAt C cert cover)

/-- **Lemma 6.**  A certificate that passes proves: every word is built, or short, or a parity word. -/
theorem long_sound {C : Ctx} (hC : C.ok = true) (hS : Sound C.L C.A) {cert start cover}
    (h : checkLong C cert start cover = true) (v : List Nat) (hv : ∀ l ∈ v, l < C.L.length) :
    HasSum C.L v ∨ nodes C.L v ≤ 26 ∨ kind C.L v = 3 := by
  simp only [checkLong, Bool.and_eq_true, decide_eq_true_eq, all_eq_true, mem_range, beq_iff_eq] at h
  obtain ⟨⟨⟨⟨hstart, hle⟩, hk⟩, hn⟩, hall⟩ := h
  let Inv (u : List Nat) (i : Nat) : Prop :=
    i < cert.size ∧ Valid C u cert[i]!.s ∧ (cert[i]!.k = kind C.L u ∨ cert[i]!.k = 4) ∧
      min 28 (nodes C.L u) ≤ cert[i]!.n
  have walk : ∀ (z u : List Nat) i, (∀ l ∈ z, l < C.L.length) → Inv u i → ∃ j, Inv (u ++ z) j := by
    intro z
    induction z with
    | nil => intro u i _ hi; exact ⟨i, by simpa using hi⟩
    | cons l z ih =>
      intro u i hz ⟨hi, hva, hki, hni⟩
      have := hall i hi
      simp only [longAt, Bool.and_eq_true, all_eq_true, mem_range, decide_eq_true_eq, Bool.or_eq_true,
        beq_iff_eq] at this
      obtain ⟨⟨⟨hj, hcle⟩, hck⟩, hcn⟩ := this.2 l (hz l mem_cons_self)
      have : Inv (u ++ [l]) (cover i l) := by
        refine ⟨hj, valid_of_le hcle (step_valid hC hS hva l), ?_, ?_⟩
        · rw [kind_snoc]
          rcases hki with hki | hki
          · rw [← hki]; exact hck
          · rw [hki] at hck
            have : kstep C.L 4 l = 4 := by simp [kstep]
            rw [this] at hck
            exact Or.inr (by rcases hck with h | h <;> exact h)
        · rw [nodes_snoc]; omega
      obtain ⟨j, hj⟩ := ih (u ++ [l]) _ (fun x hx => hz x (mem_cons_of_mem _ hx)) this
      exact ⟨j, by simpa using hj⟩
  have h0 : Inv [] start := by
    refine ⟨hstart, valid_of_le hle (init_valid hC hS), Or.inl (by simpa [kind] using hk), ?_⟩
    simp [nodes]; omega
  obtain ⟨j, hj, hva, hkj, hnj⟩ := walk v [] start hv h0
  simp only [nil_append] at hva hkj hnj
  have := hall j hj
  simp only [longAt, Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq, beq_iff_eq] at this
  rcases this.1 with (h | h) | h
  · exact Or.inl (spells_hasSum hC hS hva h)
  · right; left; omega
  · right; right
    rcases hkj with h' | h' <;> omega

/-! ### The short words (Machine Lemma B) -/

/-- `m` claims less than the state `s` with kind `k` and `n` nodes, and was tested with no more nodes. -/
def covS (m : Member) (s : State) (k n : Nat) : Bool := le m.s s && (m.k == k || m.k == 4) && decide (m.n ≤ n)

def shortAt (C : Ctx) (cert : Array Member) (cover : Nat → Nat → Nat) (i : Nat) : Bool :=
  let m := cert[i]!
  (spells C m.s || m.k == 3) &&
  (range C.L.length).all fun l =>
    if m.n + wt C.L l ≤ 26 then
      decide (cover i l < cert.size) && covS cert[cover i l]! (step C m.s l) (kstep C.L m.k l) (m.n + wt C.L l)
    else true

def checkClean (C : Ctx) (cert : Array Member) (cover : Nat → Nat → Nat) : Bool :=
  (range cert.size).all (shortAt C cert cover)

/-- Every word from `v` on with at most 26 in `nodes` is built, or a parity word, or in `missed`. -/
def Short (C : Ctx) (missed : List (List Nat)) (v : List Nat) : Prop :=
  ∀ z : List Nat, (∀ l ∈ z, l < C.L.length) → nodes C.L (v ++ z) ≤ 26 →
    HasSum C.L (v ++ z) ∨ kind C.L (v ++ z) = 3 ∨ v ++ z ∈ missed

theorem clean_sound {C : Ctx} (hC : C.ok = true) (hS : Sound C.L C.A) {cert cover}
    (h : checkClean C cert cover = true) (missed : List (List Nat)) :
    ∀ (i : Nat) (v : List Nat), i < cert.size → Valid C v cert[i]!.s → (cert[i]!.k = kind C.L v ∨ cert[i]!.k = 4) →
      cert[i]!.n ≤ nodes C.L v → Short C missed v := by
  simp only [checkClean, all_eq_true, mem_range] at h
  intro i v hi hva hk hn z
  induction z generalizing i v with
  | nil =>
    intro _ _
    rw [append_nil]
    have := h i hi
    simp only [shortAt, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq] at this
    rcases this.1 with h' | h'
    · exact Or.inl (spells_hasSum hC hS hva h')
    · exact Or.inr (Or.inl (by omega))
  | cons l z ih =>
    intro hz hsize
    have := h i hi
    simp only [shortAt, Bool.and_eq_true, all_eq_true, mem_range] at this
    have := this.2 l (hz l mem_cons_self)
    have hsz : nodes C.L (v ++ [l]) ≤ nodes C.L (v ++ l :: z) := by
      simp [nodes, sum_append] <;> omega
    rw [nodes_snoc] at hsz
    rw [if_pos (by omega)] at this
    simp only [covS, Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq, beq_iff_eq] at this
    obtain ⟨hj, ⟨hcle, hck⟩, hcn⟩ := this
    have key := ih (cover i l) (v ++ [l]) hj (valid_of_le hcle (step_valid hC hS hva l)) (by
        rw [kind_snoc]
        rcases hk with hk | hk
        · rw [← hk]; exact hck
        · rw [hk] at hck
          have : kstep C.L 4 l = 4 := by simp [kstep]
          rw [this] at hck
          exact Or.inr (by rcases hck with h | h <;> exact h))
      (by rw [nodes_snoc]; omega)
      (fun x hx => hz x (mem_cons_of_mem _ hx)) (by simpa using hsize)
    simpa using key

/-- The words not covered by a clean member are walked one by one. -/
def explore (C : Ctx) (cert : Array Member) (find : State → Nat → Nat → Nat) (missed : List (List Nat)) :
    Nat → List Nat → State → Nat → Nat → Bool
  | 0, _, _, _, _ => false
  | fuel + 1, v, s, k, n =>
    let j := find s k n
    (decide (j < cert.size) && covS cert[j]! s k n) ||
    ((spells C s || k == 3 || missed.contains v) &&
      (range C.L.length).all fun l =>
        if n + wt C.L l ≤ 26 then
          explore C cert find missed fuel (v ++ [l]) (step C s l) (kstep C.L k l) (n + wt C.L l)
        else true)

theorem explore_sound {C : Ctx} (hC : C.ok = true) (hS : Sound C.L C.A) {cert cover}
    (h : checkClean C cert cover = true) (find missed) :
    ∀ fuel v s k n, Valid C v s → k = kind C.L v → n = nodes C.L v →
      explore C cert find missed fuel v s k n = true → Short C missed v := by
  intro fuel
  induction fuel with
  | zero => intro v s k n _ _ _ h; simp [explore] at h
  | succ fuel ih =>
    intro v s k n hva hk hn he
    simp only [explore, Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at he
    rcases he with ⟨hj, hc⟩ | ⟨hg, hch⟩
    · simp only [covS, Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq, beq_iff_eq] at hc
      obtain ⟨⟨hcle, hck⟩, hcn⟩ := hc
      exact clean_sound hC hS h missed _ v hj (valid_of_le hcle hva) (hk ▸ hck) (hn ▸ hcn)
    · intro z hz hsize
      cases z with
      | nil =>
        rw [append_nil]
        rcases hg with (h' | h') | h'
        · exact Or.inl (spells_hasSum hC hS hva h')
        · exact Or.inr (Or.inl (by rw [← hk]; exact beq_iff_eq.1 h'))
        · right; right; exact contains_iff_mem.1 h'
      | cons l z =>
        simp only [all_eq_true, mem_range] at hch
        have := hch l (hz l mem_cons_self)
        have hsz : nodes C.L (v ++ [l]) ≤ nodes C.L (v ++ l :: z) := by
          simp [nodes, sum_append] <;> omega
        rw [nodes_snoc] at hsz
        rw [if_pos (by omega)] at this
        have key := ih (v ++ [l]) _ _ _ (step_valid hC hS hva l) (by rw [kind_snoc, hk])
          (by rw [nodes_snoc, hn]) this z (fun x hx => hz x (mem_cons_of_mem _ hx)) (by simpa using hsize)
        simpa using key

end Lobster4
