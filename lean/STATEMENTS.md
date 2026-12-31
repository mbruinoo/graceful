# What is claimed, and what has checked it

Every claim below is written out in one file, [`Statements.lean`](Statements.lean), which uses nothing of ours: only
Lean's mathematics library. An **α-labelling** is a graceful labelling with some number that separates the two ends of
every edge. "≤3 edges" means at most 3 edges at every node.

| Claim | Name in the file | [README](../README.md) | Checked by | Axioms |
|---|---|---|---|---|
| Hanging a suitable tree on the root of a tree whose root takes every position keeps that property (Theorem J) | `GT.theoremJ` | [note](../notes/note_root_positions/note.md) | Lean | 3 |
| A tree of diameter 4 that is not a caterpillar has no α-labelling (Rosa 1967) | `GT.rosa3` | classical | Lean | 3 |
| Lobsters of one class (at most 4 edges): α-labelling exactly when no parity property and not one of 24 trees | `Lobster4.theorem_43_6_trees`, `question_6_2` (from 15 nodes), `reps_different` | 43.6 | Lean | 3 + N |
| The same with one more branch pair: 30 trees | `Lobster4.Nine.theorem_nine_trees`, `question_6_2_nine` (from 16), `reps_different` | 43.6 | Lean | 3 + N |
| Trees with ≤3 edges within 3 steps of a path: α-labelling exactly when no parity property and not one of 5 trees | `ThreeSteps.theorem_43_7_trees`, `question_6_2` (from 13), `reps_different`, `reps_are_exceptions` | 43.7 | Lean | 3 + N |
| Every tree is 6-gracious and 7-gracious | `OnPaper.gracious_6_7` | 45 | [paper](../notes/proofs/gracious6_B_30dec.md) | |
| For each k, large trees with fewer than k leaves at every node are k-gracious | `OnPaper.gracious_of_large` | 46 | [paper](../notes/proofs/step_B_30dec.md) | |
| The same for sums in any group of k elements (k-cordial) | `OnPaper.cordial_of_large` | 46 | [paper](../notes/proofs/step_B_30dec.md) | |
| Long stretches joined three at a time, to any depth, have an α-labelling | `OnPaper.balanced_junctions` | 43.10 | [paper](../notes/proofs/long_arms_8_B_29dec.md) | |

**Axioms.** "3" is Lean's three standard ones (`propext`, `Quot.sound`, `Classical.choice`). "N": these proofs also use
`native_decide`, 20 times in all. Each use is an extra assumption: a large finite computation was run by compiled code
and its answer believed. So one trusts the Lean compiler and the machine, not only the small proof checker.

**What was run** (30 Dec 2026, Lean 4.37.0-rc2). [`comparator`](https://github.com/leanprover/comparator) (Apache 2.0;
now built into Lean as `lake comparator`) on the 12 Lean theorems with [`statements.json`](statements.json):

* statements in `Statements.lean` equal to the ones proved: **success**, all 12. With one number changed on purpose: failure.
* axioms: Theorem J and diameter 4 alone are **accepted**. The full list is **rejected**, at the first `native_decide`
  axiom. That is expected: the tool cannot permit these (their names exist only beside the proofs).
* kernel replay: inside the tool for the two accepted; with `leanchecker` for the rest (50 of our modules, no error).

It ran as the administrator of a throwaway container, against a downloaded Mathlib, which its instructions advise against.

**To run it again** (`.lake/packages` must be a real folder, not a link):

```sh
lake build && lake comparator --config statements.json   # ends at the native_decide axiom, after the statements have matched
```

The file of claims and [`StatementsProof.lean`](StatementsProof.lean), which gathers the proofs, are not part of a plain `lake build`.

**Limits.** In the last four rows Lean has only checked that the statement makes sense, on small examples in the file;
not that it is true, and not that the size conditions of 43.10 can all be met. There each end stretch is read from the
end that is joined. That the 24 and the 30 trees have no α-labelling is not a separate statement here.

**Second reading** (acting helm, 30 Dec 2026). `OnPaper.balanced_junctions` was read against the five conditions of its [proof file](../notes/proofs/long_arms_8_B_29dec.md), section 1, and agrees with them.
[`check_junction_graph.py`](check_junction_graph.py) rewrites the Lean definition of the tree in Python and compares it with a separate builder on 400 random small trees: the same trees, at most 3 edges at every node.
The class and the parity property of `ThreeSteps` were read against README 43.7 and agree (a path may be lengthened until it runs from leaf to leaf).

