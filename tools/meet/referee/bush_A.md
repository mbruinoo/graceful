# Referee report bush_A: rings of any shape and long spines (22 Dec 2026)

**Result.** Theorem 1 holds: every tree that has a path (the spine) such that at most 3 further nodes hang at each node of it is graceful. The ring lemma holds,
the finite table closes for all orders and all lengths, and every such tree on at most 18 nodes, and every order of bushes to 21 nodes, was built from the table and tested.
The statements for one repeated bush (474 of 482) and for four-legged spiders a, b, c, d with c, d ≤ 7 hold too. The exact depth law holds.
Two sentences around the theorem are wrong or unsupported, and neither is used in it: "after finitely many letters one can land again" is **false** for this
table, and "at the tip only a bounded piece changes" does not follow.

Under refereeing: [`src/blocks/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/WRITEUP.md) §2, §3, the law of §4, and the forced joining length of §1.
All code here is my own ([`ref.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_A/ref.cpp)); only the table itself comes from the worker's `spine.cpp`, run again by me.

| # | claim | verdict |
|---|---|---|
| 1 | The joining bracket of a block has length \|B\|; block ⇔ common t (§1) | NO GAP FOUND |
| 2 | Ring lemma (§2) | GAP REPAIRED: w above the throat, and a ring of one node, are not written out (§1 below) |
| 3 | The automaton: only the set of depths is passed on (§2) | NO GAP FOUND |
| 4 | Landing argument: "after finitely many letters one can land on a home set again" (§2) | **FALSE** as a sentence, for the 8-bush table; GAP REPAIRED for the conclusion "every word can be served" (§2 below) |
| 5 | Theorem 1 (§3, 8 bushes) | NO GAP FOUND, with "spine" read as *some* path (§3 below). With "the spine is a longest path, any one" the family is smaller: first difference at 9 nodes |
| 6 | Bare spine and one repeated bush of 4 to 9 nodes: 474 of 482 | NO GAP FOUND: 474 tables pass my checker, and the same 8 bushes stay open |
| 7 | Spiders a, b, c, d with c, d ≤ 7, all a, b | NO GAP FOUND: 28 of 28 |
| 8 | "Only the rings after the last landing are laid anew … at most 36 spine nodes" (§2) | GAP: not proved for one line. A weaker form is proved in §4 below |
| 9 | v on slot 0, bushes of at most 2 nodes: the exceptions (§3) | GAP REPAIRED, and made exact: the exceptions have no such line for *every* k, not only k ≤ 8 (§5 below) |
| 10 | Exact depth law (§4) | NO GAP FOUND |
| 11 | "A waiting end sinks" (§4) | GAP REPAIRED: **fails** when a hub may take leaves without limit; true for arms with bushes from a finite list (§6 below) |
| 12 | Bare legs: depths rise by (c − 1)K/2 together (§4) | NO GAP FOUND |

## 0. What is proved, exactly

**Theorem 1 (computer-assisted).** Let T be a tree with a path P in it, of any length ≥ 0, such that after the edges of P are removed every piece has at most 4 nodes.
Then T has a graceful line. P need not be a longest path and need not end in leaves.

It rests on a finite table: in my run 347,666 rings of at most 22 nodes and 1,959 last pieces, home sets {0,1}, {0,2,3}, {0,2,4}, {0,3,4}. The worker's run had 325,313 and
2,415 and three home sets. The search is random with several threads, so the table differs from run to run; mine is a second success, not a replay of the worker's.
**The table is not in the repository.** It is 4.6 MB compressed. I recommend committing one, or making the run repeatable, before the README calls this Proved.

**With one repeated bush h**: the same with pieces that are single nodes or copies of h, at any places and any number of times.

**Not proved:** a build by bounded steps of one line; anything with v on slot 0 beyond row 9; the 8 open bushes; bushes from a list that was not run.

**For the Graceful Tree Conjecture.** It gives a family with no bound on the length, on the number of branches or on their order, from a finite check,
with a hypothesis of fixed size (a set of depths). It does not touch trees with large branches on both sides of a node. No literature search was made here.

## 1. The ring lemma, line by line

*Lengths.* R has m nodes and uses 1 … m − 1. All brackets of H cross the throat, so each grows by m and H uses m + 1 … m + |H| − 1. Left over: m.

*w below the throat.* t slots lie between w and R, R is mirrored, x has m − 1 − t slots before it. Length t + (m − 1 − t) + 1 = m. As written.

*w above the throat* (not written). R is not mirrored and fills p … p + m − 1; x is on p + t; w is on p + m + t. Length m again.

*The new throat.* It is the throat of R. Brackets of H pass over all of R. In both cases x lies on the far side of R's throat from w: x is below it in R, and R
is mirrored exactly when w is below. So w–x passes over it too. If x lay above its throat the bracket would miss it; this is the worker's "error on the way", and
my checker asks for x below in every row. ∎

