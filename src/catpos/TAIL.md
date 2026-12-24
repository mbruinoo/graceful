# The end of a long bare tail: 4 new nodes at a time

**What was found.** Halving gets stuck in exactly one spot: v is the end of a bare tail longer than half the tree, on the middle place of its side. A second rule gets past it. It puts new nodes at both ends of the line and around the [gap with every arc above it](../../GLOSSARY.md#throat); the tail grows by 4 nodes and v stays in the middle. It can be repeated for ever, so **for a fixed tree four tail lengths are enough for all longer tails.** For caterpillars with all bare nodes on one side one start can be written down (Rule 4), so there every long enough tail is settled, apart from one family of words.
In 850 random stuck cases a labelling was found every time.

![the insertion rule](../../figures/catpos_tail.png)

**Status.** Rules 1 to 4: argued below (Rule 4 rests on `THEOREM.md`, not refereed yet), tested (15,951 insertions, 0 wrong), one writer, not refereed. That every stuck case has a labelling: **Observation** (850 random cases, 5 to about 65 nodes). **Credit:** built from Kotzig 1973, Theorem 4, Lemma 5 and the exchange of Lemma 9; the insertion itself is not in that paper (one paper checked; no novelty claimed). His Lemma 13 joins two separately labelled trees by a long path, so it does not keep a given labelling; Theorem 6 gives existence for all long tails, without the place of v.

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

## Rule 4 (one start for a whole class)

**Proposition 4.** *Let X be a caterpillar with at least 130 nodes and at most 3 edges per node, whose nodes with exactly two neighbours lie on one side (the class of [`THEOREM.md`](THEOREM.md)); hang a bare tail at the last spine node, which has a leaf. If X is not a word 0 1…1 with an even number of 1s, there is a K such that for every tail of K or more nodes the end v of the tail can stand on the middle place of its side.*

It uses [`THEOREM.md`](THEOREM.md), which is not refereed yet, so it can be no better than that. The case where v's side is not the larger one is Kotzig's Lemma 8 and is not repeated here; what follows is the stuck case.

*Notation.* R = side of v, s = nodes on R minus nodes on the other side, so s ≥ 1 and the size of R is odd. This fixes the tail length by its remainder by 4, and s does not depend on the tail. Cut X = x1|r with z = last node of x1 on side R. x1 has a nodes on R and a − h on the other side. Choose the start tail t0 so that r with its tail has a + 1 nodes on R. Then R has 2a + 1 nodes.

*The start.* Put x1 outside and r + tail inside, with v on place 0 of the inner part: v is on place a, the middle. In the inner part the tail is forced to run in zigzag from v, with sums 0, 1, 2, …; tail edge number h has sum |x1| + h = 2a in the whole tree. This is (size of R) − 1, so it is the edge of Rule 1. We need t0 ≥ h + 1, and h ≥ 0.

*The cut edge.* Its inner end u is on the other side, which has a + 1 − s + h nodes in the inner part. The depth asked of z is the place d of u, and z has depths 0 … a − 1. By the theorem z takes every depth in x1 (15 or more nodes), or every second one if z is the only node of x1 with two neighbours.
* *(i) h < s.* Label the inner part in zigzag from v. u comes last on its side: d = a − s + h ≤ a − 1.
* *(ii) r has 31 or more nodes.* Label r with its last node on place 0 and u not on the last 5 places (the statement J₅ of `THEOREM.md`, §2; the last node of r is a spine node, so no place is forced). Hang the tail outside. Then d ≤ a − 5 − s + h ≤ a − 1, as s − h ≥ −1: it is the number of bare nodes of the inner part on side R minus those on the other side (the two ends u and v lie on different sides, and a leafed step counts on both). If the interior bare nodes of X are on side R this is at least 0. If they are on the other side, s ≥ 1 allows only one of them.
  If z takes only every second depth, x1 = 0 1…1; if r has a bare node inside, the parity of u's place is free, and we choose it to fit. Otherwise X = 0 1…1 with an odd number of 1s; then s = 2, h = 1 and (i) applies for every cut: d = a − 1, and a is odd (steps 1, 3, 5, … are on R), so d is even as needed.

*A cut exists.* Let r be the shortest end of X with 31 or more nodes and z on R. x1 is then so much longer that t0 ≥ h + 1. If h ≥ 0, use (ii). h < 0 happens only if the first letter is a bare node on the other side and x1 has no bare node on R. Then cut just after the first bare node on R instead (it exists, as s ≥ 1): h = 0 < s, use (i). ∎

| random X of the class, stuck side | cases | start built and checked | no cut |
|---|---|---|---|
| 16 to 30 nodes | 200 | 177 | 23 |
| 31 to 60 | 200 | 191 | 9 |
| 61 to 99 | 100 | 97 | 3 |
| 31 to 99, other seed | 200 | 193 | 7 |
| 100 to 140 | 60 | 58 | 2 |

All 716 labellings right ([`tailstart.py`](tailstart.py), [log](tables/tailstart.txt)); 208 were also lengthened by Rule 1 and checked. Of the 44 words without a cut, 34 are 0 1…1 with an even number of 1s and the other 10 are small (at most 22 nodes). Tails from about twice X's nodes on v's side are settled in the best cases; 113 more in the worst.

## What is open

* **X = 0 1…1 with an even number of 1s.** Here s = h = 1, z takes only the even depths, and the balance rule in r makes d odd for every cut. This is a gap in the construction, not an exception: with 4, 6, …, 14 leafed nodes a search finds starts easily (**Observation**).
* **Tails between "short" and K.** 850 random cases at the shortest stuck tail were all fine, no argument.
* **Other places and other nodes.** Only the end v and its middle place are treated here. A theorem "every place of every node" for the class with tails needs the statement J for words with tails.
* **Kotzig's Theorem 6 does not supply the start.** It gives some α-labelling for every long enough tail. Rule 1 moves v by c places while its side grows by 2c, so v is in the middle afterwards only if it was before, and Theorem 6 does not say where v is.

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| side, place | nodes left or right of the gap; position on the own side counted from the outer end, from 0 | in the picture v has place 3 of 0 … 6 |
| sum | place(x) + place(y) of an edge; the length of the edge is n − 1 − sum | edge 0–10 of 11 nodes: sum 0, length 10 |
| stuck case | v = end of the bare tail, on the middle place, v's side odd and the larger one | the picture, before and after |

```sh
cd src/catpos; g++ -O3 -march=native -std=c++17 -fopenmp -o out/request request.cpp
python3 tailinsert.py; python3 tailstart.py 31 60 200 1; for a in "4 9 300" "10 14 300" "15 20 150" "21 28 100"; do python3 tailtest.py $a 7; done; cd ../..; python3 src/figs/catpos_tail.py
```
