# Referee A on `src/e2e`: slot sets, Theorem J, Corollary V, two at once

**The three all-sizes arguments hold: no gap found in the joining rule, Theorem J or Corollary V.** About 878,000 joined lines and 600 trees of up to 2,368 nodes, all built by my own code, were checked from the definition; none is wrong.
**Three sentences around them do not hold** and should be changed: the wall "gluing can never reach them", "for 17 and 19 nodes about half the slots exist", and the reading of "two at once" as one lemma for any two branches.

| Item in [`WRITEUP.md`](../../../src/e2e/WRITEUP.md) | Verdict |
|---|---|
| Slot set, inside out | **NO GAP FOUND**; one convention for a single node has to be written down (§1) |
| Joining, and the two-line rule | **NO GAP FOUND** |
| Theorem J | **NO GAP FOUND**; neither size condition can be dropped (5 nodes each) |
| Corollary V | **NO GAP FOUND** |
| Segments compose | **NO GAP FOUND** (read only, not tested) |
| §5 counting bound, the two failed routes, the list of exceptions for bare legs | **NO GAP FOUND**; all search numbers reproduced |
| Item 3 of the opening: "the last two at once … would settle 23 of the 27" | **GAP**: for two arbitrary branches the statement that is granted is **false** (smallest: 4 new nodes). It needs its exceptions written in, and full branches (§5) |
| Item 4 and §4: "Gluing at such a gap can never reach them, so they need another kind of step" | **FALSE** for a branch inside a tree; smallest 9 nodes (§6). True only for the branch on its own |
| §4: "For 17 and 19 nodes: about half the slots exist and the rules miss them" | **FALSE**: all slots exist; both branches are full (§6) |

By the notebook's rule, "Proved" also needs the second referee.

## 1. The definitions

Write f = far(C), k = near(C), |C| = f + k. Slots count from 0, from the outside, on the root's own side. Slot s and depth d on a side of f slots satisfy s + d = f − 1.

* **Which side.** The root of X and the root of C must be on opposite sides of the throat. A mirror image always arranges this, so nothing is hidden.
* **A single node.** It has far 1, near 0 and slot set {0}. There is no gap between two dots, so "a line with a throat" needs a convention: the throat is the place beside the dot, on either side. Corollary V starts from exactly this case ("v starts alone on slot 0 with depth 0"), and Theorem J allows it for X and for C. With the convention every argument goes through. **Repair: add that sentence to the Words table.**
* **Small full branches exist.** Every branch of 1 to 4 nodes is full. The list to 8 nodes is in §7.
* **A bare leg is not always full.** Of the legs of 1 to 12 nodes, those of 5 and 9 miss the exact middle slot. All others are full.
* **"Full" is about lines with a throat.** The last branch in Corollary V needs no throat, so asking it to be full is more than necessary, not less.

## 2. The arguments, line by line

**Inside out.** Turn both sides round. An arc from place p on the left to place q on the right of a line of N nodes changes length from q − p to N − (q − p). So lengths 1 to N − 1 are permuted, every arc still passes over the throat, and s becomes f − 1 − s. Slot sets are therefore symmetric. No gap.

**Joining.** Let the left side of X have a slots, with b at place a − 1 − d. Put C at places a to a + |C| − 1.
Arcs of X grow by |C| and become |C| + 1 to |C| + |X| − 1. Arcs of C keep 1 to |C| − 1.
The root c on slot d from the right is at place a + |C| − 1 − d, so b–c has length |C|. The throat of C is under all arcs, b–c included. No gap.

**Two-line rule.** First line: b has depth d after turning X inside out, on slot far(X) − 1 − d, and nothing left of it moves. Second line: the near(C) nodes of C on b's side lie outside X, so b is on near(C) + d. No gap.
The second line is also the first one turned inside out, because the new side has far(X) + near(C) slots. This is a useful check on the two formulas.

**Theorem J.** With f = far(X) ≤ far(C), every d from 0 to f − 1 is common to both sets. The slots reached are 0 to f − 1 and near(C) to near(C) + f − 1. Together they are all of 0 to f + near(C) − 1 when near(C) ≤ f. No gap.
Neither condition can be dropped:

| Dropped | Smallest failure (5 nodes) | Slots of the new root |
|---|---|---|
| near(C) ≤ far(X) | X one node, C a bare leg of 4 | 0, 2 of 0–2 |
| far(X) ≤ far(C) | X a bare leg of 3, C a bare leg of 2 | 1 of 0–2 |

