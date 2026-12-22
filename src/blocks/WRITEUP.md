# Blocks: one piece of tree inside another, and what is handed from one to the next

**The question.** The ring rule ([README §34](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), [`src/escape`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/escape/WRITEUP.md)) grows a bare leg for ever inside a small core. What replaces it when the branch is bushy? The ring lemma and the finite closed table are in the literature: [Younso, 27 Nov 2026](https://hexagonmath.org/2611.01156v1) (not peer reviewed) has both, for 4 of the 8 branches below. For all 8 together the second referee found no published result ([`bush_B`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_B.md) §6–7, a search of moderate strength); no claim of novelty. Putting a line into a throat is the classical gluing of Huang, Kotzig and Rosa (README §29); here the depth may be more than 0.

## What was found

1. **A ring does not have to be bare.** Any piece of tree that has a line with a throat can be a ring, and one ring hands exactly *one number* to the next: the depth of its last node. (§2)
2. **So a long spine is a finite check.** *Theorem 1 (computer-assisted: a finite table made by [`spine.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/spine.cpp), committed in [`table/`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/table/README.md) and replayed from the definitions by [`replay.sh`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/replay.sh); two referees, [`bush_A`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_A.md) and [`bush_B`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_B.md), each made a table again and tested it with a checker of their own: no gap left).*
   **Every tree that has a path, of any length, such that at most 3 further nodes hang at each node of the path, in any shape and in any order, is graceful.** (The path is the *spine*. Any path with this property will do; it need not be a longest path, and at 11 nodes there is a tree where no longest path works. All 8 branches with at most 3 further nodes; rings of at most 22 nodes; depth at most 4.) The same statement holds with one larger branch, of up to 9 nodes counting its spine node, used as often as one likes between bare spine nodes, for all but 8 of the 482 branches of 4 to 9 nodes.
   The tables also give every spider with legs a, b, c, d where c, d ≤ 7, for all a, b; those are **Classical** for all a, b, c, d (trees with at most 4 leaves: Huang, Kotzig, Rosa 1982). (§3)
3. **Two branches at once: bare legs are the bad case, not bushy ones.** The depth law of §34 is the bare case of an exact law for every line with a throat (§4). It says two bare legs can never grow together at bounded depth, in whatever order. But two *combs* (a leaf on every spine node) can:
   *Theorem 2 (**Classical** in all but wording, by a formula for all lengths at once, [`bush_B`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_B.md) §5; the table here is a second route, tested by [`check_fork.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/check_fork.py)): on any node next to the throat of any line, two combs of any two lengths can be hung; the rest does not move and v stays on slot 0.* In the table every ring has at most 10 nodes, except one last piece for lengths 1, 1.
   And a trunk can carry any number of such side combs, of any lengths, if they are far enough apart (§5).
4. **A block is less than I thought.** If the branch B sits on |B| neighbouring slots and all else passes over, the joining bracket *must* have length |B|. So the state is just: a graceful line of B alone, with its root w on slot t. Nearly every branch has one for nearly every small t. What is often missing is the other half, a line with a throat for the *rest* of the tree, v on 0. (§1)
5. **What it does not do.** It does not reach the hard shape, v between four big branches: there the branches are as big as the tree, and the size of the ring one needs seems to grow (§6). Hubs with an unbounded number of leaves along a spine are open.

What I expected first is in [`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/expected.md). Wrong: that pairs of branches are hopeless (true only for bare ones), and that small branches with depth up to 8 would be the limit: depth up to 4 is enough and larger branches work too.

*An error on the way.* My first table allowed a ring whose first node lies above its own throat. Then the joining bracket misses the new throat. The checker found it on the first whole tree it put together; everything here was made again after the repair.

## 1. Blocks

**Definition.** A branch B (a node w ≠ v with all below it), |B| = m, is a *block* if it fills m neighbouring slots and every bracket with no end in B passes over all of them.

**The joining length is forced.** A bracket that passes over m slots is longer than m. There are n − 1 − m brackets outside, and just that many lengths above m. So the m brackets with an end in B have lengths 1 … m. Those inside B are shorter than m. So the bracket from w to its parent has length m. ∎ With the parent at depth t (t slots between it and the block), w is on slot t of the block, counted from the far side.

*So: T has a line with v on 0 and B as a block exactly when some t is both a depth of the parent in a throat line of T − B with v on 0, and a slot of w in a graceful line of B alone.*

**Which slots can w take?** All rooted trees (B, w), all lines ([`spec.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/spec.cpp)). At 14 nodes, how many of the trees *miss* slot t:

