# Referee B on [`src/join/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/WRITEUP.md): legs first, leaves last

22 December 2026. The referee A report was not read. All code is my own, written from the definitions: [`work_join_B/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_join_B).

## 1. Verdicts

| # | Statement | Verdict |
|---|---|---|
| 1 | The legs-first order (Lemma 1) | **NO GAP FOUND**. One word to add: "any tip *not on v*" |
| 2 | "If R holds, every tree with two or more branch nodes, one carrying a leaf, is graceful" (Lemma 2) | **NO GAP FOUND**. For "v on slot 0" the word *ready* needs a clause (§3) |
| 3 | Theorem 4, with Lemma 3 and the rule read from the shape | **NO GAP FOUND** |
| 4 | A bare leg of m nodes last, at any q of depth at most m − 1 (Lemma 5) | **GAP REPAIRED**: the argument is right, the citation was not exact. Exact fact and a hand-made line for its exceptional case in §5 |
| 5 | (A) and (B) together give a line with v on 0 for every branch node of every tree | **GAP REPAIRED**. As written (B) **Fails** at 5 nodes, because it does not say deg v ≥ 3. With that added, the implication holds |
| 6 | §6, dead end: "copies [of a leg of 2] placed as neighbours fail for every k ≥ 2 (argued)" | **FALSE**. Smallest counterexample: 6 nodes, k = 2. It is true if the old brackets must keep their order (§7) |
| 7 | §4: a tip next to v is never at depth 0, unless the tree is a star | **NO GAP FOUND** |
| 8 | §4, the sentence after it: a single leaf cannot be hung there "with the throat kept" | True for hanging *in the throat*. **FALSE** for any other gap: 7 nodes (§7) |
| 9 | §5: v on 0 has depth (nodes at even distance) − 1 | **NO GAP FOUND** |

**Literature.** A throat line is exactly an α-labelling. Lemma 3 is a known kind of join. **Part of Theorem 4 is already in print, in a stronger form**: for a hub with an *odd* number of arms v – x – y + leaves, Superdock's Theorem 4.1 puts v on 0 with *no* condition on the numbers of leaves. Theorem 4 in general was not found (moderate search, §8).

(A) and (B) themselves stay **Observations**. Nothing here proves them.

## 2. Item 1: the order

Read the tree from v. A *leaf* is a node other than v with no child. "Another branch" means another child.

* *deg v stays.* Every leaf taken off has a parent p ≠ v.
* *It ends at the star.* If T is not a star at v, a deepest node is a leaf not on v, so a step exists.
* *Tip steps.* The first rule did not apply. So every leaf not on v is the only child of its parent, and no node but v has two leaf children. Taking off a leaf y with parent p makes exactly one new leaf, p. Let w be the parent of p. If w ≠ v had two leaf children now, one of them, l, was there before. But then l sat on a node with another child, p, and the first rule would have applied. ∎
* *It fits R\*.* An inner step has p ≠ v and p not a leaf of T′. A tip step has no node but v with two leaves in T′. So for deg v ≥ 3, R\* covers every step.

**Wording.** "Take off any tip" must exclude a leg of one node on v; taking that off lowers deg v. If v has degree 1 it is not to be counted as a leaf.

*Tried to break it:* every permitted step in every rooted tree on 3 to 12 nodes, and 114,497 steps (84,384 of them tips) down from 1,000 random trees of 30 to 200 nodes: 0 violations.

## 3. Item 2: what R gives

Let y be the leaf, u its node, v ≠ u another branch node, T′ = T − y.

* u has degree 2 or more in T′, so it is not a leaf of T′, and u ≠ v.
* y is not on v, so v keeps degree 3 or more.
* R gives a line of T′ ready at u. Putting y in gives a graceful line of T. ∎

The list of what is left is also right. If no branch node carries a leaf, every leaf sits on a node of degree 2, so every leg has 2 nodes or more.

**A clause for "ready".** By the rule in [README §24](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) (T2), the gap *left of slot 0* is sorted too, with no bracket over it, and it serves the node on the last slot. A leaf put there pushes v to slot 1. Example: v 0, a 1, p 2 with brackets 0-2, 0-1. Put y on p at the far left: y 0, v 1, a 2, p 3, brackets 0-3, 1-3, 1-2. It is graceful, but v is not on 0.

* *Repair:* in R, W3, (A) and the glossary say "**ready**: y can go in at a sorted gap other than the one left of slot 0". Then v stays on 0.
* The data are not touched. The counting code ([`rows.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/count/rows.cpp)) starts at gap 1, and [`chk.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/chk.py) asks for v on 0 with y in place. Without the clause Lemma 2 still gives "graceful".

*Counts.* My own count of trees with all legs of 2 or more agrees: 3, 5, 9, 15, 28, 48, 88 at 9 to 15 nodes. The table **includes spiders**: 3, 4, 7, 9, 15, 18, 27 of them. So at 15 nodes 61 trees are left that are not spiders, not 88.

## 4. Item 3: Lemma 3 and Theorem 4

**Lemma 3.** H has h nodes and a throat. B has n nodes and goes into the throat.

* Every old bracket passes over the throat, so it grows by n. These give n + 1, …, n + h − 1. Inside B: 1, …, n − 1.
* Between q and b lie t slots of H and n − 1 − t slots of B. So the length is n, the missing one.
* v is on the left of the throat, or is all of H, so it stays on 0.
* If B has a throat and b lies beyond it, all brackets pass over it: the old ones pass over all of B, those of B by choice, and q – b. ∎

For H = v alone, "the throat" must be read as the gap right of v. The write-up should say so.

**Theorem 4.** B is a star with centre y and ℓ + 1 leaves, one of them x.

* Put y on the side of q. Then the throat of B is just beyond y, and x is beyond it, with 0, 1, …, ℓ slots behind it as we like. So depth(q) ≤ ℓ is all that is needed, and the throat stays.
* A leaf added on v goes to a new last slot. Its bracket is the longest and passes over the throat. No old depth changes.
* So the step can be repeated for ever. ∎

**The rule read from the shape.** Every y whose parent in S is on v's side is itself put on v's side, next to the throat. So all nodes of S stand there in the order they were hung, and the depth of the parent is the number of nodes of S strictly between. The nodes x and the leaves are all on the other side. ∎

*Tried to break it:*

| test | cases | wrong |
|---|---|---|
| Lemma 3: every throat line on at most 6 nodes, every graceful line on at most 5, every q and b at the right depth | 3,268 | 0 |
| the same at a wrong depth: graceful all the same? | all | never |
| throat kept when b is beyond the throat of B | 1,813 | 0 |
| Theorem 4: every build to 14 nodes | 108,881 lines | 0 |
| Theorem 4: random trees of 31 to 231 nodes, any q on both sides | 1,500 trees, 17,660 hangings | 0 |
| the shape rule, random S | 1,500 trees to 134 nodes | 0 |

The worked lines of §1, §4 and §5 are all correct.

## 5. Item 4: the last leg

Lemma 5 is Lemma 3 with B a path and b its end. It needs exactly this:

> **Fact P.** *For every m ≥ 1 and every slot i from 0 to m − 1, the path on m nodes has a graceful line with an **end** on slot i.*

No throat is needed. **Classical**, but the reference must be the right one:

* **Cattell 2007, Theorem 3** gives Fact P in full. As recorded in [`notes/papers_read_2.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/papers_read_2.md), a node can take any label unless m is 3 mod 4 or 1 mod 12, the node is in the *smaller* colour class, and the label is the middle one. An end of an odd path is in the larger class, so no exception touches it. That note marks the paper as read, so "seen through others" is out of date. I could not open the paper myself.
* **The α-version is not enough by itself.** An end can take any label i in an α-labelling *unless m = 4s + 1 and i = s or 3s*. (Cattell, Corollary 1, as quoted in [arXiv:2605.14295](https://arxiv.org/abs/2605.14295), Lemma 2(c), opened; the same in [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), Theorem 2.8, opened.)
* Flandrin, Fournier and Germa 1983 is stated only from 8 edges on.

**Repair: the exceptional case by hand.** Then Fact P follows from the α-version, whose quotation can be opened. Let m = 4s + 1, i = s. Take

```
s, 3s+1, s−1, 3s+2, …, 1, 4s, 0,   then   2s, 2s+1, 2s−1, 2s+2, …, s+1, 3s
```

* The first part uses slots 0..s and 3s+1..4s, with lengths 2s+1, …, 4s.
* The step 0 to 2s has length 2s.
* The second part uses slots s+1..3s, with lengths 1, …, 2s − 1. ∎

For s = 1: 1, 4, 0, 2, 3, lengths 3, 4, 2, 1. Turn the line round for i = 3s.

*More by hand.* The same outer zigzag takes an end on slot t for m ≥ 3t + 2 back to a path of m − 2t − 1 nodes. The full zigzag does m = 2t + 1 and 2t + 2. This settles 5,378 of the 20,100 pairs (m, i) with m ≤ 200. The rest (smallest: m = 7, i = 2) rests on the citation.

*Tried to break it:* the 74 pairs with m ≤ 22 that the hand rule leaves were all found by search. 1,433 random last legs on trees of up to 240 nodes: 0 wrong, v on 0 each time. 567 more draws were skipped, because no path line was at hand.

**Two warnings.** (i) Lemma 5 is for the *last* leg. If the throat is to stay, the α-exceptions count. (ii) Fact P is about ends only.

## 6. Item 5: (A) and (B) together

**(B) as written Fails.** It says "every legs-only (T, v) that is not a star has a line in which some tip comes off alone", with no condition on v. For v of degree 2 the smallest failure has **5 nodes**: the middle of the bare path, `((())(()))`. For v of degree 1 it is `(((())(())))`, 6 nodes. The same tree with a longer stem fails at every size from 6 to 12 nodes.

**Repair.**

> **(B)** *Let deg v ≥ 3, and let every leaf not on v be the only child of its parent. If T is not a star at v, some graceful line with v on 0 has a tip, not on v, that comes off alone.*

**Proof that (A) and (B) suffice.** Let deg v ≥ 3.

* *T is a star at v.* Put v on 0.
* *Not a star, and some leaf y not on v sits on p with another child.* Then T′ = T − y has deg v ≥ 3, p ≠ v and p not a leaf. (A) gives a line of T′ with v on 0, ready at p. Put y in; by the clause of §3, v stays on 0.
* *Not a star, and no such leaf.* Then (T, v) is legs-only, and (B) names a line of T itself. ∎

This is not an induction: (A) speaks of all T′, (B) of T. For the conjecture add paths (**Classical**). In (B) the words "some tip comes off alone" are not needed for this conclusion; "some line has v on 0" is enough. They are needed for W3.

*Checked:* (A), repaired (B) and R\* have 0 exceptions for every T on 5 to 12 nodes and every v of degree ≥ 3 (2,128 pairs at 5 to 12 nodes, stars not counted). Every smallest number of ready lines at a tip step that I counted agrees with the write-up: 2, 2, 5, 6 at 9 to 12 nodes. So do the shares of 75, 80 and 84 % with a throat at 10, 11 and 12 nodes. "Tips last" first fails at 9 nodes, on the tree named there.

## 7. Two smaller statements that are false as worded

**Doubling a leg of 2 (§6, dead end).** Take the path 2 – 0 – 5 – 1 – 4 – 3, brackets 0-5 1-5 1-4 0-2 3-4. The leg on q = 1 is b = 4, e = 3. Make two neighbouring copies of each: e on 3, 4 and b on 5, 6.

```
 0-7  1-7  1-6  1-5  3-6  0-2  4-5        lengths 7 6 5 4 3 2 1
```

It is graceful, and q = 1 now has two legs of 2.

* *Where the argument breaks.* The two inner brackets have lengths 1 and 3, mean d + k − 1 = 2, as the write-up says. It then takes for granted that they fill *consecutive* lengths. But 0-2 sits between them with length 2.
* *Observation,* every graceful line to 12 nodes: k = 2 works 38,510 times, first at 6 nodes. k = 4 works 52,670 times, first at 7 nodes. k = 3 never works.
* *What is true.* **If all brackets must keep their order of length, copies as neighbours fail for every k ≥ 2.** Then the k inner copies fill consecutive lengths, starting at d if q – b is longer than b – e, and at d + k − 1 if it is shorter. Their mean is d + (k−1)/2 or d + 3(k−1)/2. It ought to be d + k − 1. ∎ (The write-up has only the first case.)
* *What it means.* This door is **not** closed. For many legs of 2, the "exact missing step for (B)", doubling in place works on some lines. Which lines allow it is worth a look.

**A leaf at a tip next to v (§4).** Brackets 0-6 0-5 1-5 3-6 2-4 3-4, v on 0, throat between 3 and 4. The leaf on slot 1 hangs on slot 5, a node next to v. Take it off: 0-5 0-4 2-5 1-3 2-3, graceful, throat between 2 and 3, v on 0, not a star. So a leaf *can* go in there with a throat before and after, only not in the throat itself. Say "cannot be hung there *in the throat*". For a leg of 2 there is no such case to 9 nodes.

## 8. Literature

**Is a throat line an α-labelling? Yes, for a tree with at least one edge.** A gap between slots λ and λ + 1 lies under every bracket exactly when every edge has one label ≤ λ and one > λ. That is Rosa's definition (DS6 §3.1). DS6 lists other names: balanced, *interlaced*, strongly graceful. The gap is unique, since the bracket of length 1 passes over only one. "Which depths can q have" is Kotzig's *depth set* (1973; Superdock, Definition 2.6).

**So are these known results on α-labellings?**

| Source | How read | Bearing |
|---|---|---|
| Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), **Theorem 4.1** | **opened** | v and all its neighbours have an odd number of children, all leaves at distance 3: graceful with **v on 0**. With one child on each neighbour this is **the hub of Theorem 4 with an odd number of arms, at least one leaf on each y, and no size condition**. Leaves on v can be added at the top. So "the i-th arm needs i − 1 leaves" is only of use for an even number of arms, or when some y is bare |
| Shan, Zhong, [arXiv:2605.14295](https://arxiv.org/abs/2605.14295), Theorem 2 and its proof | **opened** | **the computation of Lemma 3**: a graceful graph goes into the throat of a path with an α-labelling, and one new edge takes the missing length. Here the path is H |
| Kotzig 1973, Lemma 3, through Cattell | **notebook's notes only** | two α-labelled trees can be joined by an edge between nodes of *equal depth*. As noted, this is Lemma 3 when B has a throat |
| Huang, Kotzig, Rosa 1982 | via Superdock, Theorems 2.33 and 2.34 | glue at a *common node* that has label 0 in both. Not the same rule: that node does not stay on 0 |
| Stanton, Zarnke 1973; Burzio, Ferrarese 1998 | via Superdock §2.6 and DS6 | copies of *one* tree placed at the nodes of another. Not this rule |
| Koh, Rogers, Tan 1979 to 1981 | via DS6 | copies of one rooted tree joined at a node. "Interlaced trees" (1979) is on α-labelled trees: **not opened, a real risk** |
| Sethuraman, Ragukumar, AKCE 2017, *Construction of an α-labeled tree from a given set of α-labeled trees* | **search summary only** | one new edge between each tree and the next, the result α-labelled. **Closest title found; the main risk** |
| Barrientos, *Alpha-trees over paths and caterpillars*, Util. Math. 123 (2025) | search summary only | joins α-trees; a graceful tree may stand in for one of them |

**Suggested wording.**

* *Lemma 3:* "**Classical** in method (Kotzig 1973, through Cattell 2007; Shan and Zhong 2026, Theorem 2)."
* *Lemma 5:* "the same with Cattell's Theorem 3. Shan and Zhong hang bare paths by the same computation."
* *Theorem 4:* "the joining step repeated with stars. An odd number of arms on one hub: known, Superdock, Theorem 4.1. As a statement about all these trees, with v kept on 0: not found."

**Strength of the search: moderate.** Opened: Superdock, Shan and Zhong, and DS6 (2026 edition; the tree and α sections by keyword). Seven web searches. The sites of Elsevier, Springer, Taylor and Francis, Cambridge, Combinatorial Press and Georgia Southern could not be reached. "Not found" is not a claim of novelty.

## 9. Not checked

The Observations of §2 beyond 12 nodes, the finder runs, "8,715 of 11,922", the 357 trees of §5, the results used from README §36 and `src/leg3`, and the figure.

## 10. Commands

```sh
cd tools/meet/referee/work_join_B; mkdir -p /tmp/jb; g++ -O2 -o /tmp/jb/lines lines.cpp
for n in 2 3 4 5 6 7 8 9 10 11 12; do /tmp/jb/lines $n > /tmp/jb/l$n; done; grep -h '^S' /tmp/jb/l*[0-9]   # doubling, the sentences of sec 4 and 5
python3 check.py /tmp/jb 12      # items 1, 2, 5; tip counts; throat shares
python3 hang.py                  # items 3, 4; worked lines
python3 small.py                 # item 1 on random trees; the 7-node line
python3 legs2.py 15              # trees with all legs of 2 or more
```