**Corollary V.** v has t_i slots between it and the throat when C_i goes in, and t_i < far(C_i) supplies the slot. Only v's side grows between v and the throat, so v stays on 0.
For the last branch, if near(C_k) ≤ t_k < |C_k| then s = |C_k| − 1 − t_k lies between 0 and far(C_k) − 1, so a line with the root on slot s exists. Read from the other end, the root is t_k slots from the right end and the arc from v has length |C_k|. The arcs of the earlier part still pass over the whole block. No gap.

## 3. Tests, with code that shares nothing with `src/e2e`

I wrote [`enum.cpp`](work_e2e_A/enum.cpp) and [`lib.py`](work_e2e_A/lib.py) from the definitions. I had read `full.py` and `slots.py` before writing them; no line is taken from them. "Checked" means: tree, all lengths once, the tree is the intended one, root on the claimed slot, throat where claimed.

| Test | Size | Wrong |
|---|---|---|
| Slot sets from the rule against exhaustive slot sets | all 95,735 pairs (X, C) with \|X\| + \|C\| ≤ 14 | 0 slots that do not exist |
| Theorem J against exhaustive slot sets | all 1,654 pairs it covers, \|X\| + \|C\| ≤ 14 | 0 |
| Both lines of the rule, line built, every common d | all pairs with at most 9 nodes each: 873,916 lines, 18,435 pairs under Theorem J | 0 |
| Towers of Theorem J | 3,815 lines, up to 900 nodes | 0 |
| Corollary V on towers and small branches | 600 trees, up to 2,368 nodes, up to 7 branches; 239 ending with a throat, 361 with the last branch turned | 0 |

The write-up's own checker also gives what it reports (3,401 lines; 48 trees to 2,285 nodes; 0 wrong).
My counts agree with §3: 4,766 rooted trees on 12 nodes, 3,051 full, 360 missing only the exact middle, 285 with no slot.

**How far Theorem J reaches.** It explains few of the full branches.

| nodes | full | last step is Theorem J | built by Theorem J alone from one node |
|---|---|---|---|
| 8 | 58 | 18 | 9 |
| 10 | 383 | 48 | 9 |
| 12 | 3,051 | 165 | 10 |
| 14 | 25,049 (of 32,973) | 810 | 19 |

So "most branches turn out to reach every slot" is an **Observation** by search (51 % at 8 nodes, 64 % at 12, 76 % at 14), not a consequence of Theorem J. The write-up does not claim otherwise, but the opening puts the two side by side.

## 4. Corollary V on all trees

A pair (tree, v) is counted up to symmetry, so it is a rooted tree. The hypothesis was tested with exact fullness and every order. **It never gave a pair without v on 0** (exhaustive to 14 nodes). For n ≤ 12 the line was also built and checked for every pair in the "needed slot" column, which contains every pair in the hypothesis column.

| n | pairs | v on 0 possible | hypothesis holds | pairs with deg v ≥ 3 | hypothesis holds there | holds if only the needed slots are asked for (all / deg v ≥ 3) |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 0 | 0 | 1 / 0 |
| 2 | 1 | 1 | 1 | 0 | 0 | 1 / 0 |
| 3 | 2 | 2 | 2 | 0 | 0 | 2 / 0 |
| 4 | 4 | 4 | 4 | 1 | 1 | 4 / 1 |
| 5 | 9 | 9 | 9 | 2 | 2 | 9 / 2 |
| 6 | 20 | 19 | 16 | 5 | 5 | 18 / 5 |
| 7 | 48 | 47 | 33 | 12 | 10 | 41 / 10 |
| 8 | 115 | 112 | 69 | 30 | 22 | 91 / 24 |
| 9 | 286 | 283 | 156 | 75 | 46 | 218 / 55 |
| 10 | 719 | 715 | 363 | 194 | 104 | 535 / 134 |
| 11 | 1,842 | 1,837 | 910 | 501 | 237 | 1,363 / 328 |
| 12 | 4,766 | 4,757 | 2,389 | 1,317 | 562 | 3,567 / 837 |
| 13 | 12,486 | 12,477 | 6,572 | 3,485 | 1,421 | 9,522 / 2,196 |
| 14 | 32,973 | 32,959 | 18,393 | 9,302 | 3,762 | 25,696 / 5,845 |

