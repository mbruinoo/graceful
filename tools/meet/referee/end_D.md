# Referee end_D: the two-end form

**Result.** In each class T, N, B, A, a line that can be built at all can be built inside one bracket: start with the edge joining
its two end dots and put every later dot strictly between them. Verdict: **NO GAP FOUND** in the
[stronger form of end_B §2](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/end_B.md) as completed by [end_C §2](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/end_C.md).
By computer the two sets of lines agree on every graceful line with at most 14 dots, so for all trees on n ≤ 14.

Two side results: a shorter reason why the ends are joined on *every* halfway line (§3), and a small correction to the wording of
[README §27](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), whose "with the same last move" **fails** at 3 dots (§5).

I read end_B §0–2 and end_C §1, 2 and 4. I did not open their code or their sections on computer checks.

## 1. The claim

A *line* is a graceful line on m ≥ 2 dots. From `genForward`, `classify` and `classOK` in
[`eg.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/endgame/eg.cpp), a move K → L (both graceful) hangs one or two new leaves on dots of K. One leaf: legal in every
class (T2 of README §24). A pair {c, w}, with m dots in K: a *halfway line* is L without c or L without w, on m + 1 dots.

| class | pair allowed when |
|---|---|
| T | never |
| N | for some order, lengths 1..m with D doubled and D + 1 missing, first leaf of length D, second leaf of length D + 2 in L |
| B | for some order, lengths 1..m with exactly one doubled and one missing |
| A | always (also when a halfway line is graceful) |

**Claim.** Let L have end dots u, v and a chain in X. Then uv is an edge, and L has a chain in X that starts at the edge uv and has u and
v on the two ends of every line and of both halfway lines of every pair.

## 2. The argument, step by step

Put u on slot 0 and v on the last slot of L.

1. **uv is an edge.** The longest length of a graceful line fits only on the two end slots.
2. **A covered dot stays covered.** So u and v are on their ends from the moment they are placed. This also holds on halfway
   lines: an end dot of L is an end dot of any part of L that contains it.
3. **u and v do not come in one pair.** They would be joined to each other, but each new leaf hangs on an old dot. If both are on the start
   edge, the given chain is already the one wanted. Otherwise let v be the later one, and L′ the line just before it. Then u is in
   L′, on its end.
4. **v can go in alone.** On the line where v arrives, u and v are the ends, so v hangs on u by the longest bracket. Suppose w
   comes with it. No bracket passes over an end slot, so removing v changes no other length, and L′ + w is graceful. Removing w leaves the
   lengths of L′ plus one new longest, so L′ + v is graceful. Hence L′ → L′ + v → L′ + v + w are two single inserts, legal in every class.
5. **Raise the chain of L′.** The fixed-end lemma gives a chain in X from an edge ux to L′ with u on slot 0 throughout. Draw v at
   the far end of every line, on u. The first line u x v comes from u v by one legal insert (lengths 1, 2). The remaining moves are checked in §3.
6. **Finish.** The raised chain ends at L′ + v. Add w if there was one, then replay the old moves from there. By 2 none covers u or v. ∎

**Well-foundedness.** The two-end form does not call itself. It calls the one-end lemma once, on L′, which has fewer dots than L and does
have a chain (the part of the given one before v). The lemma recurses on strictly smaller lines only.

## 3. The points I was asked to press

**Is "the ends are joined" forced on a halfway line, which need not be graceful?** Yes, for every pair in every class, both orders.

* *The pair makes no new end.* The bracket of length m + 1 in L joins two old dots. Both new dots lie under it, so removing either one
  leaves a bracket of length m on m + 1 dots: end to end.
* *The pair makes a new end.* By step 4 both halfway lines are graceful, so their ends are joined.

This is shorter than Step 4 of end_C and does not use the one-band condition. The second case also shows that such a pair is never a
B or N move: neither order has a doubled length. And in the new chain the point is free anyway, since v's bracket joins the ends.

**Splitting a pair in class A.** Both orders are legal. The proof uses v first, then w. In the second insert w is strictly inside, because u
and v hold the ends of L′ + v + w. In N and B the case does not arise.

**Can the raised chain need a move outside the class?** No. Let K → K + {c, w} be a move of the lemma's chain, with u on slot 0 throughout.
Every new dot lands right of u and left of v. So v's bracket is over every gap used, and no other length changes.

| class | after v is drawn |
|---|---|
| single insert | lengths of K + v are 1..m, of the next line 1..m + 1; both graceful |
| N, B | the halfway line has m + 1 dots and lengths up to m; v adds length m + 1 once. The allowed range grows from 1..m to 1..m + 1, so the doubled and missing lengths are the same, and so are the two leaf lengths that N tests |
| A | graceful to graceful, both leaves still on old dots |

The inserted step u v → u x v and the split-off w are single inserts. Nothing else is added.

**Who are the ends of the lemma's lines?** The far end may be any dot, and may change along the chain. v covers whichever is there.

## 4. Own computer checks

Code: [`work_endD/`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_endD).

**All lines** ([`ends.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_endD/ends.cpp)). Every graceful line on m slots is listed as a set of
brackets, which covers all trees at once. *Free* = buildable. *Fixed* = buildable from the end-to-end edge with no
later leaf on an end slot. I expected 0 disagreements, since the argument had already been read through.

