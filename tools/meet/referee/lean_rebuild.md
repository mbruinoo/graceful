# Rebuilding the Lean files from nothing

**Built.** On a machine with no Lean, [`Nest.lean`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/lean/Nest.lean), [`LegsFirst.lean`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/lean/LegsFirst.lean) and
[`GTCStatement.lean`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/lean/GTCStatement.lean) compile with the pinned Lean 4.37.0-rc2 and Mathlib `9f5e3ee`: `lake build`, exit 0,
no errors. **Axioms:** only `propext`, `Classical.choice`, `Quot.sound`; no `sorry`. **Statement against prose:** no mismatch that
weakens a claim, and no empty hypothesis; both main theorems were applied to a small tree (section 3). Four remarks on scope are in section 3.

**The written instructions did not work as they stood.** They assumed `lake` was there, and `setup_mathlib.sh` stopped silently with
exit 0 when it was not. Both are fixed (section 1).

Not checked: the paper proofs, and the parts the [Lean README](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/lean/README.md) lists as not covered. Lean's kernel and Mathlib are trusted.

## 1. Commands, exit status, time

4 cores, 15 GB memory, commit `251f568e`. Mathlib was not compiled at any point.

| # | Command | Exit | Time |
|---|---|---|---|
| 1 | `lake exe cache get`, `lake build` as written | 127, `lake: command not found` | 0 s |
| 2 | `sh setup_mathlib.sh`, old version | **0, and did nothing** | 0 s |
| 3 | elan 4.5.0 from its GitHub release, `elan-init -y --default-toolchain none` | 0 | under 1 s |
| 4 | `lake --version` in `lean/`, so that elan fetches the pinned toolchain | failed: host `release.lean-lang.org` refused (403) | 0 s |
| 5 | `~/.elan` removed; `sh setup_mathlib.sh`, **fixed version**, from nothing | 0 | 108 s |
| 6 | `lake exe cache get` in `lean/` (new clone; the 9,177 files were already downloaded by 5) | 0 | 70 s |
| 7 | `lake build` in `lean/` | 0, 2,547 jobs | 13 s |
| 8 | the symlink route of the README, in a copy of `lean/` | 0 | 14 s |

Line 4: elan asks `release.lean-lang.org`; the script uses `releases.lean-lang.org`, which is reachable here. So on such a machine the
script is needed; elan alone is not enough. The build also warns that the files import Mathlib without the `module` keyword; harmless.