It covers half of all pairs at 12 nodes and 43 % of those with v a branch node (40 % at 14). The last column drops "full" and asks only that slot t_i is in the slot set. The same argument proves that form, and it covers 75 % and 64 % at 12 nodes. **I suggest stating Corollary V that way.**

## 5. Two at once: what is and is not established

Reproduced by my own exhaustive or random search, each filling checked:

* k bare legs of 2 or more nodes, 2 to 4 legs, M ≤ 12: every t up to M − k, except all legs of 2 nodes, (3, 3) and (2, 2, 2, 3), which miss exactly t = M − k. Same list. The words "of 2 or more nodes" matter: with a leg of one node, (1, 3), (1, 2, 2), (1, 1, 1, 3), (1, 1, 2, 2) and (1, 2, 2, 2) also miss a t. Item 3 of the opening leaves these words out.
* Two bare legs, M = 13 to 18 and 20: all 746 cases have a filling.
* Two arbitrary branches, M = 4 to 9: 353 of 397 pairs work for every t. Same numbers.
* With a throat kept, two legs reach no deeper than the longer leg alone (M ≤ 12, 0 exceptions).
* Counting bound t ≤ M − k: correct, by hand.
* The 26-node tree with legs 4, 5, 7, 9: no order fits the sizes. Correct.

Not established:

* **For two arbitrary branches the lemma as granted is false.** Smallest: a leaf and a bare leg of 3 nodes, t = 1 (M = 4). Exceptions occur at every M from 4 to 12:

| M | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|
| pairs | 3 | 6 | 16 | 37 | 96 | 239 | 622 | 1,607 | 4,235 |
| missing some t ≤ M − 2 | 2 | 1 | 6 | 6 | 14 | 15 | 31 | 35 | 93 |

  Some pairs have no t at all: a leg of 2 with a star of 4 leaves hung by its centre (M = 7); one pair at M = 10, three at M = 11.
  Crowds do not explain everything: at M = 12, 15 failing pairs have at most 2 leaves on every node.
* So **"23 of 27" is a count of what would follow, not evidence.** `two.py worth` compares sizes only: t ≤ M − 2 for the last two, t < far for the others, whose slot sets are not consulted. I read the script and the table (23 of 27 adds up) but did not re-run it, since its input files are not in the repository. Suggested wording: "would settle 23 of 27 if the last two have no exception at that t and the others are full".
* "They sit mostly at t near M − 2" (cases needing more than 4 breaks): at M = 16, 20 of 31 have t ≥ M − 4. Most of the rest have a = 2, 3 or 8. `expected.md` says "small a or t near M − 2", which is closer to the table.

## 6. The second wall

**Not a wall for gluing.** The branch C = `((((())(()))))` has 7 nodes and no slot at all; 7 is the smallest size with such branches (there are three). Give v one leaf besides C. This tree on 9 nodes has a line with a throat and v on 0, made by gluing only:

```
arcs 0-8 0-7 2-8 1-6 1-5 2-5 3-5 3-4        throat between places 3 and 4
v on 0, its leaf on 7, the root c of C on 8
first:  v, its leaf and c. The leaf lies between c and the throat, so c has depth 1.
then:   the other 6 nodes of C, on places 1 to 6, hung on c. Their root (place 2) is on slot 1.
```

Those 6 nodes, `(((())(())))`, have slot set {1} only. In C alone c has depth 0, so they do not fit; the leaf of v supplies the missing depth.
In general, nodes that do not belong to C can sit between two parts of C. So an empty slot set stops C from going in *as one uninterrupted block*, not gluing as such.
It is not rare: of the rooted trees on 9, 10, 11, 12 nodes with a slotless branch at v (12, 38, 111, 295), 2, 10, 35, 114 have a line with a throat and v on 0 (exhaustive; not all of these lines are made of small glued pieces).
An empty slot set also need not stop a branch that goes in last at v, since the last one needs no throat.

**The 16-node branch of the write-up.** No slot at all: confirmed, exhaustive. But with one leaf added at v the 18-node tree does have a line with a throat and v on 0. The best such line is glued from pieces of at most 13 nodes (exhaustive), one more than the cap of 12. So the stop is real for this builder and this tree with one leaf, and it comes from the cap.
**18 nodes.** No slot at all: confirmed, exhaustive.

