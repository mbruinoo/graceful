import ThreeSteps.Theorem
import Graceful.Defs

/-!
# README §43.7 for graphs

`tree L v` is the tree of the word `v e` as a `SimpleGraph`; `theorem_43_7_graph` says when it has an α-labelling
(`GT.IsAlpha` of `Graceful.Defs`: graceful, and some number separates the two ends of every edge).
-/

namespace ThreeSteps

open List SimpleGraph

variable (L : Letters)

/-- For every node, in the order of the items (spine node, then each branch node, each of its children and their
leaves): its colour and the node it hangs on.  `col` is the colour of the current spine node, `i` the index of the
next node, `sp`, `br`, `ch` the current spine node, branch node and child. -/
def nodesOf : List Nat → Bool → Bool → Nat → Nat → Nat → Nat → List (Bool × Option Nat)
  | [], _, _, _, _, _, _ => []
  | 0 :: ks, col, first, i, sp, br, ch =>
    (!col, if first then none else some sp) :: nodesOf ks (!col) false (i + 1) i br ch
  | 1 :: ks, col, first, i, sp, _, ch => (!col, some sp) :: nodesOf ks col first (i + 1) sp i ch
  | 2 :: ks, col, first, i, sp, br, _ => (col, some br) :: nodesOf ks col first (i + 1) sp br i
  | _ :: ks, col, first, i, sp, br, ch => (!col, some ch) :: nodesOf ks col first (i + 1) sp br ch

def kinds (L : Letters) (v : List Nat) : List Nat := (0 :: (v ++ [0])).flatMap (kindsOfLetter L)

def nodeList (L : Letters) (v : List Nat) : List (Bool × Option Nat) :=
  nodesOf (kinds L v) true true 0 (kinds L v).length (kinds L v).length (kinds L v).length

def parent (L : Letters) (v : List Nat) (i : Nat) : Option Nat := (nodeList L v).getD i (false, none) |>.2
def colour (L : Letters) (v : List Nat) (i : Nat) : Bool := (nodeList L v).getD i (false, none) |>.1

theorem length_nodesOf (ks col first i sp br ch) : (nodesOf ks col first i sp br ch).length = ks.length := by
  induction ks generalizing col first i sp br ch with
  | nil => rfl
  | cons k ks ih =>
    match k with
    | 0 => simp [nodesOf, ih]
    | 1 => simp [nodesOf, ih]
    | 2 => simp [nodesOf, ih]
    | n + 3 => simp [nodesOf, ih]

/-- The number of nodes of the tree. -/
def order (L : Letters) (v : List Nat) : Nat := (kinds L v).length

theorem length_nodeList (L v) : (nodeList L v).length = order L v := length_nodesOf ..

/-- The tree of the word `v e`: each node is joined to the node it hangs on. -/
def tree (L : Letters) (v : List Nat) : SimpleGraph (Fin (order L v)) where
  Adj a b := a ≠ b ∧ (parent L v a.1 = some b.1 ∨ parent L v b.1 = some a.1)
  symm := ⟨fun _ _ h => ⟨h.1.symm, h.2.symm⟩⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

instance (L v) : DecidableRel (tree L v).Adj := fun a b => by unfold tree; infer_instance

/-! ## Every node but the first hangs on an earlier node of the other colour -/

/-- In the list `N`, node `i` (if not the first) hangs on an earlier node of the other colour. -/
def Hangs (N : List (Bool × Option Nat)) (i : Nat) : Prop :=
  ∃ p < i, (N.getD i (false, none)).2 = some p ∧ (N.getD p (false, none)).1 = !(N.getD i (false, none)).1

/-- The list of kinds of a word, read with the state "a spine node has been seen", "a branch since then", "a child
since then". -/
def WF : List Nat → Bool → Bool → Bool → Prop
  | [], _, _, _ => True
  | 0 :: ks, _, _, _ => WF ks true false false
  | 1 :: ks, s, _, _ => s = true ∧ WF ks s true false
  | 2 :: ks, s, b, _ => b = true ∧ WF ks s b true
  | _ :: ks, s, b, c => c = true ∧ WF ks s b c

theorem wf_replicate (k : Nat) (ks : List Nat) (s b : Bool) (h : WF ks s b true) : WF (replicate k 3 ++ ks) s b true := by
  induction k with
  | zero => simpa using h
  | succ k ih => exact ⟨rfl, ih⟩

theorem wf_children (cs : List Nat) (ks : List Nat) (s : Bool) (h : ∀ c, WF ks s true c) (c : Bool) :
    WF ((cs.flatMap fun k => 2 :: replicate k 3) ++ ks) s true c := by
  induction cs generalizing c with
  | nil => exact h c
  | cons k cs ih =>
    simp only [flatMap_cons, cons_append, append_assoc]
    exact ⟨rfl, wf_replicate _ _ _ _ (ih true)⟩

theorem wf_brs (bs : List (List Nat)) (ks : List Nat) (h : ∀ b c, WF ks true b c) (b c : Bool) :
    WF ((bs.flatMap kindsOfBr) ++ ks) true b c := by
  induction bs generalizing b c with
  | nil => exact h b c
  | cons cs bs ih =>
    simp only [flatMap_cons, kindsOfBr, cons_append, append_assoc]
    exact ⟨rfl, wf_children _ _ _ (fun c => ih true c) _⟩

theorem wf_word (L : Letters) (w : List Nat) (s b c : Bool) (h : w ≠ []) :
    WF (w.flatMap (kindsOfLetter L)) s b c := by
  have : ∀ (w : List Nat) (b c : Bool), WF (w.flatMap (kindsOfLetter L)) true b c := by
    intro w
    induction w with
    | nil => intro b c; trivial
    | cons l w ih =>
      intro b c
      simp only [flatMap_cons, kindsOfLetter, cons_append]
      exact wf_brs _ _ ih _ _
  cases w with
  | nil => exact absurd rfl h
  | cons l w =>
    simp only [flatMap_cons, kindsOfLetter, cons_append]
    exact wf_brs _ _ (this w) _ _

