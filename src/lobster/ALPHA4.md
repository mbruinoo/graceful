# Degree-4 lobsters as one automaton: four letter sets close (28 Dec 2026)

**Now Proved** (28 Dec 2026, computer-assisted): the clean statement and proof are in
[`lobster_deg4_one_file_B.md`](../../notes/proofs/lobster_deg4_one_file_B.md), README §43.6. This page is the first write-up; its last part, on the full letter set, stays open.

**Result (a computer argument for every size; [referee A](../../tools/meet/referee/alpha4_onA.md): stands; reader B: passed).** Take a lobster with at most 4
edges per node in which **every spine node has at most one branch, or else two branches of which one is a single leaf and the other has at most 2 leaves below it.** It has an α-labelling
unless it has the parity property of [`DEG4.md`](DEG4.md) §2 (then it has none) or is one of the [201 listed trees](deg4/exceptions.txt)
(at most 25 nodes; the referee finds that only 24 of them, of 8 to 14 nodes, are lobsters of this kind). This settles the [Conjecture of `DEG4.md`](DEG4.md) for this part of the class. The full Conjecture is **not**
settled: spine nodes with two branches are not covered when neither branch is a single leaf, or when one is and the other has 3 leaves. **No counterexample was found.**

**Why it matters.** It answers Question 6.2, part 1, of Brinkmann et al. 2012 (is the parity property the only obstacle for large trees of bounded
degree?) for these lobsters, with branch nodes of 4 edges; [README §43.3](../../README.md) had at most 3 edges per node everywhere.
*Prior work:* nothing stating this was found in a short search (referee A, point 8); not a full search.

![a lobster of this kind with its α-labelling, as a tree and as a linear diagram](../../figures/lobster_deg4_onearm.png)

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| word, letter, cap | as in [`DEG4.md`](DEG4.md): the lobster read along its spine, one letter per spine node, the first end leaf (cap) left out | picture above: `cbace` |
| `a b c` | one branch carrying 1, 2, 3 leaves | `a`: a path of 2 nodes hanging at the spine |
| `d` | one branch with no leaf: a single leaf on the spine node | |
| `e` | a bare spine node; also the far end leaf | |
| `0` | two branches, both single leaves | two leaves on the spine node |
| `1` `2` | two branches: a single leaf, and a node with 1 or 2 leaves | `1`: a leaf and a path of 2 nodes |
| block, row | a labelled stretch of the spine, from one place to another; `B p w q`: `p` is the first spine node's number counted from the bottom of its colour, `q` the last one's counted from the top | a line of the table |
| the automaton N | reads the word letter by letter and keeps every row that may be part-way through | |
| refused word | a word that no chain of rows labels | |
| the letter sets | `abcde` (one branch at most), `0abcde` (also two leaves), `01abcde`, `012abcde` (also the letters `1`, `2`) | |

## The argument (half a page)

1. **Reading.** A word is labelled if it can be cut into stretches, each with a stored labelling, that fit: a stretch ending on place q is
   followed by one starting on place q (the ring step, Younso, hexagon 2611.01156). A stretch can be read backwards. For letters `0`, `1`, `2` there is
   also the join at a shared spine node (the idea of the degree-four repository of sparklesviii23; none of its code or data; both joins in
   [`DEG4.md`](DEG4.md) §1). `abcde` uses the ring step only. A first stretch may include the cap.
2. **All words at once.** After a word u, what can still follow depends only on the set of rows part-way through, the parity kind of u and
   its number of nodes (up to 28). So the words of every length are walked as states of one automaton.
3. **Antichain** (De Wulf, Doyen, Henzinger, Raskin, CAV 2006). A state need not be followed if one already followed has a *smaller* set of
   rows, provided it also has at least as many nodes (up to 28) and the same parity kind, or one that can no longer become a parity tree: whatever the smaller can finish, the larger can too. The walk then ends: after finitely many states nothing new appears.
4. **Acceptance.** At every state reached, adding the far end leaf gives a labelled word, unless the tree has at most 27 nodes (settled by
   the Observation of `DEG4.md` §3 and §8) or the parity property (§2, by hand). Every state reached passes, so every word does. ∎

