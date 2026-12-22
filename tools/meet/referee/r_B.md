# Referee B on R* and W3 (src/w3, with Lemma 1 of src/count)

Read: [`src/w3/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/WRITEUP.md),
[`src/count/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/count/WRITEUP.md) §2,
[README](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) §24, §28, §29. `r_A.md` was not opened. Own code, in
[`work_r_B/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_r_B); nothing of the workers' programs was run. Only their file of formulas was read as data.

## 1. Verdicts

| # | claim | verdict |
|---|---|---|
| 1 | Lemma 1: a new leaf on v, or on p, never lowers the number of ready inserts at p | **NO GAP FOUND** (one line on symmetric trees added, §2) |
| 2 | R\* implies W3 | **NO GAP FOUND** |
| 3 | W3 implies the Graceful Tree Conjecture | **NO GAP FOUND**. It is not an induction and needs no base beyond paths and stars (§3) |
| 4 | W3 only has to be shown for deg v = 3 and for v without a leaf | **NO GAP FOUND** |
| 5 | §3, "what a smallest counterexample to R\* looks like" | first point **NO GAP FOUND**; second point **GAP REPAIRED**: the list was too short (§4) |
| 6 | §4, "the fifth rule is R\* in other words" | **FALSE** as an equivalence. R\* implies the rule, not the other way round (§4). Nothing rests on it |
| 7 | §5, the explicit line of the first family, all even k | **NO GAP FOUND** |
| 8 | §6, a hub of any size elsewhere, at most 12 nodes left | **GAP REPAIRED** (three small ones). All of its finite part redone with own code: it holds (§5) |
| 9 | the 183 pairs of formulas | right, all 366, **for every N** of their parity from k = 19 on (§5) |
| 10 | §7, big hub next to v | **GAP REPAIRED**: the free choice of slots is now written out (§6). The lemma stands |
| 11 | §8, block lemma | **NO GAP FOUND** (§6) |
| 12 | tables of R and R\* to 15 nodes | reproduced exactly: 230,422 rows with p not a leaf, no zero; the same 10 zeros |
| 13 | R\* at 16 nodes, where the write-up used Lemma 1 | holds with **no** use of Lemma 1: all 768,345 rows counted in full, no zero at all |
| 14 | is there a closed statement S at least as strong as R\*? | **None found.** Every candidate that would carry itself fails by 11 nodes. One that is not closed survives (§7) |

**The main finding is in §7.** Take a line of T′ that is ready at p. One would like it to come from a line of a smaller tree. At 11 nodes there is a T′ where
*no* line ready at p has any leaf that comes off alone. So an induction that puts back one leaf at a time cannot reach this tree, whatever is added to the hypothesis; at 13 nodes there are two more.
With one or two leaves at a time, all the way down to a single edge, it already fails at 9 nodes.

**What is proved for all sizes** is listed in §8. R\*, W3 and the conjecture stay open.

## 2. Lemma 1, line by line

I(T′, v, p) counts triples (line, node q of p's kind, gap that serves q), v on slot 0. A gap is *sorted* if the brackets over it are the k longest; it serves the two slots at N − k from it.

* **Leaf on v.** The bracket 0-(N+1) is the longest and lies over all gaps 1 .. N+1. So k longest becomes k+1 longest, N − k stays, and the slots served are the same. The outer gap on the right
  (k = 0, serves v) turns into gap N+1 with k = 1 and still serves v. Removing the bracket gives the old line back. No gap.
* **Leaf on p.** y goes in at gap g with length d = N − k + 1, p on its left. A bracket over the gap just right of y either passes over y, or starts at y; none starts at y, since y is a leaf with its bracket to the left.
  So exactly the k brackets longer than d lie there. There are now N + 1 brackets, and p is at (g+1) − (N+1−k+1) from it: right. The mirror case is the same. No gap.
* **Symmetric trees (added).** "p's kind" can change when a leaf is added: with a leaf on p, the other nodes of p's old kind drop out; if p is itself a leaf on v and v gets a leaf, the kind grows. The maps still work. A triple
  (L, q, g) goes to (L⁺, q, g⁺), where q is of p's kind in the new tree in both cases, because T′ + leaf on q is the same rooted tree as T′ + leaf on p. They are one-to-one: from (L⁺, q, g⁺) one reads off y as the node on q's side of the gap.
* **"I also counts pairs (line of T, leaf of y's kind that comes off alone)".** Right, for the same reason. This is the bracket rule T1 / T2 of README §24 read backwards.

*Consequence for W3.* Take a leaf off v while deg v ≥ 4. The degree stays at least 3, T is a star at v before exactly if after, and no y is lost, since y never sits on v. The count, summed over the kinds of y, does not go up. It ends at deg v = 3 or no leaf on v. No gap.

## 3. R\* gives W3, W3 gives the conjecture

**The chain is honest, and shorter than it looks.** R\* and W3 each say "there is a line". Neither uses a line of a smaller tree. So:

* *W3 ⇒ conjecture.* T a path or a star: **Classical**. Any other T has a node v of degree 3 or more, and T is not a star at v (if T is not a star at all). W3 for this one T hands over a graceful line. No induction, no base case, nothing removed.
* *R\* ⇒ W3.* T given, deg v ≥ 3, no star at v. A node farthest from v is a leaf not on v, so such leaves exist.
  * Some leaf y not on v has a parent p with another branch. Then p has degree 2 or more in T′ = T − y, so it is not a leaf there, and R\* applies.
  * Otherwise all of them sit on nodes of degree 2. Take one off. Suppose w ≠ v has two leaves in T′. At most one of them (p) is new. The other one, z, was a leaf of T on w. And w has a third neighbour on the way to v (v is not one of the two leaves, its degree is at least 3). So w had degree 3 or more and carried z: first case. Contradiction. So R\* applies.
* *Removing the leaf leaves a star at v.* This happens for T = v with leaves and one leg of 2. R\* includes it: in the star all gaps are sorted, gap g serves v and slot 2g − 1, and p can sit on slot 1. W3 excludes stars for T only, and W3 is never applied to T′.
* *Lowering deg v below 3.* Cannot happen: y is not on v.
* *Paths.* They have no v of degree 3. They are outside R\* and W3 and are taken from the classical result.

So "honest induction" is not the issue. The issue is that R\* has no induction at all yet.

## 4. The two remarks in the write-up's §3 and §4

**Smallest counterexample, second point.** The text says: if p has degree 2 with a single leaf z, then "another node than v has two leaves". The argument takes z off and makes p a leaf. That new leaf can itself be the second leaf on p's parent q. Then T′ − z falls under the exception, although no node of T′ other than v has two leaves. Smallest shape:
`((()[()])()())`, 7 nodes: v with two leaves and a node q; q has a leaf and p; p has z. R\* holds there, but the argument does not show it.

*Repaired statement.* In a smallest counterexample to R\*, v has degree 3 or no leaf other than p; and either p has no leaf, or p has degree 2 with a single leaf z and **after z is taken off** some node other than v has two leaves. That is: some node other than v has two leaves already, **or p's parent is not v and carries a leaf**. *Why:* z can be dropped unless T′ − z is in the exception; its leaves are those of T′ with z replaced by p. ∎

**Fifth rule.** "y on a node with another branch, if there is one; else any" follows from R\*. The converse does not: `((()(()))()[])` (8 nodes with y) is a case of R\*, and the rule never allows that y. A counterexample to R\* of this sort would leave the rule standing.

## 5. The 12-node reduction

**Three points that were missing, all repaired.**

1. *w without a leaf.* The statement says "until one is left". If w has none, take off only leaves of v and p; T′ then has at most 11 nodes and the table answers.
2. *Order of the steps.* First the leaves on w (joint line and sibling lemma, or formula), with v and p reduced. That is a line of the reduced T with y coming off alone, so a line of its T′ ready at p. Then Lemma 1 puts back all leaves on v and p. In this order each step uses only what it has. The twin goes on the side of a away from w, so v stays on slot 0.
3. *Why a formula holds for all N.* The text compares slots and lengths but not the brackets of the hub with y. In full, with h the hub's slot, m = min(h, N − h), d = |p − y|:
   * the hub's free leaves have all lengths 1 .. m twice and m+1 .. N − m once, minus the lengths |h − s| of the taken slots s. So "all lengths once" is an equality between two lists of boundedly many numbers of the form (rN + c)/2, r = 0, 1, 2;
   * y comes off alone from the few other brackets: comparisons between such numbers;
   * a hub leaf s is wrong exactly if |h − s| lies between |h − y| and d on y's side (or is longer than d on the other side). If |h − y| and d have different r, that range has about N/2 slots and cannot be filled by at most 11 taken ones. If they have the same r, its length is constant and "all its slots are taken" is again a comparison.

   So each condition is settled for good after a bound. The bound I get from the constants in the file is **N = 32** (the write-up's 112 is safe). I tested each formula at every N of its parity from its start to N = 420: slots, lengths, tree equal to the core with k leaves, y taken off. 366 of 366 are right, the latest start is k = 19 ([`form.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_r_B/form.py)).