| degree of w | trees | t = 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12,486 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 11,185 | 5 | 0 | 4 | 1 | 1 | 2 | 1 |
| 3 | 5,607 | 0 | 0 | 1 | 0 | 1 | 15 | 30 |
| 4 | 2,282 | 0 | 0 | 1 | 0 | 25 | 56 | 95 |
| 6 | 329 | 0 | 0 | 1 | 11 | 37 | 76 | 178 |

* Slot 0, the hard one of the conjecture, is not special in the good sense: slots 1 and 3 are missed less often.
* *Parity.* If w has even degree and all other nodes odd degree, t is even. (Add slot × degree over all nodes: this is the sum of all lengths plus twice the lower ends, so it has the parity of 1 + … + (m − 1), which is the sum of all slots. Take the difference: every node but w cancels.) At 13 nodes this accounts for the odd slots being missed by 57, 56, 57 trees with w of degree 2.

**Is every tree covered?** ([`cover.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/cover.py); branches of at least 2 nodes, v of largest degree)

| nodes | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|
| rooted trees | 14 | 29 | 63 | 145 | 338 | 811 | 1,970 |
| some branch can be a block | 11 | 24 | 50 | 117 | 274 | 671 | 1,678 |
| every branch can | 9 | 19 | 33 | 61 | 118 | 256 | 537 |
| branches: all / can be a block | 33 / 24 | 81 / 60 | 213 / 143 | 569 / 354 | 1,525 / 922 | 4,134 / 2,497 | 11,210 / 6,853 |
| the rest has no throat line with v on 0 | 4 | 11 | 36 | 113 | 309 | 803 | 2,033 |
| both exist, no common t | 5 | 10 | 34 | 102 | 294 | 834 | 2,324 |

So "some block" **fails** (7 nodes, `((())(())(()))`; the 292 at 13 nodes are those of [`src/escape`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/escape/WRITEUP.md) §7) and "every branch" **fails** more and more.

**Growing inside a block** ([`growth.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/growth.cpp)). B at depth t; a leaf goes in at node p of B at a slot above t (then t stays); before that, j-steps of B alone with w kept on t. By Lemma 1 of [`src/escape`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/escape/WRITEUP.md) this is a step of the whole line, nothing outside is touched. All B of 10 nodes, all p (5,364 to 5,712 cases for each t):

| | t = 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| no line of B is ready for p | 65 | 125 | 57 | 186 | 263 | 756 |
| share of lines from which p is reached, j = 0 | .58 | .49 | .48 | .47 | .41 | .33 |
| j = 1 | .63 | .52 | .51 | .50 | .44 | .36 |
| j = 2 | .72 | .63 | .62 | .60 | .54 | .45 |
| j = 3 | .89 | .85 | .83 | .82 | .78 | .72 |
| j = 4 | .978 | .969 | .963 | .956 | .938 | .915 |

(mean over the cases with a ready line). The same picture as [`src/renumber`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/renumber/WRITEUP.md) found for t = 0, a little worse with depth. So growing *inside a block of bounded size* is no easier than the whole problem; what makes the statements below work is to lay rings and never touch them again.

## 2. Rings of any shape

**Ring lemma.** *Let H be a line with a throat and w a node of H at depth t. Let R be a tree with a throat line in which a node x lies on slot t,* below *the throat of R. Put R into the throat of H (mirrored if w is below the throat) and join w to x. The result is graceful, it has a throat, namely that of R, every node of R keeps its depth, and nothing of H moves except to make room.*

*Argument.* Let R have m nodes. All brackets of H pass over R and become m longer; they have the lengths above m. R has 1 … m − 1. Say w is below the throat, so t slots lie between w and R. Mirrored, x has m − 1 − t slots of R before it. So w–x has length t + (m − 1 − t) + 1 = m. The throat of R now lies between w and x (this is where "below" is used), so w–x passes over it, and so do all brackets of H.

If w is above the throat, R is not mirrored. With t slots between R and w, x has t slots of R before it and w lies m + t slots after the first slot of R: length m again, and the throat of R, above x, is again between x and w.

*A ring of one node* has no bracket. Put its throat just beyond x: x is on slot 0, t = 0, the new bracket has length 1 and x has depth 0. The rule holds. ∎

