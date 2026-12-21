# Written before the runs (21 Dec 2026)

**X1.** With c on the far end, turn the line round: c on 0, and F(j; a, b) is just "c with three stars", v's star being the one whose centre sits on the
last slot. So the lines of F(j; a, b) should be: a *core* with i spares (c on the last slot) with j − i spares hung outside, i = 0..j. Expect 0 exceptions (argument in one line).
**X2.** For fixed j and a the number of lines should stay bounded as b grows, with a period in b (2, perhaps 4 or 6), since only j + a brackets are free to
break the pairing s ↔ B − s. F(2; 1, b), b even: four lines (known to b = 14) for all b.
**X3.** Most lines are buildable; for F(2; 1, b) all four.
**X4.** Parity: the sum of j·N + a·A + b·B is even (slots counted from c). For a = 1 and b even this pins A, for b odd it pins A and B together; that is why b even is the poor case.
**X5.** The two stars never both peel alone, also in F (two-stars lemma one step down): expect true for every j, a, b.
**X6.** LAST(2) and "rest only graceful" hold on the whole family; universal (buildable) holds for F with j = 2 for all b except perhaps none; H(5; 1, b), b = 4, 8 fail.
**X7.** One level up (two copies of a small tree instead of two stars): expect no obstruction to LAST(2), universal lines rarer.

## Added after the first runs, before the next ones

The first table showed: with a, b ≥ 2 and one spare, some line always has one star served by a single and the other by a clean pair of its own (`clean.h`).
**X8.** Clone lemma: a clean set can be cloned (each copy beside its original, on the side away from the parent) and every clean set stays clean. Expect 0 violations.
**X9.** Hypothesis SS ("self-served"): v with j ≥ 2 spares, every other leaf-bearing dot carrying 2 or 3 leaves; then one graceful line gives every such dot a clean single or a clean pair of its own leaves.
I expect it to hold for two and three stars and to be in danger first on many equal small stars (v with k stars of 2) or on long stems; guess: a failure near 14 to 17 dots if it is false.

## Outcome

X1 right (0 differences to b = 18). X2 right: periods 2, 3 and 4 in b. X3 wrong in part: F(2; 1, b), b even, has 4 buildable lines but 1 to 3 more that are not. X4 right, but the direct reason is the middle slot N/2. X5 right for L = 1, wrong from L = 2 on.
X6 **wrong**: LAST(2) fails at 22 dots, D(5; 1, 11); I had not expected a new kill inside the family. X7 right on 90 small trees. X8 right. X9 wrong at 13 with 2 leaves per dot; with 3 or 4 leaves (not predicted) it stands to 18.
A slip on the way: `cover.py` first mixed up the two dots of equal depth in hooks with a = 1 and reported H(1; a, 1) as covered; `bases.py`, which reads the shape itself, showed that it is not.

## Second round (two bare legs, request of the coordinator)

**Y1.** v with two spares and bare legs (4, 15), (5, 15): the rest-only-graceful form survives, one line serving both tips. **Y2.** With another root, both spiders and D(5; 1, 11) have many buildable lines, and some root gives a universal one.

Outcome: Y1 right, both tips even come off alone. Y2 right in its main point: another root gives universal buildable lines for all three; "many" was wrong for the leg trees (3 to 22 lines per root). UL was not predicted.
