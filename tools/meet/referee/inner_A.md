# Referee A on INNER2.md §1: the free-neighbour cut

**Verdict (24 Dec 2026). §1 holds as written; I found no gap in Lemma 1 or Lemma 2.** But "parity exceptions aside" is not a formality: outside [Theorem U](../../../notes/proofs/wide_24dec.md) it hides pairs that no cut of §1 reaches. **"Three pieces are enough" survived** every family I built, to 406 nodes, including the middle and the parity pairs (spine nodes only). It stays an **Observation**: I have no proof. One recipe with three *long* pieces solved every sampled hard pair at 300 nodes, so there is a candidate for a hand argument.

Object: [INNER2.md](../../../src/catpos/INNER2.md) §1, brief [2026-12-24_inner_referee_A.md](../../../notes/briefs/2026-12-24_inner_referee_A.md). Programs: [`inner_A/`](inner_A/), on my own `word.h`, `walk.h` and tables; none of the worker's code was opened.

## 1. Line by line

| Step | Result |
|---|---|
| Lemma 1, both joins | holds. Depth of u ≤ Q − 1 ≤ P − 1, N gives z there; leaves need nothing extra |
| Condition is \|y\| ≤ R (u on O) or \|y\| ≤ O (u on R) | holds: P = R − r(y), Q = \|y\| − r(y), and the same with the sides exchanged |
| \|y₀\| ≥ K − 3 | holds: two more steps add at most 4 nodes and pass K |
| The rest has ≥ 18 nodes from n = 55 | holds: the larger side has at most (2n+1)/3 nodes; 0 cases below 18 in all runs at 55 to 300 |
| (a) at most 6 nodes, only if K ≤ n/2 + 3 | holds: \|x₀\| + \|y₀\| ≥ 2K − 6 and 2K ≥ n |
| (b) r(x₀) ≤ t and \|X\| ≤ max(t, 17) | holds. X lower gives every t from x_r to min(R, \|X\|) − 1, and x_r < r(x₀) ≤ t |
| "Both x₀, y₀ have R/2 nodes on v's side: only the middle is left" | holds: r ≤ t ≤ (R − 1)/2 contradicts it |
| For a **leaf** v | (a) and r(x₀) ≤ t hold; the second half of (b), \|X\| ≤ max(t, 17), is **not** available, as v is never the end at a cut. The lemma says "spine node", so this is not a gap |

**Parity cases skipped, exactly two:** (i) the rest is 0 1^k seen from its far end, so its end takes even places only; (ii) v is the only node of y₀ with two neighbours, so v takes even places only. Outside Theorem U they do bite: 9,883 + 8,121 of 465,701,342 pairs in random words, but 1.2% in nearly all-leafed ones; about half are cleared by another cut of the same kind and the rest by none. Example (35 letters, step 12, place 15): `01111111111110010010111010111111110`. They are not counterexamples: §3 reaches such pairs with pieces.

## 2. The cut followed literally, 55 to 300 nodes

[`lemma.cpp`](inner_A/lemma.cpp): 100,000 words in each of six families (random; one or two side switches; leafed stretches; nearly all leafed; repeated units), spine nodes and leaves apart.

| | pairs | left by the free-neighbour cut | after N on both sides |
|---|---|---|---|
| spine nodes | 6.71 thousand million | 1.7 to 4.3% (nearly all leafed: 27%) | 0.6 to 2.0% (14%) |
| leaves | 4.39 thousand million | 0.4 to 2.1% (nearly all leafed: 27%) | does not apply |

**Every pair left is of type (a), of type (b), or has a parity exception in its way: 0 others.** The 27% is parity and falls to 5% once words of Theorem U are taken out (`NU=1`).

**Carried out** ([`carry.cpp`](inner_A/carry.cpp)): random word of 40 to 60 nodes, random cut, random v (leaves too), random place, both joins tested from the definition: 5,262 labellings built (3,246 with v on the spine, 2,016 leaves), **0 wrong**. For 90 of the 3,000 words the piece y was not labelled with v on t (impossible or search limit; not told apart); x was found every time.

