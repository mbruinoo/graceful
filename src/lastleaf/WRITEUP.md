# The last leaf: line form, chain form, and the missing induction step

**What was found.**

1. **Line form needs no partner.** For every tree T on n ≤ 16 dots and every leaf x of T there is a graceful line of
   T from which x peels alone (T1). Equivalently, every rooted tree (T0, v) on at most 15 dots has a graceful line
   with a sorted-gap (T2) slot at v: 87,811 of 87,811 rooted trees on 15 dots, from all 335,394,762 graceful lines
   on 15 dots (one of each mirror pair). **Observation (n ≤ 16).** So the two-leaf alternative (T4, N) is never
   needed in line form. (The 17-dot run, all graceful lines on 16 dots, was stopped at about a fifth of the
   way; it would have taken about two hours more.) The statement is the leaf-removability conjecture on the MathWorld "Graceful Tree
   Conjecture" page (E. Pegg; checked there for rooted trees of order ≤ 22, FINDINGS rows 23 and 25); it is not new
   and these numbers are an independent check.
2. **Line form and chain form differ on exactly one tree per size, n = 13..16, and it is one family.** Call
   Y(p,q) the tree with a centre c, a leg c–u–w–x of three edges, and two neighbours A, B of c carrying p and q
   leaves (n = p+q+6). In chain form (T2 + N chains, `src/pairrule`), "x is added last by a T2 insert" fails only
   for Y(k,2), k = 5, 6, 7, 8, with x the leg tip. The tip peels alone from 2,880, 23,040 and 131,040 graceful lines
   of Y(5,2), Y(6,2), Y(7,2) (vertices labelled, up to mirror), and from none of the reachable ones. Its N partners
   are exactly the farthest leaves (every leaf of A and of B, distance 5, diametral), and each one works.
   **Fails** (T2 as last move; smallest Y(5,2), 13 dots). For every k an explicit final line puts x and a B-leaf
   in by one N move after a T2-only chain (§3; the final line and the N move are argued in two lines, the T2 part
   checked by script for k ≤ 24).
3. **No induction made of single inserts can carry a prescribed last leaf.** Fix the leaf x to be inserted last
   and ask how many further single peels can follow x's peel. Over all graceful lines the answer can be as small
   as 2 (Y(2,2), 10 dots): from every line of Y(2,2) in which the tip peels, at most two more single peels are
   possible. So "x peels, then 3 more single peels" **Fails** at 10, and the full T2-only version (x last insert
   of a T2-only chain) **Fails** at 9 (Y(2,1)). The minimal examples at 9, 10, 11, 12 and 14 dots are Y-tree tips
   (at 13 they are two other trees). Two
   prescribed leaves at once (x, then a given second leaf) **Fails** at 8. Any induction on this statement must
   therefore use N moves (or bands) in the middle of the chain, not only at its end.
4. **Parity in the Y family.** The tip of Y(p,q) is the last insert of some T2-only chain iff p and q are both odd,
   for every Y(p,q) with q ≤ p ≤ 6, and for p = 7, q ≤ 5 (n ≤ 18; the table is in §4). **Observation.** No
   explanation yet.
5. **Big cases: the two searches are complementary, and neither reaches 100.** A line from which a prescribed leaf
   peels alone was found for 20 of 20 random trees and 20 of 20 spiders at 30 dots by chain search with x forced
   to be the last T2 insert, where direct annealing on the line finds 10 of 12 and 2 of 12; on Y-trees it is the
   other way round (annealing 12 of 12 at 30 and 6 of 6 at 50; chain search 3 of 20 at 30, the rest capped). At 50
   dots random trees and spiders defeat both (annealing 0 of 6 each; chain search 0 of 6 and 2 of 6). No run
   contradicts any statement here; the misses are search limits (§5). The line form did not reach larger sizes
   than the chain form.

Nothing here is refereed. Every number comes from a command in §7, all in this folder.

---

## 1. Line form (step 1a)

`t2vert M` enumerates every graceful line on M dots (longest bracket first, union-find, one of each mirror pair) and
records, for every sorted gap, the rooted canonical string of the tree at the vertex that takes the T2 leaf. The
rooted string names both the tree and the vertex orbit. By T2 (and T1), x peels alone from a line of T iff
T − x has a line with a T2 slot at the parent of x, so "every leaf of every tree on M+1 dots peels alone" is "every
rooted tree on M dots appears". `check_keys.py M` regenerates all trees (networkx) and checks every (tree, vertex)
against the file.

