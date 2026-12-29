# README §43.6 in Lean: the theorem is machine-checked, with no `sorry`

For every word `v` in the eight letters `e d a b c 0 1 2`, the tree of `v e` has an α-labelling exactly when `v` is
not a parity word and not one of 59 listed words (the words of the 24 exceptional trees, 8 to 14 nodes).

```lean
theorem theorem_43_6_graph (v : List Nat) (hv : ∀ l ∈ v, l < 8) :
    (∃ f, GT.IsAlpha (tree v) f) ↔ kind abc8 v ≠ 3 ∧ v ∉ exceptionWords      -- Graph.lean
theorem tree_isTree (v : List Nat) : (tree v).IsTree                           -- Graph.lean
```

The proof is that of [`lobster_deg4_one_file_B.md`](../../notes/proofs/lobster_deg4_one_file_B.md), on the
[14,096-row table](../../src/lobster/deg4/small/README.md) ([`rows.txt`](rows.txt) is that file unpacked).

## Build

```sh
sh lean/setup_mathlib.sh                                   # once
cd lean && mkdir -p .lake && ln -sfn ~/leanml/gtc/.lake/packages .lake/packages
lake build Lobster4.Graph                                  # 91 s on 4 cores from a clean Lobster4, 78 s of it Cert.lean
```

## Axioms (`#print axioms`)

| Theorem | Axioms |
|---|---|
| `tree_isTree`, `parity_none` | `propext`, `Classical.choice`, `Quot.sound` |
| `built` | those three and `checkBuilt_true._native.native_decide` |
| `theorem_43_6`, `theorem_43_6_graph` | those, and `checkNone_true._native.native_decide` |

**`native_decide` trusts the Lean compiler** (and the machine it ran on), not only the kernel.

## What a person must read to trust the statement

* `Graph.lean`, up to `tree`: `nodesOf`, `kinds`, `parent` (which tree a word is), with `abc8` and `kindsOfLetter`.
* `GT.IsAlpha` ([`Graceful/Defs.lean`](../Graceful/Defs.lean)), `IsGraceful` ([`GTCStatement.lean`](../GTCStatement.lean)), `Nest.Throat`.
* `kind` (`Walk.lean`: `isX`, `isY`, `kstep`): what "parity word" means here.
* `exceptionWords` ([`Exceptions.lean`](Exceptions.lean)).

Nothing else: the certificates are made by untrusted code (`Gen.lean`) and tested by proved tests.

## Not in Lean

* **Lemma 2**: that every lobster of the class in §43.6 is the tree of some word. The theorem is about words.
* That the 59 words are exactly 24 different trees (Lean checks only that none of them has an α-labelling).
* That `kind = 3` is the graph-theoretic parity property (Lemma 4). The theorem does not need it: it proves
  directly that such words have no labelling.
* The corollary on Question 6.2 of Brinkmann et al.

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

* `decide +kernel` on 100 rows of the table: 2.8 s over the import time. All rows, both ways round, would be about
  13 minutes (extrapolated).
* The walk (1.3 million steps in the long certificate alone) **cannot be run by the kernel as written**: the
  automaton is an `Array` (a list to the kernel), rows are looked up in a hash set, and the builder is `partial`.
  It would need trie encodings and the certificates written out as terms. Not tried.
* Smaller letter sets, long walk only, compiled: `e d` 1,946 states (24 ms); `e d a` 15,738 (0.5 s); `e d a b c`
  96,196 (11 s); no word refused. These are the only sizes where a kernel run looks worth trying.

## Changing the class

`Defs`, `Join`, `Check`, `Walk`, `Search` take the letter list as a parameter (at most two levels: branch and leaf;
places below 32). `Parity` asks that every odd-colour letter have one branch (`paritySafe`). `Run`, `Theorem`,
`Graph` are fixed to the eight letters. A new class needs its table, its exception list, and these three edited.
Three steps from the spine needs a deeper `Br`.