## 3. Trying to break "three pieces"

[`pieces.cpp`](inner_A/pieces.cpp): X and Y by N (exact tables to 25 nodes). M₁ has v at an end, or is an exact block of at most 11 nodes with v inside. Further pieces, by A′ with its parity rule or by exact table, are added one at a time, right or left, below or above. This is a restriction of "closed under joins", so a success counts for the worker's version too. Words of Theorem U are out. "Pieces" counts M₁. The third cut is sampled; **what sampling misses goes through all cuts.**

| nodes | words | which pairs | not with 1 | not with 2 | not with 3 |
|---|---|---|---|---|---|
| 55–70 | 900 | poor end | 714 | 59 | **0** |
| 56–72 | 360 | **all** 473,774 | 383 | 27 | **0** |
| 98–104 | 900 | poor end | 2,982 | 1,012 | **0** |
| 98–104 | 96 | **all** 306,051 | 655 | 116 | **0** |
| 200–206 | 72 | poor end | 1,712 | 945 | **0** |
| 200–206 | 16 | **all** 199,053 | 1,697 | 448 | **0** |
| 300–306 | 20 | poor end | 1,227 | 639 | **0** |
| 400–406 | 8 | poor end | 920 | 651 | **0** |

* "All" means nothing was taken from §1: middle, poor end and parity pairs together. "Poor end" rows leave out the middle and the parity pairs.
* Climbing (flip letters, keep the word if two pieces miss more; 20 words, 25 or 120 steps): three pieces still leave 0. The climb was weak; it did not beat the hand-made families.
* **Two pieces are not enough at any size**, and the number they miss does not die out with n.
* **How close is it?** With A′ made weaker in the program (μ about 0.34 n instead of 0.32 n) three pieces still leave 0 of 109,967 pairs at 200 nodes. At 0.36 n the complete search leaves 4. So three has some room, but not much, and it rests on the constant 8/25.
* At 0.32 n sampling alone gave false misses (t near R/2) in several runs; the complete search cleared all of them. At first I also left out short exact third pieces, and pairs seemed to need more than three; that was my restriction, not a fact.

## 4. Own lead: one recipe

24 pairs that two pieces miss, taken at random from words of 300–306 nodes with two side switches: **all 24** are solved by the same recipe with **three long pieces (26 nodes or more)**: M₁ starting or ending at v; M₂ to its right and *below*; M₃ to the right of that and *above*; then X and Y. No short exact block is used, so nothing in it is tied to a fixed size. At 200 nodes, one switch, the third piece was usually short (13 to 25 nodes) in the solutions found. Observation on 24 pairs; a hand proof of case (b) could start by writing the inequalities of this recipe.

## 5. Not checked

* Leaves in §3: which places a leaf takes at the poor end was not tested with pieces.
* Three pieces for every n: no argument. Largest size 406, few words there.
* The poor-end rows at 300 and 400 nodes leave out middle and parity pairs.
* §2 to §5 of INNER2.md were read, not refereed; the worker's programs were not run.
* `lemma.cpp` below 55 nodes does not check that the rest has 18 nodes, so it says nothing about the worker's 4 others at 44 nodes.

## Commands

```sh
cd tools/meet/referee/inner_A      # needs ../base_A/out/t1..t25 (tab.cpp there), linked into out/
for p in lemma pieces carry; do g++ -O3 -march=native -std=c++17 -fopenmp -o out/$p $p.cpp; done
out/lemma 55 300 100000 5; NU=1 out/lemma 55 300 40000 3        # words per family, family 0..5
sh run3.sh 200 206 12 5 25; ALL=1 sh run3.sh 98 104 16 3 15     # sampled, then all cuts
MK=360 sh run3.sh 200 206 8 5 8; CLIMB=120 sh run3.sh 98 104 8 5 20
out/pieces need3 300 306 3 1 | shuf -n 24 | out/pieces how; out/carry 40 60 3000
```