For t = 0 this is the gluing lemma. If R needs no throat (it is the last piece), x may be on any slot t, on either side.

**The automaton.** Take a *spine* x₁ x₂ … of any length; xᵢ carries a *branch*, one of a finite list. (Here the branch at xᵢ means all that hangs at xᵢ, taken together as one rooted tree with xᵢ as its root; a bare xᵢ is `()`.) A **ring** is a run of spine nodes with their branches, with a throat line, first node on slot s, last node at depth t. Rings follow each other when t of one is s of the next. So for a given word of branches the set of depths that can be reached at each spine node is computed from the sets at the nodes before it, and that is all one has to remember.

*What is checked.* There is a finite family of sets of depths ("home sets"), and a number r (1, 2 or 3). A *state* is the list of the cuts still within reach of one ring, each with the letters since then and its set of depths. The next state depends only on the state and the next letter, and there are finitely many states. A word is *served* at its last letter if some ring or last piece starts at a cut of the state and ends there. The check goes through **all** states that can be reached from the start set and from each home set, and asks in each that the word is served at once (from a home set: if it has at least r letters). It stops only at a state seen before, or at a *landing*: the set of depths contains a home set, and every tail of fewer than r letters is served from the older cuts.

*Why this is enough* ([`bush_A`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_A.md) §2). Let P(h) be: every word of at least r letters is served, starting from the single cut with set h. Take any word from h, by induction on its length. If it meets no landing with letters still to come, it ends in a state that was looked at, and is served. If it meets one with fewer than r letters to come, that tail was checked at the landing. If at least r letters are to come, use P(h′) for the shorter rest, h′ the home set landed on. The start set is treated the same with r = 1. So every word can be served, for every length. ∎

*A landing need not come.* An earlier version said that after finitely many letters one can always land again. That **fails**: from the start set, one bare node and then `(()()())` for ever never lands in the table of referee A (when all degrees along a stretch are odd, the parity of the depth is kept). The argument does not need it, since every state on such a loop is itself checked.

So the hypothesis that is carried is a set of depths, for example {0, 3}: "at this spine node a line with depth 0 and a line with depth 3 both exist". It says nothing about sizes or shapes outside.

*What changes at the tip.* Keep, for each cut within reach of one ring and each depth in its set, one line of the tree up to that cut: a bounded number of lines. When the spine gets one more node with its branch, every new line needed is one of these with one ring of at most 22 nodes put into its throat, nothing else moved. So a bounded *collection* of lines grows by bounded steps ([`bush_A`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_A.md) §4). That *one* line can always be continued by changing a bounded piece at the tip is not proved: a home set such as {0, 2, 4} says that three lines exist, and they may come from different chains of rings. **Observation** ([`bush_A`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_A.md) §4, one table): on 64 spines to 80 nodes with all 585 endings of at most 3 letters, some pair of lines for any two endings agrees up to at most 3 spine nodes before the ending. (The number 36 given here earlier, for the spine nodes between two landings, belonged to one table; the table of referee B gives 46, the committed one 44, counted up to a landing or a repeated state.)

### Worked example 1: a spine of six nodes, depth 1 used

Spine x₁ … x₆. x₁ and x₃ carry a 2-leg a–b, x₂ and x₆ a leaf, x₄ two leaves, x₅ nothing. 14 nodes.

```
slot     0    1    2    3    4    5    6    7    8    9   10   11   12   13
node     y2   x1   b1   b3   x3   y4   y4'  x5   y6   x6   x4   a3   a1   x2

ring 1   y2   x1   b1  |                                       |  a1   x2     x1 on slot 1, x2 at depth 1 (a1 lies between)
                        ring 2   b3   x3 |                | a3                 x3 on slot 1 of its ring, depth 0
                                          ring 3   y4 y4' |  | x4              x4 on slot 0 of its ring (mirrored), depth 0
                                                   x5 , then y6 x6 (last)
lengths  y2-x2 13, x1-x2 12, x1-a1 11, a1-b1 10  |  join x2-x3 9, a3-b3 8, x3-a3 7  |  join x3-x4 6, y4-x4 5, y4'-x4 4
         |  join x4-x5 3  |  join x5-x6 2, x6-y6 1
```

