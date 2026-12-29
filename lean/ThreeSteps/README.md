# Trees within 3 steps of a path, in Lean (README §43.7, all eleven letters): a theorem about trees, machine-checked, with no `sorry`

Take a tree with at most 3 edges per node that has a path from a leaf to a leaf with every node within 3 steps of it.
It has an α-labelling **exactly when it does not have the parity property and is not one of 5 listed trees** (8, 9, 10,
10, 12 nodes).  So from 13 nodes on the parity property is the only obstacle.  There is no further condition on the
path, and the statement has no letters or words in it ([`Class.lean`](Class.lean), [`Final.lean`](Final.lean)):

```lean
structure InClass (G : SimpleGraph V) : Prop where
  tree : G.IsTree
  deg : ∀ x, G.degree x ≤ 3
  spine : ∃ (a b : V) (P : G.Walk a b), P.IsPath ∧ a ≠ b ∧ G.degree a = 1 ∧ G.degree b = 1 ∧
    ∀ x, ∃ s ∈ P.support, G.dist s x ≤ 3

theorem theorem_43_7_trees (h : InClass G) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G ∧ ∀ r ∈ exceptionReps, IsEmpty (G ≃g tree abj11 r)
theorem question_6_2 (h : InClass G) (h13 : 13 ≤ Fintype.card V) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G
theorem reps_are_exceptions : ∀ r ∈ exceptionReps,
    InClass (tree abj11 r) ∧ (¬ ∃ f, GT.IsAlpha (tree abj11 r) f) ∧ ¬ ParityProperty (tree abj11 r)
theorem reps_different : exceptionReps.Pairwise fun r r' => IsEmpty (tree abj11 r ≃g tree abj11 r')
theorem exists_word ...        -- Lemma 2: a tree with a spine for a letter list is isomorphic to `tree L v`
theorem kind_eq_three_iff ...  -- `v` is a parity word iff `tree abj11 v` has the parity property
```

`reps_are_exceptions` says the list of five cannot be shortened.  The proof is that of
[`cubic_three_steps_eleven_B.md`](../../notes/proofs/cubic_three_steps_eleven_B.md), on the
[17,610-row table](../../src/cubic3/k/rows11.txt.xz) ([`rows.txt`](rows.txt) is that file unpacked, 680 KB,
SHA-256 `42113d2a…d07b`).  The earlier ten-letter theorem (no full two-level fork on the path) is the special case of
this one; it is no longer stated separately.

## Build

```sh
sh lean/setup_mathlib.sh                                   # once
cd lean && mkdir -p .lake && ln -sfn ~/leanml/gtc/.lake/packages .lake/packages
lake build ThreeSteps.Final                                # about 3 minutes from a clean ThreeSteps, nearly all of it Cert.lean (one core)
```

## Axioms (`#print axioms`)

| Theorem | Axioms |
|---|---|
| `tree_isTree`, `exists_word`, `InClass.spine11` | `propext`, `Classical.choice`, `Quot.sound` |
| `theorem_43_7_graph` | those, and `native_decide` for `checkBuilt_true`, `checkNone_true` |
| `theorem_43_7_trees`, `question_6_2` | those, and `native_decide` for `allIsos_true`, `reps_facts`, `words_not_parity` |
| `kind_eq_three_iff`, `reps_are_exceptions` | also one `native_decide` each about the listed trees |
| `reps_different` | the three standard ones and `native_decide` (`reps_invariants`) |

**`native_decide` trusts the Lean compiler** (and the machine it ran on), not only the kernel.

## What a person must read to trust the statement

* `Class.lean`, the first section: `InClass`.
* `Final.lean`: `ParityProperty`; `exceptionReps` is the first word of each of the 5 lines of
  [`Exceptions.lean`](Exceptions.lean), and `tree abj11 w` (`Graph.lean`: `nodesOf`, `kinds`, `parent`, `tree`;
  `Defs.lean`: `abj11`) is the tree it names.
* `GT.IsAlpha` ([`Graceful/Defs.lean`](../Graceful/Defs.lean)), `IsGraceful` ([`GTCStatement.lean`](../GTCStatement.lean)), `Nest.Throat`.

Nothing else: the certificates are made by untrusted code (`Gen.lean`) and tested by proved or compiled tests.

## Not in Lean

* The converse of Lemma 2 for all words (that every `tree abj11 v` is in `InClass`); proved by computation for the 5 listed trees only.
* One-node trees are outside `InClass` (no two leaves); they trivially have a labelling.
* That the table is a smallest one; the independent C++ checks of the note.

## The sizes of the run

| | |
|---|---|
| rows, all pass as they are and turned round | 17,610 |
| automaton nodes | 6,183 |
| long certificate (trees with 23 nodes or more) | 415,172 states, 0 refused |
| short certificate (trees with at most 22 nodes) | 46,526 states |
| words the short walk leaves over | 42: 17 are the listed words, 25 have a labelling found by search |
| both computations, compiled (`checkBuilt`, `checkNone`) | 170 s and 1 s, one core |

Machine Lemma B of the note (2,370,511 words searched one by one) is replaced by the short walk, as for the lobsters.

## Another letter list

The letter list is a parameter up to the table and walks: `Defs`, `Join`, `Check`, `Walk`, `Search`, `Gen`, `Parity`,
`Graph`, `exists_word` and `class_theorem` take any list.  A new list needs: a table (`rows.txt`, letter characters in
`Exceptions.lean`, and `Run.lean`'s list name), its exceptions, and `hanging`-lemma (`InClass.spine11`, `exists_letter`)
for its class.  `Run`, `Theorem`, `Cert`, `Final` name `abj11`, so those four need the new name.
Not one file per list.  (The change from ten letters to eleven was exactly this.)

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
| the class has the eleven letters; Lemma 2 | `Class.lean` | kernel |
| parity property, the 5 trees, the final theorem | `Final.lean` | kernel and `native_decide` |
