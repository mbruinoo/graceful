# Referee A: every place of every node, caterpillars with all bare nodes on one side

**Verdict: NO GAP that affects the result, and no counterexample.** One step in the proof of Lemma 1 is wrong as written and is repaired in one line (§1, hole 1). The rest are wording.
With that repair the theorem of [`src/catpos/THEOREM.md`](../../../src/catpos/THEOREM.md) stands for every size from 15 nodes on, with a computer base. This is referee A only; reader B is still to come. The Graceful Tree Conjecture stays open.

| Item of the brief | Verdict |
|---|---|
| 1. Lemma 1: parity at the cut, tight shapes | one hole, repaired; the lemma itself passed a literal test on 165,011,684 demands |
| 2. Excluded demands | each exclusion is forced; list complete from 31 nodes on (everything else was found, to 61 nodes, and Lemmas 1 and 2 carry it on) |
| 3. Lemma 2 and the seams | no gap; Lemma 2 also has a finite check that covers all sizes; every size 31 to 95 is covered |
| 4. Joining rule (Kotzig 1973, Lemma 5) | hypotheses met at each use |
| 5. Corollaries | correct, exception included |

My programs are in [`work_sameside_A/`](work_sameside_A/). I did not open `cover.cpp` or `base.cpp`, before or after: there was no disagreement to explain. I did use one *output* of the writer's program, see §4.

## 1. Lemma 1

What I followed by hand and found right: t ≥ R_x after turning inside out; d ≤ Q_y − 6 < P_x; the end demands pass on or hold by themselves; the size shift changes a parity by a known amount; U4 gives an unknown parity or no node with two neighbours; the flip for t′ = 0.

**Hole 1 (repairable).** Case "x has no interior 0, z has a leaf, no forced place". The text takes "any labelling of x with z on the right depth". There may be none. Example: x = 0 1 1 1 1 1 (11 nodes). z is its only node with two neighbours, so z never stands on an odd place.
*Repair.* No labelling is needed, only counting mod 2. For any filling of the places (sums allowed to repeat) let D be the sum of all edge sums minus (0 + 1 + … + (n − 2)), mod 2. D depends only on the sizes of the sides and on the parities of the places of the nodes with two neighbours.
When z's depth equals u's place, the cut edge has exactly the missing sum, so D(w) = D(x) + D(y). The demand of w is allowed: D(w) = 0. π is allowed in y: D(y) = 0. So D(x) = 0, which says that the demand on x is allowed. The same line covers both places where "the last argument applies".

**Hole 2 (wording).** "z is a spine node, so (x, z) is not tight." Shape D has the bare end node itself as v. The reason that works: that shape needs z and the letter before it both 0, and both would be interior 0s of w at neighbouring steps, which class S forbids.

**Hole 3 (wording).** "Ask anything there" at the last node. When t′ is the last place of y, the argument "(w, v) is tight in the same way" needs the *same* wish asked of y as of w, since in shape C the wish decides whether a place is forced. Say "ask the same".

**Hole 4 (wording).** In shape C, "if the first spine node is not there" must be read as "if its demand keeps it from place 1", by the parity or by "not on the first 5".

**Hole 5 (wording).** "At least 5 nodes on each side" is enough for the join, but on a side with fewer than 7 nodes a demand can have no place left (5 nodes: "not on the last 5"). Jp then simply fails for that piece, so nothing breaks: all pieces used have 20 nodes or more, hence at least 7 on each side.

*Literal test* ([`lemma1.cpp`](work_sameside_A/lemma1.cpp)): all words with 28 to 38 nodes, every node, every cut that meets U1–U5 (sides at least 7), every allowed demand: is there a parity (turned inside out or not) for which both piece demands are allowed, at every depth that y may return? 600,476 cuts, 165,011,684 demands, 0 failures.

## 2. Excluded demands

* The balance rule mod 2 is right: with degrees 1, 2, 3 the parity is (a − 1)(b − 1), a and b the sizes of the sides. A lone node with two neighbours gives n odd, parity even, and its side odd.
* C, D, E are forced as stated. I coded the exclusion from the reason (sum 0, then who can make the sum 1), not from the list of shapes. The number of allowed demands equals the writer's at each size 20 to 26 (223,148; 289,762; 402,216; 524,156; 719,032; 928,514; 1,257,564).
* No excluded demand was ever met by a labelling (the program stops if one is).
* The step "the Claim gives the theorem" is right, including shape C (put the first node on an odd place) and D, E (zigzag).

## 3. Lemma 2

**For all sizes at once** ([`lemma2.cpp`](work_sameside_A/lemma2.cpp)). Near the balance point, U1–U5 depend only on: the letters within 8 steps of it, the two end letters, the numbers of 0s left and right of that window (from 8 on, more makes no difference; I go to 13), the balance, and v's step in the window or its shape near an end. That is a finite list.
I built all of it as words (11,239,424 words, 1,424,195,584 pairs of word and node): **a usable cut exists every time**, with 2c within 8 of L for v on E, and |g| ≤ 6 for v on O. This replaces the case analysis of §4 of the text if reader B prefers it.

