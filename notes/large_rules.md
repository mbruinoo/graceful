# Large rules: leave a hole for the unknown tree (1 January 2027)

Brief: [large rules](briefs/2027-01-01_large_rules.md), follow-up of [fresh eyes](fresh_eyes.md). One writer; **nothing here is refereed**, so nothing is called Proved. Programs: [`src/large_rules/`](../src/large_rules).

## Result first

* **A large rule needs no repeated branches.** Cut T at any node w into an unknown tree T′ and the rest P. Number P once, on paper, so that it leaves out the numbers c + k, c + 2k, …, c + tk (w on c) and the lengths k, 2k, …, tk. Then *every* graceful labelling of T′ with w on 0 fits into that hole. T′ has t edges; P must be at least as large as T′, unless P has an α-labelling.
* **How many trees have such a cut, with T′ at least a quarter of the edges** (**Observation**, all trees of 5 to 14 nodes): every tree has one for some choice of v; of all pairs (tree, v) with v not a leaf, 99.5% at 13 nodes and 91.7% at 14. (The share jumps down each time "a quarter" rounds up to one more edge, then climbs again.)
* **So the brief's end condition is not met,** but this is not yet an induction either: T′ comes from the induction, P has to be numbered by hand or by search, and P is half the tree or more. The precise missing statement is in §4.
* **Multiplication mod N gave nothing new** at the sizes tried (T′ to 5 nodes).

![one blue part with a hole; two different orange trees put into it](../figures/large_rules.png)

([script](../src/figs/large_rules.py); it re-checks both labellings. Blue and its numbers are the same in both rows. The hole is 7, 4, 1 and the lengths 3, 6, 9, counted down from w on 10.)

## Words

