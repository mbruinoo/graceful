# README §43.7 in Lean: a theorem about trees, machine-checked, with no `sorry`

Take a tree with at most 3 edges per node that has a path from a leaf to a leaf with every node within 3 steps of it,
and no full two-level fork on that path.  It has an α-labelling **exactly when it does not have the parity property and
is not one of 5 listed trees** (8, 9, 10, 10, 12 nodes).  So from 13 nodes on the parity property is the only
obstacle.  The statement has no letters or words in it ([`Class.lean`](Class.lean), [`Final.lean`](Final.lean)):

```lean
def FullFork (G : SimpleGraph V) (S : List V) (s : V) : Prop :=
  ∃ v w₁ w₂, G.Adj s v ∧ v ∉ S ∧ w₁ ≠ w₂ ∧ w₁ ≠ s ∧ w₂ ≠ s ∧ G.Adj v w₁ ∧ G.Adj v w₂ ∧
    G.degree w₁ = 3 ∧ G.degree w₂ = 3

structure InClass (G : SimpleGraph V) : Prop where
  tree : G.IsTree
  deg : ∀ x, G.degree x ≤ 3
  spine : ∃ (a b : V) (P : G.Walk a b), P.IsPath ∧ a ≠ b ∧ G.degree a = 1 ∧ G.degree b = 1 ∧
    (∀ x, ∃ s ∈ P.support, G.dist s x ≤ 3) ∧ ∀ s ∈ P.support, ¬ FullFork G P.support s

theorem theorem_43_7_trees (h : InClass G) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G ∧ ∀ r ∈ exceptionReps, IsEmpty (G ≃g tree abj10 r)
theorem question_6_2 (h : InClass G) (h13 : 13 ≤ Fintype.card V) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G
theorem reps_are_exceptions : ∀ r ∈ exceptionReps,
    InClass (tree abj10 r) ∧ (¬ ∃ f, GT.IsAlpha (tree abj10 r) f) ∧ ¬ ParityProperty (tree abj10 r)
theorem reps_different : exceptionReps.Pairwise fun r r' => IsEmpty (tree abj10 r ≃g tree abj10 r')
theorem exists_word ...        -- Lemma 2: a tree with a spine for a letter list is isomorphic to `tree L v`
theorem kind_eq_three_iff ...  -- `v` is a parity word iff `tree abj10 v` has the parity property
```

`w` has degree 3 in `FullFork` means it has two further neighbours; in the class these are leaves.  `reps_are_exceptions`
says the list of five cannot be shortened.  The proof is that of
[`cubic_three_steps_one_file_B.md`](../../notes/proofs/cubic_three_steps_one_file_B.md), on the
[11,610-row table](../../src/cubic3/k/rows10.txt.xz) ([`rows.txt`](rows.txt) is that file unpacked,
SHA-256 `96cf1cfe…2081`).

## Build

```sh
sh lean/setup_mathlib.sh                                   # once
cd lean && mkdir -p .lake && ln -sfn ~/leanml/gtc/.lake/packages .lake/packages
lake build ThreeSteps.Final                                # 76 s on 4 cores from a clean ThreeSteps
```

## Axioms (`#print axioms`)

| Theorem | Axioms |
|---|---|
| `tree_isTree`, `exists_word`, `InClass.spine10` | `propext`, `Classical.choice`, `Quot.sound` |
| `theorem_43_7_graph` | those, and `native_decide` for `checkBuilt_true`, `checkNone_true` |
| `theorem_43_7_trees`, `question_6_2` | those, and `native_decide` for `allIsos_true`, `reps_facts`, `words_not_parity` |
| `kind_eq_three_iff`, `reps_are_exceptions` | also one `native_decide` each about the listed trees |
| `reps_different` | the three standard ones and `native_decide` (`reps_invariants`) |

**`native_decide` trusts the Lean compiler** (and the machine it ran on), not only the kernel.

## What a person must read to trust the statement

* `Class.lean`, the first section: `FullFork`, `InClass`.
* `Final.lean`: `ParityProperty`; `exceptionReps` is the first word of each of the 5 lines of
  [`Exceptions.lean`](Exceptions.lean), and `tree abj10 w` (`Graph.lean`: `nodesOf`, `kinds`, `parent`, `tree`;
  `Defs.lean`: `abj10`) is the tree it names.
* `GT.IsAlpha` ([`Graceful/Defs.lean`](../Graceful/Defs.lean)), `IsGraceful` ([`GTCStatement.lean`](../GTCStatement.lean)), `Nest.Throat`.

Nothing else: the certificates are made by untrusted code (`Gen.lean`) and tested by proved or compiled tests.

## Not in Lean

* The full fork `k`: the theorem says nothing about trees that carry it on every possible spine.
* The converse of Lemma 2 for all words (that every `tree abj10 v` is in `InClass`); proved by computation for the 5 listed trees only.
* One-node trees are outside `InClass` (no two leaves); they trivially have a labelling.
* That the table is a smallest one; the independent C++ checks of the note.

## The sizes of the run

| | |
|---|---|
| rows, all pass as they are and turned round | 11,610 |
| automaton nodes | 4,397 |
| long certificate (trees with 23 nodes or more) | 176,070 states, 0 refused |
| short certificate (trees with at most 22 nodes) | 34,397 states |
| words the short walk leaves over | 16: 15 are the listed words, 1 has a labelling found by search |
| the computation alone, compiled | 36 s |

Machine Lemma B of the note (2,327,936 words searched one by one) is replaced by the short walk, as for the lobsters.

## Another letter list (the eleventh letter `k`)

The letter list is a parameter up to the table and walks: `Defs`, `Join`, `Check`, `Walk`, `Search`, `Gen`, `Parity`,
`Graph`, `exists_word` and `class_theorem` take any list.  A new list needs: a table (`rows.txt`, letter characters in
`Exceptions.lean`, and `Run.lean`'s list name), its exceptions, and `hanging`-lemma (`InClass.spine10`, `exists_letter`)
for the wider class.  `Run`, `Theorem`, `Cert`, `Final` name `abj10`, so those four need the new name.
Not one file per list.

## How it goes

| Step | File | Checked by |
|---|---|---|
| labelled stretches, sum labelling, blocks, letters | `Defs.lean` | (definitions) |
| ring join (no shared-node join is needed) | `Join.lean` | kernel |
| rows and the automaton made from them | `Check.lean` | kernel proof; run by `native_decide` |
| states, one letter, both certificates | `Walk.lean` | the same |
| parity words | `Parity.lean` | kernel |
| exhaustive search misses nothing | `Search.lean` | kernel proof; run by `native_decide` |
| sum labellings are α-labellings of the tree | `Graph.lean` | kernel |
| the class has the ten letters; Lemma 2 | `Class.lean` | kernel |
| parity property, the 5 trees, the final theorem | `Final.lean` | kernel and `native_decide` |