* *Sizes.* I redid the two inequalities by hand: n ≤ (7/3)|x| + 18 and n ≤ (5/2)|x| + 20.5. Both are right, use only the two bounds above, and give 31 nodes from n = 96.
* *The cuts named in the text.* I did not re-derive each case by hand. I ran the writer's own transcription (`casecheck.py`) on 484,082 random pairs with 30 to 120 letters ([`proseall.py`](work_sameside_A/proseall.py)): 0 failures. That adds long words to its 18 to 24 letters. The rarest cases ("2low+1 again", "2low right5") did not come up there.

**Seams** ([`sweep.cpp`](work_sameside_A/sweep.cpp), every word and node; [log](work_sameside_A/out_sweep.txt)):

| Nodes | Covered by |
|---|---|
| 31 to 60 | base (§4), or a usable cut into good pieces |
| 61 to 88 | a usable cut into pieces that are good, 20 to 30 nodes, or have at least 31 |
| 89 to 95 | a usable cut into two pieces of at least 31 nodes |
| 96 on | Lemma 2 |

No pair without a cut from 61 on. Table of good pieces: scratch store, `catpos/sameside_A_good_20_30.txt.gz`. At 58, 59, 60 there are 550, 120, 12 pairs without one (mirror images counted once); the base meets them. At 58 to 61 this agrees with the writer's log.

## 4. The base

| | What | Result |
|---|---|---|
| Theorem, 15 to 26 nodes | [`direct.cpp`](work_sameside_A/direct.cpp): search only, **no joining, nothing of the writer's** | every node on every place, only the stated exception missing. At 14 nodes, word 010111010, step 5, places 2 and 6 and word 01111101, step 3, places 3 and 4 not found |
| Theorem, 15 to 30 | the writer's 538,774 explicit labellings, my checker ([`certfull.cpp`](work_sameside_A/certfull.cpp)) | 0 wrong, no (word, node, place) missing |
| Demands, 31 to 61 | [`base.cpp`](work_sameside_A/base.cpp) ([log](work_sameside_A/out_base.txt)): complete lists to 17 nodes, joins, the writer's 334,337 labellings (each checked by me first, 0 wrong), then my search for the rest | **all allowed demands met, 0 open** |

* The second program for the base therefore exists, but **my search for 31 to 61 nodes was seeded with the writer's labellings**. A labelling that passes the definition is evidence whoever found it, so correctness does not lean on his program. A run without them was started and stopped at 27 nodes for time.
* What both programs share is the joining rule. Joins against complete lists to 16 nodes: 154,564 triples from joins, none outside the lists.
* The proof run literally ([`recipe.cpp`](work_sameside_A/recipe.cpp)): random trees of 96 to 200 nodes, random allowed demands, two in five at an end place, cut as in Lemma 1. 146 asked, 142 built. Every output was checked as an α-labelling with its demand. The other 4 stopped in pieces under 80 nodes, which this builder makes by trying cuts and a search with a time limit; they are not failures of the step.

## 5. Joining rule and corollaries

* The rule asks for one common depth: z on depth d in x, u on place d in y. That is what is asked, and d < P_x is guaranteed by U2.
* Corollary 1: place 0 is label 0, or label n − 1, which the complement turns into 0. Place 0 is even, so the exception is included.
* Corollary 2: one node on the last place, the other on place 0. For the exception the side is odd, so its last place is even. Correct; needs 15 nodes in each tree, as "of this kind" says.

## 6. Not checked

* The case analysis of §4 line by line by hand (replaced by the finite check).
* The literature paragraph, and `overlap.py`.
* A base for 31 to 61 without the writer's labellings.
* `TAIL.md`: added later, the theorem does not use it.

## 7. Own lead: one bare node on the wrong side

Take words with exactly one interior 0 on the other side (any spacing, neighbouring 0s allowed). Search without joins ([`lead_one_minor.cpp`](work_sameside_A/lead_one_minor.cpp)): **every node takes every place at 16, 17, 18, 19 and 20 nodes** (248 to 429 words from 18 on; 234,557 requests from 16 on, all found). At 15 nodes one request was not found: 0101100110, step 8, place 3.
**Observation** (16 ≤ n ≤ 20). The same method looks likely to work: one 0 on the wrong side moves the two sides against each other by at most 1, so U2 with 6 or 7 in place of 5 should do, and a base from somewhat above 31. Not tried. Two leaves per spine node: not tried.

## 8. Commands

```sh
cd tools/meet/referee/work_sameside_A; mkdir -p out; for p in count lemma1 lemma2 direct sweep base recipe certfull lead_one_minor; do g++ -O3 -march=native -std=c++17 -fopenmp -o out/$p $p.cpp; done
out/count; out/lemma1 28 38                          # demands; Lemma 1 literally, 30 s
for i in 0 1 2 3; do out/lemma2 $i 4 & done; wait    # Lemma 2, all sizes, 45 s
out/direct 15 26 11; out/lead_one_minor 15 20 6      # about 2 minutes together
# writer's labellings: scratch store, catpos/theorem_base.cert.gz and catpos/theorem_full_14_30.cert.gz (unzip first)
out/certfull theorem_full_14_30; CERT=theorem_base out/base 17 36 61 20000 20000 100000 31 good.txt    # 12 minutes
for n in $(seq 58 95); do out/sweep $n 31 good.txt; done    # about 12 minutes
JTEST=1 out/base 16 16 16 0 1 0 99; out/recipe 1 50; python3 proseall.py 1 40
```