Ring 1 has 5 nodes and leaves 9 slots in its throat. The next piece has to be joined by length 9: x₂ is on 13, so x₃ is on 4, and one slot (3) of the ring lies outside it. That is s = 1 = the depth of x₂.

## 3. Which spines

`spine.cpp` finds the rings (longest bracket first, random order, many restarts) and writes every line it uses to a file. `check.py lines` tests every line from the definition; `check.py replay` goes through the finite argument; `check.py grow` puts whole random trees together and tests them. A word that is not served makes the replay fail. The table for all 8 branches is committed; [`replay.sh`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/replay.sh) tests it with a second program, [`replay.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/replay.py), and [`table/README.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/table/README.md) has the counts.

| list of branches | rings to | r | home sets | rings / last pieces in the table | replay | whole random trees |
|---|---|---|---|---|---|---|
| at most 2 extra nodes (4 branches) | 20 | 1 | | 11,475 rings | 0 wrong | 300, to 399 nodes: 0 wrong |
| at most 3, without the hub with 3 leaves (7) | 22 | 1 | | 63,775 / 94 | 157,136 cases, 0 wrong | 150, to 301 nodes: 0 wrong |
| **at most 3 extra nodes (all 8)** | 22 | 2 | {0,1}, {0,3}, {0,2,4} | 307,999 / 2,236 (the committed table) | 654,760 cases, 0 unserved | all 28,225 words to 13 nodes; 400, to 2,974 nodes; 60, to 289 nodes: 0 wrong |
| bare, and two short legs c, d at a node; all 28 pairs c, d ≤ 7 | 20 or 24 | 2 or 3 | | one table for each pair | 28 of 28, 0 wrong | |
| bare, and one branch of 4 to 9 nodes ([`hubs.sh`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/hubs.sh), [`retry.sh`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/retry.sh)) | 20 to 26 | 2 or 3 | | one table for each branch | 474 of 482, 0 wrong | |

A row with c, d ≤ 7 gives the spiders with four legs: the branch sits at one spine node, the two sides of the spine are the legs a and b (**Classical**, see above). The rows for the 28 pairs, and for one branch of 4 to 9 nodes, were made again and tested by referee A: 28 of 28, and the same 474 of 482.

**Still open:** 8 branches: hubs with several 2-legs, `((())(())(()))`, `((())(())(())())`, `((())(())(())()())`, `((())(())(())(()))`; `((()())(())(())())`, `((()())(()())(()))`; `((()()())(()()()))`; `((()()()()()()()))`. The first is the smallest: legs a, b, 2, 2, 2 is a case of it. On the first pass (12 seconds for each) 14 were open. The search gave up or met a word it could not finish; that is a limit of the search and shows nothing against these trees.

* *With v on slot 0 at the end x₁ of the spine* (branches of at most 2 further nodes): every *tree* except those of k bare nodes followed by `((()))`, `(()())`, k = 0, 1, 2, … (The words k bare nodes, `((()))`, `(())`, `()` are unserved too; they give the same trees.) None of these trees has a graceful line with v on slot 0, for **every** k ([`bush_A`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_A.md) §5): if v is on slot 0 with one neighbour u, the longest bracket puts u on the last slot; take v away and mirror, and u is on slot 0 of the rest; after k such steps the 6-node tree `((())(()()))` has its root on slot 0, and it has no such line (exact search). So the answer is complete.
* *Any number of leaves at a spine node.* `spine.cpp` can ask for this (letter `+b`: one leaf that comes off alone and lies where doubling it changes neither s nor t; clone lemma, README §29). For 2-legs mixed with hubs of any size no closed table was found with rings to 20 nodes: **open**. One leaf that serves all numbers at once is probably too much to ask; two leaves, or odd and even separately, was not tried.

## 4. The depth law for every tree

**Law.** *In every line with a throat, on n nodes, let d(u) = 1, 2, 3, … be the distance of u to the throat on its side, and D the difference of the numbers of nodes on the two sides. Then*

  Σ (2 − deg u) · d(u) = (n + 2 + D²) / 2.