| m | graceful lines | T | N | B | A | free but not fixed, any class |
|---|---|---|---|---|---|---|
| 8 | 752 | 224 | 566 | 694 | 698 | 0 |
| 9 | 4,020 | 694 | 2,172 | 3,236 | 3,308 | 0 |
| 10 | 23,576 | 2,148 | 8,434 | 15,464 | 16,256 | 0 |
| 11 | 155,632 | 6,826 | 33,162 | 77,220 | 84,896 | 0 |
| 12 | 1,112,032 | 21,580 | 131,094 | 390,166 | 452,586 | 0 |
| 13 | 8,733,628 | 69,270 | 522,952 | 2,014,184 | 2,504,156 | 0 |
| 14 | 73,547,332 | 221,404 | 2,090,482 | 10,453,726 | 13,964,202 | 0 |

Sizes 3 to 7 also agree. The free and fixed counts are equal in every cell, so one column serves for both. At m = 14 there are 72,111,304
pairs (between graceful lines). Of these, 12,008,404 make a new end, and in every one both halfway lines are graceful. No
halfway line at any size has unjoined ends.

**The proof as a program** ([`rewrite.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_endD/rewrite.py)). Random chains, weighted towards pairs and new
ends, are rewritten exactly as in §2, and every step of the result is tested against §1. There were 13,200 chains (3,300 per class): 12,000 up to
16 dots and 1,200 up to 30. None failed. In class A, 3,536 pairs brought in a dot that ends up on an end. In N and B
the new chain has the same pairs as the old one, in all 6,600 cases, as end_C says.

**Definitions.** On 4,176 lines the sorted-gap rule and the near-miss rule, transcribed from `eg.cpp`, give exactly the moves of §1
(31,467 single inserts, 30,557 near-misses).

```sh
g++ -O2 -fopenmp -o ends ends.cpp && ./ends 14      # 37 s on 4 cores
python3 rewrite.py 1500 16 11                       # also: 1500 16 12, 150 30 13, 150 30 14
```

## 5. What to change

1. The two-end form may be entered as **Proved**: a written argument, and two readings since its author's (end_C and this one).
2. **README §27, fixed-end lemma, "and with the same last move": this clause fails when the last move places v.** Smallest case, 3 dots: the
   chain u x, then v on the end, giving u x v. A chain with v on its end throughout starts at uv and adds x last. Correct wording: *the last
   move is the same unless it places v; if it places v together with y, the new last move adds y alone.* For the two-end form read "u or v" for
   v. The write-up's own statement does not claim it, and
   [end_A](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/end_A.md) has the exception for v. The lemma and the two-end form are not affected.
3. Optional: use the first bullet of §3 in place of end_C's Step 4.
