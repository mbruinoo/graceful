# The end of a long bare tail: 4 new nodes at a time

**What was found.** Halving gets stuck in exactly one spot: v is the end of a bare tail longer than half the tree, on the middle place of its side. A second rule gets past it. It puts new nodes at both ends of the line and around the [gap with every arc above it](../../GLOSSARY.md#throat); the tail grows by 4 nodes and v stays in the middle. It can be repeated for ever, so **for a fixed tree four tail lengths are enough for all longer tails.**
In 850 random stuck cases a labelling was found every time.

![the insertion rule](../../figures/catpos_tail.png)

**Status.** Rules 1 to 3: argued below, tested (15,951 insertions, 0 wrong), one writer, not refereed. That every stuck case has a labelling: **Observation** (850 random cases, 5 to about 65 nodes). **Credit:** built from Kotzig 1973, Theorem 4, Lemma 5 and the exchange of Lemma 9; the insertion itself is not in that paper (one paper checked; no novelty claimed). His Lemma 13 joins two separately labelled trees by a long path, so it does not keep a given labelling; Theorem 6 gives existence for all long tails, without the place of v.

## Rule 1 (insertion)

*T has an α-labelling, xy is an edge, y's side has b nodes, and place(x) + place(y) = b − 1. Put p = place(x) and take any c > p. Replace xy by a path x – 4c new nodes – y. The new tree has an α-labelling in which every old node stands c places further in.*

Every α-labelling has exactly one edge with sum b − 1, since the sums 0 … n − 2 occur once each. On the [linear diagram](../../GLOSSARY.md#linear-diagram) it is the edge whose length is the number of nodes on x's side.

*Proof.* Let A be the side of x (a nodes), B the side of y. Take a path of 2c nodes with an α-labelling whose two ends are on places p (side A) and c − 1 − p (side B); it exists for every p from 0 to c − 1 (Classical: Kotzig 1973, Theorem 4; the ends of an even path are at mirror places). Use it twice.
* *Outside:* places 0 … c − 1 on both sides, sums 0 … 2c − 2. Its end on side B is joined to x, now on place p + c: sum (c − 1 − p) + (p + c) = 2c − 1.
* *Old nodes:* sums go up by 2c, so 2c … 2c + n − 2, except that of xy, which was b − 1 + 2c.
* *Inside:* the last c places on both sides, sums 2c + n … 4c + n − 2. Its end on side A is on place c + a + p and is joined to y, on place b − 1 − p + c: sum 2c + n − 1.
* *The middle edge* joins the other two ends, p on side A outside and c + b + (c − 1 − p) on side B inside: sum 2c + b − 1. This is the sum that was missing. ∎

The middle edge has again the sum (size of B) − 1, with its end on side A on place p. So the rule can be used again. Both sides grow by 2c and v moves c places in: **middle stays middle.**

## Rule 2 (four tail lengths are enough)

*Let X have a bare tail with end v. If the tree with tail length k has an α-labelling with v in the middle and the edge of Rule 1 in the tail, with place(x) = p, the same holds for tail lengths k + 4c, all c > p.* Up to four such starts, one for each remainder of k by 4, settle all long tails of X. (v on the middle place needs an odd side, so at most the remainders with an odd side occur.)

## Rule 3 (why halving is stuck)

*Let v's side have r nodes, r odd and more than half of all. No labelling with v on the middle place comes from joining two nested pieces at an edge of the tail.*

*Proof.* Let y be the piece with v, a path, with r_y nodes on v's side; turn inside out so that y is inside. The two ends of a path are at mirror places, so with v on place t in y the depth asked of the last node z of x is r_y − 1 − t if y is even, and also r_y − 1 − t if y is odd. In both cases v is in the middle when r_x + t = (r − 1)/2, so the depth is (r − 1)/2.
Then z's side in x has at least (r + 1)/2 nodes, and t ≥ 0 gives r_x ≤ (r − 1)/2. So z is not on v's side and y is odd, r_y = r − r_x ≥ (r + 1)/2, and the other side has at least (r + 1)/2 + r_y − 1 ≥ r nodes. But it has fewer than r. ∎

So Kotzig's Lemma 8 (a depth passes to the end of an attached path) does not reach this spot either: it is a join of this kind.

## Test

[`tailtest.py`](tailtest.py): random X with at most 3 edges per node, the shortest tail that is at least as long as X and gives a stuck case. ([log](tables/tail.txt))

| nodes in X | stuck cases | built by Rule 1 from a shorter tail | the rest, found by search |
|---|---|---|---|
| 4 to 9 | 300 | 42 | 258 |
| 10 to 14 | 300 | 272 | 28 |
| 15 to 20 | 150 | 149 | 1 |
| 21 to 28 | 100 | 100 | 0 |

The shorter tree is labelled by random search, 60 tries for each length.

## What is missing for a theorem

**Kotzig's Theorem 6 does not supply the start.** It gives some α-labelling for every long enough tail. Rule 1 can then lengthen the tail if the special edge lies in it, and moves v by c places while its side grows by 2c: v keeps its distance from the middle. So v is in the middle afterwards only if it was before, and Theorem 6 does not say where v is.

A start for every X, not for one X at a time. A way in, by hand and not tested: cut the shorter tree inside X so that v stands on place 0 of the inner half. Its edge then has the lowest sum of that half, and it is the edge of Rule 1 when the outer half has as many nodes as one of the sides, less one. That asks for a stretch of X with two equal sides (or sides differing by the total difference) of about the right size, and for the statement J of [`WRITEUP.md`](WRITEUP.md) or
[`THEOREM.md`](THEOREM.md) in the inner half, which now has a short bare tail itself.

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| side, place | nodes left or right of the gap; position on the own side counted from the outer end, from 0 | in the picture v has place 3 of 0 … 6 |
| sum | place(x) + place(y) of an edge; the length of the edge is n − 1 − sum | edge 0–10 of 11 nodes: sum 0, length 10 |
| stuck case | v = end of the bare tail, on the middle place, v's side odd and the larger one | the picture, before and after |

```sh
cd src/catpos; g++ -O3 -march=native -std=c++17 -fopenmp -o out/request request.cpp
python3 tailinsert.py; for a in "4 9 300" "10 14 300" "15 20 150" "21 28 100"; do python3 tailtest.py $a 7; done; cd ../..; python3 src/figs/catpos_tail.py
```
