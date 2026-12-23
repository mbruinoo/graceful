# Referee C: three short arguments

23 Dec 2026. Own code: [`work_three_C/`](work_three_C/); none of the authors' programs was run or copied.

## Verdicts

| item | verdict |
|---|---|
| 1a. End lemma, [`src/deg3/WRITEUP.md`](../../../src/deg3/WRITEUP.md) §2 | **NO GAP FOUND**, once one missing condition is written in: the side must have a place k (k smaller than the number of nodes on that side). Without it the wording fails for stars. The use made of it is not affected |
| 1b. The 19-node branch cannot have its root on slots 2 and 10 (same §2) | **NO GAP FOUND** |
| 2. One labelling when b > a, [`src/exhaust/WRITEUP.md`](../../../src/exhaust/WRITEUP.md) §5 | **NO GAP FOUND**. "Exactly one" means: leaves on the same node are interchangeable |
| 3. "Balance allows no slot" = parity property, at most 3 edges at a node, [`slots_B.md`](slots_B.md) Part 3 (a) | **NO GAP FOUND**. One line should be added for the case where both sides have only odd degrees. The definition of the parity property is taken from this repo's notes; I could not open the paper |

## 1a. End lemma

*In my own words.* The arc of sum s joins places i and s − i, so i is at most s. If i is below s, that place holds a leaf, and its only arc
is the one of sum i, by the step before. So i = s and the other end is at place 0. This is complete, and works for either side.

**The missing condition.** Take a star. The side with the leaves has f places, all leaves, so k = f fits the hypothesis. The lemma then
speaks of place f and of an arc of sum f, and neither exists. Smallest case: 2 nodes, k = 1. *Repair:* add "k smaller than the number of nodes on that side".
Only stars are affected: if a whole side is leaves, the tree is a star.

**Computer.** Every line of every tree on 2 to 15 nodes (2,387,204 at 15 nodes, 472,182 at 14; a line and its mirror count
separately), both sides, every allowed k: 0 wrong. Of these tests 259,750 at 15 nodes have k of 2 or more, so the lemma is really used. The list of lines equals the one
made from the definition over all labelled trees, on 3 to 7 nodes.

## 1b. The 19-node branch

Checked by hand, step by step:

* The tree has 1 + 2·9 = 19 nodes; root's side 1 + 4 + 8 = 13, other side 6. The six nodes of the other side all have 3 edges, so that side adds 0.
* Balance: t + 2(p + p′) = 30, with p, p′ the places of the two busy nodes d, d′. For t = 2: p + p′ = 14. No place is above 12, so neither is below 2; place 2 is the root's; so both are at least 3.
* Places 0 and 1 are then neither the root nor d, d′, so they hold leaves. The end lemma with k = 2 (13 places, so the condition holds) joins one node w to places 0, 1 and 2: to two leaves and the root.
* Neighbours of the root have one leaf each. Contradiction. Slot 10 is slot 2 with the line turned inside out. ∎

**Computer** (`nineteen.cpp`, all choices with these degrees, then the shape compared). Arc choices by degrees only, those that are trees, and those that are this branch:

| slot | 0 | 2 | 4 | 6 | 8 | 10 | 12 | odd |
|---|---|---|---|---|---|---|---|---|
| by degrees | 5,246 | 139 | 3,903 | 11,583 | 3,903 | 139 | 5,246 | 0 |
| trees | 2,288 | 105 | 1,986 | 5,359 | 1,986 | 105 | 2,288 | 0 |
| this branch | 298 | **0** | 672 | 1,645 | 672 | **0** | 298 | 0 |

* The write-up's side remarks hold: at slot 2 the busy nodes are at (3, 11) or (4, 10), and sums 0, 1, 2 always sit at one node. A little more is true: two *other trees* with the same degrees and sides do reach slot 2. So the shape is what decides.
* The two names in use, `((()((()())(()())))(()((()())(()()))))` and `((((()())(()()))())(((()())(()()))()))`, are the same branch.

## 2. v with a leaves, a bare node u, a hub h with b leaves

*The argument, with the steps the write-up leaves short.* Edges at v have length = label. So s → |h − s| must send u and the leaves of h one-to-one onto h and the leaves of h.