Expected before the run: a handful of (tree, leaf) pairs with no single peel by 16, needing a T4 or N partner (the
chain form needs N from 13 on). Result: none.

| M (dots of T0) | graceful lines (one per mirror pair) | rooted trees with a T2 slot / all rooted trees | so every leaf peels alone for n = |
|---|---|---|---|
| 10 | 11,788 | 719 / 719 | 11 |
| 11 | 77,816 | 1,842 / 1,842 | 12 |
| 12 | 556,016 | 4,766 / 4,766 | 13 |
| 13 | 4,366,814 | 12,486 / 12,486 | 14 |
| 14 | 36,773,666 | 32,973 / 32,973 | 15 |
| 15 | 335,394,762 | 87,811 / 87,811 | 16 |

The line counts are half the "tree placements" column of README §4 (8,733,628 and 73,547,332 at 13 and 14). The
rooted-tree counts are OEIS A000081. An independent per-tree search (`linepeel`, randomised depth-first over the
labellings of each tree, full enumeration if a leaf is unresolved) agrees for all trees on n ≤ 13. Since no
(tree, leaf) pair fails, the partner question of step 1a is empty: no T4 pair and no N pair is ever needed.

## 2. Chain form against line form (step 1b, step 3)

`src/pairrule/pairmine 16` (rerun here, unchanged) gives per tree whether every leaf is the last T2 insert of some
reachable line ("lastT2") and whether it is the last leaf of some T2 or N move ("lastany"):

| n | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|
| every leaf last by T2 or N | 551/551 | 1,301/1,301 | 3,159/3,159 | 7,741/7,741 | 19,320/19,320 |
| every leaf last by T2 | 551/551 | 1,300/1,301 | 3,158/3,159 | 7,740/7,741 | 19,319/19,320 |
| the failing tree | | Y(5,2) | Y(6,2) | Y(7,2) | Y(8,2) |

(pairrule's write-up quotes 1,300 of 1,301 at 13 and 19,319 of 19,320 at 16; the 14 and 15 columns and the
identification of the four trees are new here.) In pairmine's canonical form the failing tree is
`(((()()…())(()()))(()))`: a vertex with a k-leaf star and a 2-leaf star below it, and a path of length 2 on the
other side, i.e. Y(k,2) rooted at A's and B's common neighbour. Only the leg tip fails; in each of these trees only
28 to 31 lines (up to isomorphism) are reachable at all.

`chainlast "EDGES"` lists, for every leaf, the graceful lines from which it peels alone, how many of them are
reachable after the peel, and, if none, the N partners that make it the last leaf of an N move:

| tree | graceful lines (labelled, up to mirror) | reachable | tip peels alone from | of them reachable after the peel | N partners of the tip |
|---|---|---|---|---|---|
| Y(5,2), 13 dots | 46,320 | 6,960 | 2,880 | 0 | all 7 leaves of A and B (distance 5) |
| Y(6,2), 14 dots | 303,840 | 40,320 | 23,040 | 0 | all 8 |
| Y(7,2), 15 dots | 2,832,480 | 312,480 | 131,040 | 0 | all 9 |

So (a) and (b) differ only through reachability: the tip of Y(k,2) has plenty of lines; none of them can be reached
by T2 and N moves, and N as the last move is what puts it back in. Step 3's questions have clean answers on this
family: the partner is never a sibling or a near vertex; it is always at maximum distance from x, and **every**
farthest leaf works ("x plus a farthest leaf" never fails here; there are no other cases to 16).

**Choice rules for the leaf x itself (step 2, "which leaf to remove").** In line form every leaf works (§1), so every
rule survives to 16. In chain form with N allowed as the last move every leaf works to 16 (`pairrule` 12a). In chain
form with a T2 insert as the last move the only failures to 16 are the leg tips of Y(5,2)..Y(8,2) (checked leaf by
leaf with `chainlast` at 13, 14, 15 and with `lastsearch` for the star leaves of Y(8,2)). The tip hangs on a vertex of
degree 2 at an end of a longest path, so:

| rule for x (chain form, last move a T2 insert of x) | result |
|---|---|
| every leaf | **Fails** n = 13, Y(5,2), x = tip |
| every leaf whose neighbour has degree 2 | **Fails** n = 13, same |
| every leaf at an end of a longest path | **Fails** n = 13, same |
| every leaf whose neighbour has degree ≥ 3 | **Observation** n ≤ 16 |
| every leaf on a vertex of maximum degree | **Observation** n ≤ 16 |

