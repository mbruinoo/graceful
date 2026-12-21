# Referee end_B: three statements of `src/whyend/WRITEUP.md` §2

**Result.** The fixed-end lemma is sound in all four classes, and its own argument gives more: *every buildable line can
be built from the edge joining its two end dots, with both of those dots on the ends throughout*. "Ends are joined" is sound.
"M-chains are heavy walks" is right for classes T, N and B at each change of ends, false as written in class A (smallest
case 4 dots; repaired below), and its closing sentence is false in every class (6 dots in N, B, A; 8 dots in T).

| item | verdict |
|---|---|
| (a) Ends are joined; every change of ends is an end insert | **NO GAP FOUND** (one case left unsaid, supplied) |
| (b) Fixed-end lemma, X = T, N, B, A | **NO GAP FOUND** (class-by-class check supplied); stronger form below |
| (c1) An end is covered only by a child of the opposite end; the covered dot did not have the largest demand | T, N, B: **NO GAP FOUND**. A: **FALSE** as written, smallest 4 dots; **GAP REPAIRED** by splitting |
| (c2) "So the heavy role passes only from a dot to its own child" | **FALSE**, smallest 6 dots (N, B, A), 8 (T); **GAP REPAIRED** by a weaker sentence |

The statements are in [the write-up](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/whyend/WRITEUP.md).
My code is in [`work_endB/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_endB)
and shares nothing with `src/whyend`. I did not read the other referee's report on these items.

## 0. Definitions, read from the code

From `genForward`, `classify` and `classOK` in
[`eg.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/endgame/eg.cpp) and `moves` in
[`lines.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/whyend/lines.cpp).
A chain starts at a 2-dot line; every line in it is graceful. Moves out of a line K on m dots:

* **T**: one leaf at gap g, with the brackets over g exactly the k longest and the parent at distance m − k.
* **N**: T, plus a pair: c1 at a sorted gap of count k, at distance D = m − 1 − k; then c2 at a gap whose shadow is all
  brackets of length at least D + 2, exactly one D-bracket and nothing else, at distance D + 2, on an old dot.
* **B**: T, plus a pair which in some order has a halfway line with lengths 1..m except one doubled and one missing.
* **A**: T, plus every pair of leaves on old dots that gives a graceful line.

**The two programs differ on A.** `eg.cpp` (hence `wy`, which tests rule M) keeps pairs that are just two graceful single
inserts; `lines.cpp` drops them. The buildable lines are the same, but the chains are not, and (c) is about chains. For a pair
that splits into two graceful singles both halfway lines are graceful, or only one is; if the pair makes a new end both are
(see (a)), so such a pair is never a B or N move.

## 1. (a) Ends are joined

*Restated.* On a graceful line of m ≥ 2 dots the bracket of length m − 1 joins slots 0 and m − 1. If a legal move puts a new
dot c on an end, c hangs on the dot u at the other end. If the move is a pair {c, w}, it can be replaced by two legal single
inserts.

*Check.*

1. Length m − 1 fits only on slots 0 and m − 1. A new dot is a leaf, so this bracket is its only one. Fine.
2. **Unsaid:** a pair cannot fill both ends. The long bracket would join two new dots, but both hang on old ones. So u is
   old, and it was already on that end of K.
3. *Without w:* K + c has the lengths of K plus the new longest one, m. Graceful.
4. *Without c:* c's bracket is the longest, and no bracket passes over an end slot, so the others keep lengths 1..m.
   Graceful.
5. By T2 (an insert between two graceful lines is a sorted-gap insert) both orders are T moves, so legal in every class.

**NO GAP FOUND.** The write-up states only step 3; step 4 is the one needed in §3 below.

## 2. (b) Fixed-end lemma

*Restated.* Let X be T, N, B or A, and let L have a chain in X, with v on an end. Then L has a chain in X whose start edge
contains v and in which v is on that same end on every line.

**The induction.** It is on the number of dots of L, for all trees and all end dots at once.

* *Well founded.* L′ is a line of the given chain without v, so it is smaller, and it has a chain (the part before it).
* *"The last time v became an end"* is simply when v was placed: moves never uncover a dot, and v is on an end of L, so v was
  never covered. If v is on the start edge there is nothing to do.
* *v arrives inside a pair {v, w}.* By (a), split it as v first, then w. Then L′ is the line before the pair, and the single
  insert of w leads from L′ + v to the old line. No halfway line of a class is used.
* *u not on the start edge of the old chain.* Harmless. The hypothesis is applied to (L′, u) and returns a different chain,
  one that does start at an edge with u. The old chain before L′ is thrown away.
* *Start.* The write-up skips one step. The new chain is v–u, then the old start edge u–x with v outside, then the rest. The
  first move puts x between u and v on u: shadow {1}, k = 1, m − k = 1, a T insert.

**Lifting a move.** Put u on slot 0 of K (m dots). In K + v, v is on slot m with a bracket of length m to slot 0. Since u keeps
its end, every insert is at a gap g with 1 ≤ g ≤ m, so v's bracket passes over **every** gap used and remains the longest.
Distances between other dots do not change.

| class | condition on K | condition on K + v |
|---|---|---|
| T | shadow = k longest, distance m − k | shadow = k + 1 longest, distance (m + 1) − (k + 1): the same distance |
| N, first leaf | count k, D = m − 1 − k | count k + 1, D = m − (k + 1): the same D |
| N, repair | shadow = all lengths ≥ D + 2, one D-bracket, no other; distance D + 2 | v's bracket now has length m + 1 ≥ D + 2 (as D ≤ m − 1) and is in the shadow, as required; the rest is unchanged |
| B | halfway line: lengths 1..m, one doubled, one missing | same band, plus length m + 1: lengths 1..m + 1, same doubled and missing |
| A | K′ graceful, both leaves on old dots | K′ + v graceful, both leaves on old dots; by T4 (exact) its block condition then holds, so it need not be tracked |

So the changes in m and in "the k longest" cancel, because the new bracket is over every gap. **NO GAP FOUND.**

**Stronger form (this report).** *If L has a chain in X, it has one that starts at the edge joining the two end dots of L and
keeps both of them on the ends on every line.*

*Argument.* Let v be the end dot of L placed later and u the other one. (If both are on the start edge, neither is ever
covered; done. By (a) they are not placed in the same pair.) When v is placed, u is already on its end (it is an end of L,
so it was never covered), and v hangs on that opposite end. The new chain of the lemma builds L′ with u fixed and v outside, so
both are ends from the edge u–v up to L′ + v. After that the old chain covers neither. ∎

So a build can be drawn as filling the inside of one bracket that only stretches: every insert is at an inner gap. Only its
author, me, has checked this argument. It does **not** carry rule M along: the new chain has other lines.

## 3. (c) M-chains are heavy walks

*Restated.* In a chain where every line but the full one has an end dot of largest demand: when a move covers the end x, the
new end c hangs on the other end u, and just before the move x did not have the largest demand.

"Never" has to mean "at that moment". Read as "at no earlier time" it is false at 4 dots, in every class: on the path 2-1-0-3
take the chain `3 0`, `1 3 0`, `1 3 0 2`. Dot 0 has the largest demand on the first line and is covered by the last move.

**Single inserts (all end changes in T, N, B).** The argument is right. After the move the ends have demands dem(u) − |c| and
|c| − 1, both below dem(u). M on the new line bounds dem(x) by one of them, so dem(x) < dem(u). If the new line is the full
tree M is not asked there, but then dem(x) = 0 and dem(u) = 1. In N and B a pair never makes a new end (§0).

**FALSE in class A as the search tool defines it.** A pair can hang c on u and w on x at once. Then x is relieved by |w| in the
same move, and M on the new line says nothing about x before it.

* *Smallest, a tie:* path 2-1-0-3, line `0 1` → `2 0 3 1`. The covered dot 0 had demand 1, equal to the largest.
* *Smallest, strict:* 7 dots, tree 1-0 1-2 0-4 0-6 2-3 4-5, line `0 1` → `2 0 4 1`. The covered dot 0 had demand 3, dot 1 only
  2. The heavy role goes from 0 to 2, which are not even joined.

Both moves lie on complete M-chains.

**Repair.** *Every M-chain in A can be rewritten, by splitting each pair {c, w} that makes a new end into w first, then c, and
is still an M-chain. In the rewritten chain the statement holds.*

*Argument.* Let b be the largest demand after the pair, so by M b ≤ max(dem(u) − |c|, |c| − 1) (less if w is on u too). Let e
be the demand of u on K + w; then e ≥ |c| and b < e. Every other dot of K + w, w and x included, has the same demand there as
after the pair, so at most b < e. So u alone has the largest demand on K + w, and u is an end: M holds, and x is smaller. If
the pair completes the tree, K + w misses only c and u has demand 1, the others 0. Both inserts are legal by (a). ∎

The order matters: c first can break M.

**The closing sentence is FALSE.** Between two changes of ends the heavy role can move from one end to the other because a
branch of the first was placed *inside*. The two ends are joined, but the role may go back from child to parent.

* *Smallest (N, B, A), 6 dots:* tree 1-0 1-2 1-3 0-4 0-5. Chain: `0 5`, then 1 outside on 0, then a near-miss:
  `1 5 0` → `1 2 5 3 0`. Demands before: dot 1 has 2, dot 0 has 1. After: 0 and 1. Dot 1 is the child of 0.
* *Smallest with single inserts (T), 8 dots:* tree 1-0 1-2 1-3 1-4 0-5 0-7 5-6, line `0 4 7 3 1` → `0 4 7 5 3 1`.

*What is true* (T, N, B, and A after splitting): **at a change of ends the heavy dot is u before and u or its new child c
after; between changes the role can only pass between the two ends, which are joined. So it walks along edges of T, in either
direction.** The parts of the write-up that use the hand-over from u to c only at a new end (condition `clean`, §4) are not
affected.

## 4. Computer checks

| check | bound | result |
|---|---|---|
| Free = fixed, classes T, N, B, A, by peeling **backwards** from every graceful line (so every tree, every line, both ends) | all trees on n ≤ 13 (8,733,628 lines at 13) | 0 differences |
| Free = both ends fixed (stronger form) | all trees on n ≤ 13 | 0 differences |
| The same as the first row, forwards, labelled, each tree with all lines of its subtrees | all trees on 4 to 7 dots | 0 differences |
| Lifted move has the same class bits | every move keeping slot 0, onto lines on n ≤ 12 dots | 0 failures |
| (a): new end hangs on the other end; both orders of a pair with a new end graceful; no such pair in N or B | n ≤ 13 | 0 violations |
| Direct near-miss description = flag test of `eg.cpp` | every pair, n ≤ 13 | 0 mismatches |
| Buildable lines against `src/whyend/lines.cpp` (up to mirror) | n ≤ 12, four classes | mine are exactly twice as many |
| (c1) at covers, lines on complete M-chains | all trees on n ≤ 8 | T, N, B, and A without splittable pairs: 0 violations; A: ties from 4, strict from 7 |
| Repair of (c1): K + w satisfies M and the covered dot is smaller | every such pair from M-reachable lines, n ≤ 8 (170,014 at 8) | 0 failures; c first breaks M 6,672 times at 8 |

At 12 dots the buildable lines, both mirror images counted, are T 21,580, N 131,094, B 390,166, A 452,586 of 1,112,032.

```sh
cd tools/meet/referee/work_endB          # needs networkx for the .py files
g++ -O2 -o /tmp/fe fixedend.cpp && /tmp/fe 12        # 12 s; "/tmp/fe 13 10" about 80 s, lift check to 10
python3 forward.py 7; python3 split.py 8; python3 heavywalk.py 8     # heavywalk 8: 35 s
```

## 5. What to change in the write-up

1. (a): add that a pair cannot fill both ends, and that either new dot may be taken out.
2. (b): add the first step (x between u and v) and "v's bracket is over every gap used, so k and m both rise by one". The
   stronger form could replace the lemma after a second reading.
3. (c): say "at that moment", ask in class A that pairs making a new end be split inner dot first, and replace the last
   sentence by the one in §3.