*Argument.* A bracket is as long as its two distances together, less 1. So Σ deg u · d(u) = (1 + … + (n − 1)) + (n − 1) = (n − 1)(n + 2)/2. With l and h nodes on the sides, 2 Σ d(u) = l(l + 1) + h(h + 1) = (n² + D²)/2 + n. Subtract. ∎ (Every throat line to 9 nodes: [`law.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/law.py); to 16 nodes by [`bush_B`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_B.md) §4.) README §35 records the law as **Classical**: the "tip identity", Lemma 2 of [Younso, 13 Dec 2026](https://hexagonmath.org/2612.01789v4), not peer reviewed.

For a path only the two ends count, and it is the law of §34.

**Several open ends.** Suppose c open ends are being worked on, and a new layer of K nodes goes into the throat, K₁ below and K₂ above. Every older node sinks by K₁ or K₂.

* *A waiting end sinks.* An end that is not continued in a layer gets deeper by the number of nodes laid on its side. If every node has degree at most Δ, each side has at least (n − 1)/Δ nodes, since every edge joins the two sides; so both sides grow without bound, and with bounded depth all open ends must be continued again and again, in whatever order ("alternate which one is innermost" does not help). Without a bound on the degrees this **fails**: put w and v below the throat and u above it, u joined to both (3 nodes, slots 0 1 2), and hang leaves on v for ever, each just above the throat; w stays at depth 1 ([`bush_A`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_A.md) §6, [`bush_B`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_B.md) §4). For branches from a finite list the bound holds.
* *Bare legs.* On bare legs new nodes have degree 2 and count nothing. The sides of each leg alternate, so K₁ and K₂ differ by at most c, however many layers. Nodes that are finished have Σ (2 − deg) = 2 − c in all, since the sum over the whole tree is 2. Putting this into the law: *the depths of the c open ends together rise by (c − 1)K/2, up to a bounded amount.* One leg can go on for ever, two cannot. That is a statement about every order and every step size.
* *Bushy branches.* A new leaf counts + d, a new hub of degree 3 counts − d. If the leaves are laid far from the throat and their hubs near it, they pay for the K/2. So the law does not forbid it, and it happens:

| two arms, every spine node carries | can both grow at depth ≤ 4, rings to 12 nodes? | shortest closed round |
|---|---|---|
| nothing / nothing | **no** (law) | |
| 1 leaf / nothing | yes | 4 and 2 spine nodes |
| 1 leaf / 1 leaf | yes | 2 and 4 |
| 2 leaves / nothing | yes | 2 and 4 |
| 2 leaves / 1 leaf | yes | 6 and 2, in two rings |
| 2 leaves / 2 leaves | yes | 4 and 4, in two rings |
| a 2-leg / nothing | yes | 2 and 2 |
| a 2-leg / 1 leaf, 2 leaves or a 2-leg | yes | 4 and 2; 6 and 2; 2 and 4 |
| 3 leaves / nothing; 3 leaves / 1 leaf | yes | 2 and 8; 2 and 8 |
| 3 leaves / 2 leaves, a 2-leg or 3 leaves | none found (rings too short?) | |

([`twoarm.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/twoarm.cpp); a random search, "none found" is not a no.)

## 5. Two combs, and a trunk with side combs

**Theorem 2.** *Let a line have a throat with the node c beside it (depth 0). For all a, b ≥ 1, two combs of a and b spine nodes, one leaf on each, can be hung on c. All else only makes room; v stays on 0.*

**Classical** in all but wording. *Argument by a formula* ([`bush_B`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_B.md) §5). Let S be any tree with N edges and a graceful line with c on the last slot N. Give every node except c a leaf: the node on slot i goes to slot 2i, its leaf to slot 2(N − i) − 1, c to 2N. Old edges double: 2, 4, …, 2N. The leaf at slot i gets length |4i + 1 − 2N|, and for i = 0 … N − 1 these are 1, 3, …, 2N − 1, once each. For two combs, S is the path of a + 1 + b nodes, which has a graceful line with any chosen node at an end (Rosa). Turn the result round so that c is on slot 0 and put it into the throat (Huang, Kotzig, Rosa). ∎ The formula is the smallest case of the construction of Stanton and Zarnke. It hangs three, four, … combs on c as soon as the bare spider has a line with c at an end.