The strongest surviving choice rule is "every leaf whose neighbour has degree ≥ 3" (such a leaf exists in every tree
that is not a path). It survives only because Y(k,2) is the sole obstruction to 16; nothing explains why.

## 3. The explicit last move for Y(k,2), every k

Final line on n = k + 8 dots, any s with 3 ≤ s ≤ n − 5:

    c 0,  u 1,  w n−3,  A n−2,  B n−1,  B's leaves 2 and s+1,  x on s,  A's leaves on {3, …, n−4} ∖ {s, s+1}.

*Graceful (argument written, not refereed).* Lengths: c–u 1, u–w n−4, w–x n−3−s, c–A n−2, c–B n−1, B–2 n−3,
B–(s+1) n−2−s, and A–t = n−2−t for t ∈ {3..n−4} ∖ {s, s+1}, which is {2..n−5} ∖ {n−2−s, n−3−s}. Together:
1..n−1 once each.

*The last move is N with x first (argument written, not refereed).* Remove x and the B-leaf on s+1: the line
before the move has m = n−2 dots, c 0, u 1, B's first leaf 2, A's leaves 3..m−4, w m−3, A m−2, B m−1, and it is
graceful (lengths: c–u 1, A–t = m−2−t gives 2..m−5, u–w m−4, B–2 m−3, c–A m−2, c–B m−1). The gap in front of slot
s is crossed by c–B, c–A, B–2, u–w and the A-brackets A–t with t < s, lengths m−1, m−2, m−3, m−4 and m−5..m−1−s:
the k = s+1 longest, a sorted gap. Hanging x there on w (slot m−3, distance m−2−s = D, one short of the T2
distance D+1) is the first half of N; the B-leaf then goes in at slot s+1 at distance n−2−s = D+2 from B, the second
half. `ychain.py` checks all of this with the exact rules (graceful before and after, the sorted shadow, the
distances D and D+2) and rebuilds the line before the move from one edge by T2 inserts alone: start c–B, add A, u,
B's first leaf, w, then A's leaves one at a time. Checked for every s and every k ≤ 24 (n ≤ 32); the T2 part is only
checked, not argued.

So Y(k,2) has a chain whose last move adds x for every k, while by `pairmine` no chain ends with a T2 insert of x
for k = 5..8 (**Observation**, k ≤ 8; beyond 16 dots only the N side is checked).

## 4. The honest induction (step 2)

An induction on n would remove x (or x and a partner y) from T, use a hypothesis P on the smaller tree, and need P
to (i) give a slot that accepts x and (ii) hold again for T. With P = "some graceful line has a slot at v", (i) is
item 1 and holds, but (ii) needs control of a *second* slot in the same line, and then a third, and so on.
`seqpeel` and `depth` measure how far that regress goes over **all** graceful lines (not only reachable ones).

Tournament, one sentence each, killed by the first counterexample. "(T; a1, a2, …)": a line of T from which a1 peels
alone, then a2 from the result, and so on (read forwards: a line of the smaller tree that takes T2 inserts of …,
a2, a1 in that order).

| # | candidate | expected | result | smallest counterexample |
|---|---|---|---|---|
| P1 | every (T, v): some line has a T2 slot at v (vertex-universal, one level) | holds | **Observation** n ≤ 16 (§1) | — |
| P1' | every (T, v): T + leaf on v arises by one T2 or one N from a line of T or of T − leaf | holds | **Observation** n ≤ 16 (implied by P1: T2 alone suffices) | — |
| P2 | every T, every leaf a1, every leaf a2 of T − a1: (T; a1, a2) | fails early | **Fails** n = 8 (114 of 115) | 0-1 1-2 1-3 0-4 4-5 0-6 6-7, a1 = 5, a2 = 4 |
| P2a | as P2 with a2 a leaf of T (not the parent of a1) | — | **Fails** n = 11 (the only P2 miss up to 12 with a2 ≠ parent) | 0-1 1-2 1-3 1-4 1-5 0-6 6-7 6-8 0-9 9-10, a1 = 7, a2 = 10 |
| E2 | every (T, a1): (T; a1, a2) for some a2 | holds | **Observation** n ≤ 14 | — |
| E3 | every (T, a1): some a2, a3 | — | **Observation** n ≤ 14 (every run, a1 included, is ≥ 3 to 14) | — |
| E4 | every (T, a1): three further single peels | — | **Fails** n = 10 | Y(2,2), a1 = tip |
| E5 | four further single peels | — | **Fails** n = 9 | Y(2,1), a1 = tip |
| E∞ | x is the last insert of a T2-only chain | fails ~12 | **Fails** n = 9 | Y(2,1) |
| R1 | every a2 whose neighbour has degree 2 (in T − a1) works | — | **Fails** n = 9 | |
| R2 | every a2 at an end of a longest path of T − a1 works | — | **Fails** n = 9 | |
| R3 | every a2 on a vertex of maximum degree of T − a1 works | — | **Fails** n = 8 | as P2 |
| R4 | every a2 farthest from a1 works | — | **Fails** n = 11 | as P2a |
| R5 | every a2 not a sibling of a1 works | — | **Fails** n = 8 | as P2 |
| R1∃ | some a2 whose neighbour has degree 2 works (where one exists) | — | **Fails** n = 11 | |
| R2∃ | some a2 at an end of a longest path of T − a1 works | — | **Observation** n ≤ 13 | — |
| R3∃ | some a2 on a vertex of maximum degree works (where one exists) | — | **Observation** n ≤ 13 | — |
| R4∃ | some a2 farthest from a1 works | — | **Observation** n ≤ 13 | — |

