# README §43.6 in Lean: a theorem about trees, machine-checked, with no `sorry`

A tree of the class of §43.6 has an α-labelling **exactly when it does not have the parity property and is not one of
24 listed trees** (8 to 14 nodes). So from 15 nodes on the parity property is the only obstacle (their Question 6.2,
part 1, for this class). The statement has no words in it ([`Final.lean`](Final.lean)):

```lean
def InClass (L : Letters) (G : SimpleGraph V) [DecidableRel G.Adj] : Prop :=        -- Class.lean
  G.IsTree ∧ ∃ (a b : V) (P : G.Walk a b), Spine L G P
-- Spine: P.IsPath; every node within distance 2 of P; at every node of P what hangs off is a letter of L

theorem theorem_43_6_trees (h : InClass abc8 G) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G ∧ ∀ r ∈ exceptionReps, IsEmpty (G ≃g tree abc8 r)
theorem question_6_2 (h : InClass abc8 G) (h15 : 15 ≤ Fintype.card V) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G
theorem reps_different : exceptionReps.Pairwise fun r r' => IsEmpty (tree abc8 r ≃g tree abc8 r')
theorem exists_word ...        -- Lemma 2: a tree of the class with ≥ 2 nodes is isomorphic to `tree L v`
theorem kind_eq_three_iff ...  -- Lemma 4: `v` is a parity word iff `tree abc8 v` has the parity property
```

The proof is that of [`lobster_deg4_one_file_B.md`](../../notes/proofs/lobster_deg4_one_file_B.md), on the
[14,096-row table](../../src/lobster/deg4/small/README.md) ([`rows.txt`](rows.txt) is that file unpacked).

## Build

```sh
sh lean/setup_mathlib.sh                                   # once
cd lean && mkdir -p .lake && ln -sfn ~/leanml/gtc/.lake/packages .lake/packages
lake build Lobster4.Final                                  # 79 s on 4 cores from a clean Lobster4
```

## Axioms (`#print axioms`)

| Theorem | Axioms |
|---|---|
| `tree_isTree`, `parity_none`, `exists_word`, `class_theorem` | `propext`, `Classical.choice`, `Quot.sound` |
| `theorem_43_6_graph` | those, and `native_decide` twice (`checkBuilt_true`, `checkNone_true`) |
| `theorem_43_6_trees`, `question_6_2` | those, and `native_decide` for the exceptions (`allIsos_true`, `reps_facts`, `words_not_parity`) |
| `reps_different` | the three standard ones and `native_decide` (`reps_invariants`) |

**`native_decide` trusts the Lean compiler** (and the machine it ran on), not only the kernel.

## What a person must read to trust the statement

* `Class.lean`, the first section: `branches`, `Spine`, `InClass`; with `abc8` (`Defs.lean`).
* `Final.lean`: `ParityProperty`; `exceptionReps` is the first word of each of the 24 lines of
  [`Exceptions.lean`](Exceptions.lean), and `tree abc8 w` (`Graph.lean`: `nodesOf`, `kinds`, `parent`, `tree`) is the
  tree it names.
* `GT.IsAlpha` ([`Graceful/Defs.lean`](../Graceful/Defs.lean)), `IsGraceful` ([`GTCStatement.lean`](../GTCStatement.lean)), `Nest.Throat`.

Nothing else: the certificates are made by untrusted code (`Gen.lean`, [`isos.py`](isos.py)) and tested by proved
or compiled tests.

## Not in Lean

* The converse of Lemma 2 (that `tree abc8 v` is in `InClass`). The theorem does not use it.
* The count of the walk or table being smallest; nothing about the lobsters of at most 4 edges per node outside this class.

## How it goes

| Step | File | Checked by |
|---|---|---|
| labelled stretches, sum labelling, blocks | `Defs.lean` | (definitions) |
| ring join, shared-node join | `Join.lean` | kernel |
| rows and the automaton made from them | `Check.lean` | kernel proof; run by `native_decide` |
| states, one letter, both certificates | `Walk.lean` | the same |
| parity words have none (Lemmas 3, 4) | `Parity.lean` | kernel |
| exhaustive search misses nothing | `Search.lean` | kernel proof; run by `native_decide` |
| sum labellings are α-labellings of the tree | `Graph.lean` (with `GT.exists_isAlpha_iff`, Lemma 1) | kernel |
| Lemma 2: longest spine ends in leaves; the word; the isomorphism | `Class.lean` | kernel |
| parity property (Lemmas 3, 4), the 24 trees, the final theorem | `Final.lean`, `ExceptionIsos.lean` | kernel and `native_decide` |
| the two computations | `Cert.lean` | `native_decide` |

No turning-round lemma was needed: the turned rows are tested from the definition like the others.

## Sizes of the run

| | |
|---|---|
| rows; automaton nodes | 14,096; 9,357 |
| long certificate (words with 28 nodes or more) | 160,859 states |
| short certificate, in place of the run over 236 million words | 58,286 states, then a walk of what they do not cover |
| words to 27 nodes neither built nor parity | 67: 59 with no labelling, 8 (seven trees, 25 to 27 nodes) with the labellings in [`Labelled.lean`](Labelled.lean) |
| search that the 59 have none | about 60 s |

The state counts differ a little from the C++ walk (about 171,000), which treats states in another order.

## What a kernel-only proof would cost (not done)

* `decide +kernel` on rows of the table: **200 rows of the class `e d a b` (at most 3 edges per node, §43.3) take
  2.3 s** over the import time. That class uses 1,834 of the 14,096 rows, so about 40 s with both ways round
  (extrapolated). All 14,096 rows: about 13 minutes (from the first 100 rows, 2.8 s).
* The walk **cannot be run by the kernel as written** (the automaton is an `Array`, rows are looked up in a hash set,
  the builder is `partial`), so no part of it was timed there and **no total is estimated**. For `e d a b`, compiled:
  automaton 1,522 nodes, long walk 39,592 states, 21 s. A kernel run needs trie encodings and the certificates written
  out as terms. Not tried.

## A new class

`Class.lean`, `Graph.lean`, `Parity.lean` and `class_theorem` (`Final.lean`) take the letter list as a parameter.
`class_theorem` asks for: the list is `Closed` and `paritySafe` (both by `decide`); the theorem over words
(`HasSum L v ↔ kind L v ≠ 3 ∧ v ∉ ex`); and for each word of `ex` an isomorphism onto a listed tree. **Not yet one file
per class:** `Run.lean`, `Theorem.lean`, `Cert.lean` (the table, the walks, the two computations) name `abc8` and its
files, and need a copy with the new names. Branches deeper than leaves (three steps from the spine,
[`THREE_STEPS.md`](../../src/cubic3/THREE_STEPS.md)) need `Br` made recursive: not done. The class `0123abcde`
([`ALPHA4_2.md`](../../src/lobster/ALPHA4_2.md)) waits for a small table.