*Argument by a table* (what it adds: a build in steps that never moves an older ring). Two open ends, each with a side and a depth: 20 home states, 88 rings of at most 10 nodes ([`fork.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/fork.cpp)). `check_fork.py` tests each ring and then the claim: from each home state, for all lengths a, b ≥ 2 (each value up to 9, and "10 or more" as one case that a single move has to serve), some chain of rings lands on a home state with at least 2 left on both arms, or ends one arm with the other at depth 0, where a comb goes on alone (node and leaf into the throat). From the start (both at depth 0) only a = b = 1 is left over; its last piece, without a throat, is: slots 1, 2, 3, 0 for x, its leaf, x′, its leaf. ∎ Whole trees: v at the end of a third comb, all a, b ≤ 40: 1,718 trees to 163 nodes, 0 wrong.

So all trees with three comb arms of any lengths are graceful with the end of an arm on slot 0, step by step.

### Worked example 2: side comb of 3, trunk of 2, on v

v on 0. Side comb p₁ p₂ p₃ with leaves p′; trunk q₁ q₂ with leaves q′. 11 nodes.

```
slot     0    1    2    3    4    5    6    7    8    9   10
node     v    p1'  p2   p3'  q1'  q2   q1   p3   q2'  p2'  p1

ring 1        p1'  p2  |                             | p2'  p1      4 nodes: v is now at depth 2, p2 at depth 0
                        ring 2  p3' q1' q2 | q1 p3 q2'              6 nodes, both arms: v-q1 has length 6, p2-p3 has length 5
lengths  v-p1 10, p1-p1' 9, p1-p2 8, p2-p2' 7  |  v-q1 6, p2-p3 5, p3-p3' 4, q2-q2' 3, q1-q1' 2, q1-q2 1
```

Ring 1 lets the trunk wait, so v sinks by 2. Ring 2 takes both arms, and its last trunk node q₂ (slot 5) is again right beside the throat. So the next fork can start at q₂, or the trunk goes on.

**A trunk with side combs.** Let m(a) be the least number of trunk nodes needed so that a side comb of a nodes ends and the trunk is again at depth 0. With rings to 14 nodes ([`trunk.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/trunk.py)) m(a) ≤ 3 for a ≤ 18 and ≤ 4 for a ≤ 24; and a turn (16 side nodes, 2 trunk nodes) that comes back to its own state gives, *for every a ≥ 4, that 2⌊(a − 4)/16⌋ + 9 trunk nodes are enough* (+ 4 is already enough: [`bush_B`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_B.md) §5). So: **every tree made of a trunk with a leaf on each trunk node** (any number of leaves where a fork starts) **and side combs of any lengths, with that many trunk nodes after each fork, is graceful, v on 0.** Computer-assisted, with the pieces of the table route; no gap found by referee B. Here the number of long branches is not bounded. 30 random whole trees to 343 nodes: 0 wrong (`trunk.py out/fa 24 30 300`).

The distance is really needed for this method: a waiting end sinks (§4; the degrees are bounded here).

## 6. The tournament

| candidate | verdict |
|---|---|
| Every tree has a block at some branch | **fails**, 7 nodes |
| Every tree has one at every branch | **fails**, 7 nodes |
| Two blocks side by side, each blind to the other | impossible: each would have to pass over the other. What works is one ring with a piece of both |
| Two bare arms, any order | **fails** for all sizes (law, §4) |
| Every spine with branches from a finite list is a finite table | holds for every list on which the search finished (§3) |
| **Every tree, v of largest degree, can be laid in rings of at most R nodes, R fixed** | looks false, see below |

*Ring size of a tree.* rho(T, v) = the least R such that some line with v on 0 is laid from outside in layers of at most R nodes, a throat after each ([`rho.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/rho.cpp), all lines; any depth allowed). v of largest degree:

| nodes | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|
| largest rho | 3 | 3 | 4 | 6 | 5 | 6 | 7 |
| share with rho ≤ 3 | 100 % | 100 % | 92 % | 85 % | 76 % | 68 % | 60 % |

Rho = 1 for 2^(n − 2) of the rooted trees, v anywhere: the caterpillars. Leaves on v do not matter. The largest values belong to v with many equal branches: six 2-legs (13 nodes), four `(()())` (13 nodes): 7. So a fixed R seems hopeless when v has many branches that are not leaves, and with it any rule that lays bounded layers round v. For v of degree 3 it is 5 at 11 and 13 nodes and 6 at 12.

*20 to 40 nodes* ([`shell.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/shell.cpp), 8 trees of each kind, half a second for each R up to 7; it gives upper bounds only and agrees with `rho.cpp` on all trees of 9 nodes): caterpillars 1 (20 and 30 nodes, 8 of 8). At 20 nodes: spiders with four legs 6 or 7, with three 3 to 6, the hard shape (v between four big branches) 4 to 7, random trees 3 to 7. At 30 nodes most are undecided in that time (hard shape 1 of 8, four legs 0 of 8). 40 nodes was not run to the end. The uniform random trees and the hard shape were made with throwaway commands (hard shape: `heavy4` of [`src/pdfind`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdfind/)), so only the caterpillar and spider rows can be repeated with `testtrees.py`. So **the hard shape is not reached by anything here.**

