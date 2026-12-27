# Referee A: a centre with branches of b, 1 and 1 leaves (27 December 2026)

**Verdict: stands, with three small repairs to the wording. I found no gap and no counterexample.** Under review: [`three_levels_27dec.md`](../../../notes/three_levels_27dec.md), item 2 and the section
"Branches (b, 1, 1)"; FINDINGS row 336. The statement, for every b ≥ 1:

* y, the leaf on a 1-branch, comes off alone from some two-level labelling **exactly when 3 divides b**, and then from only one, up to turning the picture over;
* one explicit three-level labelling, with only the other single leaf the wrong way, always lets y come off.

![one leaf the wrong way](../../../figures/three_levels_one_leaf.png)

## 1. Brute force, b = 1 to 20

[`brute.cpp`](work_three_levels_b11/brute.cpp), written from the definitions (5 s on 4 cores). It tries all places for the six named nodes; B's leaves take the rest. It does not assume which way up the picture is or
where B sits. "Two levels" is tested node by node, "comes off" by deleting y, closing the gap and testing again.

| b | graceful labellings | two levels | y comes off, two levels | y comes off, any levels | y comes off, a the only wrong node |
|---|---|---|---|---|---|
| 1 | 60 | 24 | 0 | 8 | 4 |
| 2 | 32 | 8 | 0 | 4 | 2 |
| 3 | 60 | 12 | **2** | 10 | 4 |
| 4 | 48 | 16 | 0 | 6 | 4 |
| 5 | 76 | 8 | 0 | 14 | 8 |
| 6 | 76 | 12 | **2** | 12 | 6 |
| 9 | 148 | 20 | **2** | 26 | 12 |
| 12 | 184 | 20 | **2** | 28 | 12 |
| 15 | 296 | 28 | **2** | 44 | 16 |
| 18 | 352 | 28 | **2** | 50 | 18 |
| 20 | 420 | 32 | 0 | 56 | 20 |

For all 14 values of b to 20 that 3 does not divide the count is 0; for the six others it is 2, the labelling of (iii) and the same one turned over. Formula (i) is right for all 20.
The writer's count "exactly one" is with B above its neighbours, so the two programs agree.

## 2. The hand argument, line by line

| Step | Checked | Verdict |
|---|---|---|
| (i) | The b + 6 numbers are different; the lengths are 1 to 6 as listed and 7, …, b + 5. The four other short edges and all long ones pass over b + 2, and A–w, on b − 1 and b, does not. Heights: w and the leaves of B and Y at 0; A, B, Y at 1; a at 2. For b = 1 the list 0, …, b − 2 is empty and all still holds | **stands** |
| Equation (1) | B's edges have all lengths 1, …, B except B − x for x among A, Y, a below B. The other three edges have what is left of 1, …, M | **stands** |
| d = Y − g + 1, and "over g exactly when the old length is at least d" | After the insert Y moves up one and y is on g; an edge over g grows by one | **stands** |
| Statement (2) | For an edge from B to ℓ the two conditions are ℓ ≤ g − 1 and ℓ ≤ g − 1 + (B − Y). It needs g ≤ B, and is used only there | **stands** |
| Y above B, g = 0 | e = 1 leaves B = 3a, A = 2a, w = 0. e = 2 and e = 3 are impossible | **stands** |
| Y above B, 1 ≤ g ≤ B | e = 1, both sub-cases; e = 2; e = 3 | **stands** |
| Y below B | A and a above; A above; none above, with both ways to match the lengths | **stands**, repairs 1 and 2 |
| g above B | All b + 1 edges at B are shorter than d ≤ 3, so b = 1 and e = 3, excluded by (1) | **stands** |
| (iii) | 3 divides b is enough | **stands**, repair 3 |

The places where a case could have been lost, tried one by one:
* *Y above B:* the numbers above B are among A, Y and a, so e ≤ 3, and each value of e fixes who else is there.
* *Only a above B* is missing from the list when Y is below B (repair 1).
* *δ = 3 with A above B* needs three places in a row from Y and a alone. *δ = 2 or 3 with none above B* gives places δ apart, so not in a row. Both right.
* *b = 1:* M = 5 and B ≥ 2. B ≥ 4 is used only where A alone is above B, and there B = M − 1 = b + 3 ≥ 4.
* *Turning over* changes neither "two levels" nor "comes off alone", so B above its neighbours is no loss.

## 3. Repairs

1. Y = B − δ: add "only a above B cannot be, since a is below A".
2. A alone above B with a = 0: add that the other matching, B + 1 − w = δ and B − δ − w = B, would need w negative.
3. (iii) gives the labelling without its lengths. Add: before y is put back the numbers are w 0, a, A 2a, B 3a, Y 3a + 1. The edges at B have the lengths 1, …, 3a except a and 2a; A–a has a, A–w has 2a, Y–w has 3a + 1.
   Then y goes in at the outer end with the longest edge: every other edge is shorter, and none is over the end.

With 1 to 3 the case list is complete. It also shows that the labelling of (iii) is the only one, since exactly one case survives; the note claims this from the program only.

## 4. What it gives

* "The exceptions never stop" is right: every b that 3 does not divide is one, so two levels plus the leaf clause **Fails** for infinitely many trees, all of diameter 4. The rows (b, 1, 1) of the note's table, b = 1, 2, 4, 5, 7, 8, 10, 11, are those.
* The argument treats only y (and by symmetry a). For the leaves of the big branch: **Observation**, 2 ≤ b ≤ 20: some leaf of B comes off alone from a two-level labelling. So in this family the leaf on a 1-branch is the only trouble.
* Not refereed: the rest of the note (the scan to 16 nodes, the other three-branch trees, the repair numbers).

Machine-only: nothing in the statement; the program is a check.