**By hand:** the joins, the parity obstruction, why dropping larger sets is safe. **By machine only:** the rows, the walk, and the trees of at
most 27 nodes.

## Checks

| Check | `abcde` | `0abcde` | `01abcde` | `012abcde` |
|---|---|---|---|---|
| [`auto.cpp`](deg4/auto/auto.cpp): states kept, refused words | 2,599,745; 0 | 2,975,510; 0 | 3,887,075; 0 | 4,918,038; 0 |
| [`indep.cpp`](deg4/auto/indep.cpp), a second program (own trie, joins and walk; reads rows only) | 4,351,917; 0 | 5,157,940; 0 | 7,212,248; 0 | 9,852,179; 0 |
| Whole trees built from the rows and tested from the definition ([`trees.py`](deg4/auto/trees.py): 2,000 random and 500 periodic words, 28 to 2,000 nodes) | 2,500 built, 0 wrong | 2,500 built, 0 wrong | 2,500 built, 0 wrong | 2,500 built, 0 wrong |

**Frozen rows.** The counts above are for one file, `deg4/alpha4_frozen_rows_28dec.txt.xz` in the scratch store (5,418,680 rows, the five row files in name order; SHA-256 unpacked `ae74a6899c2a30c884e87145eeca3618d998db595ce42f69cb20a73d2675a012`). The deputy ran `run.sh` from start to end on them on 28 Dec: 0 refused on all four sets in both programs, 2,500 trees built per set with 0 wrong, rows 0 wrong.

Every row is tested from the definition by [`check_rows.py`](deg4/check_rows.py) (the new ones: 0 wrong). Both programs were written
in one session by one author. The brief asked for the certificate to be saved as a list of sets: it was **not** saved (millions of sets); the
second program recomputes the walk instead. Run again: `sh src/lobster/deg4/auto/run.sh DIR` (run from start to end by the deputy). Rows in the scratch store:
`deg4/auto_rows_28dec.txt.xz`, with the four files of `DEG4.md` §7 and `RESETS4.md`.

## The full letter set: how far (open)

All 15 letters, same method (each round: run the walk, give every refused word a row):

| Rows | states kept | refused words | longest |
|---|---|---|---|
| stored rows of 27 and 28 Dec | 1,542,264 | 35,712 | 29 letters |
| after round 1 | 2,068,399 | 34,662 | |
| after round 2 | 2,475,703 | 30,624 | 33 |
| after round 3 | 2,817,542 | 29,734 | 33 |
| plus start blocks for short starts | 2,798,052 | 29,103 | |

The walk **closes every time**: it finds the whole list of refused words in minutes, which earlier methods did not. But the list shrinks
slowly and the state count grows, so the loop was stopped after 4 rounds (the brief allowed 20), in favour of smaller letter sets. All
refused words of rounds 1 to 4, about 131,000, were labelled when asked (a stretch or the whole tree); none was shown impossible.

**Forced starts** (**Observation**, complete search). A first stretch cannot be `09`, `09e`, `09ee`, `d7` or `d7d`: no labelling of these, with
the cap, for any place of the last node. So those words need long first stretches, and they are the bulk of the refusals. About 80% of the
refused words were accepted when read from the other end, which one automaton reading forwards does not use.

**Next step, if wanted.** Go on adding letters one at a time (`grow` order `0123abcde`, `01234abcde`, …): each refused word becomes a row
([`loop.sh`](deg4/auto/loop.sh)). Or give the automaton both reading directions.

## Draft brief for referee A (not launched)

Attack the result above. Read this page and `DEG4.md` §1 to §3. In order: (1) is the word description complete (every lobster of the stated kind
is a word over `012abcde` for some spine; both spine ends leaves)? (2) is the dominance rule in `auto.cpp` (`Anti::covered`) safe, including the
parity state and the node count? (3) do the two joins in `table.h` (`step`) give α-labellings, and is reading a row backwards right for rows
that start at the cap? (4) is the excuse for at most 27 nodes sound, given that `DEG4.md` rests on an Observation there? (5) write your own walk
for `abcde` from the rows and the definition of the ring step. State the first gap found, or that none was found and what was not checked.