*One node.* R has no bracket. Take x on slot 0 and the throat just beyond x. Then t = 0, the length is 1, and the new depth of x is 0. The rule holds.

*Depths.* A mirror and an outer frame both keep the number of slots to the throat. *Last piece:* only the first two steps are used, so x may be on either side. ∎

## 2. From the finite table to all sizes

**What is false.** From the start set the word (one bare node), then eleven or more copies of `(()()())`, never lands: from some point on the set of depths is {0, 4} at every cut, and no
home set is contained in it. From home set {0,1} the word (bare), then `((()()))` for ever, gives {0, 2} at every cut. The state graph has loops with no landing in it, from all five
starting sets (`ref endless`). The cause is parity: when all degrees along a stretch are odd, the parity of the depth is kept, and every home set here holds both parities or needs one more depth.
So "after finitely many letters" is wrong, and "most letters between two landings" printed by `check.py` is only the
longest word met before a *repeated state*. (The table for bushes of at most 2 nodes has no such loop.)

**The repaired argument.** Let D_j be the set of depths available after j letters. A *state* is the list of the cuts at most 22 letters back, each with the letters since then and its set D.
The next state depends on the state and the next letter only, and there are finitely many states. A word is *served* at its last letter when some ring or last piece starts at a cut in
the state and ends there. Dropping cuts, or making a set D smaller, can only lose lines.

Let P(h) be: every word of at least r letters is served starting from the single cut with set h. The check goes through *all* states reached from h. In each it asks that the word is
served at once (if it has at least r letters). It stops only at a state seen before, or at a landing: D_j contains a home set h′ and every tail of fewer than r letters is served from the
older cuts. Now take any word from h and use induction on its length.
* If it never passes a landing with letters still to come, it ends in a state that was looked at, and is served.
* If it passes one with fewer than r letters to come, those tails were checked at the landing.
* If at least r are to come, P(h′) for the shorter rest applies.

The start set is treated the same with r = 1. So loops do no harm, since every state on them is itself checked. ∎

**The questions asked of this step.**
* *Is every depth that is used one that a ring ends at?* Yes. D_j is made only from the ends of rings whose first slot is in an earlier D. A landing keeps a subset of D_j.
* *Is the family of sets closed?* Yes: from each of the 5 sets 5,215 to 21,003 states, 525,456 cases, none unserved, 0 exceptions.
* *First node.* There is no ring before it, so x₁ may be on any slot; the table allows 0 to 7. This is right.
* *Last node, short spines.* Served from the first letter on; the words of 1, 2, 3 … letters are among the cases. No word is an exception.
* *Same shape, other order.* Each letter is asked at each state, so all orders are covered.

One thing to guard in the worker's checker: `check.py replay` *prints* the words from the start set that have no line, and calls the run "0 wrong" all the same. `hubs.sh` cuts that line after 90 letters,
before the number. My replay stops on any such word. There were none in the 502 tables, so nothing was lost.

## 3. What "spine" and "further nodes" must mean

The proof takes *any* path P whose pieces have at most 4 nodes. It never uses that P is longest. The reading matters:

| nodes | 9 | 10 | 11 | 12 | 14 | 16 | 18 |
|---|---|---|---|---|---|---|---|
| trees | 47 | 106 | 235 | 551 | 3,159 | 19,320 | 123,867 |
| in the family (some path works) | 40 | 89 | 183 | 410 | 1,962 | 9,544 | 46,783 |
| every longest path works | 38 | 83 | 166 | 364 | 1,700 | 8,166 | 39,854 |
| in the family, no longest path works | 0 | 0 | 1 | 5 | 28 | 139 | 683 |

* Smallest tree where the choice matters: 9 nodes, `((()())(())(())())`. Through the two 2-legs the middle node carries 4 further nodes; through one 2-leg and the cherry it carries 3.
* Smallest where only a path that is *not* longest works: 11 nodes, `(((()))((()))(()()()))`. The spine ends at the hub with 3 leaves.

So the theorem should say "a path such that …". It then covers every tree of the family, whichever longest path a reader had in mind.

## 4. "Only a bounded piece changes": what is and is not shown

A home set such as {0, 2, 4} says that three lines exist. They may come from different chains of rings. If a new end of the spine needs depth 2 where the old one used 0, the change can go back
before the landing, and nothing in §2 of the write-up bounds how far. Also, by §2 above, the last landing itself may be arbitrarily far back.

**Proved instead.** Keep, for each of the last 22 cuts and each depth in its set, one line of the tree up to that cut: a bounded number of lines. When the spine
gets one more node with its bush, every new line needed is one of these with one ring of at most 22 nodes put into its throat, nothing else moved.
(This is how D_j is defined, with the ring lemma.) So a *bounded collection* of lines grows by bounded steps; not one line.