**17 and 19 nodes.** [`no_slot.txt`](../../../src/e2e/tables/no_slot.txt) prints one character for each of the 17 or 19 *places*, not for each slot of the root's side. The 17-node branch has far = 7 and 7 slots (my exhaustive search); the 19-node branch has far = 11 and the table shows 11 slots (table only, not re-run). **Both are full.** The conclusion gets stronger: the rules miss every slot of two full branches.

Suggested text for item 4: "Some branches have no line at all with a gap that every arc is above. Such a branch cannot go in as one block before the last step. It can sometimes be interleaved with other branches of v."

## 7. Which branches are full, up to 8 nodes

Own exhaustive search. A branch is written as nested brackets, the outer pair being its root. After the colon: far, then for branches that are not full the slots that exist.

**1 nodes: 1 full of 1.** `():1`

**2 nodes: 1 full of 1.** `(()):1`

**3 nodes: 2 full of 2.** `((())):2` `(()()):1`

**4 nodes: 4 full of 4.** `(((()))):2` `((()())):3` `((())()):2` `(()()()):1`

**5 nodes: 6 full of 9.** `(((()()))):2` `(((())())):3` `((()()())):4` `(((()))()):2` `((())()()):2` `(()()()()):1`

Not full: `((((())))):3;0,2` `((()())()):3;0,2` `((())(())):3;1`

**6 nodes: 11 full of 20.** `(((((()))))):3` `(((()()()))):2` `((((()))())):4` `(((()())())):3` `(((())()())):4` `((()()()())):5` `(((()()))()):2` `(((()))(())):3` `(((()))()()):2` `((())()()()):2` `(()()()()()):1`

Not full: `((((()())))):4;0,3` `((((())()))):3;0,2` `(((())(()))):3;1` `((((())))()):3;0,2` `(((())())()):3;0,2` `((()()())()):4;0,3` `((()())(())):4;1,2` `((()())()()):3;0,2` `((())(())()):3;1`

**7 nodes: 25 full of 48.** `((((((())))))):4` `(((((()()))))):3` `(((((())())))):4` `(((((()))()))):3` `(((()()()()))):2` `(((((())))())):4` `((((())())())):4` `(((()()())())):3` `((((()))(()))):4` `((((()))()())):5` `(((()())()())):4` `(((())()()())):5` `((()()()()())):6` `(((((()))))()):3` `(((()()()))()):2` `((((()))())()):4` `((((())))(())):4` `(((()()))(())):3` `(((()()))()()):2` `(((())())(())):4` `(((()))((()))):3` `(((()))(())()):3` `(((()))()()()):2` `((())()()()()):2` `(()()()()()()):1`

Not full: `((((()()())))):5;0,4` `((((()())()))):4;0,3` `((((())(())))):4;none` `((((())()()))):3;0,2` `((((()()))())):5;0,1,3,4` `(((()())(()))):3;1` `(((())(())())):4;1,2` `((((()())))()):4;0,3` `((((())()))()):3;0,2` `(((()())())()):3;0,2` `(((())(()))()):3;none` `(((())()())()):4;0,3` `((()()()())()):5;0,4` `((((())))()()):3;0,2` `(((())())()()):3;0,2` `((()()())(())):5;1,3` `((()()())()()):4;0,3` `(((()))(()())):4;1,2` `((()())(()())):5;2` `((()())(())()):4;1,2` `((()())()()()):3;0,2` `((())(())(())):4;none` `((())(())()()):3;1`

**8 nodes: 58 full of 115.** `(((((((()))))))):4` `((((((()())))))):5` `((((((())()))))):4` `(((((()()()))))):3` `((((((()))())))):5` `((((((())))()))):4` `(((((()()))()))):3` `(((((())())()))):4` `(((((()))(())))):4` `(((((()))()()))):3` `(((()()()()()))):2` `((((((()))))())):5` `(((((()())))())):4` `(((((())()))())):5` `(((((()))())())):4` `((((())()())())):4` `(((()()()())())):3` `(((((())))(()))):4` `(((((())))()())):5` `((((()()))(()))):5` `((((()()))()())):6` `((((())())(()))):4` `((((())())()())):5` `(((()()())()())):4` `((((()))((())))):5` `((((()))(())())):5` `((((()))()()())):6` `(((()())()()())):5` `(((())()()()())):6` `((()()()()()())):7` `((((((())))))()):4` `(((((()()))))()):3` `(((((())())))()):4` `(((((()))()))()):3` `(((()()()()))()):2` `(((((())))())()):4` `((((())())())()):4` `((((()))(()))()):4` `(((((()))))(())):4` `(((((()))))()()):3` `((((())()))(())):4` `(((()()()))(())):3` `(((()()()))()()):2` `((((())))((()))):4` `((((())))(()())):5` `((((())))(())()):4` `(((()()))((()))):3` `(((()()))(()())):4` `(((()()))(())()):3` `(((()()))()()()):2` `(((())())((()))):4` `(((())())(()())):5` `(((())())(())()):4` `(((()))((()))()):3` `(((()))(())()()):3` `(((()))()()()()):2` `((())()()()()()):2` `(()()()()()()()):1`

