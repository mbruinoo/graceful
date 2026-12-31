# Referee A on SORTING.md (Lemmas 12, 13, Theorem 10) and SPREAD.md (Theorem 11)

31 Dec 2026 · programs in [`work_sorting/`](work_sorting/) · brief [`2026-12-31_sorting_referee.md`](../../../notes/briefs/2026-12-31_sorting_referee.md)

## Verdict

| claim | verdict |
|---|---|
| Lemma 12 | **stands** |
| Lemma 13 | **stands** |
| Theorem 10 | **stands with these words** (finding 1) |
| Theorem 11 | **breaks as written** at "an arc more with its cap adds 2R+O(h)" when the rows of Lemma 13 are used; **stands with these words** (finding 2) |

## Finding 1: a row of Lemma 13 makes a long arc (Theorem 10)

A row with g = 3^j extra pairs joins g+1 arcs into one, with g up to w/81. The new arc is as long as all of them together, not O(w). So "f(p+1)−f(p) = 2R up to C₅w" is false if a stretch S is given such an arc. Joining the merged arc again in each row gives one arc of length of order w², while R is only asked to be about m·w.

*Words to add:* "In each row of Lemma 13, one of the g+1 arcs is the arc merged by the row before. So only one arc of the upper parts is longer than C·w, and it goes to H." H has no length to meet. The count of arcs still works: the stretches other than H need at most about q−7w/(16m) arcs in each part, and 7w/(16m) ≥ 17m is far more than the 3L+2 that are lost.

## Finding 2: the same in Theorem 11, where there is no H

Here every arc must go to some stretch, and a long arc can be longer than the stretch.

*Smallest case built by me* ([`t5.py`](work_sorting/t5.py)): w = 243, N mod w asking for s = 242, rows of Lemma 13 keeping one growing arc, R = 200,000. Caterpillar with 9 leaves, stretches about equal: the longest arc has 4,167,036 edges, the shortest stretch 3,769,497. The shares cannot be met (|e|/R = 4.9). With 5 leaves: arc 4,408,864, |e|/R = 5.6.

There R is only about 6h. The page allows R ≥ 1000h. By arithmetic on arc lengths only ([`arcs.py`](work_sorting/arcs.py), no tree), with s = w−1 the growing arc is 147h, 407h, 1182h, 3459h for w = 3⁵ to 3⁸, so it passes 1000h at w = 2187 and grows like w. With a random choice of arcs it is 14h, 85h, 145h, 281h: also growing.

*Words that mend it (mine; please have them read):* drop Lemma 13. Use s < w rows of type W§3.3, each joining the **two shortest** arcs. Then h ≤ w+(L+w)(K+2), still at most C·w·k², and at most 2wh edges, as the page counts. *Every arc is at most 30h:* before such a row there are at least q−3L ≥ w/7+1 arcs, of total length at most 2wh, so the two shortest have at most 14h each; the merged arc has at most 28h and grows by at most 2h afterwards. With R ≥ 1000h the greedy step gives |e| ≤ 0.52R and the rows 0.2R to 0.8R still leave R/20. Measured: longest arc 2.1h, also in the arithmetic up to w = 3¹¹.

*Smaller words:* "Caps as in W§6" must say: each stretch gets **the caps counted in its share** (they have different lengths). Lemma 12 can bring them there.

[`spread.py`](../../../src/blurred/spread.py) could not see finding 2: it draws the upper lengths at random within assumed bounds.

## By hand

**Lemma 12.** Two stages: digits i ≠ j go +1 then −1; digit j turns by d₁+d₂, any of 0, 1, 2 on each line; sums right in both stages. Hall with 9 colours is right. For odd k the single digit sits inside a 9-block; at most k layers. Odd blocks: the swapped places differ in one digit of the layer, so for each further digit i they lie in one block for (i, that digit); the number of swaps is 0 or 2; after the k−2 digits at most one block waits. The two digits may change from layer to layer: a layer is finished before the next begins. Swaps moved past even layers stay swaps; their number is even; at most k 3-cycles. Two digits tell three places apart. 8k(k−1)+k(2k+4) ≤ 10k². Doing nothing takes 2 or 3 stages, so every number from 20k²+2 on.