**Changed.** [`setup_mathlib.sh`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/lean/setup_mathlib.sh): when `lake` is missing it now installs elan from GitHub instead of leaving;
the comment names the refused host. elan is taken at its latest version, not pinned. [`README.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/lean/README.md): the fresh-machine steps
are written out in order.

## 2. Independent checks

* **Words.** `grep -nwE "sorry|admit|axiom|native_decide|sorryAx|unsafe|implemented_by|extern|opaque"` over all `lean/*.lean`: no hit.
* **Axioms**, printed from a separate file that imports both modules. Each of `Nest.nest_tree`, `Nest.nest_below`, `Nest.nest_above`,
  `Nest.fill_graceful`, `Nest.nest_tree_depth_le_one`, `LegsFirst.order_lemma`, `LegsFirst.order_lemma_two_le`,
  `LegsFirst.reaches_star` gives `[propext, Classical.choice, Quot.sound]`. (The build itself does not print `fill_graceful`.)
* **Really in the target.** A bare `touch` recompiles nothing: lake compares contents, not dates, and says "Replayed". With one comment
  line added, `Nest` is rebuilt (9.1 s), `LegsFirst` likewise (2.8 s). With a false theorem added to either file, the build fails.
  Both files were restored and the build passes again.

## 3. Do the statements say what the prose says?

**`Nest.nest_tree`: yes.** H is a finite tree, f a graceful labelling, g a throat, q the node with label g. Then for **every** K,
H with K paths of 2 nodes hung on q is a tree and has a graceful labelling: labels at most g stay, larger ones go up by 2K, leg i sits on g + 2(i+1)
and g + 2K − 1 − 2i.

* `IsGraceful`: labels are different, all below the number of nodes, and two edges of equal length are the same edge. For a tree this is the
  usual definition; `isGraceful_iff` proves that labels are then exactly 0..n and lengths exactly 1..n.
* `Throat`: every edge has one end at most g and the other above g. It can hold (below), and it is a real demand: in the example g = 0 and
  g = 2 are not throats. For a tree of one node it holds trivially, and q is then that node on 0; a true case.
* `hang`: old edges, q to the first node of each leg, first to second node of each leg, nothing else.
* Subtraction in Lean stops at 0. Here i is below K, so 2K − 1 − 2i is at least 1 and nothing is cut off.

**`LegsFirst.order_lemma`: yes.** From the whole tree, by any steps the order allows, at every stage S: a tree containing v, the degree of v as
at the start, a next step unless S is a star at v, and after a tip step no node but v has two leaf neighbours other than v.

* `Leaf`: one neighbour inside S. `TreeOn`: v is in S and the graph on S is a tree. `Star`: every other node of S is joined to v (v alone counts).
* `Step` is not empty: the lemma itself gives a step at every stage that is not a star, `reaches_star` gives a whole run, and the example has one step of
  each kind.
* `TipStep` includes "the first rule does not apply". That is where the conclusion comes from; in the example it is false without it.

**Four remarks on scope; none is an error.**

1. `nest_tree` has q just **below** the throat. The mirror case and depth 1 are in `nest_above`, `nest_below`, `nest_tree_depth_le_one`; the last does
   not say where the new nodes go.
2. The theorems start from a labelling with a throat. They do not say which trees have one. "v stays on 0" is not a separate line; it follows, as 0 is at most g.
3. If v has degree 1, the exception for v is needed: on v–w–x (three nodes left) w has the leaves v and x. The Lean README says so;
   [README §38](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#38-the-current-candidates-w3-r-and-the-legs-first-order) says only "used for deg v ≥ 3". No conflict.
4. "Every run ends at the star" is not one theorem. It follows from `order_lemma` (never stuck earlier) and `Step.card` (each step removes one node).

### Example 1: the nest, K = 3

The host of [the picture of many short legs](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/gloss_short_legs.png): slots 0..4, edges 0–4, 0–3, 0–2, 1–2; lengths 4, 3, 2, 1. Every edge has one end in
0..1 and one in 2..4, so g = 1, and q is on 1. By hand: 0 and 1 stay; 2, 3, 4 become 8, 9, 10; the legs go on 3–6, 5–4, 7–2.

| length | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| edge | 4–5 | 1–3 | 3–6 | 1–5 | 2–7 | 1–7 | 1–8 | 0–8 | 0–9 | 0–10 |

Lean accepts all hypotheses of `nest_tree` for this tree, and `#eval`, reading the edges off `hang` itself, prints exactly this table. It is the picture.
The same recipe at depth 2 (g = 2, K = 2) puts nodes on 2, 7, 4, 5 instead of 3..6, so the limit to depth 0 and 1 is real.

### Example 2: the order

v = 0 with a leaf 5 and a neighbour 1; node 1 has a leaf 2 and a leg 3–4. Node 1 has degree 3, so the first rule takes 2 off. Now 4 sits on 3, of degree 2:
a tip step takes 4 off. Node 1 then has one leaf other than v, namely 3. Taking 4 off first is not allowed; it would leave node 1 with the two leaves 2 and 3.
Lean checks both steps, both "not allowed" and "two leaves", and `order_lemma` applied here gives that 3 is the only one.

## 4. Older files, not in the lake target

`Stack`, `LeafFill`, `LeafFillEven`, `LeafFillTree`, `LeafInsert`, `TwoLeaf`, `Parity`, `Walk40`. Each was compiled alone with the pinned 4.37.0-rc2
(`LeafFillTree` after `Stack` and `LeafFill`): **all eight compile**, exit 0, no errors or warnings, 0 to 5 s each. Axioms printed: the
same three, and none for `Walk40.every_step_graceful`. The Lean README says they were checked with 4.35.0; they also pass with 4.37.0-rc2.
`lake build` does not check them, so a change that breaks one would go unseen.

## The two example files

Run from `lean/` with `lake env lean FILE`; both exit 0, axioms as above.

<details><summary>NestEx.lean</summary>

```lean
import Nest
open SimpleGraph Nest
-- host of figures/gloss_short_legs.png without its legs: slots 0..4, arcs 0-4 0-3 0-2 1-2
def es : List (Fin 5 × Fin 5) := [(0,4),(0,3),(0,2),(1,2)]
def H : SimpleGraph (Fin 5) where
  Adj a b := (a,b) ∈ es ∨ (b,a) ∈ es
  symm := ⟨fun _ _ h => h.symm⟩
  loopless := ⟨fun a => by unfold es; revert a; decide⟩
instance : DecidableRel H.Adj := fun a b => inferInstanceAs (Decidable ((a,b) ∈ es ∨ (b,a) ∈ es))
def f : Fin 5 → ℕ := fun x => x.val
theorem H_graceful : IsGraceful H f := by unfold IsGraceful f; decide +kernel
theorem H_throat : Throat H f 1 := by unfold Throat f; decide
theorem H_no_other_throat : ¬ Throat H f 0 ∧ ¬ Throat H f 2 := by unfold Throat f; decide
theorem H_tree : H.IsTree := by
  refine isTree_iff_connected_and_card.2 ⟨?_, ?_⟩
  · have h : ∀ x : Fin 5, H.Reachable 0 x := by
      have a4 : H.Adj 0 4 := by decide
      have a3 : H.Adj 0 3 := by decide
      have a2 : H.Adj 0 2 := by decide
      have a1 : H.Adj 2 1 := by decide
      intro x; fin_cases x
      · exact .refl _
      · exact a2.reachable.trans a1.reachable
      · exact a2.reachable
      · exact a3.reachable
      · exact a4.reachable
    exact ⟨fun x y => (h x).symm.trans (h y)⟩
  · rw [Nat.card_eq_fintype_card, Nat.card_eq_fintype_card]; decide +kernel
-- the theorem really applies, K = 3
def inst := nest_tree H_tree H_graceful H_throat (q := (1 : Fin 5)) rfl 3
#check inst
#print axioms inst
-- the labelling, computed from the definitions
def F := fill f 1 3 (nestBelow 1 0 3)
#eval (List.finRange 5).map fun a => F (.inl a)
#eval (List.finRange 3).map fun i => (F (.inr (i,false)), F (.inr (i,true)))
instance (K : ℕ) (q : Fin 5) : DecidableRel (hang H q K).Adj := fun x y => by
  rcases x with a | ⟨i,c⟩ <;> rcases y with b | ⟨j,d⟩ <;> unfold hang <;> dsimp only <;> infer_instance
-- edges of the new graph as (label,label,length), read off `hang` itself, independent of the proof
def nodes : List (Fin 5 ⊕ Fin 3 × Bool) := (List.finRange 5).map .inl ++ (List.finRange 3).flatMap fun i => [.inr (i,false), .inr (i,true)]
def edges := nodes.flatMap fun x => nodes.filterMap fun y =>
  if (hang H 1 3).Adj x y ∧ F x < F y then some (F x, F y, F y - F x) else none
#eval (nodes.map F).mergeSort
#eval edges.mergeSort (fun a b => a.2.2 ≤ b.2.2)
-- depth 2 with the same recipe breaks (so t ≤ 1 is a real hypothesis): slots for g=2, t=2, K=2
#eval (List.finRange 2).map fun i => (nestBelow 2 2 2 (i,false), nestBelow 2 2 2 (i,true))
```
</details>

<details><summary>OrderEx.lean</summary>

```lean
import LegsFirst
open SimpleGraph LegsFirst
-- v = 0, w = 1; 1-2 leaf, 1-3-4 leg, 0-5 leaf on v
def es : List (Fin 6 × Fin 6) := [(0,1),(1,2),(1,3),(3,4),(0,5)]
def T : SimpleGraph (Fin 6) where
  Adj a b := (a,b) ∈ es ∨ (b,a) ∈ es
  symm := ⟨fun _ _ h => h.symm⟩
  loopless := ⟨fun a => by unfold es; revert a; decide⟩
instance : DecidableRel T.Adj := fun a b => inferInstanceAs (Decidable ((a,b) ∈ es ∨ (b,a) ∈ es))
def d (S : Finset (Fin 6)) (x : Fin 6) : ℕ := (S.filter (fun y => T.Adj x y)).card
theorem deg_d (S x) : deg T S x = d S x := by unfold deg d; congr
abbrev S0 : Finset (Fin 6) := Finset.univ
abbrev S1 := S0.erase 2
abbrev S2 := S1.erase 4
theorem step1 : InnerStep T 0 S0 S1 := by
  refine ⟨2, ?_, by unfold S1; congr; exact Subsingleton.elim _ _⟩; unfold Branchy OffLeaf Leaf; simp only [deg_d]; decide +kernel
theorem step2 : TipStep T 0 S1 S2 := by
  refine ⟨?_, 4, ?_, by unfold S2; congr; exact Subsingleton.elim _ _⟩ <;> (try unfold Branchy) <;> unfold OffLeaf Leaf <;> simp only [deg_d] <;> decide +kernel
-- the tip step may not be taken first: rule 1 applies
theorem not_first (S' : Finset (Fin 6)) : ¬ TipStep T 0 S0 S' := by
  rintro ⟨h, -⟩; apply h 2; unfold Branchy OffLeaf Leaf; simp only [deg_d]; decide +kernel
-- and if it were taken first, the conclusion would be false: nodes 2, 3 are two leaves on 1
theorem bad : Leaf T (S0.erase 4) 2 ∧ Leaf T (S0.erase 4) 3 ∧ T.Adj 1 2 ∧ T.Adj 1 3 := by
  unfold Leaf; simp only [deg_d]; decide +kernel
theorem T_tree : T.IsTree := by
  refine isTree_iff_connected_and_card.2 ⟨?_, ?_⟩
  · have h : ∀ x : Fin 6, T.Reachable 0 x := by
      have a1 : T.Adj 0 1 := by decide
      have a2 : T.Adj 1 2 := by decide
      have a3 : T.Adj 1 3 := by decide
      have a4 : T.Adj 3 4 := by decide
      have a5 : T.Adj 0 5 := by decide
      intro x; fin_cases x
      · exact .refl _
      · exact a1.reachable
      · exact a1.reachable.trans a2.reachable
      · exact a1.reachable.trans a3.reachable
      · exact (a1.reachable.trans a3.reachable).trans a4.reachable
      · exact a5.reachable
    exact ⟨fun x y => (h x).symm.trans (h y)⟩
  · rw [Nat.card_eq_fintype_card, Nat.card_eq_fintype_card]; decide +kernel
theorem reach1 : Relation.ReflTransGen (Step T 0) Finset.univ S1 := .single (.inl step1)
-- the lemma applied at a stage with a real tip step after it
example : TreeOn T 0 S1 ∧ deg T S1 0 = 2 := ⟨(order_lemma T_tree 0 reach1).1, by rw [deg_d]; decide +kernel⟩
def concl := (order_lemma T_tree 0 reach1).2.2.2 S2 step2
#check concl
#print axioms concl
#print axioms step2
-- one leaf neighbour (3) on node 1 in S2, by direct count
example : Leaf T S2 3 ∧ ¬ Leaf T S2 0 ∧ ¬ Leaf T S2 1 := by unfold Leaf; simp only [deg_d]; decide +kernel

theorem only3 : ∀ a, Leaf T S2 a → a ≠ 0 → T.Adj 1 a → a = 3 := fun a ha h0 h =>
  concl 1 (by decide) (by decide) a 3 ha (by unfold Leaf; simp only [deg_d]; decide +kernel) h0 (by decide) h (by decide)
#print axioms only3
-- the exception: without node 5, v = 0 has degree 1; at S = {0,1,3} node 1 has the two leaves 0 (= v) and 3
def S3 : Finset (Fin 6) := {0,1,3}
theorem exception : Leaf T S3 0 ∧ Leaf T S3 3 ∧ T.Adj 1 0 ∧ T.Adj 1 3 := by
  unfold Leaf S3; simp only [deg_d]; decide +kernel
#print axioms exception
```
</details>
