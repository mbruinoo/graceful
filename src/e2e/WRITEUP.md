# The plan, run end to end: where it stops, and what gets it going again

> **Correction (23 Dec 2026).** Written before its referee reports ([`e2e_A`](../../tools/meet/referee/e2e_A.md), [`e2e_B`](../../tools/meet/referee/e2e_B.md)). Theorem J and Corollary V are **Proved** and the joining rule is Classical (Kotzig 1973); README §39. False below, and marked there: gluing "can never reach" a branch with no slot; "about half the slots" for the 17- and 19-node branches; the last two at once for two arbitrary branches.

**What was found.** The [plan](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) "legs first, leaves last" was run as one builder, by rules only, on whole trees.
As it stood it breaks early: it builds nearly every tree on 30 nodes and almost none on 200. It does not break at the leaves. It breaks because a node that still waits for a branch sinks too far from the gap with every arc above it.

One change of view repairs most of that. Do not keep *one* line per branch; keep the *set of slots* on which the branch's root can stand. Those sets join by a two-line rule, and most branches turn out to reach every slot. With them the same trees are built like this:

![trees built, by size and kind](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/e2e_rate.png?raw=true)

1. **Every tree on 5 to 15 nodes, with every branch node as v, is built** (Observation, n ≤ 15; 24,976 choices of tree and v at 15 nodes). At 200 nodes 70 to 100 % of random trees are built, depending on the kind.
2. **[Theorem J](#3-the-rule-that-did-it-argued-not-refereed)** (argued, not refereed): a full branch hung on the root of a full branch is full again, when the sizes are balanced. "Full" means that the root can stand on every slot of its side. No size limit. **[Corrected 23 Dec 2026:** refereed since, no gap; **Proved**, README §39.**]**
3. **The single most valuable missing lemma is now [the last two at once](#5-the-missing-lemma-the-last-two-at-once)**: put the last two branches of v in together. It would settle 23 of the 27 most common failures. For two bare legs with M nodes together and t slots behind v it held in every case searched, for every t up to M − 2 except in two tiny cases (Observation, M ≤ 18 and M = 20). No other t is possible, by counting. No rule for all sizes yet. **[Corrected 23 Dec 2026:** "would settle 23 of the 27" holds only if the last two branches are no exception at that t and the others are full. For two arbitrary branches the statement **Fails**, first for a leaf and a leg of 3 nodes at t = 1 ([e2e_A](../../tools/meet/referee/e2e_A.md) §5).**]**
4. **One wall is real.** Some branches have no line at all with a gap that every arc is above. The smallest that stopped a build has 16 nodes (exhaustive search). Gluing at such a gap can never reach them, so they need another kind of step. **[Corrected 23 Dec 2026:** the last sentence is false. Such a branch cannot go in as one block before the last step, but other branches of v can stand between its parts; smallest example 9 nodes ([e2e_A](../../tools/meet/referee/e2e_A.md) §6).**]**

Every line counted as built was checked from the definition. The Graceful Tree Conjecture stays open.

## Words

| Word | Plain meaning | Small example |
|---|---|---|
| line | a [linear diagram](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#graceful-line) of a graceful labelling | path 0–2–1 |
| throat | a [gap with every arc above it](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#throat); the labelling is then an α-labelling | in 0–2–1: the gap between 1 and 2 |
| depth t of q | t slots lie between q and the throat | in 0–2–1: node 0 has depth 1 |
| far(C), near(C) | nodes of branch C at an even / odd number of steps from its root, the root counted in far | leg of 5 nodes: 3 and 2 |
| [slot set](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#slot-set) of C | all slots, counted from the outside, where the root of C can stand in a line with a throat | c, a neighbour, two leaves: 0, 1, 2 |
| [full](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#full-branch) | the slot set is everything: 0 to far(C) − 1 | the same branch |
| [segment](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#segment) | a branch with one deeper branch cut off at node p; we keep all pairs (slot of the root, depth of p) | see §3 |
| filling | at most 12 new nodes put into the throat, found by search | |
| tail | leaves and short tips held back and put in at the end at sorted gaps, one or two nodes at a time | |
| two at once | the last two branches of v put in together | [picture](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/e2e_two.png) |

## 1. The builder

[`e2e.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/e2e.py) is the plan as it stood: fillings, Theorem 4 of [`src/join`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/WRITEUP.md),
any-slot arms of [`src/hub`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/WRITEUP.md), a bare leg last, nest and pair swap of [`src/tips`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/tips/WRITEUP.md),
clones, sorted gaps. [`slots.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/slots.py) adds slot sets.
Two things are not rules. (i) Search inside pieces of at most 12 nodes, as the brief allowed. (ii) The order of choices is random and repeated (60 passes for the plan, 150 for the final builder), so "not built" means "not built in that many passes".

## 2. The table

Trees built, in percent. 60 trees per entry, 30 at 200 nodes; the same trees for both builders.

| kind | plan 30 | 50 | 100 | 200 | final 30 | 50 | 100 | 200 |
|---|---|---|---|---|---|---|---|---|
| caterpillar-like | 100 | 88.3 | 45 | 16.7 | 100 | 100 | 100 | 100 |
| one or several crowded nodes | 100 | 95 | 50 | 3.3 | 100 | 100 | 96.7 | 86.7 |
| no leaf next to a branch | 100 | 100 | 75 | 3.3 | 100 | 100 | 100 | 100 |
| legs only | 85 | 30 | 1.7 | 0 | 98.3 | 96.7 | 86.7 | 86.7 |
| lobsters | 95 | 73.3 | 20 | 0 | 100 | 100 | 90 | 70 |
| many nodes of degree 2 | 96.7 | 50 | 1.7 | 0 | 98.3 | 95 | 95 | 96.7 |
| uniform random | 100 | 73.3 | 3.3 | 0 | 100 | 100 | 96.7 | 96.7 |

All trees, every branch node as v: 100 % to 14 nodes even when pieces have at most 8 nodes, and at 15 nodes with pieces of at most 12.
At 14 nodes with pieces of at most 8 nodes the slot sets alone do 78.0 %, and the held-back leaves do the rest. Raw tables: [`tables/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/src/e2e/tables).

### What classical gluing alone builds

Two trees can be glued at nodes on 0 when one of them has a throat (Huang, Kotzig, Rosa 1982; [Superdock, Theorems 2.33 and 2.34](https://arxiv.org/abs/1403.1564)). [`glue.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/glue.py) uses only that, in chains of any number, with pieces of at most 13 nodes by search. Same trees, percent built:

| kind | v anywhere: 30 | 50 | 100 | 200 | v on 0: 30 | 50 | 100 | 200 |
|---|---|---|---|---|---|---|---|---|
| caterpillar-like | 100 | 100 | 100 | 100 | 26.7 | 18.3 | 11.7 | 10 |
| crowded | 95 | 21.7 | 1.7 | 0 | 21.7 | 1.7 | 1.7 | 0 |
| no leaf next to a branch | 96.7 | 75 | 8.3 | 0 | 30 | 16.7 | 3.3 | 0 |
| legs only | 90 | 13.3 | 0 | 0 | 0 | 0 | 0 | 0 |
| lobsters | 88.3 | 75 | 35 | 6.7 | 25 | 13.3 | 3.3 | 0 |
| many of degree 2 | 93.3 | 23.3 | 0 | 0 | 5 | 0 | 0 | 0 |
| uniform | 90 | 21.7 | 0 | 0 | 20 | 0 | 0 | 0 |

So at 30 nodes "graceful" is mostly within reach of gluing alone, and what the other rules add is v on 0. From 100 nodes on, except for caterpillar-like trees and some lobsters, gluing alone builds almost nothing. The gain comes from joining at *any* equal depth (Kotzig's lemma), not only next to the gap, and from keeping the whole slot set.
Of the 47 trees the final builder misses at 30 to 200 nodes with v on 0, gluing alone makes 5 graceful with v elsewhere and none with v on 0.
This counts what the program finds, not what gluing could do with larger pieces. It reports that a chain of gluings exists and does not write out the line. At 14 to 16 nodes all 273 yes answers for v on 0 were confirmed by direct search ([`check_glue.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/check_glue.py)).

The nest and the pair swap of [`src/tips`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/tips/WRITEUP.md) are used here only as constructions whose result is checked each time. The builder never relies on their bounds, so the referees' repairs ([tips_A](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/tips_A.md), [tips_B](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/tips_B.md)) change no number.

### Where the plan as it stood stops first

At 200 nodes, 210 trees, 203 of them not built. First step without a rule:

| what was missing | trees |
|---|---|
| **q too deep**: a branch waits at q, and q has more slots behind it than the branch can bridge | 105 |
| **branch, no piece**: q is shallow enough, but no filling of at most 12 nodes starts the branch | 81 |
| a leaf does not go back in (statement A), first or later leaf at that node | 13 |
| **v too deep** | 4 |

![smallest failures of the plan](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/e2e_plan_wall.png?raw=true)

These three are the smallest found with 60 passes; other passes do build them. "v with no bare leg" never came up: that condition belongs to a tip coming off alone, not to v on 0.

**Which lemma would help?** Take a lemma for granted and only count (100 nodes, 30 trees each, 40 passes, percent built):

| | nothing | a leaf always goes in | a bare leg always goes in | a branch can start on any slot |
|---|---|---|---|---|
| caterpillar-like | 33 | 40 | 33 | **87** |
| crowded | 40 | 77 | 47 | **80** |
| no leaf next to a branch | 63 | 90 | 67 | 77 |
| legs only | 0 | 0 | 23 | **70** |
| lobsters | 3 | 23 | 3 | **77** |
| many of degree 2 | 3 | 3 | 10 | **70** |
| uniform | 3 | 10 | 13 | **77** |

So the any-slot lemma for all branches is worth most. That is what §3 is about.

## 3. The rule that did it (argued, not refereed)

**[Corrected 23 Dec 2026:** both referees found no gap in this section; Theorem J and Corollary V are **Proved**, README §39. Clean proofs and wider forms: [note](../../notes/note_root_positions/note.md) §2.**]**

![a full branch](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/e2e_slotset.png?raw=true)

**Joining (Classical:** Kotzig 1973, Lemma 5, p. 273; Huang–Kotzig–Rosa 1982 for the case of two nodes on 0; as used in [`src/join`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/WRITEUP.md)**).** Put a line of C into the throat of a line of X.
If the root b of X has depth d and the root c of C stands on slot d from the outside of C, on the other side, then the arc b–c has length |C|. That is exactly the one length that is missing.

**Inside out.** Turn each side of a line round. The root goes from slot t to far − 1 − t and the throat stays.

![inside out, for a segment](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/e2e_segment.png?raw=true)

**The two-line rule.** Let d be in the slot set of X and in the slot set of C. Hang C on the root b of X. Then b can stand on slot far(X) − 1 − d (C goes into X) and on slot near(C) + d (X goes into C).

*Why.* First: turn X inside out, so b has depth d and slot far(X) − 1 − d; C goes into the throat and nothing outside moves.
Second: change roles. Turn C inside out, so c has depth d; X goes into C's throat with b on its slot d. The near(C) nodes of C on b's side all lie outside X, so b's slot is near(C) + d.

**Theorem J (argued).** Let X and C be full and near(C) ≤ far(X) ≤ far(C). Then X with C hung on its root is full.

*Why.* Write f = far(X). Every d from 0 to f − 1 is in both slot sets, because f ≤ far(C). The first line of the rule gives the slots 0 to f − 1. The second gives near(C) to near(C) + f − 1.
The new branch has far = f + near(C). The two blocks cover 0 to f + near(C) − 1 as soon as near(C) ≤ f. ∎

![Theorem J](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/e2e_join.png?raw=true)

**Corollary V (argued).** Let all branches C₁, …, C_k of v be full, and write t_i = near(C₁) + … + near(C_{i−1}). Let t_i < far(C_i) for i < k. For the last one let t_k < far(C_k), or near(C_k) ≤ t_k < |C_k|. Then the tree has a graceful labelling with v on 0.

*Why.* v starts alone on slot 0 with depth 0. Each C_i goes into the throat, with its root on slot t_i of its side. That adds near(C_i) to the depth of v and never moves v. The last one need not leave a throat, so a line of C_k may also be read from the other end.
Its root must stand t_k slots from the end. If t_k < far(C_k), use slot t_k. If t_k ≥ near(C_k), use the line with the root on slot |C_k| − 1 − t_k, which is less than far(C_k), and read it from the other end. ∎

Checked by [`full.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/full.py): 3,401 joined lines from 50 full branches, towers up to 1,152 nodes, 48 trees up to 2,285 nodes for Corollary V; none wrong.

**Segments.** Theorem J only hangs a branch on the *root*. For a branch deeper down, keep the pairs (slot of b, depth of p) for the piece between them. Two pieces compose when the depth of one is the slot of the next, and a pair can be turned inside out like a line. This raised the slot sets alone from 12 % to 83–100 % for most kinds at 100 nodes.

**How many branches are full?** Exact count of all rooted trees (`full.py count`): of 4,766 on 12 nodes 3,051 are full, 360 more miss only the exact middle slot, and 285 have no slot at all.
At 13 and 14 nodes the rules find about 90 to 98 % of the slots that exist, by kind (samples of 60, [`truth.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/truth.py)), and never a slot that does not exist.

## 4. Where the final builder stops

All failures of the final builder at 26, 30, 50, 100 and 200 nodes, 53 trees:

| what is missing | trees | smallest |
|---|---|---|
| **v, no order fits**: even if every branch were full, each one put in sinks v too far for the next | 27 | 26 nodes: legs of 4, 5, 7, 9 |
| **q, no slot at all**: some branch has an empty slot set as far as the rules know | 15 | tree of 100 nodes, branch of 16 |
| crowds of leaves (7 or more at one node) near v or q | 6 | 100 nodes |
| v, slot sets do not meet: sizes fit, but a slot is missing | 5 | 100 nodes |

![the three walls](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/e2e_wall.png?raw=true)

The names are in [`smallest_final.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/tables/smallest_final.txt). No failure turned up at 18, 20, 22 or 24 nodes (400 trees of each kind and size). "Smallest" means smallest found.

**The second wall is partly real.** For the four smallest such branches (16 to 19 nodes) an exhaustive search asked whether a line with a throat exists ([`no_slot.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/tables/no_slot.txt)). For 16 and 18 nodes: none at all. For 17 and 19 nodes: about half the slots exist and the rules miss them. **[Corrected 23 Dec 2026:** false; both branches are full, and the rules miss every slot. The table prints places, not slots ([e2e_A](../../tools/meet/referee/e2e_A.md) §6).**]**
All four have a node with several branches of 2 to 4 nodes on it.

## 5. The missing lemma: the last two at once

![two at once](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/e2e_two.png?raw=true)

v has t slots behind it and two branches left, with M nodes together. Put both in at the same time. This is the last step, so no throat has to be left.

**Counting bound.** The two arcs from v are longer than t and at most M, and different. So t ≤ M − 2; for k branches t ≤ M − k.

**Observation (k bare legs together, M ≤ 12, 2 to 4 legs of 2 or more nodes, exhaustive).** Every t up to M − k works, except when all legs have 2 nodes, for legs 3, 3, and for legs 2, 2, 2, 3; then t up to M − k − 1.
**Observation (two bare legs of 2 or more nodes, M = 13 to 18 and 20).** All 746 cases work, every t up to M − 2.
**Observation (two arbitrary branches, M = 4 to 9).** 353 of 397 pairs work for every t up to M − 2. Most of the misses shown have a crowd of leaves.

**What it is worth.** Granted for two arbitrary branches at v, it settles 23 of the 27 failures "no order fits" **[Corrected 23 Dec 2026:** by size only, with the condition added to item 3 above**]**. The picture is the smallest failure, finished this way.

**Where it stands.** No rule for all sizes. What was tried:

* *Keep the throat.* Two legs together then reach no deeper than one leg alone. Fails already for legs 2 and 2 at t = 0.
* *Hang one leg on the other and move one arc.* Hang C₁ on a node x of C₂, then replace the arc x–c₁ by v–c₁. This keeps the lengths when x stands on slot 2y + t + 1 and c₁ on slot y, counted from the first new slot. If C₁ sits in the throat of C₂, the condition is the old one-by-one condition again. A gain needs lines where the two legs interleave.
* *Count zigzag runs.* If every filling needed a bounded number of zigzag runs, a finite list of formulas would do. Most cases need 3 or 4 breaks at M = 10, 13 and 16, but the number of cases needing more than 4 grows: 0, 11, 31 ([`runs.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/tables/runs.txt)). Not settled. They sit mostly at t near M − 2. The builder needs t only a little beyond what one leg can bridge, and there 3 or 4 breaks are typical. That is where to look for formulas first.

A warning about aiming too high: the same statement for all k legs at once, at t = 0, says that every [spider](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#spider) is graceful with its centre on 0. Whether all spiders are graceful is an open problem. Two at once is the smallest step past the present rules.

## 6. Dead ends

* More passes for the plan as it stood: 2,500 passes give 40 % for legs-only trees at 50 nodes.
* A lemma for bare legs only: little gain (table in §2).
* Segments along the heaviest path only: small side branches need them too.
* Small top pieces with one branch hung on: they reach slots near the two ends, not the middle.
* The hope that branches fill up with size, so that the rate rises: wrong. The slot sets fill, but the sizes at v still have to fit.

## 7. Literature

A light search (22 Dec 2026) found the joins above in Kotzig 1973 and Huang–Kotzig–Rosa 1982, and joins through one arc in several later papers. It found nothing on the *set* of slots of a root or on "full" branches. That is not enough to call Theorem J new. **[Corrected 23 Dec 2026:** the set of slots is Kotzig's depth set, 1973. For the papers read since then see README §39.**]**

## 8. Commands

```sh
cd src/e2e && mkdir -p out
g++ -O3 -march=native -shared -fPIC -o out/fill.so fill.cpp
g++ -O3 -march=native -DMX=40 -shared -fPIC -o out/fill40.so fill.cpp   # only for two.py big, nobr.py and the figures
sh run_tables.sh greedy                         # all tables of section 2, about six minutes
python3 census.py all 15 12 150 min=15 all3     # all trees on 15 nodes
python3 full.py count; python3 full.py join 7; python3 full.py rand 60; python3 truth.py; python3 check_tail.py
python3 two.py 4; python3 two.py big 16; python3 two.py br 8; python3 two.py worth; python3 nobr.py
python3 glue.py 100 60; python3 check_glue.py      # gluing alone; after run_tables.sh
cd ../.. && python3 src/figs/e2e_figs.py
```

Guesses made before each run, and what came out: [`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/expected.md).