## All large trees are A-cordial and k-gracious: the whole theorems

**Checked by Lean: for every finite abelian group A there is an N such that every tree on at least N nodes is
A-cordial** ([Conjecture 6.3 of Erickson and others](https://arxiv.org/abs/2211.10044); the definition is their 2.2
and is the same, by `Iff.rfl`, as `OnPaper.IsCordial` in `Statements.lean`). Nothing is assumed. The sizes are not the paper's.

**And for differences: for every k ≥ 1 there is an N such that every tree on at least N nodes is k-gracious**
(`Cordial.all_large_trees_gracious`; `Cordial.IsGracious` is the same, by `Iff.rfl`, as `OnPaper.IsGracious`). This is
for large trees only: it does not prove `OnPaper.gracious_6_7`, and not the sizes of `OnPaper.gracious_of_large`.

| In [`Cordial/`](Cordial) | What it says | Axioms |
|---|---|---|
| `Cordial.conjecture_6_3` | the statement above, for trees on the nodes 0, …, n−1 | 3 |
| `Cordial.all_large_trees_cordial` | the same, for any finite node set | 3 |
| `Cordial.small_trees` | (S), [README 46](../README.md) for sums: every large tree with fewer than 2k leaves at every node is A-cordial (k = size of A) | 3 |
| `Cordial.conjecture_6_3_of_S`, `conjecture_6_3_of_SPaper` | the last step alone, from (S) with any constants or with the paper's | 3 |
| `Cordial.erdos_ginzburg_ziv_abelian` | among 2k − 1 elements of A some k add to 0 | 3 |
| `Cordial.all_large_trees_gracious` | every large tree is k-gracious | 3 |
| `Cordial.graced_small` | (S) for differences: every large tree with fewer than 2k leaves at every node | 3 |

No `sorry`, no `native_decide`, no computation by program. `lake build Cordial`.

**`comparator`** (30 Dec 2026, by the writer): the claims alone are in [`CordialChallenge.lean`](CordialChallenge.lean),
which uses only Mathlib. `lake comparator --config cordial.json --inadvisably-no-sandbox`: **accepted** (statements equal,
only the three axioms, default kernel); with one number of a statement changed it fails. Run **without the sandbox**.

**Second run, sums only** (acting helm, 30 Dec 2026, other container, fresh Mathlib): all nine files then there build; `leanchecker` replays each of them without error; the axioms are the three standard ones. The final statement was read, and [`SecondStatement.lean`](Cordial/SecondStatement.lean) states the theorem again without the writer's definitions ("the set of n for which some tree on n nodes is not A-cordial is finite") and derives it. What a person must check is that statement, about ten lines.

**The size.** For A a product of g cyclic groups, (S) starts at 8·(10⁴(g+1))²·k⁵·(g+3) + 10⁶(g+1)·k·(R+1) + 1 nodes
(R = `room`, about 3k·Σdᵢ), and N = 2k·(that + 1) + 3. No effort was made to make it small. So the paper's numbers
(10²⁴·k⁴ in `OnPaper.cordial_of_large` above) are **not** checked by this.

**How the proof of (S) differs from the paper's** ([`Cordial/PLAN.md`](Cordial/PLAN.md)): a second moment in place of
tail bounds; only "fewer than 2k leaves" is needed; Hall's theorem of 1952 and Erdős–Ginzburg–Ziv are proved from
scratch. Files: `Hall`, `Fill`, `Fill2` (two neighbours), `Count`, `Theorem`, `Final` (facts about trees), `Small`
(the two cases).

**Differences** (`Gracious.lean`). Write h = f on the top nodes and h = −f on the bottom ones: the difference of an edge
is the sum of h over its ends, so the filling is that of the sums. The free nodes are all top. The sum condition is met
by moving one leaf and, if that leaf is bottom, one merged node too (changes 3y and 8z, which give every element).
Second run by the acting helm (30 Dec 2026): builds, replays in `leanchecker`, three standard axioms; `IsGracious` read against its [glossary entry](../GLOSSARY.md#k-gracious).

**The last step came out shorter than on paper.** Take a tree that is not A-cordial, with m edges, m > K. By (S) some
node has at least 2k leaves. Take off a multiple of k of them: the rest is still not A-cordial, and **at most one node
that was not a leaf becomes one** (only the node they hung on can). So by induction
2k·(nodes that are not leaves) ≤ 2k·(K+1) + m: each round adds 2k on the left, and the at least 2k edges it removes
pay for it. No logarithm, and no list of the chosen nodes.

## The k-th shortest edge has length k + O(log n)

**Checked by Lean: every tree on n nodes with at most D ≥ 3 edges at a node can be numbered 0, …, n−1 so that the k-th
shortest edge has length at least k and at most k + w − 1 (never more than n−1), for every k, where
w = (D−2)·⌊log₂ n⌋ + D − 1.** This is Theorem A of [`exact_blocks_B`](../notes/proofs/exact_blocks_B_31dec.md)
(sections 1 and 2, the easy bound on w). A graceful labelling is the case where the k-th length is exactly k, so this is
**not** graceful: the lengths are off by up to w−1. It says something only when n is much larger than w. Exact blocks of
lengths (Theorem B there) are **not** formalised.

**Reading the Lean statement.** `len f d` is the length of the edge d: the distance between the numbers at its ends. The
two counts say "at most k−1 edges are shorter than k" (so the k-th shortest has length ≥ k) and "at least k edges have
length ≤ k−1+w" (so it has length ≤ k−1+w).

| In [`Nearly/`](Nearly) | What it says | Axioms |
|---|---|---|
| `Nearly.nearly_graceful` | the statement above | 3 |
| `Nearly.path_exact` | control: on a path the lengths are exactly 1, …, n−1 | 3 |
| `Nearly.theoremA` | the same for **any** order in which each new node hangs on an earlier one, with w the largest number of edges ever joining "already met" to "not yet met" | 3 |

No `sorry`, no `native_decide`, no computation by program. `lake build Nearly`. The claims alone, from Mathlib's
definitions, are in [`NearlyChallenge.lean`](NearlyChallenge.lean): `lake comparator --config nearly.json
--inadvisably-no-sandbox` **accepts** them (by the writer, 31 Dec 2026, default kernel, without the sandbox), and fails
when w is lowered by one in the claim. One run, by the writer.

**Second run (acting helm, 31 Dec 2026).** Built from the same files on a separate Lean 4.37.0-rc2 and Mathlib: no error; `leanchecker` replays both files; the same three axioms. A statement written independently, with lengths and degrees spelled out as plain sets ([`SecondStatement.lean`](Nearly/SecondStatement.lean): for every t, at most t edges have length at most t, and more than t have length at most t + w), follows from it.

**How it goes.** Count one colour up from 0 and the other down from n−1, along the order (`Order.lean`). The order is
depth-first with the largest branch last (`Dfs.lean`): every time an edge is left waiting along the path from the root,
the branch being walked has at most half the nodes of the one above it.

## Every tree: the k-th shortest edge within 4√n of k

**Checked by Lean: every tree on n nodes can be numbered 0, …, n−1 so that, for every k, the k-th shortest edge has
length within 4√n of k.** No condition on the tree. This is the theorem of
[`every_tree_B`](../notes/proofs/every_tree_B_31dec.md), sections 1 to 3. A graceful labelling is the case of error 0,
so this is **not** graceful; and for n ≤ 17 the statement is empty of content (4√n is then about n−1 or more).

**Reading the Lean statement** (`Nearly.every_tree`). There are a whole number E with E² ≤ 16n and a numbering f such
that, for every k from 1 to n−1, at most k−1 edges have length below k−E (written `len f d + E < k`) and at least k edges
have length at most k+E.

No `sorry`, no `native_decide`, no computation by program; axioms `propext`, `Classical.choice`, `Quot.sound`.
`lake build Nearly`. The claim alone, from Mathlib's definitions, is in [`EveryChallenge.lean`](EveryChallenge.lean):
`lake comparator --config every.json --inadvisably-no-sandbox` **accepts** it (by the writer, 31 Dec 2026, default
kernel, without the sandbox), and fails when 16 is changed to 15 in the claim. That failure only shows the two
statements are compared; it does not show 16 is best. One run, by the writer.

| file | what is in it |
|---|---|
| [`EveryCut.lean`](Nearly/EveryCut.lean) | at most n/(h+1) cut nodes leave pieces of at most h nodes; the greedy order of the pieces |
| [`EveryCount.lean`](Nearly/EveryCount.lean) | numbering from both ends |
| [`EveryFill.lean`](Nearly/EveryFill.lean) | which colour goes left, pair by pair, and the three counts of edges |
| [`Every.lean`](Nearly/Every.lean) | h = the least with 5h² ≥ 2n, the constant, and n ≤ 17 |

No gap was found in the written proof. Not formalised: the running time, and the two consequences listed there
(even filling; one node with many branches).

**Second run (acting helm, 31 Dec 2026).** Built from the same files on a separate Lean 4.37.0-rc2 and Mathlib: no error; `leanchecker` replays every file; the same three axioms. A statement written independently ([`EverySecondStatement.lean`](Nearly/EverySecondStatement.lean)): sort the n−1 edge lengths, shortest first; then the k-th entry a_k has |a_k − k| ≤ 4√n for every k. It follows from `Nearly.every_tree`.

## Large trees with two leafy nodes are graceful

**Checked by Lean: for every γ with 0 < γ ≤ 1/10 there are c > 0 and n₀ such that a tree on n ≥ n₀ nodes is graceful when two of its nodes have at least n^(1−c) leaves each, at least n^(1−c) other nodes have two or more leaves, every other node has at most n^(1/2−2γ) neighbours, and those two nodes have at most that many neighbours that are not leaves.**
Theorem `two_leafy_nodes_graceful`; [README 49](../README.md), [proof on paper](../notes/proofs/two_stars_B_31dec.md), [files](TwoStars/PLAN.md). Exactly graceful, no error; but only for these trees, and n₀ is not computed.

* **The corollary too:** `TwoStars.hang_graceful` ([`Hang.lean`](TwoStars/Hang.lean)): hang between m^(1−c) and m^(1+c) new leaves on each of two nodes of a large tree on m nodes in which every node has at most m^(1/2−2γ) neighbours and at least m^(1−c) nodes have two or more leaves; the result is graceful.
* Axioms: the three standard ones. No `sorry`, no `native_decide`. `lake build TwoStars`. The claim alone, from Mathlib's definitions: [`TwoStarsChallenge.lean`](TwoStarsChallenge.lean), with [`two_stars.json`](two_stars.json) for `lake comparator` (not run yet).
* **Second run (acting helm, 31 Dec 2026).** Built from the same files on a separate Lean 4.37.0-rc2 and Mathlib: no error; `leanchecker` replays all 87 files, the corollary included; the same three axioms. The page's statement written out once more with other Mathlib notions ([`SecondStatement.lean`](TwoStars/SecondStatement.lean)) is accepted as proved by `two_leafy_nodes_graceful`.

## Every tree is graceful up to an error below every power of n

**Checked by Lean: for every ε > 0 there is a K such that the nodes of every tree with n ≥ 2 nodes can be numbered 0, …, n−1, each number once, with the k-th shortest edge within K·n^ε of k, for every k.**
Theorem `SmallPower.small_power`; [README 47](../README.md), [proof on paper](../notes/proofs/small_power_B_31dec.md), [files](SmallPower/PLAN.md). The case of error 0 is the Graceful Tree Conjecture, which this does not prove.

* **Reading the statement.** K depends on ε only. `f : V ≃ Fin n` is the numbering; `Nearly.len f` the length of an edge; `l` the list of the lengths of all edges, shortest first; `l[i]` against `i + 1` is the k-th length against k.
* **Not in Lean:** the explicit bound with one constant for all D, and Theorem 2 of the page.
* Axioms: the three standard ones. No `sorry`, no `native_decide`. `lake build SmallPower`. The claim alone, from Mathlib's definitions: [`SmallPowerChallenge.lean`](SmallPowerChallenge.lean), with [`small_power.json`](small_power.json) for `lake comparator` (not run yet).
* **Second run (acting helm, 31 Dec 2026).** Built from the same files on a separate Lean 4.37.0-rc2 and Mathlib: no error; `leanchecker` replays every file; the same three axioms. A statement written out once more with Mathlib notions only ([`SecondStatement.lean`](SmallPower/SecondStatement.lean)) is accepted as proved by `small_power`.