theorem hangs_go (ks : List Nat) :
    ∀ (pre : List (Bool × Option Nat)) (col first : Bool) (sp br ch : Nat) (s b c : Bool),
      WF ks s b c → (first = !s) → (pre = [] → s = false) → (s = false → pre = []) →
      (s = true → sp < pre.length ∧ (pre.getD sp (false, none)).1 = col) →
      (b = true → br < pre.length ∧ (pre.getD br (false, none)).1 = !col) →
      (c = true → ch < pre.length ∧ (pre.getD ch (false, none)).1 = col) →
      (s = false → b = false) → (b = false → c = false) → (pre = [] → ks.head? = some 0 ∨ ks = []) →
      (∀ i, 0 < i → i < pre.length → Hangs pre i) →
      ∀ i, 0 < i → i < (pre ++ nodesOf ks col first pre.length sp br ch).length →
        Hangs (pre ++ nodesOf ks col first pre.length sp br ch) i := by
  induction ks with
  | nil => intro pre col first sp br ch s b c _ _ _ _ _ _ _ _ _ _ hp; simpa [nodesOf] using hp
  | cons k ks ih =>
    intro pre col first sp br ch s b c hwf hfirst hps hsp hs hb hc hsb hbc hhead hp
    have old : ∀ (n : Bool × Option Nat) (j : Nat), j < pre.length →
        (pre ++ [n]).getD j (false, none) = pre.getD j (false, none) := by
      intro n j hj; simp [getD_eq_getElem?_getD, getElem?_append_left hj]
    have new : ∀ (n : Bool × Option Nat), (pre ++ [n]).getD pre.length (false, none) = n := by
      intro n; simp [getD_eq_getElem?_getD]
    have keep : ∀ (n : Bool × Option Nat), (pre = [] ∨ ∃ q < pre.length, n.2 = some q ∧ (pre.getD q (false, none)).1 = !n.1) →
        ∀ i, 0 < i → i < (pre ++ [n]).length → Hangs (pre ++ [n]) i := by
      intro n hn i hi hlt
      by_cases h : i < pre.length
      · obtain ⟨p, hp1, hp2, hp3⟩ := hp i hi h
        refine ⟨p, hp1, ?_, ?_⟩
        · rw [old n i h]; exact hp2
        · rw [old n i h, old n p (by omega)]; exact hp3
      · have hi' : i = pre.length := by simp at hlt; omega
        rcases hn with hn | ⟨q, hq1, hq2, hq3⟩
        · subst hn; simp at hi'; omega
        · subst hi'
          exact ⟨q, hq1, by rw [new]; exact hq2, by rw [new, old n q hq1]; exact hq3⟩
    have step : ∀ (n : Bool × Option Nat) (rest : List (Bool × Option Nat)),
        pre ++ n :: rest = (pre ++ [n]) ++ rest := by intros; simp
    have lenstep : ∀ n : Bool × Option Nat, (pre ++ [n]).length = pre.length + 1 := by simp
    have ne : ∀ n : Bool × Option Nat, pre ++ [n] ≠ [] := by simp
    have old' : ∀ (n : Bool × Option Nat) (j : Nat) (x : Bool), j < pre.length → (pre.getD j (false, none)).1 = x →
        j < (pre ++ [n]).length ∧ ((pre ++ [n]).getD j (false, none)).1 = x := by
      intro n j x h1 h2
      exact ⟨by simp; omega, by rw [old _ _ h1]; exact h2⟩
    have new' : ∀ (n : Bool × Option Nat), pre.length < (pre ++ [n]).length ∧
        ((pre ++ [n]).getD pre.length (false, none)).1 = n.1 := by
      intro n; exact ⟨by simp, by rw [new]⟩
    match k, hwf, hhead with
    | 0, hwf, _ =>
      simp only [nodesOf]
      rw [step, ← lenstep (!col, if first then none else some sp)]
      refine ih _ (!col) false pre.length br ch true false false hwf rfl (fun h => absurd h (ne _)) (by simp)
        (fun _ => new' _) (by simp) (by simp) (by simp) (by simp) (fun h => absurd h (ne _)) (keep _ ?_)
      cases hs' : s
      · exact Or.inl (hsp hs')
      · obtain ⟨h1, h2⟩ := hs hs'
        exact Or.inr ⟨sp, h1, by simp [hfirst, hs'], by simp [← getD_eq_getElem?_getD, h2]⟩
    | 1, hwf, _ =>
      obtain ⟨hs', hwf⟩ := hwf
      obtain ⟨h1, h2⟩ := hs hs'
      simp only [nodesOf]
      rw [step, ← lenstep (!col, some sp)]
      exact ih _ col first sp pre.length ch s true false hwf hfirst (fun h => absurd h (ne _)) (by simp [hs'])
        (fun _ => old' _ _ _ h1 h2) (fun _ => new' _) (by simp) (by simp [hs']) (by simp) (fun h => absurd h (ne _))
        (keep _ (Or.inr ⟨sp, h1, rfl, by simp [← getD_eq_getElem?_getD, h2]⟩))
    | 2, hwf, _ =>
      obtain ⟨hb', hwf⟩ := hwf
      obtain ⟨h1, h2⟩ := hb hb'
      have hs' : s = true := by
        cases hs' : s
        · rw [hsb hs'] at hb'; cases hb'
        · rfl
      obtain ⟨h3, h4⟩ := hs hs'
      simp only [nodesOf]
      rw [step, ← lenstep (col, some br)]
      exact ih _ col first sp br pre.length s b true hwf hfirst (fun h => absurd h (ne _)) (by simp [hs'])
        (fun _ => old' _ _ _ h3 h4) (fun _ => old' _ _ _ h1 h2) (fun _ => new' _) hsb (by simp [hb'])
        (fun h => absurd h (ne _)) (keep _ (Or.inr ⟨br, h1, rfl, h2⟩))
    | n + 3, hwf, _ =>
      obtain ⟨hc', hwf⟩ := hwf
      obtain ⟨h1, h2⟩ := hc hc'
      have hb' : b = true := by
        cases hb' : b
        · rw [hbc hb'] at hc'; cases hc'
        · rfl
      have hs' : s = true := by
        cases hs' : s
        · rw [hsb hs'] at hb'; cases hb'
        · rfl
      obtain ⟨h3, h4⟩ := hs hs'
      obtain ⟨h5, h6⟩ := hb hb'
      simp only [nodesOf]
      rw [step, ← lenstep (!col, some ch)]
      exact ih _ col first sp br ch s b c hwf hfirst (fun h => absurd h (ne _)) (by simp [hs'])
        (fun _ => old' _ _ _ h3 h4) (fun _ => old' _ _ _ h5 h6) (fun _ => old' _ _ _ h1 h2) hsb hbc
        (fun h => absurd h (ne _)) (keep _ (Or.inr ⟨ch, h1, rfl, by simp [← getD_eq_getElem?_getD, h2]⟩))

theorem hangs (v : List Nat) (i : Nat) (hi : 0 < i) (hlt : i < order L v) : Hangs (nodeList L v) i := by
  have := hangs_go (kinds L v) [] true true (kinds L v).length (kinds L v).length (kinds L v).length false false false
    (wf_word _ _ _ _ _ (by simp)) rfl (fun _ => rfl) (fun _ => rfl) (by simp) (by simp) (by simp) (fun _ => rfl)
    (fun _ => rfl) (fun _ => Or.inl (by simp [kinds, kindsOfLetter])) (fun i _ h => by simp at h) i hi
  simp only [nil_append, length_nil, length_nodesOf] at this
  exact this hlt

theorem hangs' (v : List Nat) (i : Fin (order L v)) (hi : 0 < i.1) :
    ∃ p : Fin (order L v), p.1 < i.1 ∧ parent L v i.1 = some p.1 ∧ colour L v p.1 = !colour L v i.1 := by
  obtain ⟨p, h1, h2, h3⟩ := hangs L v i.1 hi i.2
  exact ⟨⟨p, by omega⟩, h1, h2, h3⟩

theorem parent_zero (v : List Nat) : parent L v 0 = none := by
  simp [parent, nodeList, kinds, kindsOfLetter, nodesOf]

theorem order_pos (v : List Nat) : 0 < order L v := by simp [order, kinds, kindsOfLetter]

theorem tree_adj_parent {L v} {i p : Fin (order L v)} (h1 : p.1 < i.1) (h2 : parent L v i.1 = some p.1) :
    (tree L v).Adj i p := ⟨fun h => by subst h; omega, Or.inl h2⟩

theorem adj_colour {L v} {a b : Fin (order L v)} (h : (tree L v).Adj a b) : colour L v a.1 ≠ colour L v b.1 := by
  have key : ∀ a b : Fin (order L v), parent L v a.1 = some b.1 → colour L v a.1 ≠ colour L v b.1 := by
    intro a b h
    have hp : 0 < a.1 := by
      apply Nat.pos_of_ne_zero
      intro h0; rw [h0, parent_zero] at h; cases h
    obtain ⟨p, -, hp2, hp3⟩ := hangs' L v a hp
    rw [h] at hp2
    simp only [Option.some.injEq] at hp2
    rw [hp2, hp3]; cases colour L v a.1 <;> simp
  rcases h.2 with h | h
  · exact key _ _ h
  · exact (key _ _ h).symm

/-- `tree L v` is a tree. -/
theorem tree_isTree (v : List Nat) : (tree L v).IsTree := by
  have reach : ∀ n (i : Fin (order L v)), i.1 = n → (tree L v).Reachable i ⟨0, order_pos L v⟩ := by
    intro n
    induction n using Nat.strongRecOn with
    | _ n ih =>
      intro i hi
      by_cases h0 : i.1 = 0
      · have : i = ⟨0, order_pos L v⟩ := Fin.ext h0
        rw [this]
      · obtain ⟨p, h1, h2, -⟩ := hangs' L v i (Nat.pos_of_ne_zero h0)
        exact (tree_adj_parent h1 h2).reachable.trans (ih p.1 (by omega) p rfl)
  rw [isTree_iff_connected_and_card]
  have conn : (tree L v).Connected := by
    rw [connected_iff]
    exact ⟨fun a b => (reach _ a rfl).trans (reach _ b rfl).symm, ⟨⟨0, order_pos L v⟩⟩⟩
  refine ⟨conn, ?_⟩
  -- every edge is (node, the node it hangs on) for exactly one node other than the first
  rw [Nat.card_eq_fintype_card (α := Fin (order L v))]
  have hex : ∀ i : {i : Fin (order L v) // i ≠ ⟨0, order_pos L v⟩},
      ∃ p : Fin (order L v), p.1 < i.1.1 ∧ parent L v i.1.1 = some p.1 := by
    intro i
    obtain ⟨p, h1, h2, -⟩ := hangs' L v i.1 (Nat.pos_of_ne_zero fun h => i.2 (Fin.ext h))
    exact ⟨p, h1, h2⟩
  choose par h1 h2 using hex
  let e : {i : Fin (order L v) // i ≠ ⟨0, order_pos L v⟩} → (tree L v).edgeSet :=
    fun i => ⟨s(i.1, par i), tree_adj_parent (h1 i) (h2 i)⟩
  have bij : Function.Bijective e := by
    constructor
    · intro i j h
      have h0 : s(i.1, par i) = s(j.1, par j) := congrArg Subtype.val h
      rcases Sym2.eq_iff.1 h0 with ⟨h, -⟩ | ⟨h, h'⟩
      · exact Subtype.ext h
      · have a := h1 i
        have b := h1 j
        rw [h'] at a
        rw [← h] at b
        omega
    · rintro ⟨x, hx⟩
      induction x with
      | _ a b =>
        have key : ∀ a b : Fin (order L v), a ≠ b → parent L v a.1 = some b.1 → ∃ i, (e i).1 = s(a, b) := by
          intro a b _ h
          have ha : a ≠ ⟨0, order_pos L v⟩ := by
            intro h0; rw [h0, parent_zero] at h; cases h
          refine ⟨⟨a, ha⟩, ?_⟩
          have : par ⟨a, ha⟩ = b := by
            apply Fin.ext
            have := h2 ⟨a, ha⟩
            rw [h] at this; exact (Option.some.inj this).symm
          simp [e, this]
        have hx' : (tree L v).Adj a b := hx
        rcases hx'.2 with h | h
        · obtain ⟨i, hi⟩ := key a b hx'.1 h
          exact ⟨i, Subtype.ext hi⟩
        · obtain ⟨i, hi⟩ := key b a hx'.1.symm h
          exact ⟨i, Subtype.ext (hi.trans Sym2.eq_swap)⟩
  rw [← Nat.card_eq_of_bijective e bij, Nat.card_eq_fintype_card, Fintype.card_subtype_compl]
  simp
  have := order_pos L v
  omega

/-! ## Numbers on the nodes against numbers on the stretch -/

/-- The numbers in `xs` of the nodes (from the `i`-th on) of colour `c`. -/
def colourNums (xs : List Nat) (c : Bool) : List (Bool × Option Nat) → Nat → List Nat
  | [], _ => []
  | n :: N, i => (if n.1 = c then [xs.getD i 0] else []) ++ colourNums xs c N (i + 1)

/-- The edge sums, one for every node that hangs on another. -/
def edgeSums (xs : List Nat) : List (Bool × Option Nat) → Nat → List Nat
  | [], _ => []
  | n :: N, i =>
    (match n.2 with | some p => [xs.getD p 0 + xs.getD i 0] | none => []) ++ edgeSums xs N (i + 1)

theorem fold_nodes (xs : List Nat) (is : List Item) :
    ∀ (st : Used) (i sp br ch : Nat), is.map (·.2) = xs.drop i → st.sp = xs.getD sp 0 → st.br = xs.getD br 0 →
      st.ch = xs.getD ch 0 →
      let e := is.foldl after st
      let N := nodesOf (is.map (·.1)) st.col st.first i sp br ch
      (∀ c, (e.get c).Perm (colourNums xs c N i ++ st.get c)) ∧ e.sm.Perm (edgeSums xs N i ++ st.sm) := by
  induction is with
  | nil => intro st i sp br ch _ _ _ _; exact ⟨fun c => by simp [nodesOf, colourNums], by simp [nodesOf, edgeSums]⟩
  | cons it is ih =>
    obtain ⟨t, x⟩ := it
    intro st i sp br ch hxs hsp hbr hch
    have hx : xs.getD i 0 = x := by
      have := congrArg (·[0]?) hxs
      simp only [map_cons, getElem?_cons_zero, getElem?_drop, Nat.add_zero] at this
      simp [getD_eq_getElem?_getD, ← this]
    have hrest : is.map (·.2) = xs.drop (i + 1) := by
      have := congrArg (drop 1) hxs
      simpa [drop_drop] using this
    have hput : ∀ (d c : Bool), (st.put d x).get c = (if d = c then [x] else []) ++ st.get c := by
      intro d c; rw [get_put]; cases c <;> cases d <;> simp
    have glue : ∀ (A B C : List Nat), (A ++ (B ++ C)).Perm (B ++ A ++ C) := by
      intro A B C
      rw [← append_assoc]; exact perm_append_comm.append_right _
    have ksp : ∀ d, (st.put d x).sp = st.sp := fun d => by unfold Used.put; split <;> rfl
    have kbr : ∀ d, (st.put d x).br = st.br := fun d => by unfold Used.put; split <;> rfl
    have kch : ∀ d, (st.put d x).ch = st.ch := fun d => by unfold Used.put; split <;> rfl
    have kcol : ∀ d, (st.put d x).col = st.col := fun d => by unfold Used.put; split <;> rfl
    have kfirst : ∀ d, (st.put d x).first = st.first := fun d => by unfold Used.put; split <;> rfl
    simp only [foldl_cons, map_cons]
    match t with
    | 0 =>
      have h := ih (after st (0, x)) (i + 1) i br ch hrest (by rw [hx]; rfl)
        (by rw [← hbr]; exact kbr _) (by rw [← hch]; exact kch _)
      have hc : (after st (0, x)).col = !st.col := rfl
      have hf : (after st (0, x)).first = false := rfl
      have hg : ∀ c, (after st (0, x)).get c = (st.put (!st.col) x).get c := fun c => by cases c <;> rfl
      have hsm : (after st (0, x)).sm = if st.first then st.sm else (st.sp + x) :: st.sm := rfl
      simp only [hc, hf, hg, hsm] at h
      obtain ⟨h1, h2⟩ := h
      simp only [nodesOf]
      refine ⟨fun c => ?_, ?_⟩
      · refine (h1 c).trans ?_
        rw [hput]; simp only [colourNums, hx]
        exact glue _ _ _
      · refine h2.trans ?_
        simp only [edgeSums, hx, ← hsp]
        cases st.first
        · simp only [Bool.false_eq_true, if_false]
          rw [← hsp]; exact perm_middle
        · simp
    | 1 =>
      have h := ih (after st (1, x)) (i + 1) sp i ch hrest (by rw [← hsp]; exact ksp _) (by rw [hx]; rfl)
        (by rw [← hch]; exact kch _)
      have hc : (after st (1, x)).col = st.col := kcol _
      have hf : (after st (1, x)).first = st.first := kfirst _
      have hg : ∀ c, (after st (1, x)).get c = (st.put (!st.col) x).get c := fun c => by cases c <;> rfl
      have hsm : (after st (1, x)).sm = (st.sp + x) :: st.sm := rfl
      simp only [hc, hf, hg, hsm] at h
      obtain ⟨h1, h2⟩ := h
      simp only [nodesOf]
      refine ⟨fun c => ?_, ?_⟩
      · refine (h1 c).trans ?_
        rw [hput]; simp only [colourNums, hx]
        exact glue _ _ _
      · refine h2.trans ?_
        simp only [edgeSums, hx, ← hsp]
        exact perm_middle.trans (by simp)
    | 2 =>
      have h := ih (after st (2, x)) (i + 1) sp br i hrest (by rw [← hsp]; exact ksp _) (by rw [← hbr]; exact kbr _)
        (by rw [hx]; rfl)
      have hc : (after st (2, x)).col = st.col := kcol _
      have hf : (after st (2, x)).first = st.first := kfirst _
      have hg : ∀ c, (after st (2, x)).get c = (st.put st.col x).get c := fun c => by cases c <;> rfl
      have hsm : (after st (2, x)).sm = (st.br + x) :: st.sm := rfl
      simp only [hc, hf, hg, hsm] at h
      obtain ⟨h1, h2⟩ := h
      simp only [nodesOf]
      refine ⟨fun c => ?_, ?_⟩
      · refine (h1 c).trans ?_
        rw [hput]; simp only [colourNums, hx]
        exact glue _ _ _
      · refine h2.trans ?_
        simp only [edgeSums, hx, ← hbr]
        exact perm_middle.trans (by simp)
    | n + 3 =>
      have h := ih (after st (n + 3, x)) (i + 1) sp br ch hrest (by rw [← hsp]; exact ksp _)
        (by rw [← hbr]; exact kbr _) (by rw [← hch]; exact kch _)
      have hc : (after st (n + 3, x)).col = st.col := kcol _
      have hf : (after st (n + 3, x)).first = st.first := kfirst _
      have hg : ∀ c, (after st (n + 3, x)).get c = (st.put (!st.col) x).get c := fun c => by cases c <;> rfl
      have hsm : (after st (n + 3, x)).sm = (st.ch + x) :: st.sm := rfl
      simp only [hc, hf, hg, hsm] at h
      obtain ⟨h1, h2⟩ := h
      simp only [nodesOf]
      refine ⟨fun c => ?_, ?_⟩
      · refine (h1 c).trans ?_
        rw [hput]; simp only [colourNums, hx]
        exact glue _ _ _
      · refine h2.trans ?_
        simp only [edgeSums, hx, ← hch]
        exact perm_middle.trans (by simp)

/-- A stretch whose items are the nodes of `v e`, against the lists read off the tree. -/
theorem stretch_nums (v : List Nat) (s : Stretch) (hk : (items s).map (·.1) = kinds L v) :
    let xs := (items s).map (·.2)
    (∀ c, (colourNums xs c (nodeList L v) 0).Perm (owns c s)) ∧ (edgeSums xs (nodeList L v) 0).Perm (sums s) := by
  intro xs
  have len : xs.length = (kinds L v).length := by rw [← hk]; simp [xs]
  have h := fold_nodes xs (items s) Used.init 0 (kinds L v).length (kinds L v).length (kinds L v).length
    (by simp [xs])
    (by simp [Used.init, getD_eq_getElem?_getD, len])
    (by simp [Used.init, getD_eq_getElem?_getD, len])
    (by simp [Used.init, getD_eq_getElem?_getD, len])
  simp only [hk] at h
  obtain ⟨h1, h2⟩ := h
  obtain ⟨p0, p1, ps⟩ := fold_items s Used.init
  have ps' : ((items s).foldl after Used.init).sm.Perm (sums s) := by
    refine ps.trans (Perm.of_eq ?_)
    cases s
    · exact append_nil _
    · exact append_nil _
  clear ps
  have ps := ps'
  have e0 : Used.init.get (!Used.init.col) = [] := rfl
  have e1 : Used.init.get Used.init.col = [] := rfl
  rw [e0, append_nil] at p0
  rw [e1, append_nil] at p1
  refine ⟨fun c => ?_, ?_⟩
  · have := h1 c
    rw [show Used.init.get c = [] by cases c <;> rfl, append_nil] at this
    refine this.symm.trans ?_
    cases c
    · exact p0
    · exact p1
  · rw [show Used.init.sm = [] from rfl, append_nil] at h2
    exact h2.symm.trans ps

/-! ## The lists as lists over the nodes -/

theorem colourNums_eq (xs : List Nat) (c : Bool) (N : List (Bool × Option Nat)) (i : Nat) :
    colourNums xs c N i =
      ((range N.length).filter fun j => (N.getD j (false, none)).1 == c).map fun j => xs.getD (i + j) 0 := by
  induction N generalizing i with
  | nil => rfl
  | cons n N ih =>
    simp only [colourNums, ih, length_cons, range_succ_eq_map, filter_cons, getD_cons_zero, filter_map,
      Function.comp_def, getD_cons_succ, beq_iff_eq]
    have : ∀ j, i + 1 + j = i + (j + 1) := by omega
    split <;> simp [this, Function.comp_def]

theorem edgeSums_eq (xs : List Nat) (N : List (Bool × Option Nat)) (i : Nat) :
    edgeSums xs N i =
      (range N.length).filterMap fun j => (N.getD j (false, none)).2.map fun p => xs.getD p 0 + xs.getD (i + j) 0 := by
  induction N generalizing i with
  | nil => rfl
  | cons n N ih =>
    have : ∀ j, i + 1 + j = i + (j + 1) := by omega
    simp only [edgeSums, ih, length_cons, range_succ_eq_map, filterMap_cons, getD_cons_zero, filterMap_map,
      Function.comp_def, getD_cons_succ, this, Nat.add_zero]
    cases n.2 <;> simp

theorem colourNums_tree (v : List Nat) (xs : List Nat) (c : Bool) :
    colourNums xs c (nodeList L v) 0 =
      ((range (order L v)).filter fun j => colour L v j == c).map fun j => xs.getD j 0 := by
  rw [colourNums_eq, length_nodeList]; simp only [Nat.zero_add]; rfl

theorem edgeSums_tree (v : List Nat) (xs : List Nat) :
    edgeSums xs (nodeList L v) 0 =
      (range (order L v)).filterMap fun j => (parent L v j).map fun p => xs.getD p 0 + xs.getD j 0 := by
  rw [edgeSums_eq, length_nodeList]; simp only [Nat.zero_add]; rfl

theorem cls_eq (v : List Nat) (c : Bool) :
    GT.cls (fun i : Fin (order L v) => colour L v i.1) c = ((range (order L v)).filter fun j => colour L v j == c).length := by
  unfold GT.cls
  have h : (List.finRange (order L v)).map Fin.val = List.range (order L v) := by
    apply List.ext_getElem <;> simp
  rw [← h, filter_map, length_map, Finset.card_def, Finset.filter_val, Fin.univ_def]
  have e : (fun b : Fin (order L v) => decide (colour L v b.1 = c)) = (fun j => colour L v j == c) ∘ Fin.val := by
    funext x; exact (Bool.beq_eq_decide_eq _ _).symm
  exact congrArg (fun p => ((List.finRange (order L v)).filter p).length) e

/-! ## The two directions -/

theorem hasSum_of_pos (hn : 0 < L.length) (hL : Sorted L) (v : List Nat) (c : Fin (order L v) → Bool) (p : Fin (order L v) → ℕ)
    (h : GT.PosAlpha (tree L v) c p) (h0 : c ⟨0, order_pos L v⟩ = colour L v 0) (hv : ∀ l ∈ v, l < L.length) :
    HasSum L v := by
  -- the two colourings agree
  have hcol : ∀ i : Fin (order L v), c i = colour L v i.1 := by
    have : ∀ n (i : Fin (order L v)), i.1 = n → c i = colour L v i.1 := by
      intro n
      induction n using Nat.strongRecOn with
      | _ n ih =>
        intro i hi
        by_cases hz : i.1 = 0
        · have : i = ⟨0, order_pos L v⟩ := Fin.ext hz
          rw [this]; exact h0
        · obtain ⟨q, h1, h2, h3⟩ := hangs' L v i (Nat.pos_of_ne_zero hz)
          have hq := ih q.1 (by omega) q rfl
          have := h.proper i q (tree_adj_parent h1 h2)
          rw [hq, h3] at this
          revert this; cases c i <;> cases colour L v i.1 <;> simp
    exact fun i => this _ i rfl
  have hc : c = fun i => colour L v i.1 := funext hcol
  subst hc
  let xs := List.ofFn p
  let w := 0 :: (v ++ [0])
  have hlen : xs.length = (w.flatMap (kindsOfLetter L)).length := by
    simp only [xs, length_ofFn]; rfl
  obtain ⟨hsp, hks, hxs⟩ := fill_spec L hL w xs hlen
  have hks' : (items (fill L w xs)).map (·.1) = kinds L v := hks
  obtain ⟨n1, n2⟩ := stretch_nums L v _ hks'
  rw [hxs] at n1 n2
  have hget : ∀ i : Fin (order L v), xs.getD i.1 0 = p i := by
    intro i; simp [xs, getD_eq_getElem?_getD]
  have hsz : ∀ b, size b (fill L w xs) = GT.cls (fun i : Fin (order L v) => colour L v i.1) b := by
    intro b
    rw [size, ← (n1 b).length_eq, colourNums_tree, length_map, cls_eq]
  have hcolPerm : ∀ b, (owns b (fill L w xs)).Perm (range (size b (fill L w xs))) := by
    intro b
    have nd : (colourNums xs b (nodeList L v) 0).Nodup := by
      rw [colourNums_tree]
      apply Nodup.map_on _ (nodup_range.filter _)
      intro x hx y hy hxy
      simp only [mem_filter, mem_range, beq_iff_eq] at hx hy
      have := h.inj ⟨x, hx.1⟩ ⟨y, hy.1⟩ (by rw [hx.2, hy.2]) (by rw [← hget, ← hget]; exact hxy)
      exact Fin.mk.inj_iff.1 this
    have sub : owns b (fill L w xs) ⊆ range (size b (fill L w xs)) := by
      intro x hx
      rw [← (n1 b).mem_iff, colourNums_tree] at hx
      simp only [mem_map, mem_filter, mem_range, beq_iff_eq] at hx ⊢
      obtain ⟨j, ⟨hj, hjc⟩, rfl⟩ := hx
      rw [hget ⟨j, hj⟩, hsz, ← hjc]
      exact h.lt ⟨j, hj⟩
    exact (subperm_of_subset ((n1 b).nodup_iff.1 nd) sub).perm_of_length_le (by rw [length_range]; exact Nat.le_refl _)
  have htot : size false (fill L w xs) + size true (fill L w xs) = order L v := by
    rw [hsz, hsz, Nat.add_comm, GT.cls_add, Fintype.card_fin]
  have hne : fill L w xs ≠ [] := by simp [w, fill]
  refine ⟨fill L w xs, ⟨hne, hcolPerm false, hcolPerm true, ?_⟩, hsp⟩
  rw [htot]
  -- the sums: all different, all below `order - 1`, and `order - 1` of them
  have key : ∀ x y : Fin (order L v), ∀ a b, parent L v x.1 = some a → parent L v y.1 = some b →
      xs.getD a 0 + xs.getD x.1 0 = xs.getD b 0 + xs.getD y.1 0 → x = y := by
    intro x y a b ha hb hs
    have pos : ∀ (x : Fin (order L v)) a, parent L v x.1 = some a → 0 < x.1 := by
      intro x a ha
      apply Nat.pos_of_ne_zero
      intro hz; rw [hz, parent_zero] at ha; cases ha
    obtain ⟨q, q1, q2, -⟩ := hangs' L v x (pos x a ha)
    obtain ⟨r, r1, r2, -⟩ := hangs' L v y (pos y b hb)
    have ea : a = q.1 := by rw [ha] at q2; exact Option.some.inj q2
    have eb : b = r.1 := by rw [hb] at r2; exact Option.some.inj r2
    rw [ea, eb, hget, hget, hget, hget] at hs
    have := h.sums q x r y (tree_adj_parent q1 q2).symm (tree_adj_parent r1 r2).symm hs
    rcases Sym2.eq_iff.1 this with ⟨-, e⟩ | ⟨e1, e2⟩
    · exact e
    · rw [e1] at q1; rw [← e2] at r1; omega
  have nd : (edgeSums xs (nodeList L v) 0).Nodup := by
    rw [edgeSums_tree]
    have : ∀ l : List Nat, l.Nodup → (∀ x ∈ l, x < order L v) →
        (l.filterMap fun j => (parent L v j).map fun p => xs.getD p 0 + xs.getD j 0).Nodup := by
      intro l hl hb
      induction l with
      | nil => simp
      | cons x l ih =>
        have ih := ih hl.of_cons (fun y hy => hb y (mem_cons_of_mem _ hy))
        rw [filterMap_cons]
        cases hp : parent L v x with
        | none => simpa using ih
        | some a =>
          simp only [Option.map_some]
          refine nodup_cons.2 ⟨fun hmem => ?_, ih⟩
          obtain ⟨y, hy, hyv⟩ := mem_filterMap.1 hmem
          cases hpy : parent L v y with
          | none => rw [hpy] at hyv; cases hyv
          | some b =>
            rw [hpy] at hyv
            simp only [Option.map_some, Option.some.injEq] at hyv
            have := key ⟨y, hb y (mem_cons_of_mem _ hy)⟩ ⟨x, hb x mem_cons_self⟩ b a hpy hp hyv
            have e : y = x := Fin.mk.inj_iff.1 this
            exact (nodup_cons.1 hl).1 (e ▸ hy)
    exact this _ nodup_range (fun x hx => mem_range.1 hx)
  have sub : sums (fill L w xs) ⊆ range (order L v - 1) := by
    intro x hx
    rw [← n2.mem_iff, edgeSums_tree] at hx
    obtain ⟨j, hj, hjv⟩ := mem_filterMap.1 hx
    rw [mem_range] at hj
    cases hp : parent L v j with
    | none => rw [hp] at hjv; cases hjv
    | some a =>
      rw [hp] at hjv
      simp only [Option.map_some, Option.some.injEq] at hjv
      have hz : 0 < j := by
        apply Nat.pos_of_ne_zero
        intro hz; rw [hz, parent_zero] at hp; cases hp
      obtain ⟨q, q1, q2, -⟩ := hangs' L v ⟨j, hj⟩ hz
      have ea : a = q.1 := by simp only at q2; rw [hp] at q2; exact Option.some.inj q2
      have := h.sum_lt (tree_adj_parent q1 q2)
      rw [Fintype.card_fin] at this
      rw [mem_range, ← hjv, ea, hget q, show xs.getD j 0 = p ⟨j, hj⟩ from hget ⟨j, hj⟩]
      omega
  have len : (range (order L v - 1)).length ≤ (sums (fill L w xs)).length := by
    rw [length_range, ← n2.length_eq, edgeSums_tree]
    have : ∀ n, n ≤ order L v → n - 1 ≤
        ((range n).filterMap fun j => (parent L v j).map fun p => xs.getD p 0 + xs.getD j 0).length := by
      intro n
      induction n with
      | zero => intro _; omega
      | succ n ih =>
        intro hn
        have := ih (by omega)
        rw [range_succ, filterMap_append, length_append]
        by_cases hz : n = 0
        · omega
        · obtain ⟨q, -, q2, -⟩ := hangs' L v ⟨n, by omega⟩ (Nat.pos_of_ne_zero hz)
          simp only at q2
          simp only [filterMap_cons, filterMap_nil, q2, Option.map_some, length_cons, length_nil]
          omega
    exact this _ (Nat.le_refl _)
  exact (subperm_of_subset (n2.nodup_iff.1 nd) sub).perm_of_length_le len

theorem pos_of_hasSum (v : List Nat) (h : HasSum L v) :
    ∃ c p, GT.PosAlpha (tree L v) c p := by
  obtain ⟨s, hs, hsp⟩ := h
  obtain ⟨s', o, sm, -, -, hk⟩ := normalise L s _ hsp
  have hk' : (items s').map (·.1) = kinds L v := hk
  obtain ⟨n1, n2⟩ := stretch_nums L v s' hk'
  generalize hxs : (items s').map (·.2) = xs at n1 n2
  have c1 : ∀ b, (colourNums xs b (nodeList L v) 0).Perm (range (size b s)) := by
    intro b
    refine ((n1 b).trans (o b)).trans ?_
    cases b
    · exact hs.col0
    · exact hs.col1
  have hsz : ∀ b, size b s = GT.cls (fun i : Fin (order L v) => colour L v i.1) b := by
    intro b
    rw [cls_eq, ← length_map (fun j => xs.getD j 0), ← colourNums_tree, (c1 b).length_eq, length_range]
  have es : (edgeSums xs (nodeList L v) 0).Perm (range (size false s + size true s - 1)) :=
    (n2.trans sm).trans hs.edges
  refine ⟨fun i => colour L v i.1, fun i => xs.getD i.1 0, ?_, ?_, ?_, ?_⟩
  · intro a b hab; exact adj_colour hab
  · intro i
    rw [← hsz, ← mem_range, ← (c1 _).mem_iff, colourNums_tree]
    exact mem_map.2 ⟨i.1, mem_filter.2 ⟨mem_range.2 i.2, by simp⟩, rfl⟩
  · intro x y hc hp
    have nd : (colourNums xs (colour L v x.1) (nodeList L v) 0).Nodup := (c1 _).nodup_iff.2 nodup_range
    rw [colourNums_tree] at nd
    apply Fin.ext
    exact inj_on_of_nodup_map nd (mem_filter.2 ⟨mem_range.2 x.2, by simp⟩)
      (mem_filter.2 ⟨mem_range.2 y.2, by simp [hc]⟩) hp
  · intro a b a' b' hab hab' hsum
    have nd : (edgeSums xs (nodeList L v) 0).Nodup := es.nodup_iff.2 nodup_range
    rw [edgeSums_tree] at nd
    -- each edge is (node, the node it hangs on), and different nodes give different sums
    have inj : ∀ (l : List Nat), (l.filterMap fun j => (parent L v j).map fun p => xs.getD p 0 + xs.getD j 0).Nodup →
        ∀ x ∈ l, ∀ y ∈ l, ∀ a b, parent L v x = some a → parent L v y = some b →
          xs.getD a 0 + xs.getD x 0 = xs.getD b 0 + xs.getD y 0 → x = y := by
      intro l
      induction l with
      | nil => intro _ x hx; exact absurd hx not_mem_nil
      | cons z l ih =>
        intro nd x hx y hy a b ha hb hs
        rw [filterMap_cons] at nd
        have tail : (l.filterMap fun j => (parent L v j).map fun p => xs.getD p 0 + xs.getD j 0).Nodup := by
          split at nd
          · exact nd
          · exact nd.of_cons
        have no : ∀ x ∈ l, ∀ a, parent L v x = some a → ∀ d, parent L v z = some d →
            xs.getD a 0 + xs.getD x 0 ≠ xs.getD d 0 + xs.getD z 0 := by
          intro x hx a ha d hd he
          simp only [hd, Option.map_some] at nd
          exact (nodup_cons.1 nd).1 (mem_filterMap.2 ⟨x, hx, by simp only [ha, Option.map_some, he]⟩)
        rcases mem_cons.1 hx with ex | hx' <;> rcases mem_cons.1 hy with ey | hy'
        · rw [ex, ey]
        · subst ex; exact absurd hs.symm (no y hy' b hb a ha)
        · subst ey; exact absurd hs (no x hx' a ha b hb)
        · exact ih tail x hx' y hy' a b ha hb hs
    have orient : ∀ a b : Fin (order L v), (tree L v).Adj a b →
        ∃ x y : Fin (order L v), s(a, b) = s(x, y) ∧ parent L v x.1 = some y.1 ∧
          xs.getD a.1 0 + xs.getD b.1 0 = xs.getD y.1 0 + xs.getD x.1 0 := by
      intro a b hab
      rcases hab.2 with h | h
      · exact ⟨a, b, rfl, h, Nat.add_comm _ _⟩
      · exact ⟨b, a, Sym2.eq_swap, h, rfl⟩
    obtain ⟨x, y, e1, p1, s1⟩ := orient a b hab
    obtain ⟨x', y', e2, p2, s2⟩ := orient a' b' hab'
    have : x.1 = x'.1 := inj _ nd x.1 (mem_range.2 x.2) x'.1 (mem_range.2 x'.2) _ _ p1 p2 (by omega)
    have hx : x = x' := Fin.ext this
    have hy : y = y' := by
      apply Fin.ext
      rw [hx, p2] at p1; exact (Option.some.inj p1).symm
    rw [e1, e2, hx, hy]

/-- The tree of `v e` has an α-labelling exactly when its stretch has a sum labelling. -/
theorem alpha_iff_hasSum (hn : 0 < L.length) (hL : Sorted L) (v : List Nat) (hv : ∀ l ∈ v, l < L.length) :
    (∃ f, GT.IsAlpha (tree L v) f) ↔ HasSum L v := by
  rw [GT.exists_isAlpha_iff]
  constructor
  · rintro ⟨c, p, h⟩
    by_cases h0 : c ⟨0, order_pos L v⟩ = colour L v 0
    · exact hasSum_of_pos L hn hL v c p h h0 hv
    · refine hasSum_of_pos L hn hL v _ p h.swap ?_ hv
      revert h0; cases c ⟨0, order_pos L v⟩ <;> cases colour L v 0 <;> simp
  · exact pos_of_hasSum L v

theorem sorted_abj11 : Sorted abj11 := by
  unfold Sorted abj11; simp [List.mergeSort, List.MergeSort.Internal.splitInTwo, List.merge]

/-- **README §43.7.**  For a word `v` in the eleven letters, the tree of `v e` has an α-labelling exactly when it is
not a parity word and not one of the listed exception words. -/
theorem theorem_43_7_graph (v : List Nat) (hv : ∀ l ∈ v, l < 11) :
    (∃ f, GT.IsAlpha (tree abj11 v) f) ↔ kind abj11 v ≠ 3 ∧ v ∉ exceptionWords :=
  (alpha_iff_hasSum abj11 (by decide) sorted_abj11 v hv).trans (theorem_43_7 v hv)

end ThreeSteps

#print axioms ThreeSteps.tree_isTree
#print axioms ThreeSteps.theorem_43_7_graph