Longest run of single peels after a prescribed first leaf (`depth M`), minimum over all (tree, leaf) on M dots,
with the number of (tree, leaf) orbits that reach the full M − 2:

| M | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|
| min run (counting a1) | 6 (full) | 4 | 3 | 4 | 5 | 5 | 4 |
| attained by (tip x) | — | Y(2,1) | Y(2,2) | Y(3,2) | Y(4,2) | 0-1 1-2 0-6 2-3 3-4 4-5 6-7 7-8 7-11 8-9 8-10 11-12, x = 12 (and one more) | Y(4,4) |
| (T, leaf) orbits with full run | 48/48 | 114/115 | 282/286 | 707/719 | 1,804/1,842 | 4,632/4,766 | 12,072/12,486 |

The histogram is bimodal: a run either reaches M − 2 (two dots left) or stops with at least five dots left; no run
stops with three or four dots left, because every graceful line on 3 or 4 dots peels down to an edge.

The Y family in detail (`ytab`; lines up to mirror and to permutations of each star's leaves; "run" = the longest
run of single peels starting with the tip, n − 2 = a T2-only chain ending with the tip):

| (p,q) | n | lines | tip peels alone | from an end slot | run |
|---|---|---|---|---|---|
| (1,1) | 8 | 46 | 18 | 2 | 6 of 6 |
| (2,1) | 9 | 62 | 7 | 0 | 4 of 7 |
| (2,2) | 10 | 90 | 18 | 4 | 3 of 8 |
| (3,1) | 10 | 81 | 11 | 1 | 8 of 8 |
| (3,2) | 11 | 114 | 8 | 0 | 4 of 9 |
| (3,3) | 12 | 182 | 34 | 4 | 10 of 10 |
| (4,1) | 11 | 103 | 8 | 0 | 6 of 9 |
| (4,2) | 12 | 144 | 16 | 2 | 5 of 10 |
| (4,3) | 13 | 206 | 13 | 1 | 8 of 11 |
| (4,4) | 14 | 236 | 26 | 4 | 4 of 12 |
| (5,1) | 12 | 123 | 13 | 1 | 10 of 10 |
| (5,2) | 13 | 193 | 12 | 0 | 6 of 11 |
| (5,3) | 14 | 289 | 30 | 1 | 12 of 12 |
| (5,4) | 15 | 341 | 19 | 0 | 10 of 13 |
| (5,5) | 16 | 464 | 62 | 4 | 14 of 14 |
| (6,1) | 13 | 155 | 12 | 1 | 8 of 11 |
| (6,2) | 14 | 211 | 16 | 2 | 7 of 12 |
| (6,3) | 15 | 341 | 22 | 0 | 10 of 13 |
| (6,4) | 16 | 393 | 21 | 4 | 6 of 14 |
| (6,5) | 17 | 542 | 26 | 0 | 12 of 15 |
| (6,6) | 18 | 614 | 52 | 4 | 8 of 16 |
| (7,1) | 14 | 176 | 15 | 0 | 12 of 12 |
| (7,2) | 15 | 281 | 13 | 0 | 8 of 13 |
| (7,3) | 16 | 449 | 40 | 3 | 14 of 14 |
| (7,4) | 17 | 554 | 28 | 0 | 12 of 15 |
| (7,5) | 18 | 720 | 69 | 1 | 16 of 16 |

