# Referee A2 on WEAVE.md: Theorem 8 (§10) and what it stands on in §§1–6

31 Dec 2026 · page [`WEAVE.md`](../../../src/blurred/WEAVE.md) · my programs in [`work_weave_A2/`](work_weave_A2/) · the other referee's files not read; the writer's programs were read but no code or table layout taken over except 3.4, which is in the text.

## Verdict

**Theorem 8 stands with these words: one constant in the text is wrong and has to be changed (finding 1); the idea, the cases and the counts are right.** K_L is a function of L only. No tree was found on which the construction fails once finding 1 is repaired. I wrote my own builder of §10 from the text (two upper parts, one turned over, longest stretch cut); it builds **the right tree in every run where the rows had enough room**: 224 of 224 with w = 27, 20 of 21 with w = 81 (the last one is finding 1 itself, and comes out when given room).

## Finding 1 (a gap; easily mended): "at least 3K apart" is not enough

§10, *Places for the exchange rows*: rows at least 3K apart. §10, *Exactly*: then "move one exchange row by half the error". The error is bounded, **but not by a few K.** Both end strands of S, and the p−1 arcs that S takes all the way, also pass the upper part, which has s rows of type 3.3 (s up to w−1), each after at least K plain stages. A stretch whose two end strands run through all of them is too long by at least 2sK, so its row must move by at least sK: more than 3K from s = 3 on. With p arcs it is about p·sK. A moved row can then cross its neighbour or leave the long part, and "still at least K between them" is false.

*Seen in the builder* (shift the text would make, against the longest route really needed, which plays the part of K):

| tree | w | s | "K" | shift |
|---|---|---|---|---|
| legs 30001, 30000, 400001 | 27 | 15 | 182 | 450 |
| legs 90001, 90001, 90001 | 27 | 15 | 180 | 2402 |
| legs 900019, 900019, 900019 | 81 | 42 | 894 | 26357 (R = 31867) |

Smallest shape: three legs. In the w = 27 seam runs the shift was above 3 routes in 43 of 224 trees. One w = 81 tree stopped for exactly this reason (a row pushed out of the long part).

*Mend (mine).* Let B be a bound for half of every such error, for all trees with at most L leaves. B depends on L only: the two upper parts have at most a bounded number of rows, and S has at most w strands in each. Ask for distances **3K+2B** between rows and from both ends, instead of 3K, and choose K_L after B. The placing argument is unchanged, as each range (μ/100, R/100) only has to be large against m(3K+2B). Order of choice: L → m → w → K → upper parts → B → K_L.

**The same words are needed in §6 (Theorem 7): "more than 10K from each other" should be 10K+2B.** There the ranges are R/20, so n₀ large repairs it in the same way.

## Finding 2 (wording): the case p = 0, μ > ¾R

"Join near 0.9R … may be negative or small; then take r near ½R instead" leaves open what to do when 0.9R almost fits. The first half is not needed: **r near ½R works for all ρ from ¾R to 5R/4.** Then ρ−r is between about R/4 and ¾R: one interval if at most ⅖R, otherwise two, each at most ⅖R; both fit above ½R with R/10 to spare, and may overlap. Suggest deleting the 0.9R sentence. My builder uses ½R only.

## Finding 3 (wording): which strands may be joined at the lower end b of an interval

"Never both ends of the same piece" is not all that is needed: **the pieces of E and E′ must not be joined there either**, or S closes too early and what is left of its arcs can only close into cycles. §6 has this condition, §10 does not repeat it. My first version did this and got wrong lengths and a cycle. It is always avoidable: before such a row S has at least 4 strands, so at least one arc. For S in the second part, seen from above, all its pieces are arcs and there are at least two.

## Finding 4 (one line missing): S in the second upper part

"Count rows from the other end" is right, but the row of 3.4 has to be turned over too. It works because the *kind* of row is symmetric: two pairs joined, two arcs begin; upside down the nodes 0, 3 and 1, 2 change parts. So the lower end b, read from below, is a row where an arc of S begins when read from above, and a is one where two strands of S are joined. No new table is needed. One sentence would help.

## What was attacked and stands

*By hand, unless said.*