Not full: `(((((()())())))):4;0,3` `(((((())(()))))):4;1,2` `(((((())()())))):5;0,1,3,4` `((((()()()())))):6;0,5` `((((()()())()))):5;0,4` `((((()())(())))):5;none` `((((()())()()))):4;0,3` `((((())(())()))):4;none` `((((())()()()))):3;0,2` `((((()()()))())):6;0,1,4,5` `((((()())())())):5;0,1,3,4` `((((())(()))())):5;none` `(((()()())(()))):3;1` `((((()))(()()))):4;1,2` `(((()())(()()))):3;1` `(((()())(())())):4;1,2` `(((())(())(()))):4;none` `(((())(())()())):5;1,2,3` `((((()()())))()):5;0,4` `((((()())()))()):4;0,3` `((((())(())))()):4;0,3` `((((())()()))()):3;0,2` `((((()()))())()):5;0,1,3,4` `(((()()())())()):3;0,2` `((((()))()())()):5;0,2,4` `(((()())(()))()):3;none` `(((()())()())()):4;0,3` `(((())(())())()):4;none` `(((())()()())()):5;0,4` `((()()()()())()):6;0,5` `((((()())))(())):5;0,1,3,4` `((((()())))()()):4;0,3` `((((())()))()()):3;0,2` `((((()))())(())):5;0,1,3,4` `((((()))())()()):4;0,3` `(((()())())(())):4;1,2` `(((()())())()()):3;0,2` `(((())(()))(())):4;0,3` `(((())(()))()()):3;none` `(((())()())(())):5;0,1,3,4` `(((())()())()()):4;0,3` `((()()()())(())):6;1,4` `((()()()())()()):5;0,4` `((((())))()()()):3;0,2` `(((())())()()()):3;0,2` `(((()))(()()())):5;1,2,3` `((()()())(()())):6;2,3` `((()()())(())()):5;1,3` `((()()())()()()):4;0,3` `(((()))(())(())):4;1,2` `(((()))(()())()):4;1,2` `((()())(()())()):5;2` `((()())(())(())):5;none` `((()())(())()()):4;1,2` `((()())()()()()):3;0,2` `((())(())(())()):4;none` `((())(())()()()):3;1`

## 8. By hand, and by search

| By hand, all sizes | By search |
|---|---|
| inside out; joining; the two-line rule | which branches of at most 12 nodes are full, and every slot set the builder starts from |
| Theorem J, *given* that X and C are full | that X and C are full at the start of a tower |
| Corollary V, *given* that the branches are full (or have the needed slots) | "most branches turn out to reach every slot"; all counts of full branches |
| composition of segments | the pairs (slot, depth) of segments of at most 12 nodes; all fillings of at most 12 nodes |
| counting bound t ≤ M − k; the reduction of "hang one leg on the other" to the one-by-one condition | every statement that some t *works* for two at once (M ≤ 12, 13 to 18, 20 for legs; M ≤ 9 for arbitrary branches) |
| | the table of trees built, the table of walls, "no slot at all" for the 16- and 18-node branches |

No statement about an infinite family of full branches is complete without its base cases. For a tower on named small branches the base is a finite exhaustive check, so the result is then computer-assisted.

## 9. Small repairs

1. Words table: say what the throat of a single node is.
2. Theorem J: "when the sizes are balanced" (item 2 of the opening) should give the condition or link to it, since both halves are needed.
3. `full.py` refers to "WRITEUP.md section 5"; the statements are in §3.

Not checked: the figures, the percentages in §2 and in the wall table, the zigzag-run counts (only their distribution over t), and the literature.

## 10. Commands

[`run.sh`](work_e2e_A/run.sh) reproduces every number above that comes from my own code (about four minutes on 4 cores; tables are written outside the repository).
