# README §43.6, the nine letters `0123abcde`, in Lean

Take a tree with at most 4 edges per node that has a path such that every node is within 2 steps of it, and at every
node of the path at most two branches hang off it, one of them a single leaf if there are two. **It has an
α-labelling exactly when it does not have the parity property and is not one of 30 listed trees** (8 to 15 nodes). So
from 16 nodes on the parity property is the only obstacle (Question 6.2, part 1, of Brinkmann et al., for this class).
No `sorry`. The statements have no words in them ([`Final.lean`](Final.lean)):

```lean
theorem theorem_nine_trees (h : InClass abc9 G) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G ∧ ∀ r ∈ exceptionReps, IsEmpty (G ≃g tree abc9 r)
theorem question_6_2_nine (h : InClass abc9 G) (h16 : 16 ≤ Fintype.card V) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G
theorem reps_different : exceptionReps.Pairwise fun r r' => IsEmpty (tree abc9 r ≃g tree abc9 r')
```

This folder holds only what depends on the class. Joins, automaton, walks, parity, the class definition and
`class_theorem` are those of [`Lobster4`](../Lobster4/README.md), imported unchanged; the eight-letter theorem there is
untouched. The paper proof is [`lobster_deg4_nine_letters_B.md`](../../notes/proofs/lobster_deg4_nine_letters_B.md).

## Build

```sh
sh lean/setup_mathlib.sh                                   # once
cd lean && mkdir -p .lake && ln -sfn ~/leanml/gtc/.lake/packages .lake/packages
lake build Lobster4Nine.Final
```

## What a person must read to trust the statement

* `Lobster4/Class.lean`, first section (`Spine`, `InClass`), with `abc9` ([`Run.lean`](Run.lean)).
* `Lobster4/Final.lean`: `ParityProperty`. Here: `exceptionReps` is the first word of each line of
  [`Exceptions.lean`](Exceptions.lean), and `tree abc9 w` (`Lobster4/Graph.lean`) is the tree it names.
* `GT.IsAlpha`, as in `Lobster4`.

## Axioms (`#print axioms`)

| Theorem | Axioms beyond `propext`, `Classical.choice`, `Quot.sound` (`native_decide`) |
|---|---|
| `theorem_43_6_nine` (over words) | `checkBuilt_true`, `checkNone_true` |
| `theorem_nine_trees`, `question_6_2_nine` | those two, `allIsos_true`, `reps_facts`, `words_not_parity` |
| `reps_different` | `reps_invariants` |

**`native_decide` trusts the Lean compiler** and the machine it ran on, not only the kernel.

## Sizes and times (4 cores, 15 GB)

| | |
|---|---|
| rows; automaton nodes | 30,951; 18,138 |
| long certificate (words with 28 nodes or more) | 358,974 states, 0 refused |
| short certificate | 174,976 states |
| words to 27 nodes left over that are not parity words | 187 (84 with no labelling, 103 with one) |
| `lake build Lobster4Nine.Cert`, the two computations | 455 s |
| then `Theorem`, `ExceptionIsos`, `Final` (with the parts of `Lobster4` they import) | 110 s |
| making both certificates alone (no search, no tests) | 112 s, about 1 GB |

## The table

[`rows.txt`](rows.txt): 30,951 rows, the 31,166 of
[`rows_0123abcde.txt.xz`](../../src/lobster/deg4/auto3/rows_0123abcde.txt.xz) without the 215 that have a place of 32 or
more (the Lean automaton holds places in 32 bits). Without them reader B's C++ walk still refuses nothing, and the same
389 words to 27 nodes are left over. Of those 389: 202 parity words, 84 words of the 30 trees, 103 words with a
labelling found by search ([`Labelled.lean`](Labelled.lean)). `ExceptionIsos.lean` is written by
[`isos.py`](isos.py); none of these generated files is trusted.