**The finite part, own code.**

| step | write-up | here |
|---|---|---|
| reduced pairs (tree, y, w) to 12 nodes | 3,821 | 3,821 |
| with a joint line at some k | 3,638 | 3,638 (3,631 on at most 14 nodes by going through all lines; the other 7 at k = 4, 5 or 6) |
| the rest | 183 | the same 183 trees as in the file |
| k below the joint line | tables | T has at most 16 nodes there: my tables |
| k below the formula, T on 17 / on 18 or more nodes | "all yes" | 17 of 17 / 76 of 76, a line each |

Of those 7, all on 12 nodes, three have a joint line at k = 4 and two at k = 5; the last two have none at k = 5 (full search) and one at k = 6. The search [`find.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_r_B/find.cpp) agrees with the exact table on all 5,344 rows on 8 to 11 nodes, including the 4 zeros. So the statement of §6 stands, **computer-assisted**. I did not check that the 183 have no joint line; nothing needs it.

## 6. The two lemmas for all sizes

**Big hub next to v.** The line has p on 0 and v on N, turned round at the end. The construction is right. What was missing is that the slots can really be chosen different.

*Written out.* Let D = 2^(number of nodes). Every free number is a multiple of D, so halving is always possible. A free number b below a small node on F is taken between F/4 and F/3, so no slot shrinks by more than a factor 4 per level, and the first ones are chosen large enough for that.
Each slot is a sum: a *big* node is N minus free numbers; a *small* one has no N. Below a small node on F the slots are b, F − b (b new) and F/2. Two different nodes never get the same formula: by induction, below b every formula has either a positive multiple of b or only newer free numbers, so none of them is F itself; below F − b, a positive multiple of F − b or only newer ones; below F/2, a positive multiple of F, without b, or only newer ones; and newer numbers are different in different branches. So equality is one non-trivial equation for each pair. Choose the free numbers one after the other, each from a range far larger than the number of pairs: all slots differ. Then every N beyond a bound works, even or odd, because big nodes are even and never need F/2.

*Any hub leaf between the small and the big slots comes off*, as claimed. The point to see: the lengths not at p are exactly the slots of the nodes not next to p. A bracket from a big to a small node has the length of the *big* one of the pair, which is more than s. A bracket between two big or two small nodes has the length of the small one, less than s. The bracket 0-v is N. ∎
Checked: 10,054 random trees with v even, both parities of N, at both ends and the middle of the range: 0 wrong.

**Block lemma.** With m = |B|: w is t + 1 slots from the first slot of B and b is m − 1 − t further in, so w-b has length m. Brackets of H become l + m > m. So the lengths are 1 .. m−1, m, m+1 .. , each once. All brackets of H and w-b pass over y, because y lies between w and b. Inside B nothing changes; y is not b. v stays on 0. ∎ Every pair of lines with at most 6 nodes each: 7,710 gluings, 0 wrong ([`lemmas.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_r_B/lemmas.py)).

