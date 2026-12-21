# Referee report end_A: whyend §2, three facts for all sizes (21 Dec 2026)

**Result.** The fixed-end lemma holds in all four classes: a line with v on an end dot can be built with v on that end
from the first edge on. The hinge is that hanging v outside adds one bracket longer than every other, and no class
condition can see it. "Ends are joined" also holds. The third item, about M-chains, is **false as written** in class A,
smallest on the 4-dot path, and its last sentence is false in N, B and A from 6 dots. Both parts have a short repair, given below.

| item in [whyend §2](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/whyend/WRITEUP.md) | verdict |
|---|---|
| (a) Ends are joined; every change of ends is an end insert | NO GAP FOUND, read as "can be taken to be" (class A allows the pair as one move) |
| (b) Fixed-end lemma, classes T, N, B, A | NO GAP FOUND; steps 1 and 3 are terse and are written out below |
| (c1) M-chains: a covered end was covered by a child of the opposite end, and never had the largest demand | True in T, N, B. In A as the search tool has it: **FALSE**, smallest at n = 4. GAP REPAIRED by splitting the pair |
| (c2) "So the heavy role passes only from a dot to its own child" | True at a change of ends. As a sentence about the whole chain: **FALSE**, smallest at n = 6 (N, B, A). GAP REPAIRED by rewording |

My code is in [`work_endA/`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_endA/)
and shares nothing with `src/whyend`. I did not read any other report on these items.

## 1. The classes, read from the code

From `classify`, `classOK` and `genForward` in
[`eg.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/endgame/eg.cpp), which `wy.cpp`
includes, and from `moves` in
[`lines.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/whyend/lines.cpp).

A move takes a graceful line to a graceful line by adding one leaf, or two leaves both hung on **old** dots. By T2,
"one leaf, graceful before and after" is the same as a sorted-gap insert. For a pair, add the leaves one at a time, in
either order; the line in between is the *halfway line*. If the final line has M dots, the halfway line has M − 1.

* **T**: single inserts only.
* **N**: also pairs where, in some order, the halfway line has lengths 1..M−2 except that D is doubled and D + 1 is
  missing, the first leaf has length D there, and the second has length D + 2 in the final line.
* **B**: also pairs where, in some order, the halfway line has 1..M−2 with one length doubled and one missing.
* **A**: also any pair at all.

The two programs differ on one point. `lines.cpp` drops pairs with a graceful halfway line, since these are two single
inserts. `eg.cpp` in class A keeps them as one move. The sets of buildable lines agree, but the *chains* do not, and
that is what breaks (c1).

## 2. (a) Ends are joined

*Restated.* On a graceful line of m ≥ 2 dots a bracket joins slots 0 and m − 1. If a move of class X puts a new dot c on
an end, then c hangs on the dot u at the other end, u was already on that end, and the move can be replaced by single
inserts, one of which puts c outside, on u.

* Length m − 1 occurs and only fits on slots 0 and m − 1. Fine.
* c is a leaf on an old dot, so its one bracket is the one joining the ends. So u is old. Nothing lies beyond u, so u was
  an end before. In particular the two leaves of a pair are never both ends.
* In a pair (c, y), remove y. What is left is the old line with c outside it on u: old lengths 1..m−1 unchanged, plus m.
  It is graceful, so c and then y are two single inserts. Removing c first also works, because only the longest bracket goes.

**NO GAP FOUND.** Literally, a class A chain may contain such a pair as one move, so "is" should read "can be taken to
be". In N and B this never arises: both halfway lines are graceful, so neither has a band.

## 3. (b) Fixed-end lemma

*Restated.* If L has v on its left end and has a chain in X from some edge, then L has a chain in X starting at an edge
v–u in which v is on the left end of every line.

**Step 1.** Dots are never removed, so a covered dot never becomes an end again. So either v is on the start edge and is
never covered, or v became an end exactly once, in the move that placed it. "The last time" is therefore the only
time. If that move was a pair (v, y), split it by (a), v first. Every class contains the single inserts, so this is
allowed. Now v is added alone, outside a line L′ with u on its right end.