* **Below h.** If s below h is used, h − s is hit, so it is a leaf of h, and it hits s. So s is a leaf of h too, and u is not below h. (s = h/2 is its own partner; that does no harm.)
* **Above h, not a multiple of h.** Go down by h: every label met is hit and is not h, so it is a leaf of h. The last one, r, is below h. Then r is hit from r + h and from h − r, which differ. Not allowed.
* **Multiples.** h itself can only be hit from 2h. The multiples in use form a chain with no hole down to 2h. u is hit by nothing, so u = k·h is the top of the chain, k at least 2.
* **Count.** b = (k − 2) + (leaves below h), at most k + h − 3. With a at most b − 1: k·h ≤ a + b + 2 ≤ 2b + 1 ≤ 2k + 2h − 5, which is (k − 2)(h − 2) ≤ −1. So h = 1 (and k at least 3). Then b = k − 2 and every label is fixed. The labelling is graceful: lengths 1 to b, then b + 1, b + 2, then b + 3 to N. ∎

It also holds for a = 0. **Wording:** say "up to swapping leaves on the same node"; counted with named leaves there are a!·b!.

**Computer** (`hub.cpp`: every h, every u, every choice of b labels, only the definition). All a, b with 4 to 17 nodes: exactly 1 for every b > a, and it is the stated one.
The condition is sharp in the runs: whenever a ≥ b ≥ 1 the count is at least 2, for example 2 at (1, 1) and (2, 1), 3 at (2, 2).

## 3. Balance and the parity property

*Definition used* (from [`slots_B.md`](slots_B.md), which had it from excerpts and a helper's reading): within each side all degrees have the same parity, and n(n − 1)/2 and the sum of degree × label have different parity.

**Read line by line.** I redid each case: sides of kind E, O and M, both parities of f, and the pairs. All the explicit patterns add up as claimed, and fit: the one
that needs six places (a₁ and a₃ odd, a₁ at least 3, a₂ even and at least 2) has at least six. In O + M with a₁ = a₃ = 1 the value 2 needs f at least 3, which holds, and b₃ is even there, so O does reach −2.

**One line to add.** The text says the parity property "needs one odd and one even side". The definition also allows two odd sides. That case never counts: if every degree is odd, the
sum of degree × label has the parity of the sum of all labels, which is n(n − 1)/2. So the two parities agree. Two even sides cannot occur, because of the leaves.

**Trivial edge.** One node has degree 0 and is outside the cases; balance is satisfied there and there is no obstruction.

**Computer.**

* `balance3.py 44`: the exact value set of every side with up to 44 places (16,214 sides) agrees with each statement about E, O and M. The equivalence holds for all 62,744 degree data with both sides up to 44. A side has at most 2g + 1 nodes when the other has g, so this covers **every tree with at most 3 edges at a node up to 66 nodes**. Balance has no solution only at 7, 15, 23, … nodes, with one set of degrees each time.
* `trees3.py 17`: tree by tree, with a different way of finding the values: all trees with at most 3 edges at a node on 2 to 17 nodes (5,098 at 17): 0 disagreements. Forbidden: one tree at 7 nodes and one at 15.

Part 3 (b), "the Conjecture from N on gives a yes to Question 6.2.1 from N on": I read it and found no gap, but tested nothing there.

## Suggested changes

1. End lemma: add "k smaller than the number of nodes on that side".
2. `src/exhaust` §5 and the README sentence that quotes it: "exactly one, up to swapping leaves on the same node".
3. `slots_B` Part 3 (a): add the line on two odd sides.

By CLAUDE.md, **Proved** needs two referees. Each item had one reader before; whether that reader was independent of the writer is for the parent to judge. For item 3 the argument's author was itself a referee, so this is the first independent reading.

## Not checked

* The paper of Brinkmann et al.: its hosts are blocked here, and one web search did not give the wording of the parity property.
* Other parts of the three files: the corner-leaf statistics, the searches to 26 nodes, Lemma 4, the remark on Shiue and Lu, the data on 20 and 21 nodes.
* The remark that the same forcing "leaves room" at 25 nodes.
* Novelty of any of the three. No Lean.

## Commands

```sh
cd tools/meet/referee/work_three_C && mkdir -p /tmp/three
for x in lines nineteen hub; do g++ -O3 -march=native -o /tmp/three/$x $x.cpp; done
/tmp/three/lines 7 dump | python3 complete.py
/tmp/three/lines 15; /tmp/three/nineteen; /tmp/three/hub 17
python3 balance3.py 44; python3 trees3.py 17        # everything together: a few seconds
```
