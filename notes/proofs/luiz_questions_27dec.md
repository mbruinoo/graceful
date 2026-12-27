# Two questions of Luiz on lobsters with largest degree three (reader B)

**Helm note (27 Dec).** A referee passed this file ([report](../../tools/meet/referee/luiz_questions_onB.md)); entered as Proved in README §43.3. Read with its repairs: "no lower than 10" for Question 7.2 holds if "without Y-legs" means for some spine (for every spine, 7.2 is yes at every size); §5: no such lobster has a Y-leg, so the thesis leaves only those with two forbidden endings and an unbalanced contree (108 of the 6,868 to 22 nodes; smallest 0PP0).

**Theorem.** *Let G be a [lobster](../../GLOSSARY.md#lobster) with largest degree 3.*
1. *If G has at least 15 nodes, no Y-leg, two forbidden endings, and is not in the family ℱ, then G has an [α-labelling](../../GLOSSARY.md#alpha-labelling).*
2. *If G has at least 15 nodes and a Y-leg, then G has an α-labelling.*

These are yes, for every size, to Questions 7.2 and 7.3 of A. G. Luiz's doctoral thesis (Unicamp 2018, p. 161). They follow from
[README §43.3](../../README.md), which lists every lobster with at most 3 edges per node that has no α-labelling
([proof](subcubic_lobster_alpha_26dec.md), computer-assisted; its method is Younso's, who claims the weaker "graceful").

**What was known.** Luiz, Theorem 4.4 (p. 92): yes with no Y-leg and at most one forbidden ending. By computer, for 15 to 36 nodes, both answers were yes already
(Brinkmann, Crevals, Mélot, Rylands and Steffen 2012, as reported on p. 91 of the thesis). New here is every size. **Unread:** Luiz, Campos and Richter,
[Discrete Appl. Math. 268 (2019) 137–151](https://doi.org/10.1016/j.dam.2019.05.004), and what cites it. So the questions are open *as far as we have read*.

**Verdict: argument complete, my check passes.** The status word is for the helm. The [writer's note](../luiz_questions_26dec.md) and
[referee A](../../tools/meet/referee/luiz_questions_A.md) came first; A's repairs are built in, and §3 below replaces the argument about ℱ by a shorter one.

![one lobster for each question, with an α-labelling](../../figures/luiz_questions.png)

| Part | How |
|---|---|
| The definitions read as letters (§2), ℱ among lobsters (§3), the answers (§4), the perfect matchings (§5) | by hand |
| §43.3: the exceptions have no α-labelling | by hand, in its own proof |
| §43.3: every other such lobster has one | 1,044 stored labellings, each testable by a person; the closing of a finite graph of 19,619 states is **machine only** |

Nothing computed in this file is needed for the argument. The program in §6 is a check.

## 1. Words

| Handle | Plain meaning | Example |
|---|---|---|
| **spine** | a longest path v₁, …, v_t of the tree (thesis p. 19) | |
| **leg** | remove the spine's edges; the pieces that still have an edge are the legs (p. 92). A leg includes its spine node | |
| **1-leg, 2-leg, Y-leg** | a leg that is a path of 2 nodes, a path of 3 nodes, or a node with three neighbours | letters `L`, `P`, `C` |
| **word** | one letter for each of v₂, …, v_{t−1}: `0` if the node is in no leg, else its leg's letter | `0P0`: a path of 5 nodes, a path of 2 more nodes hung on its middle |
| **forbidden ending** | at the v₁ end (p. 92): a 2-leg at v₃ with v₂ bare or in a 1-leg; or a 2-leg at v₄ with v₂ and v₃ in 1-legs. The same three from the v_t end | a word that begins `0P`, `LP`, `LLP`, or ends `P0`, `PL`, `PLL` |
| **ℱ** | take a tree T′ with 4k nodes, every degree odd, and put one new node on every edge (p. 91) | k = 1: `0P0` |

## 2. The definitions as letters

By §2 of [the proof of §43.3](subcubic_lobster_alpha_26dec.md), for *every* longest path of a lobster with at most 3 edges per node, each inner spine node carries nothing, a leaf, a
path of 2 nodes, or a node with two leaves. With the spine node counted in, these are: no leg, a 1-leg, a 2-leg, a Y-leg. So every choice of spine gives a word, and
the table above translates each definition exactly. The three beginnings exclude each other, so an end has at most one forbidden ending, and
"two forbidden endings" means one at each end.

The word depends on the spine chosen: `0PL`, `LP0` and `0C0` are one tree, and only the last shows a Y-leg. This does no harm. An α-labelling belongs to the
tree, and §4 uses only the number of nodes and whether the tree is in ℱ.

## 3. The lobsters in ℱ

**Lemma.** *The lobsters with largest degree 3 in ℱ are exactly `(0P)^i 0` with i odd, on 4i + 3 nodes. For every choice of spine they have two forbidden endings and no Y-leg.*

*Proof.* Let G be such a lobster, made from T′. The new nodes have degree 2, the old ones degree 1 or 3, and every edge joins a new node to an old one. Take any spine.
* v₁ is a leaf, so it is old. New and old alternate along the spine, so v₂, v₄, … are new and v₃, v₅, … are old. v_t is a leaf, so it is old too.
* A new spine node has both its edges on the spine: letter `0`.
* An old inner spine node has degree 3, so one edge leaves the spine. It goes to a new node, which has one further neighbour. That neighbour is 2 steps from the spine, so in a lobster it is a leaf: letter `P`.

So the word is `0P0P…P0` with some number i ≥ 1 of letters `P` (i = 0 has no node of degree 3). It begins `0P` and ends `P0`. T′ has i nodes of degree 3 and the leaves:
v₁, v_t and the i far ends. That is 2i + 2 nodes, and 4k = 2i + 2 says i = 2k − 1, which is odd.
Conversely, in `(0P)^i 0` with i odd, take out the nodes of degree 2 and join their two neighbours. This gives a tree on 2i + 2 nodes, a multiple of 4, with all degrees 1 or 3. ∎

## 4. The two answers

§43.3: a lobster with at least 3 nodes and at most 3 edges per node has an α-labelling unless it is one of the five trees `0PL`, `0CL`, `LCL`, `00CL`, `0PCL`
(8, 9, 10, 10, 12 nodes) or `(0P)^i 0` with i odd.

*Proof of the Theorem.* G has at least 15 nodes, so it is none of the five. By the Lemma, the others are the lobsters of ℱ. In part 1, ℱ is left out by hypothesis.
In part 2, no member of ℱ has a Y-leg. ∎

**ℱ has to be left out of 7.2:** its members have two forbidden endings and no α-labelling (thesis, Theorem 2.44). The thesis does not leave ℱ out of 7.3, and need not.

**Where the bound 15 can go.** Only the five trees matter below 15. All five have a Y-leg for some spine (`0C0` = `0PL`), and the largest has 12 nodes: Question 7.3 has the answer yes from **13** nodes on, and not from 12. A
tree of the five with no Y-leg and two forbidden endings for some spine is `LP0` = `0PL` (8 nodes) or `LPL` = `0CL` (9 nodes), as the list of readings in §5 of the proof of §43.3 shows. So
Question 7.2 has the answer yes from **10** nodes on, and not from 9.

## 5. Own lead: lobsters with a perfect matching

**Corollary.** *Every lobster with largest degree 3 and a perfect matching has an α-labelling.*

This is Conjecture 4.2 of the thesis (Brankovic and others: all *trees* with largest degree 3 and a perfect matching), for lobsters. The thesis calls it open even for lobsters (p. 92) and
settles the case of a balanced contree (Corollary 4.7). By computer it was known to 28 nodes (p. 91), and through the search of 2012 to 36. The 2019 article has "trees with a perfect matching" in its title and is unread,
so the same caution applies.

![a lobster with a perfect matching and its α-labelling; an exception, which has none](../../figures/luiz_perfect_matching.png)

*Proof.* Each of the five trees has a node with two leaves (the fork; in `0PL` it is seen in the reading `0C0`). Two leaves on one node cannot both be matched. The family has 4i + 3 nodes, an odd number. So no exception of §43.3 has a
perfect matching. ∎

## 6. My check

```sh
sh notes/proofs/check_luiz_questions/run.sh      # about 10 s on 4 cores
```

[`classify.cpp`](check_luiz_questions/classify.cpp) works on the bare tree with the thesis's definitions. It makes every tree once, by its centroid; takes every spine; finds the legs as pieces;
counts forbidden endings; builds ℱ *forwards* from all trees T′; and looks for an α-labelling, which it tests from the definition. "None" means a completed search. Our letters appear only at the end,
to write down the exceptions of §43.3. It shares no code with the writer's or the referee's program (the referee grew trees leaf by leaf and undid the subdivision); I had seen parts of the referee's program before writing mine.

| Nodes | lobsters, largest degree 3 | in ℱ | Theorem 4.4's class: all / without | Q 7.2: all / without | Q 7.3: all / without | perfect matching: all / without |
|---|---|---|---|---|---|---|
| 4 to 14 | 919 | 1 | 722 / 0 | 32 / 2 | 244 / 5 | 114 / 0 |
| 15 | 824 | 1 | 594 / 0 | 20 / 0 | 276 / 0 | 0 |
| 16 | 1,595 | 0 | 1,092 / 0 | 40 / 0 | 586 / 0 | 200 / 0 |
| 17 | 3,035 | 0 | 1,990 / 0 | 69 / 0 | 1,201 / 0 | 0 |
| 18 | 5,862 | 0 | 3,661 / 0 | 127 / 0 | 2,488 / 0 | 564 / 0 |

* A tree whose spines give different classes is counted in each. The numbers equal referee A's at every size.
* **Comparison with §43.3:** the trees without an α-labelling are exactly its list to 18 nodes, seven trees (the five, `0P0`, `0P0P0P0`). None was left undecided.
* The last tree without one is at 9 nodes for 7.2 and at 12 nodes for 7.3, as §4 says.
* ℱ to 47 nodes: 1, 1, 2, 6, 18, 66 trees with largest degree 3 for k = 1 to 6. Exactly one of each is a lobster, and it is `(0P)^(2k−1) 0`.

**The source.** I read pp. 19, 62, 90 to 93, 108 and 161 in the verified transcription (two AI readers; no person has compared it with the thesis). I did not open the page images; referee A did, for pp. 91 to 93 and 161.
From the edge lists in the transcription I also tested by program that the seven trees of Figure 4.2 are the seven above, that the two lobsters of Figure 4.3 are `(0P)^5 0` and `(0P)^7 0`,
and that Figure 4.5 (a) to (d) are `0P0L0PPLL`, `0P0C0P0LL`, `0P0P0P0LL`, `00PP0P0LL`. All agree.