The run is full exactly when p and q are both odd. Equal even stars are the worst: (2,2), (4,4), (6,6) stop after
3, 4, 8 peels. The tip peels alone in every case (the leaf-removability statement on this family to 18 dots), and
"from an end slot" (w on an end slot of a line of Y − x) is often impossible, so the general sorted gap is needed.

**Reading.** The regress of single inserts dies at depth 4 (E4 at 10 dots), and it dies on the same family Y that
the chain form needs N for. A two-level hypothesis with free choice of the second leaf (E2, R2∃–R4∃) survives, but
it is only useful if the next level does too, and three levels down (E4) it does not. So the last-leaf statement
cannot be made an induction step with single inserts and any hypothesis of the form "some graceful line has these
slots"; N moves must occur inside the chain. That is consistent with what is known: T2 + N chains with x last
(T2 or N) exist for every tree to 16 (`pairrule` 12a), and T2-only chains do not exist for every tree from 12 on.

## 5. Big cases (step 4)

`bigcases.py` anneals (`../leafpeelsa.cpp`) for a line of T from which a prescribed leaf x peels alone, re-checking
every line found; `chainbig.py` runs `lastsearch` (`src/pairrule/bigsearch.cpp` with x forced to be added by the last
move; LAST=T: last move a T2 insert of x, which also gives a line from which x peels alone; LAST=A: T2 or N). The leaf
is adversarial: random trees, the leaf farthest from the centre; spiders (3–6 legs), the tip of the longest leg;
Y(p,q), the leg tip.

Expected before the run: annealing as in FINDINGS row 24 (60 of 60 random trees at 30); chain search about as
pairrule's plain search (20 of 20 at 30).

| run | random | spider | Y(p,q) |
|---|---|---|---|
| 30 dots, annealing, 12 trees (seed 7, 10^7 steps × 6 restarts) | 10 / 12 | 2 / 12 | 12 / 12 |
| 30 dots, chain, last move adds x (LAST=A), 20 trees (seed 5, cap 2·10^6 nodes, 2 start edges) | 20 / 20 | 20 / 20 | 3 / 20 (17 capped) |
| 30 dots, chain, last move a T2 insert of x (LAST=T), same 20 trees | 20 / 20 | 20 / 20 | 2 / 20 (18 capped) |
| 50 dots, annealing, 6 trees (seed 11, 3·10^7 steps × 4 restarts) | 0 / 6 | 0 / 6 | 6 / 6 |
| 50 dots, chain, LAST=T, 6 trees (seed 13, cap 2·10^6, 1 start edge) | 0 / 6 (6 capped) | 2 / 6 (2 capped, 2 exhausted from the one start edge tried) | — |

A LAST=T chain ends with a T2 insert of x, so its final line is a graceful line from which x peels alone: chain search
is a line search here, and on random trees and spiders a better one than the annealer. On Y-trees chain search with
x last is hard (it needs N; §2, §3), while the annealer finds the lines at once. The two spiders at 50 exhausted from
one start edge are not counterexamples (pairrule row 11: the start edge matters); they were not rerun from every edge.
Nothing was tried at 100 dots: both methods already fail on random trees at 50.

### Hard spiders suggested by the main session

Instances on which the main session's earlier candidates died, prescribed leaf x as stated; "chain" = `lastsearch`
with x the last T2 insert (its final line is a line from which x peels alone), cap 3·10^6, 3 start edges;
"anneal" = `leafpeelsa` 3·10^7 × 6. Built by `hardsp.py`.

| spider (leg lengths) | dots | x = tip of | anneal | chain, LAST=T |
|---|---|---|---|---|
| S(14,6,1) | 22 | leg 1 | found | found (0 N moves) |
| S(14,6,1) | 22 | leg 6 | found | found (5 N) |
| S(14,6,1) | 22 | leg 14 | — | found (5 N) |
| S(17,7,1) | 26 | leg 1 | none | found (0 N) |
| S(17,7,1) | 26 | leg 7 | none | found (0 N) |
| S(20,8,1) | 30 | leg 1 / leg 8 | — | found / found |
| S(24,10,1) | 36 | leg 1 | — | found (8 N) |
| ten legs of 2 | 21 | a tip | found | found (7 N) |
| eleven legs of 2 | 23 | a tip | found | capped (also LAST=A capped) |
| twelve legs of 2 | 25 | a tip | — | found (4 N) |