**The 8 steps:** my program ([`lemmas.py`](work_sorting/lemmas.py)) gets 1, 27, …, 181197, 181440 from either starting direction. *A bound with no machine:* the line rotations are 3-cycles on six lines that hang together, so they generate A₉; while a round of both directions adds nothing new, everything is reached; so at most 2·181440 steps do.

**Lemma 13.** Sums q … 3q+2g once each, then q+g … 3q+g; degrees; balance; the joined pairs are g apart; chaining g+1 arcs closes no cycle. By program for all 28 pairs j < k ≤ 7: right.

**Theorem 10, the four questions.** (1) Yes, every length is known: a stretch is its upper pieces plus the number of its strands in each stage; joined strands end and new arcs begin in the exchange row itself. The parity is right. (2) p = 0 / 1: just below the seam Σ = ¾R, just above ρ = ¼R; both have room. (3), count 4 of the brief: in the long part H has at least 7w/(8m)−6m ≥ 29m strands in every row. In the upper parts, the rows of Lemma 13 included, no strand belongs to a stretch yet; only g+1 ≤ w/81+1 free arcs are needed, and there are. (4) I found no other use of k ≥ L+2. The order "special rows, then rows for N mod w" (W§5) should be kept, so that the end strands are O(w).

**Theorem 11, the four questions.** (1) All arcs and caps are given out; S_m gets the rest; strands add to w in every row and caps to q by themselves; c_m ≥ 27. Joins are always between different pieces, never of the two end pieces: no cycle. (2) R/h is about N/(w²k²) and R/(mK) at least that, both large when C is, also for constant w. (3) At most 8 away at once. (4) Missing: arc lengths (finding 2). Λ_i−F_i is even. Pairs of rows: the forbidden set is at most 160mK, less than R/20 when C₃ > 3200.

## Whole trees by program

[`weave.py`](work_sorting/weave.py): grown out of [`build8.py`](work_weave_A2/build8.py) (rows, special rows 3.1/3.2, the leaf count); sorting is the writer's [`sorting.py`](../../../src/blurred/sorting.py), with every stage tested; Lemma 13 rows, choice of pieces and placing are mine. **One construction, no correction.** The final check is my own ([`check.cpp`](work_sorting/check.cpp)): numbers 0…N once, lengths 1…N once, a tree, the given shape with exact stretch lengths.

**Theorem 11, with the mend of finding 2 ([`r11.py`](work_sorting/r11.py), `t1`–`t6`), all exact:**

| leaves (stretches m) | lengths | w | N in millions |
|---|---|---|---|
| 5 (7), s = 40 and 100 | equal | 243 | 13, 52, 82 |
| 5 (5), spider | 1:5 | 243 | 26 |
| 6 (9) | equal | 243 | 26 |
| 7 (11) | 1:5 | 243 | 38 |
| 8 (13) | 1:5 | 729 | 61 |
| 9 (15) | equal; 1:5 | 243; 729 | 38; 65 |

*Narrower than the text:* w below 30N/λ in all runs but the 5-leaf caterpillar; rows D = 440 or 540 apart (about one route) in place of 10K; R from 40,000 to 300,000 (about 3 to 23 h) in place of 1000h. At w = 243 the 8-leaf 1:5 tree stopped for lack of strands (6 for one stretch); it comes out at w = 729.

**Theorem 10, with the mend of finding 1 ([`r10.py`](work_sorting/r10.py), `u1`–`u3`), 14 of 14 exact:** 3 leaves with λ/R = 1.49, 1.5, 1.51, 2.49, 2.51, 2.52, 2.55, 2.56, 2.62 (so (λ/2)/R on both sides of ¾ and about 5/4; p = 0 and 1, ρ = 0.25R and 1.25R occur); 4 leaves (spider; two branch nodes with H in the middle); 5 leaves (spider of degree 5; three branch nodes); p = 2. N from 15 to 60 million. *Narrower:* w = 243 except one run with 729, where the text asks 729 for 3 leaves and more for 4 and 5; D = 440 or 540; arcs counted as long above three upper heights, not C·w.

## Not examined

Theorem 8 and WEAVE.md (taken as passed); prior work; n ≥ C·L⁵ or C·√n·ln n at their true sizes (far beyond a build).