**Step 2.** L′ has fewer dots than L and at least 2, and the statement is used for the pair (L′, u). It does not matter
whether u was on the start edge; the smaller case takes care of it. The induction is on the number of dots, for all v
and both ends at once, and is well founded.

**Step 3.** Let K → K′ be a move in the chain of L′ that keeps u on the right end. Write v+K for K with v hung on u
outside on the left. If K has m dots, v+K has the old lengths 1..m−1 and a new one m. Both K and v+K pass through the
same steps, one slot to the right:

| class | what must hold | why it survives |
|---|---|---|
| T | the shadow is the k longest brackets and the parent is at distance m − k | nothing goes in beyond u, so v–u is over the gap; k and m both go up by one, and the distance m − k is unchanged |
| N | D doubled, D + 1 missing, first leaf D, second leaf D + 2 | no old bracket changes length. The halfway line gains one bracket, longer than all its others, so D, D + 1 and D + 2 are unchanged. Read by gaps: one short is m − 1 − k, the same; the repair shadow "one D-bracket and everything of length at least D + 2" gains v–u, which is longer than D + 2 or equal to it |
| B | one length doubled and one missing in the halfway line | the same doubled and missing lengths, with one more length on top |
| A (T4) | both lines graceful, both leaves on old dots | immediate from the definition. v–u is over both new dots, so it is one more bracket longer than both new ones and leaves the word of in-between brackets alone |

**Step 4.** The 2-dot line a–u becomes v, a, u with lengths 1 and 2. It comes from the edge v–u by putting a in the
middle, a single insert. The new chain reaches v+L′, and the old chain continues from there without covering v. ∎

**NO GAP FOUND.** Two remarks:

* *The last move is kept.* If the old chain ends by adding y ≠ v, alone or in a pair, the new one also ends by adding y:
  only moves up to the placing of v change, and a final pair (v, y) is split with y last. So the lemma can be used
  for LAST in whyend §3, as is done there.
* *State rules are not kept.* The new chain goes through other lines, so the lemma says nothing about chains that must
  also satisfy M, BIG or a port rule.

## 4. (c) M-chains are heavy walks

*Setting.* Demand and M as in
[`rules2.h`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/whyend/rules2.h) and
[`staterules.h`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/whyend/staterules.h): on every line
short of T, some end dot has the largest demand, ties allowed. On the full line all demands are 0.

### 4.1 The covered dot

For a **single** insert the argument is right. Let c, with branch size a, go outside on u and cover x. Demands become
dem(u) − a and a − 1, and nothing else changes. M on the new line gives dem(x) ≤ max(dem(u) − a, a − 1) < dem(u), as
1 ≤ a ≤ dem(u). So x was strictly below u. That settles T, N and B, where an end never changes inside a pair.

**In class A it is FALSE.** The second leaf of the pair can hang on x and lower its demand in the same move, so M
afterwards says nothing about x before.

* *Smallest, a tie:* the path 2–1–0–3. Line `1 0`, demands 1 and 1. Add 3 on 0 and 2 on 1 together: `3 1 2 0`. Dot 1 is
  covered and had the largest demand. There is nothing smaller: at n = 3 no pair can be added.
* *Smallest with x strictly heaviest:* n = 7, edges 0-1 0-4 0-6 1-2 2-3 4-5. Line `1 0` has demands 2 and 3. Add 4 on 0
  and 2 on 1: `1 4 0 2`, demands 0, 1, 1, 1. Dot 0 is covered and was the only heaviest dot. The line satisfies M and
  can be completed under M.

**Repair.** *Split every such pair, y first and then c. The result is again an M-chain, and in it every covered dot was
strictly below the opposite end.*

1. Let H be the final line F without c. It is graceful by §2, and y goes in by a single insert.
2. Let e be the demand of u on H. The branch at c is still missing there, so e ≥ a. Every other dot has the same demand
   on H as on F.
3. On F the ends are c and u, with demands a − 1 and e − a. By M (or because F is full and all demands are 0) every
   demand on F is at most max(a − 1, e − a) < e.