Every instance has a line from which the prescribed leaf peels alone. The parent's question whether leg-by-leg spider
placements are all-sorted or one-band was not tested here (no definition of those placements in this folder).

## 6. What survives and what a proof would need (step 5)

**Cleanest surviving statement.** *(Leaf-removability, Pegg; Observation n ≤ 16 here, n ≤ 22 on MathWorld.)* For
every tree T and every leaf x, some graceful line of T lets x peel alone; equivalently every rooted tree (T0, v) has
a graceful line with a sorted gap at distance n − k from v.

**Why it does not give an induction, exactly.** It implies "every tree on n + 1 dots is graceful" from the trees on n
dots, but the implication needed is *P(all trees on n dots) ⇒ P(every tree on n + 1 dots)*, and the only handle on
a line of T = T0 + x is the line of T0 it came from. To put a slot at a prescribed vertex v of T, that line of T0
must have two slots (one for x, one surviving at v): this is P2, false at 8; with the second leaf chosen freely it is
E2 (alive to 14), whose proof needs E3 (alive to 14), whose proof needs E4: **false at 10** (Y(2,2)). The missing
implication is therefore not a lemma about one insert; it is that some *move other than a single insert* restores the
slots. The data say which: the N move, and on Y(k,2) it is the last move itself.

**What a proof would need.**

* A family F(T) of lines of T, defined by moves (T2 and N at least), with two properties: (i) for every vertex v,
  F(T) has a T2 slot at v or an N slot pairing v with a far vertex; (ii) a move into F(T) keeps (i) for the bigger
  tree. The reachable family satisfies the conclusion of (i) to 16 (`pairrule` 12a) but nothing here tests (ii) for
  it; pairrule's two-step test (T2 only) fails at 7 for every leaf and at 12 with the leaf chosen.
* The family Y is where any such argument will be tested: Y(2,2) kills single-insert regress at depth 4, Y(k,2)
  kills "T2 last", and the parity of p, q decides whether T2 alone suffices. Explaining Y(p,q) completely (why odd
  stars allow a T2-only chain ending at the tip, why the farthest leaves are always N partners) is the concrete next
  step; it is small enough to do by hand.

## 7. Commands

```sh
cd src/lastleaf     # needs networkx for ../gentrees.py
g++ -O2 -pthread -o t2vert t2vert.cpp && ./t2vert 14 && python3 check_keys.py 14    # §1; ./t2vert 15: 14 min, 4 threads
g++ -O2 -o linepeel linepeel.cpp && python3 ../gentrees.py 13 | VERB=1 ./linepeel 13 # §1 cross-check (2 min)
g++ -O2 -pthread -o seqpeel seqpeel.cpp && python3 ../gentrees.py 13 | VERB=1 ./seqpeel 13 2   # §4 P2, rules
python3 ../gentrees.py 11 | ./seqpeel 11 4                                            # §4 E2..E4 to 11
g++ -O2 -pthread -o depth depth.cpp && python3 ../gentrees.py 14 | ./depth 14 2       # §4 run table (45 s)
g++ -O2 -o chainlast chainlast.cpp && ./chainlast "$(python3 fam.py 5)"                # §2 (fam.py K = Y(K,2))
PRINTX=3 ./chainlast "$(python3 yedges.py 5 2)"                                       # §3 the reachable N-last lines
python3 ychain.py 24                                                                   # §3 explicit family, k <= 24
g++ -O2 -o ytab ytab.cpp && ./ytab 7                                                   # §4 item 4 (Y table; memory grows fast)
g++ -O2 -o leafpeelsa ../leafpeelsa.cpp && python3 bigcases.py random 30 12 7 10000000 6 2   # §5 (also spider, Y)
g++ -O2 -o lastsearch lastsearch.cpp && python3 chainbig.py random 30 20 5 2000000 2 A      # §5 (also spider, Y; LAST T)
X=3 LAST=T ./lastsearch - 20000000 -1 < <(python3 yedges.py 6 2)
FMT=chain python3 hardsp.py 17 7 1 -- 2 > c.txt; X=25 LAST=T ./lastsearch - 3000000 3 < c.txt   # hard spiders                      # exhaustive: no T2-last chain
# pairmine, from src/pairrule: ./pairmine 16  (pertree_N.txt: lastT2 / lastany flags), 7 min, 2 GB
```
