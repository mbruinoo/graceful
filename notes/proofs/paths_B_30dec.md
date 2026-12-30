# Long bare paths come off, for every k (reader B, 30 December 2026)

**Result.** Take any tree numbered k-graciously and any edge of it. 2k new nodes can be put on that edge and numbered so that the bigger tree is again k-gracious, with no old number changed. So a smallest tree
that is not k-gracious has no 2k nodes of degree 2 in a row. The same holds for k-cordial labellings (sums modulo k), and for sums in Z₂×Z₄ and Z₂³ with 16 nodes. This does not give "every tree is 8-gracious":
trees with many branch points are not touched.

![six new nodes put into an edge, modulo 3](../../figures/paths_B.png)

The method is the usual one of cutting a piece off and putting it back, used for modular gracious labellings by Grannell, Griggs and Holroyd
([*Modular gracious labellings of trees*](https://doi.org/10.1016/S0012-365X(00)00318-6), 2001); here the piece is taken out of the middle of a path. The insertion was not found in what we have read (a limited
search); Hovey 1991 is unread, and the device is short and may be folklore.

First version [`MOD8.md`](../../src/gracious/MOD8.md), referee A [`mod8_A.md`](../../tools/meet/referee/mod8_A.md). No computation is needed for anything below.

## 0. Definitions

A tree with m edges has m + 1 nodes. Colour the nodes in two colours so that every edge joins the two colours, and call one colour *upper*. A numbering f of the nodes with elements of Z_k is **k-gracious** if

* the node numbers contain each remainder as often as 0, 1, ..., m do, and
* the lengths, f(upper end) − f(lower end), contain each remainder as often as 1, 2, ..., m do.

Either colour may be upper: replacing f by m − f and exchanging the colours keeps both conditions.

For a finite abelian group A, a numbering of the nodes by A is **A-cordial** if each element is used on the nodes, and each element occurs as a sum f(x) + f(y) on the edges, "equally often": two elements' counts differ
by at most 1. No colours are involved. *k-cordial* means A = Z_k.

In both cases, adding 2k new nodes and 2k new edges such that **every element occurs exactly twice more on the nodes and twice more on the edges** keeps a good numbering good. (For k-gracious: the 2k new numbers
m + 1, ..., m + 2k cover every remainder exactly twice.)

## 1. The walk

Go round the cycle of 2k numbers

0, 0, 1, −1, 2, −2, ..., k−1, −(k−1)  (modulo k).

Call the 1st, 3rd, 5th, ... places upper and the others lower. The upper places hold 0, 1, ..., k−1 and the lower places hold 0, −1, ..., −(k−1). So **each remainder occurs once upper and once lower.**

The lengths (upper minus lower) of the 2k steps of the cycle: for i = 0, ..., k−1, the step from upper i to lower −i has length 2i, and the step from lower −i to upper i + 1 has length 2i + 1. For i = k − 1 this
last step goes back to the start, whose number 0 equals k modulo k, so the formula still holds. The lengths are therefore 0, 1, ..., 2k−1 modulo k: **each remainder exactly twice.**

## 2. Lemma A

**Lemma A.** Let k ≥ 1, let T be a tree with a k-gracious numbering f, and let uv be an edge of T. Replace uv by a path u, w₁, ..., w₂ₖ, v. The new tree has a k-gracious numbering that agrees with f on the nodes of T.

**Proof.** *Colours.* u and v are now 2k + 1 steps apart, an odd number, so u and v still have different colours, and every node of T keeps its colour. Along the path the colours alternate.

*Numbers.* The remainder f(u) occurs once in the walk at a place of u's colour. Start the cycle there, and give w₁, ..., w₂ₖ the next 2k numbers of the cycle. The colours of the nodes and of the places agree all along,
and after 2k steps we are back at the start: w₂ₖ has the number f(u) and the colour of u.

*Count.* The new nodes receive every number of the cycle once, so each remainder twice. The edges uw₁, w₁w₂, ..., w₂ₖ₋₁w₂ₖ are the 2k steps of the cycle, so their lengths are each remainder twice. The last edge,
w₂ₖv, joins a node with the colour and number of u to v, so it has the length that uv had. Hence the edge uv is gone, its length is back on w₂ₖv, and each remainder has been added exactly twice to the node
numbers and to the lengths. By section 0 the numbering is k-gracious. ∎

*Remark.* Starting at the other place that holds f(u) works too: it only changes the sign of the 2k new lengths, which still contain each remainder twice.

## 3. Sums

The statement of Lemma A holds with "A-cordial" for "k-gracious", for A = Z_k (every k ≥ 1), with 2k new nodes, and for A = Z₂×Z₄ and Z₂³, with 16. What is needed is a cycle of 2|A| elements that contains each
element twice and whose 2|A| sums of neighbours contain each element twice. Then start at u with the number f(u), number w₁, ..., w₂|A| with the next 2|A| entries, and w₂|A| again has f(u), so the last edge has the
sum that uv had.

**Z_k:** 0, 0, 1, 1, 2, 2, ..., k−1, k−1. The sums are i + i = 2i and i + (i + 1) = 2i + 1 for i = 0, ..., k−2, then 2(k − 1), and finally (k − 1) + 0 = k − 1, which equals 2k − 1. So the sums are 0, 1, ..., 2k−1
modulo k: each element twice.

**Z₂×Z₄** (write ab for (a, b)):

| entry | 00 | 00 | 01 | 01 | 02 | 10 | 02 | 11 | 03 | 10 | 13 | 13 | 12 | 12 | 03 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sum with the next | 00 | 01 | 02 | 03 | 12 | 12 | 13 | 10 | 13 | 03 | 02 | 01 | 00 | 11 | 10 | 11 |

**Z₂³** (sum is digit by digit, without carrying):

| entry | 000 | 000 | 001 | 001 | 010 | 100 | 010 | 101 | 100 | 110 | 011 | 110 | 101 | 111 | 011 | 111 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sum with the next | 000 | 001 | 000 | 011 | 110 | 110 | 111 | 001 | 010 | 101 | 101 | 011 | 010 | 100 | 100 | 111 |

The last sum in each table is with the first entry. In each table every element occurs twice in each row. ∎

## 4. Corollary

**Corollary.** For every k ≥ 1, a tree with the fewest nodes among those that are not k-gracious has no 2k nodes of degree 2 in a row. The same holds for A-cordial with A = Z_k (2k nodes), Z₂×Z₄ or Z₂³ (16 nodes).

**Proof.** Suppose such a smallest tree T has a path w₁, ..., w₂ₖ of nodes of degree 2. Let u be the neighbour of w₁ off the path and v the neighbour of w₂ₖ off the path. u ≠ v, since otherwise the path and u would
close a cycle (for k = 1, a triangle). Delete w₁, ..., w₂ₖ and join u to v. The result is a tree with at least two nodes and fewer nodes than T, so it has a good numbering, and by section 2 or 3 so does T. ∎

For k = 8: no 16 nodes of degree 2 in a row.

## 5. Check

`sh notes/proofs/check_paths_B/run.sh` (about 25 seconds; output in [`output.txt`](check_paths_B/output.txt)). Written without reading the programs of the first writer or of referee A.

| what | result |
|---|---|
| the walk of section 1, k = 1..400 | holds |
| insertion into whole trees (all recursive trees to 5 nodes, random trees of 7..11), k = 1..12, both upper colours, every edge both ways, judged from the definition | 47,428 insertions, 0 bad |
| the remark of section 2 | 5,984 insertions, 0 bad |
| the sum cycles: Z_k for k = 1..400, the two tables | holds |
| cordial insertion, 200 trees for each of Z2..Z9, Z2×Z4, Z2³ | 0 bad |
| the surgery of section 4 (contract, rebuild, compare shapes) | 3,000 trees |
| controls: one new number changed; walk 0, 1, 2, ...; start at a number other than f(u); changed numbers in a cordial insertion; a swapped table entry; the Z_8 cycle in Z₂³ | all rejected (the wrong start on 3,722 of 4,816, the cordial change on 196 of 200) |

## Words

| word | meaning | example |
|---|---|---|
| k-gracious | numbers modulo k on the nodes, used as often as in 0..m; lengths (upper minus lower) as often as in 1..m | the upper picture, k = 3 |
| A-cordial | numbers from the group A, used equally often on nodes and as sums on edges | section 3 |
| upper | one of the two colours of the nodes | blue rings in the picture |
| bare path | nodes of degree 2 in a row | the six yellow nodes |
| the walk | the cycle of 2k numbers of section 1 | k = 3: 0, 0, 1, 2, 2, 1 |