4. So u is strictly heaviest on H, and u is an end dot. Hence H satisfies M.
5. H → F is a single insert covering an end of demand below e. If y itself was put on an end of H, it hangs on u and
   covers x by a single insert, and the argument above applies to that too. ∎

So a tree has an M-chain in class A with such pairs iff it has one without them, and the bounds for M alone do not depend
on which program's class A is meant. Rules added to M (clean, asc, W in whyend §4) were not checked for this.

### 4.2 The heavy role

At a change of ends, the role was at u alone and is afterwards at u or at c. That part is right. But the role can also
move while both ends stay, because leaves placed inside use up a demand. Then it can go from a child **back to its parent**.

*Smallest case,* n = 6, in N, B and A: edges 0-1 0-4 0-5 1-2 1-3. Start `1 2`, then hang 0 on 1: `1 2 0`, demands 1, 0, 2, heaviest
dot 0. The near-miss pair 4, 5 on 0 gives `1 4 2 5 0`, demands 1, 0, 0, 0, 0, heaviest dot 1. Then 3 goes on 1. Dot 0
is a child of dot 1, and the role went from 0 to 1.

**Repair.** Say: *the heavy role always sits on an end dot and moves along edges of T. At a change of ends it stays at u
or passes to the new child c. Between changes of ends it can only pass between the two end dots, in either direction.*
The first sentence follows from (a), since the two ends are always joined. "Heavy walk" is still a fair name, but the
walk may step back.

## 5. Computer checks

Expected before running: equality everywhere in (b), as the argument was already read; a failure of (c1) in class A.

* **All lines at once** (`fixedend.cpp`). Every slot and every old parent is tried, and the class is computed from the two
  halfway lines. A line carries its tree and v is the dot on slot 0, so this covers every tree and every v. The class
  sets of lines built freely and with slot 0 never covered agree on **every line with m ≤ 14 dots** (0 differences).

| m = 14 | T | N | B | A |
|---|---|---|---|---|
| free, v on slot 0 | 221,404 | 2,090,482 | 10,453,726 | 13,964,202 |
| v fixed from the first edge | 221,404 | 2,090,482 | 10,453,726 | 13,964,202 |

* **Step 3 by itself.** 56,787,932 moves that keep the right end were repeated with v hung outside: 0 illegal, and 0 pairs
  whose two halfway lines changed type.
* **(a).** 6,924,490 pairs make a new end; both halfway lines are graceful in all of them. No line lacked the joining bracket.
* **Tree by tree, with vertex names** (`mchain.py lemma`). For every tree with 3 ≤ n ≤ 9 and 105 of the 106 trees on 10
  dots, every class and every vertex v, the full lines built with v pinned equal the full lines with v on that end: 0
  differences. The last tree, the star on 10 dots, was stopped at 8 GB (every ordering of its nine leaves is kept
  separately); the first check covers it.
* **(c)** (`mchain.py M`), all trees with 3 ≤ n ≤ 8, moves on complete M-chains. At n = 8:

| n = 8 | T | N | B | A without split pairs | A as in `eg.cpp` |
|---|---|---|---|---|---|
| changes of ends | 74,356 | 80,196 | 80,962 | 79,922 | 416,322 |
| covered dot had the largest demand | 0 | 0 | 0 | 0 | 6,686 (48 strictly) |
| pairs split y first: H graceful, M holds, u strictly heaviest | – | – | – | – | 335,304 of 335,304 |
| role goes from child to parent, both strictly heaviest | 0 | 290 | 674 | 824 | 1,260 |

"A without split pairs" is class A as in `lines.cpp`: pairs with a graceful halfway line are left out.

```sh
cd tools/meet/referee/work_endA      # mchain.py needs networkx
g++ -O2 -o /tmp/fixedend fixedend.cpp && /tmp/fixedend 14                    # 2 min; 12 takes 3 s
python3 mchain.py lemma 3 8; python3 mchain.py M 3 8                         # under a minute each
seq 0 105 | xargs -P4 -I{} python3 mchain.py lemma 10 10 {} 106              # n = 10, one tree per job; job 105 (star) did not finish
```