* **§1.** Balance after a plain stage; reversed lines; both directions of the 3-cycle in two stages; every number of stages ≥ K.
* **§2.** Pairs y, w−2−y by induction (start 0, 1; steps checked); the new last stage; the mirrored fan, its caps q±i and the free place q.
* **§3.** 3.1 for *all* allowed a, b, by sums, w = 9 to 729 (668 pairs), with strands different; 3.2; 3.3; 3.4. In the builder every single stage is also tested for "the next places, each once".
* **§4, centre v.** Leaves at q±3^j come from different arcs of the fan: right.
* **Lemma 3 for one side.** All cases by hand; by program 19,193 cases (up to 4 branch nodes, 9 leaves, all sides, every distribution for the smaller ones, a sample for the larger). The reduction always ends in one of the listed forms.
* **Leaves = 1+Σ(d−2)** in each part, also when the part is a single leaf (H a leg).
* **Turning over.** The places start at F exactly; the common row is used by both parts, each position once from above and once from below. With T₂ = one leaf it is the mirrored fan.
* **Sides.** T₂ has an odd number of nodes of odd degree, so all of T₂ on the wrong side contradicts the parity of N. Asserted in every run, never violated.
* **Can a cycle close?** No. Above the common row only different pieces are joined. At that row the pieces of each stretch are put in one sequence, and the number of caps fits: S in T₁: 2p strands, p caps; S in T₂: p arcs (one if p = 0) against E, E′ and p−1 caps; H: one special piece from above, arcs, one special strand from below.
* **S between branch nodes in different parts** cannot happen: S ≠ H does not contain the cut edge, so it lies in one part.
* **Strand counts.** S has at most 2(p+3) strands; the sum gives H at least w/m−6m−1 ≥ 34m−1; one exchange row needs 4 arcs of H, so 9 strands. With w = 27, below what the text asks, H does run out for some equal legs (5 of 6 trees near 90000 stop): the condition w ≥ 40m² is doing work, not a defect.
* **Seams.** μ near ¾R; ρ near ¼R and 5R/4. At ρ = ¼R one interval is enough; at 5R/4 three of about 0.42R. If a correction carries μ over a seam, p may be kept: the lengths have room. b−a small when μ is near K_L/2: b−a ≥ μ/10, still large against 3K+2B.
* **Moving one row** changes S and H only, by an even amount, and the choices of strands can be kept, because Lemma 2 gives the same permutation in any number ≥ K of stages.
* **Is K_L a function of L only?** Yes, in the order above; there are finitely many shapes with at most L leaves, and s < w.
* **Corollary with 1−O(1/n)** for a fixed shape: right, constant depending on the shape.

## The builder

[`build8.py`](work_weave_A2/build8.py) (w = 27 and 81). It first plans as in the text and records the shift the text would make; then it plans again with this known part taken off, and corrects what is left. The final check uses only the edges and the given tree: numbers 0…N, lengths 1…N once, no cycle, connected, same tree with the same lengths.

| run | result |
|---|---|
| [`seams.py`](work_weave_A2/seams.py), w = 27: spiders with 3, 4 legs, two branch nodes of degree 3; H any stretch; μ/R from 0.16 to 1.03, many at 0.75; N about 432,000 | [224 of 224](work_weave_A2/s3.log) |
| the same, w = 81: also 5 legs, degrees 3+4, 5+5, three and four branch nodes; p = 0, 1, 2 with ρ/R at 0.25 and 0.75, and p = 0 up to 1.249; N about 3.24 million | [10 of 10](work_weave_A2/s4a.log), [10 of 11](work_weave_A2/s4b.log) |
| [`again.py`](work_weave_A2/again.py): the one that stopped, with more room; and degrees 5+5 with nine stretches | [right, right](work_weave_A2/again.log) (a third tree, legs 900001, 900000, 900000, found no places at R = 31466: too small) |
| [`equal.py`](work_weave_A2/equal.py): three equal legs | [w = 81: 2 of 2 (p = 13); w = 27: 1 of 6, H short of strands](work_weave_A2/equal.log) |
| an earlier w = 81 run with only 300 rows kept free at the ends, less than one route | [10 of 19](work_weave_A2/s4.log); the 9 stops are lack of room or finding 1, no wrong tree |

No run ended with a wrong tree. *Not tested by program:* w ≥ 40m² itself (w = 729 for three stretches), and ρ near 5R/4 with p ≥ 1 beyond one tree (1.242). These rest on the argument.

## Not examined

Prior work (§8); Theorem 7's own §6 beyond what §10 uses, except the remark under finding 1.