**Observation** (`ref tip`). For the 8-bush table: 64 spines made by repeating one or two bushes to 80 nodes, all 585 endings of at most 3 letters. For any two endings some pair of lines
agrees up to at most 3 spine nodes before the ending. So the sentence may well be true.

## 5. v on slot 0

*Repair 1.* "Every word except …" should be "every *tree* except …": the words bare^k `((()))` `(())` `()` are also unserved. They give the same trees as bare^k `((()))` `(()())`.
With this, my replay from slot 0 finds exactly these exceptions (home sets closed; the state graph shows no others, at any length).

*Repair 2, stronger.* None of these trees has a graceful line with v on 0, **for every k**. Let v be on slot 0 with one neighbour u, on n nodes. The bracket of length n − 1 joins slots 0 and n − 1, so u is on n − 1. Take v away and mirror: this is a graceful
line of the rest with u on slot 0. After k such steps the 6-node tree `((())(()()))` has its root on slot 0, and it has no such line (exact search, 6 nodes; k = 0 to 8 also searched directly,
[`zero.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_A/zero.py)). ∎
So for bushes of at most 2 nodes the answer with v = x₁ on slot 0 is complete. "Beyond that they are only not covered" can go.

## 6. The depth law

*The law.* A bracket from a low node to a high one has length d + d′ − 1. Sum: Σ deg u · d(u) = n(n − 1)/2 + (n − 1) = (n − 1)(n + 2)/2. On the sides d runs through 1 … l and 1 … h, so
2Σd = l² + h² + n = (n² + D²)/2 + n. Difference: 2Σd − Σ deg·d = (n² + D² + 2n − n² − n + 2)/2 = (n + 2 + D²)/2. ∎ It holds for n = 1 as well. My own enumeration
([`law.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_A/law.py)): every throat line to 10 nodes (1,456 at 10) and 2,000 zigzag-type lines to 400 nodes, 0 wrong.

*Waiting ends.* "With bounded depth all open ends must be continued again and again" **fails** with hubs of unlimited size: put w on slot 0, a hub c on slot 1 beside the throat, and give c leaves for ever, each just above the throat. All new nodes are on the other side, so w stays at
depth 1. For bushes from a finite list it is true. Neighbours on a spine lie on opposite sides of the throat, so any 2j neighbouring spine nodes put at least j nodes on each side, and with bounded bushes the number of spine nodes laid
goes to infinity with the number of nodes.

*Bare legs.* Before and after the layers, finished nodes have Σ(2 − deg) = 2 − c and sink by K₁ or K₂, both K/2 up to c/2. The law's right side grows by K/2 plus a bounded amount, since D stays bounded. So the
open ends together rise by K/2 − (2 − c)K/2 = (c − 1)K/2, up to a bounded amount. ∎ With c = 2 two bare legs cannot go on at bounded depth, in any order. The two weights of the bushy case (+d for a leaf, −d for a hub of degree 3) are right.

## 7. What was run

Each row of each table is tested from the definition: every slot once, every length once, n − 1 brackets, connected, exactly one throat, first node below it, slot and depth as stated. Whole lines are put together from the outside in
(not by inserting, as the worker does) and tested the same way.

| test | result |
|---|---|
| 8 bushes, finite argument | 525,456 cases, 0 unserved |
| every order of bushes, n ≤ 21, each built and tested | 9,183,405 words at 21 nodes, 0 wrong; at most 14 pieces, depth at most 4 |
| every tree on n ≤ 18 (own leaf-by-leaf generator), membership from the definition, against the trees the words give | 46,783 at 18, 0 mismatches, so every tree of the family to 18 nodes was built |
| random words to 300 nodes, four mixtures | 3,000, 0 wrong |
| bushes of at most 2 nodes, r = 3 and r = 1 | closed, 0 unserved |
| 28 pairs c, d ≤ 7 | 28 closed; each with all words to 24 nodes and 40 random words to 300 nodes |
| one bush, 4 to 9 nodes | 474 of 482 closed, tested the same way. Open: the 8 trees named in the write-up |
| worked example 1 | lengths 13 … 1 as stated |

*Controls.* A row with two slots exchanged, a table without last pieces, a table without the longer rings and an empty table are all rejected.
*Not finished:* the 7-bush table with r = 1 (my run was stopped after 90 seconds). Its statement is contained in the one for 8 bushes.

*Not refereed:* the tables of §1, the yes/no table of §4, Theorem 2 and §5, §6, §7. The report `bush_B` was not read.

To run all of it: [`runall.sh`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_A/runall.sh) with a scratch folder.