## 7. The exact missing step

Bounded frontier is the point. A tree can be laid with bounded rings if at each moment only few branches are open and those that are open can all be fed. §3 is one open end, §5 two. *Missing:*

1. **Three or more open ends.** Is there, for every number c, a table that feeds c bushy arms? The law allows it. A tree on n nodes can be walked with at most about log₂ n open ends, so c bounded is a real restriction, but a natural next one.
2. **Mixed arms.** Two arms with *arbitrary* branches from a list (not the same branch all along): `fork.cpp` does not close for {1 leaf, 2-leg} or {1 leaf, 2 leaves} with rings to 12 to 14 nodes and single states; with sets of states, as in §3, it was not tried.
3. **Bare stretches in branched trees.** By the law they have to be finished one at a time, and the others sink meanwhile. This is where depth without bound, or another idea, is needed.
4. **Any size of branch.** In §3 the table is made anew for each list. A reason why it always closes would be a theorem about all long spines.
5. **Leaves put aside** (suggested by referee B). By the formula of §5 a leaf on every node is free, so ask for lines of the bare skeleton with a chosen node at an end. Two bare legs cannot grow together in rings (§4), yet the doubled skeleton carries two combs of any length: the law blocks the route, not the trees.

## 8. Commands

```sh
cd src/blocks; mkdir -p out; ulimit -s unlimited
for p in spec alpha growth spine twoarm fork rho shell; do g++ -std=c++17 -O3 -march=native -fopenmp -w -o out/$p $p.cpp; done
for n in $(seq 2 14); do out/spec $n > out/s$n; done; python3 specstat.py 5 14; echo "[] 1" > out/h1; for n in $(seq 2 13); do out/alpha $n 0 > out/h$n; done; python3 cover.py 4 13      # section 1
for m in 5 6 7 8 9 10; do out/growth $m 5; done; python3 law.py 9
RT=3 DM=3 TR=20 LIM=1000 TX=4 out/spine out/c3 20 255 "()" "(())" "(()())" "((()))"                                              # section 3, seconds
RT=2 DM=4 TR=20 LIM=1000 TX=4 T=900 out/spine out/c8 22 255 "()" "(())" "(()())" "((()))" "((())())" "((()()))" "(((())))" "(()()())"     # 8 minutes on 4 cores
./replay.sh                                                                                                                       # the spine theorem from the committed table; minutes
python3 check.py replay out/c3; python3 check.py grow out/c3 300 400 1                                                          # the same for each file
RT=2 DM=3 TR=20 LIM=1000 TX=4 out/spine out/c3v 20 1 "()" "(())" "(()())" "((()))"                                               # v on 0; then: python3 check.py replay out/c3v exceptions
./hubs.sh bush 9 > out/log; ./hubs.sh legs 7; grep open out/log | cut -d' ' -f1 | ./retry.sh 26 2 5 50                               # one branch; minutes
for a in "()" "(())" "(()())" "((()))" "(()()())"; do out/twoarm 12 4 "$a" "()"; done                                             # section 4
R=2 out/fork out/f 10 4 1 "(())"; python3 check_fork.py out/f 40 1; python3 close.py 1 1                                          # section 5
ALL=1 BT=20 BL=20000 out/fork out/fa 14 4 1 "(())"; python3 trunk.py out/fa 24 5 200
for n in $(seq 5 13); do out/rho $n; done; DEG=1 out/rho 13; python3 testtrees.py > out/tt; out/shell 7 0.5 < out/tt                                                                      # section 6
```
`spine.cpp`: `N` most nodes in a ring, then the slots allowed for x₁ as bits (255: any slot to 7, 1: slot 0), then the branches (a rooted tree, its root on the spine). `DM` largest depth, `RT` = r. A search with several threads gives another table on each run; with `OMP_NUM_THREADS=1` it gives the same table each time (two runs, 16 minutes each, same file byte for byte; this is the committed table). What counts is that the file passes the replay.