**The one-line family of §5.** Slots 0, 1, 2, N/2, N−2, N−1, N are taken; the hub on N − 1 gives lengths 2 .. N − 4 without N/2 − 1; the others give N, N−1, N−2, N−3, N/2 − 1, 1. Right for every even N ≥ 8. The counts in the table agree with mine as far as mine go (T′ on at most 16 nodes).

## 7. Is there a statement that carries itself?

**R\* again, without Lemma 1.** [`r.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_r_B/r.cpp) makes all rooted trees first, then goes through all graceful lines with v on 0. To 11 nodes readiness was also tested by putting y on every slot and looking at the lengths: identical tables.

| nodes of T′ | 5 to 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|
| rows, p not a leaf | 26,095 | 51,644 | 152,683 | 450,113 | 1,324,173 |
| rows, p a leaf, no node but v with two leaves | 5,572 | 8,265 | 20,665 | 51,821 | 130,283 |
| zeros among these | 0 | 0 | 0 | 0 | 0 so far |
| zeros in the exception of R\* | 7 | 1 | 2 | 0 | not run |
| least count outside the exception | 1 | 1 | 1 | 1 | not counted |

* **To 16 nodes** these are full counts over all lines (4,085,097,208 lines with deg v ≥ 3 at 16). Every line found belonged to a tree of the separate list.
* **Comparison at 16**, where the write-up used Lemma 1: its 238,066 and 207,521 reduced cases are exactly what its reduction leaves of my rows. All of them, and all the rows it had left out, have a ready line.
* **At 17**, beyond the write-up: 969,638 of the 1,454,456 rows are done, all have a line; the rest is still running. Each row was settled by a line found with `find.cpp` and re-checked from the definition, again without Lemma 1.

**What an induction would look like.** T′ − z has a line; put z back; the line should now be ready at p. So a closed S says "some line ready at p, *of a certain sort*", and lines of that sort come from smaller lines of that sort. I tested sorts, one line at a time, over all rows of R\* with T′ on 4 to 13 nodes ([`cand.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_r_B/cand.cpp)). Below, p is not a leaf.