| word | plain meaning | example (picture) |
|---|---|---|
| T′, t | the unknown tree, t edges, graceful with w on 0 | orange, t = 3 |
| P, p | the rest of T, p edges, holding v (on 0) and w | blue, p = 7 |
| hole (k, c, ±) at w | numbers c ± kx and lengths kx, x = 1 … t, not used by P; w is on c | k = 3, c = 10, minus |
| request | (P, v, w, t): is there a hole? | |
| top block | the case w = v, k = 1, for legs, in [README §15](../README.md#15-composition-fattening-and-explicit-rules-for-spider-families) | |

## 1. The hole lemma

**Lemma H.** Let P have a labelling with the different numbers 0 … p + t except c + ekx (e = 1 or −1; x = 1 … t), with edge lengths 1 … p + t except kx, and w on c. Then for every tree T′ with t edges and every graceful labelling g of T′ with g(w) = 0, P and T′ joined at w are graceful: y in T′ gets c + ek·g(y). If P has v on 0, so has the whole.

*Argument.* T′ takes exactly the missing numbers, and its lengths k|g(y) − g(z)| are exactly the missing lengths. Two trees sharing one node make a tree. ∎

**Lemma H2 (two steps make one).** Suppose P has a hole (k, c, e) at w for t edges, and T′ (w on 0) has a hole (k₂, c₂, e₂) at w₂ for t₂ edges, where t = |edges of T′| + t₂. Then P and T′ joined at w have a hole (k·k₂, c + ekc₂, e·e₂) at w₂ for t₂ edges. *Argument:* stretch T′ with its hole by k and put both into P's hole. ∎

**How large P must be.** If k ≥ 2, the length kt is at most p + t, so p ≥ (k − 1)t ≥ t. If k = 1 and p ≤ t, Theorem C of fresh eyes makes P an α-labelled piece with w next to the gap. So P is an α-piece, or p ≥ t. Cutting at a middle node of T always allows p ≥ t.

**Credit.** k = 1, w = v, P made of legs is our own *top block* (README §15; Corollary 15.5 already says it sits on any graceful labelling). α-pieces are **Classical** (the joining rule). Multiplying a tree by k and filling in leaves is our Rule B, whose filling depends on the labelling. The stretch is [fattening](../README.md#15-composition-fattening-and-explicit-rules-for-spider-families) without the growth condition; it is not used here. Holes with k ≥ 2, holes at an inner node w, and H2 were not found in a word search of our notes; the literature was not searched.

## 2. Which requests have a hole

**Observation** (`holes.cpp`; all trees P, all v and w; share with a hole for some k, c, ±):

| p | requests | t = 1 | t = 2 | t = 3 | t = 4 |
|---|---|---|---|---|---|
| 8 | 2,033 | 99.6% | 94.6% | 71.8% | 47.9% |
| 9 | 5,714 | 99.8% | 97.2% | 86.4% | |
| 10 | 16,136 | 99.9% | 98.8% | 93.3% | 74.1% |
| 11 | 45,733 | 100.0% (18 fail) | 99.5% | 96.8% | 86.0% |

* k ≥ 2 does most of it: at p = 11, t = 3, a hole with k ≥ 2 exists in 95%, with k = 1 in 72%.
* **v with 3 or more neighbours:** no failure at all for t = 1 (p to 11). For t = 2: 4, 3, 3, 4 failures at p = 8 to 11, all trees where one node has most of the leaves. For t = 3: 54, 29, 31, 20. For t = 4: 174, 322, 321, 207.
* The t = 1 failures at v a leaf are expected in part: a hole for one edge gives a labelling of T with v on 0, which some leaves cannot have.

**The share of trees** (`cover.cpp`; T′ with at least a quarter of the edges, and checked to have a labelling with w on 0; v not a leaf):

| nodes | pairs (T, v) | shift (k = 1) | only k ≥ 2 | none | trees with some v |
|---|---|---|---|---|---|
| 9 | 171 | 91.8% | 7.6% | 0.6% | all |
| 10 | 433 | 77.1% | 7.4% | 15.5% | all |
| 11 | 1,123 | 84.0% | 6.9% | 9.1% | all |
| 12 | 2,924 | 91.0% | 5.2% | 3.7% | all |
| 13 | 7,720 | 96.8% | 2.7% | 0.5% | all |
| 14 | 20,487 | 86.7% | 5.0% | 8.3% | all |

**What the trees not reached have in common:** at 13 nodes, all 35 have v with only 2 or 3 neighbours, and (by eye) most are built from a few equal small forks or pairs of legs of 2, so that P has little freedom at the one or two places where a quarter can be cut.

**Random trees** (`random50.py`, SAT solver, k = 2 or 3 only, at most three cuts and one random c each, 15 to 40 seconds a try): found for 5 of 8 at 20 nodes, 6 of 8 at 32, 2 of the 4 finished at 50. The others are not settled, not refuted.

## 3. One family by size: legs of 2

P is q legs of 2 nodes at v (w = v), beside an unknown tree with t edges. Our top blocks need q ≥ 2t + 1 (README, Lemma N). **Observation** (`fill.py legsat 11 2`, t = 1 … 11, q from t − 1 to 2t):

* with k ≥ 2 a hole exists for every q from t to 2t, **except t = q = 2**; none at q = t − 1;
* k = 3 for q from t up, k = 2 from q about 4t/3 up.

So large rules halve the number of legs needed. With README Corollary 15.5 for q ≥ 2t + 1 the candidate statement is: *T′ with t edges and v on 0, plus q ≥ t legs of 2 at v, is graceful with v on 0, unless t = q = 2.* (For t = q = 2 only the hole fails, not the tree.) No pattern for all t was found, so this is not a theorem. What is clear at k = 3, q = t: each leg must use one number of remainder 1 and one of remainder 2 after dividing by 3.

## 4. What is missing, exactly

**Candidate (H).** *There is a number C so that every request (P, v, w, t) with v of 3 or more neighbours, p ≥ C·t, and no node holding most of the leaves, has a hole.* The tables fit C about 4 or 5; the "most of the leaves" clause is not made precise.

* With t = 0 it is the statement "v can take 0", so it implies the conjecture for those trees. It is stronger than what is wanted; the hope was that it can be carried.
* **How far it carries itself.** By H2, a request (T, v, w₂, t₂) follows from two smaller ones if T is cut at a node w that separates v from w₂, or at v or w₂ with the cut-off branches on the right side of the hole.
* **Where it sticks.** If the branch that should be cut off hangs elsewhere, P must leave *two* holes, one at w and one at w₂; after j such cuts, j holes. Nothing measured here says that several holes can be had, and carrying a growing number of them is the growth that has killed other ideas. The trees at the bottom (nothing to cut off that is a quarter of the tree without spoiling P) also need to be numbered directly.
* So the next question is one line: **do two holes at once, at two given nodes, become as easy as one when P grows?** If yes, H is worth a unit; if the failures do not thin out, this road ends.

## 5. The other leads

* **Multiplication mod N** (`fill.py mult 5`; N = 2m − 1, T′ to m = 5 nodes). Counted: trees T that can be completed for every labelling of T′. For a = 2 there are many (nothing wraps, so it is a hole with k = 2). Otherwise T′ with one labelling only tells nothing, and T′ with two labellings gave no completion, except one tree at m = 5, a = 5. Reason to expect this: an edge of length D leaves one of two lengths free, and which one depends on where the edge lies. Very small sizes; not a proof.
* **Unequal blocks.** Not with a stretch: an edge of unknown length D must supply the same set of offsets whichever edge it is and whichever end is higher, so every edge needs the same symmetric set. The hole avoids this by putting all freedom into P. (An argument in words, not written out.)
* **The wall at 3m/2:** not tried.

## 6. Expected, and what happened

Written first: [`expected.md`](../src/large_rules/expected.md). E1 (90% at p = 8 with t = p/2) **Fails**: 48%. E2 held: failures thin out for fixed t. E3 (95% at a quarter) is about right for pairs, low for trees. E4 held.

## 7. Checks and runs

* `glue.py`: 611 trees from Lemma H and 1,502 from H2, over every labelling of the unknown part, all graceful.
* Build outside the repository with `g++ -O2`: `holes.cpp` (`MMAX=5 LIST=1 BIN 11`, MMAX is t + 1, about 8 min), `cover.cpp` (`BIN 14 25`, about 5 min; `LIST=1` prints the trees not reached).
* `python3 random50.py 2 6 50 40`, `fill.py mult 5`, `fill.py legsat 11 2`, `glue.py`. SAT runs are cut by the clock and may differ.
* One program for each table; no second program.
