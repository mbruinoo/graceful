# Each number once, lengths mod n (30 Dec 2026)

**Found.** No chain argument for adding a leaf came out, but the exact problem has a clear shape. When n + 1 is prime, number a tree of n nodes with all of 0..n but one. The spare length can then be any multiple of the spare number's offset from any node
p, with one exception that shows up again and again: **the multiple −1**. It is impossible at the centres of double stars, the middle of two stars joined through a node, and the leaves of stars (written argument, not refereed), and nowhere else in the sizes searched.

![a double star on 6 nodes mod 7: a leaf fits in one labelling; in the other the spare length is t − a](../../figures/each_once.png)

## Words

| word | meaning | example |
|---|---|---|
| labelling mod n | the n nodes get all of 0..n−1; the lengths (upper colour minus lower, mod n) are all of 1..n−1 ([k-gracious](../../GLOSSARY.md#k-gracious) with k = n) | path of 3 nodes, middle 0: ends 1, 2, lengths 1, 2 |
| labelling with a spare (mod n + 1) | the n nodes get all of 0..n but one, the spare number a; the n − 1 lengths are all of 1..n but one, the spare length ℓ | figure |
| offset | a − f(p), signed so that p counts as lower | p numbered 0, lower: the offset is a |
| the leaf step | ℓ = offset: a new leaf numbered a fits at p | top of the figure |
| read backwards | ℓ = −offset | never, on the double star |

## Prior work

Graceful implies a labelling mod n, so every tree to 35 nodes has one. Each one gives a cyclic decomposition of K(n,n) minus a perfect matching into copies of the tree (which needs less: numbers distinct within a colour only).
Not found stated as known or open in two web searches and our notes; the nearest paper on cyclic decompositions of K(n+1,n+1) − I could not be fetched from here.

## 1. Free moves, and what they make free

Adding a number to every node keeps a labelling; so does multiplying by a unit mod n (and swapping the colours while negating). So **for prime n, any two nodes can be given any two different numbers** as soon as one labelling exists.
In the same way, for prime n + 1 the spare length alone, or the offset alone, can be anything. Only the **ratio** ℓ / offset carries information there; 1 is the leaf step.

## 2. Tournament

Expected, written first: "any two nodes" dies at the path of 4 nodes; "any spare length" survives; no short chain does the leaf step. (The helm's guess, that "one length doubled, any one missing" survives, was tested first by hand.)

| property | verdict |
|---|---|
| any two nodes, any two different numbers (mod n) | **Fails**: path of 4 nodes, the two middle nodes cannot differ by 1. Fails for some tree at n = 4, 6, 8, 9, 10; holds (and is free) at prime n ≤ 11 |
| one length used twice, one chosen length missing | **Fails**: path of 3 nodes (on a star all lengths are different anyway) |
| one number used twice, one missing | **Fails**: path of 3 nodes (two leaves with one number give equal lengths; centre and leaf give length 0) |
| any spare length (mod n + 1) | **Observation**: all trees n ≤ 13 |
| any offset at any node | **Observation**: all trees n ≤ 13 |
| any node together with any spare length | **Observation**: all trees n ≤ 12 |
| node, offset and spare length all chosen | **Fails**: at a star's centre ℓ is forced to equal the offset |
| any ratio ℓ / offset at any node (n + 1 prime) | **Fails**: star centres (only ratio 1), and ratio −1 below |

The survivors have content only when n + 1 is composite (n = 3, 5, 7, 8, 9, 11, 13 here). None is shown to survive adding a leaf.

## 3. The ratio −1

**Observation** (all trees, n = 6, 10, 12, every node): apart from star centres, the only ratio ever missing is −1, and it is missing exactly at: (i) a leaf of a star, (ii) either centre of a double star, (iii) the middle node of two stars joined through one node.
(n = 4 has one more: an end of the path, ratio 2.) Random trees: no failure at n = 16, 18 (150 each; such samples hardly ever contain the three shapes).

**The three cases are impossible** (written argument, not refereed). p is lower and numbered 0; a is the spare number, ℓ the spare length. Claim: ℓ ≠ −a (when −a ≠ a).

* **(i)** Let the centre be numbered t. The other numbers are all of 0..n except 0, t, a; subtracting them from t gives all lengths but t, t − a, 0. With the length t of p's edge, the spare length is t − a. It is −a only if t = 0. ∎
* **(ii)** Other centre numbered t, leaves at p numbered by the set P, leaves at the other centre by Q. Lengths: P, t, t − Q. Subtracting "numbers used" from "lengths used" leaves, for indicator functions,
  1[t − Q] − 1[Q] = δ_a − δ_ℓ. The left side changes sign under x → t − x, so δ_{t−a} − δ_{t−ℓ} = δ_ℓ − δ_a. If ℓ ≠ a this forces ℓ = t − a. So ℓ is a or t − a. ∎
* **(iii)** Centres numbered s, t with α and β leaves. Add all the numbers used and all the lengths used: every leaf number cancels, leaving (α + 2)s + (β + 2)t + a + ℓ = 0 (mod n + 1), and α + β + 4 = n + 1.
  With ℓ = −a this is (α + 2)(s − t) = 0. But s ≠ t and n + 1 is prime. ∎

**The general identity behind (i)** and the forced star centre: Σ (±degree(v))·f(v) = Σ lengths = (all of Z) − ℓ, while Σ f(v) = (all of Z) − a.

## 4. The leaf step by chains

The number of nodes of T whose number must change to reach a labelling with a leaf step at p, after the best shift and unit; worst case over trees, nodes and 60 starting labellings (mean in brackets):

| n | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|
| from a labelling with a spare (mod n + 1) | 2 (0.6) | 3 (1.4) | 3 (1.2) | 4 (1.8) | 4 (1.9) | 5 (2.2) |
| from a labelling mod n, with a gap opened anywhere | 1 (0.2) | 3 (0.3) | 2 (0.4) | 3 (0.7) | 4 (0.8) | 5 (1.2) |

The worst case keeps growing, so **no chain of bounded length works from an arbitrary labelling**, and no candidate reached the test on 50 and 100 nodes. What a chain would need is a rule for choosing the starting labelling; none is proposed here.

## 5. Signs: does a signed count settle prime n? (acting helm, 30 Dec 2026)

Expected, written first: a few zeros by accident at small n, none by symmetry.

Let n be prime, with 0 on one node. Give each labelling mod n the sign (order of its node numbers) × (order of its lengths), +1 or −1, and add them up. By the polynomial method (Alon; Kézdy uses it for ρ-labellings) this sum mod n is, up to
sign, one coefficient of ∏(differences of numbers)·∏(differences of lengths): the degree (n − 1)² fits n − 1 variables of degree n − 1 with nothing to spare. **A sum that is not 0 proves that the tree has a labelling.**
A symmetry of the tree never makes two labellings cancel: it moves nodes and edges by the same permutation, so the two signs change together.

![four labellings that cancel](../../figures/signed_count.png)

| n | trees | sum 0 | sum 0 mod n | 1/n of the trees |
|---|---|---|---|---|
| 5 | 3 | 0 | 0 | 0.6 |
| 7 | 11 | 1 | 1 | 1.6 |
| 11 | 235 | 5 | 22 | 21 |
| 13 | 1,301 | 10 | 105 | 100 |

"The sum is never 0" **Fails**: the smallest prime case is the spider with legs of 3, 2, 1 nodes (n = 7). The zeros are about as frequent as for random numbers mod n, so there is no hidden rule here and no proof for all trees. Adding up the sums over all places
for a new leaf does not help either: that total is 0 already for the path of 4 nodes (2 − 2 + 1 − 1). Closed.
Programs: `src/gracious/signed/` (`signed.cpp`; `plain.py`, by permutations; at n = 7 both give 0 for the spider).

## Rebuild

In `src/gracious/once/`: `python3 trees.py 11 > t11.txt`; `g++ -O3 -march=native -o t t.cpp`; `t 11 A|B|C|D|E < t11.txt` (A: two nodes; B: ratios, n + 1 prime, failures to stderr; C: spare length; D: offset at a node; E: node and length);
`cls.py` (the three shapes, needs `t n B < tn.txt 2> bn.txt` for n = 6, 10, 12); `d 9 S|Z < t9.txt` (§4); `brute.py` (second, plain program: agrees on C, D, E to 9 nodes and on the ratio failures at 4 and 6); figure `src/figs/each_once.py`.