| S: some line of T′ is ready at p and ... | smallest failure | nodes | fails at 12 | at 13 |
|---|---|---|---|---|
| (R\* itself) | none | | 0 of 5,829 | 0 of 17,399 |
| has a throat | `((())()[()])` | 6 | 1,071 | 2,381 |
| is ready at p *in* the throat | `((())()[()])` | 6 | 2,578 | 6,928 |
| is ready at a second inner node | `((())(())[()])` | 7 | 4 | 12 |
| is ready at every inner node | `(((()))(())())` | 7 | 588 trees of 1,317 | 1,762 of 3,485 |
| was built from one edge by single leaves | `((())()([()]))` | 7 | 1,563 | 5,291 |
| the same, with deg v ≥ 3 all along | `((())()([()]))` | 7 | 1,928 | 6,487 |
| **another leaf comes off alone** (any leaf, v's too) | `((()()())(())[(()())])` | **11** | 0 | 2 |
| another leaf not on v comes off alone | `(()()[((()())(()))])` | 10 | 3 | 5 |
| **was built from one edge by single leaves and pairs** | `((())(())[(()())])` | **9** | 0 | 1 |
| another leaf, or some pair, comes off | **none** | | 0 | 0 |

Two leaves asked for (p and q both given, to 12 nodes):

| S | smallest failure | nodes | fails at 12, of 22,833 |
|---|---|---|---|
| for all p, q: one line ready at both | `((()){()}[()])` | 7 | 30 |
| for all p, q: takes y at p, then another at q | `({()}()[()()])` | 7 | 85 |
| for all p, q: and both come off alone at the end | `({()}()[()])` | 6 | 492 |

The last one fails for infinitely many trees, by the two-stars lemma ([README §29](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), **Proved**).

**"R\* for every v at once".** For the tree this is R\*, which already speaks of every v; it adds nothing. For one line it is impossible: two nodes v, v′ can only share the end slots, and then the bracket 0-N joins them. So it fails as soon as two nodes of degree 3 are not neighbours.

**Why the failures matter.**

* *One leaf at a time cannot be the whole step.* T′ = `((()()())(())[(()())])`: v has a node with 3 leaves, a leg of 2, and p; below p is a node with 2 leaves. It has 54 lines. 6 are ready at p, and in none of the 6 does any leaf come off alone (own second code, [`dead.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_r_B/dead.py)). One of them:
  `0-10 0-9 2-10 1-8 3-9 1-6 3-7 1-4 3-5 0-1`, p on 9. So *every* S that is proved by "line of a tree with one leaf less, put the leaf back" misses this tree. It is a statement about the step, not about the hypothesis. (With p a leaf this happens at 8 nodes already: `(((()))((()))[])`, two lines ready at p, no other leaf comes off alone in either.)
* *One or two leaves at a time, from the bottom, is not enough either.* `((())(())[(()^b)])` with b = 2, 4, 6, 8: 1, 3, 2, 2 ready lines, none can be taken down to an edge by single leaves and pairs. With b = 3, 5, 7 most or all of them can. (Second code: [`built.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_r_B/built.py).) If it goes on for all even b, it is a family of base cases without end; I have no argument for that.
* *The survivor is not closed.* "Ready at p, and a leaf or a pair comes off" (**Observation**, p not a leaf, T′ on 5 to 13 nodes) gives one step down. With p a leaf it **fails** at 8 nodes, `(((()))((()))[])`, unless p itself may be one of the pair. To go up again one needs a line of the smaller tree that takes the pair **and then** is ready at p. S does not say that. Asking for it at every level is the row above that fails at 9 nodes.
* *In general:* let S_j say "some line takes j given leaves, one after the other". S_(j+1) for T′ − z gives S_j for T′. The number goes down with every step, so none of them carries itself this way. S_2 already fails at 7 nodes.

**Where that leaves the search.** If steps of one and two leaves are all that is used, base cases are needed at 9, 11, 13 and 15 nodes at least. The other way is a larger step: a clean set (clone lemma), a block (§8 of the write-up), or a move that keeps the tree and changes the line. I found no such S, and I did not show that none exists.

## 8. What is proved for all sizes

"No gap" below is my verdict. **Proved** in the notebook's sense needs the second referee.

1. Lemma 1, both halves; W3 reduces to deg v = 3 or no leaf on v.
2. R\* ⇒ W3 ⇒ conjecture.
3. The repaired list of what a smallest counterexample to R\* looks like (§4).
4. Big hub next to v: if v is even (p not counted), a leaf of p comes off alone for every large enough number of leaves on p.
5. The block lemma.
6. The explicit line for `((A)(())(()[]))`, A = k leaves, every even k ≥ 2 (that it is the only one is a count, not proved).
7. *Computer-assisted, for infinitely many trees:* y on p with another branch, any number of leaves on v, on p and on one more node w, reduced tree at most 12 nodes. So W3 holds for these trees whenever p has a leaf y and another branch.

Not proved for all sizes: R\*, R, W3, or any closed statement implying them.

## 9. Commands

```sh
cd tools/meet/referee/work_r_B; O=/tmp/rB; mkdir -p $O
g++ -O3 -march=native -pthread -o $O/r r.cpp; g++ -O3 -march=native -pthread -o $O/jt jt.cpp; g++ -O3 -march=native -o $O/cand cand.cpp; g++ -std=c++17 -O3 -march=native -pthread -o $O/find find.cpp
for n in 4 5 6 7 8 9 10 11 12 13 14 15 16; do $O/r $n > $O/t$n; done; $O/r 10 def | cmp - $O/t10; python3 sumr.py $O 4 16     # 15 nodes: about a minute on 4 cores; 16: about 10
python3 selft.py $O; for n in 15 16 17; do $O/r $n list | $O/find | grep -vc LINE; done      # 0 = every row has a line
$O/cand 13 $O; python3 dead.py '((()()())(())[(()())])'; python3 built.py '((())(())[(()())])'; python3 lemmas.py
python3 jrun.py $O 14 12; python3 form.py ../../../../src/w3/forms/formulas.txt $O/forms.out
```
