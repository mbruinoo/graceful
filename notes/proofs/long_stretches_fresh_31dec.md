# Fresh reader on `weave_B.md` and `spread_B.md` (31 Dec 2026)

**Verdicts.**

| statement | verdict |
|---|---|
| [`weave_B.md`](weave_B.md), Theorem 8 (at most L leaves, all stretches ≥ K_L) | **stands** |
| [`spread_B.md`](spread_B.md), Theorem 11 (all stretches ≥ 30000·√N) | **stands with these words** (§3 below: three sentences to add; no step, constant or statement changes) |
| `spread_B.md` §8, Theorem 11′ (≥ 30000·√(N ln N)) | **stands by itself** |

No smallest failing case: I found none. **The argument does not have to be changed**, so on my reading no further reader is needed for that reason. I set no status word. Both pages are right that the proofs need no computation: every table is small and I did each one by hand.

*How it was read.* I had seen neither page before, nor the findings file, the digest or any referee file on them. Every line of the proofs was worked through by hand first. My own programs were written afterwards from the text; the pages' programs were neither read nor run. While I was working the coordinator passed on that both pages have one writer, so a slip in `weave_B` §5 or §7 would carry over. I went through those two sections a second time as if new, and tested the rows by program (§4). Nothing was found.

## 1. `weave_B.md`, what was worked out

* **§3.** Balance after a plain stage; the sums of P, P⁻¹ and of one reversed line. Lemma 2: 2 + 2(k−1) turns, doubled, plus one = 4k+1. In (b) a free z exists because at most w−3 positions are settled. (w−2)(8k+2)+2 ≤ 10kw.
* **§4.** Fan: starts of the rows, both halves of the table, places 2h(h−1) to 2h(h+1)−1 without a gap, the pairing y ↔ 2h−1−y carried from h to h+1, the replaced last stage, (∗). Lemma T: the smallest new place is exactly F. It does not ask the two parts to have the same first side.
* **§5 (read twice).** The digit identity for ε = 1, 0, −1.
  * *5.1:* sums q…3q+b, then q+b…3q+b; balance after both stages; the used positions differ (two highest digits 1,1 against 2,2); v's own strands go to positions with highest digits 2,2, so never to a leaf's position 0…b−1.
  * *5.1′:* the leaves are on different arcs by (∗).
  * *5.2:* images w−5, w−4, w−6, w−2; the two exchanged sums; 9δ stays inside the digits from 2 on.
  * *5.3:* w+2 edges with sums q…3q+2; every position below is used once, position 0 twice; balance after both stages.
  * *5.4:* both lines have sums 4…12, each position above and below once; 4–5 and 3–7 are joined, 1 and 2 begin arcs.
* **§6.** The count 1+Σ(d−2). Lemma 3: all cases, also three or more odd nodes, and exactly one odd node.
* **§7 (read twice).** Arcs used ≤ 2L; B; the choice of s; the side of T₂. The parity argument also holds when T₂ is a single leaf (degree sum 1, odd). **All special nodes but one leaf in one part:** Lemma 3 for the other part only says "the centre is that leaf"; the first part still has a leaf, so its z exists.
* **§8.** Each of the three cases with its lengths and its number of free values (at least 24mD each time); the turned-over reading for S in T₂; H ≥ 34m+5 strands; arcs of S are there whenever they are asked for. The equations count strands correctly at both ends of an interval.
* **§§9, 10.** Sequences, parity, and the order L⁶·log L of the remark.

## 2. `spread_B.md`, the places the brief asked about

1. **Batches.** *Excluded translations:* one for each pair (strand begun in the batch, needed position), so at most t·t′ ≤ w/4. Right. *Can a needed position trace back to a strand that has ended?* No: every position of a row in balance carries exactly one strand; followed upwards it reaches either the first row of the batch or a node of the batch where it began, and the second is what the translation excludes. Two needed positions never lead to the same strand, because every strand at a needed position ends there (or becomes a strand of v, which counts as begun). *Sides:* every translation is possible in 2 and in 3 stages (Lemma T2), so either side can be had. Number of batches ≤ √w/20+1: right.
2. **Rows 5.3.** Edges so far ≤ (w+w/80)·h, so fewer than 0.13w arcs are longer than 8h; their strands and the special ones are at most 0.285w < w/3; one line is free of them. Among its three cyclic pairs at most one is a single arc. Digit 0 of q is 1, so q+1 has no carry. 18h: right, see §3 (b).
3. **Height.** (√w/20+1)(40k²+3)/w = 7.35 at k = 5 and falls by a factor ≤ 0.84 for each k. Sum 12.5w < 13w.
4. **Shares.** The first gift cannot overshoot (R+9.5h+2R+5h < 80R). The arcs cannot run out: with all arcs given, exactly m−1−i caps are left, and what is left has at most (m−i)(2R+5h) edges, less than the later stretches need. This covers the last stretches and very unequal lengths; only λ_j ≥ 80R is used. The caps left for S_m are exactly (c_m−1)/2. The shares: 77.2 for i < m and 78.2 for S_m, so > 77.
5. **Passing on.** S_i and S_(i+1) together keep their number of strands, so F_j is unchanged for j ≠ i, and F_i grows by 2(r−r′). Two pairs give exactly 2e_i, also for e_i = 0 and for i = m−1. Differences ≤ 0.6048R+1 ≤ 0.606R.
6. **Room and open rows.** At least 90h−h−w > 0 positions. An open row is at least K+3 after the start u of its period, so at least 2 stages lie between the sorting and the first exchange row; between later ones at least 2 as well; the last one ends by the next period.
7. **16 strands.** S gives in one row of each of its two pairs with the next stretch and one of each of its two pairs with the one before: 4 rows, 16 strands. It never has fewer than 69 strands, so 33 arcs at the start of the period. *Giving and receiving in one zone:* the arcs received began in the period, and those are never used in it. *No cycle:* the 16 strands lie on 16 different arcs, and the other end of each is not used in this period.
8. **Lemma S.** Layers: 2k−1, same directions for the three parts. The table of six steps followed for all nine positions by hand. A line that is not waiting and gets the swap becomes waiting; only the line with all other digits 2 can remain. Swaps left over: conjugated to the end, even in number since every turn is even, at most 2k−2, so at most 2k−2 3-cycles. (2k−1)(6k−5)+(2k−2)(4k+1) = 20k²−22k+3.
9. **Constants, in order.** w ≥ 243, L ≤ m ≤ w/80; K = 40k²+2; h = 13w; V ≤ 17w; N > 15,600w²; U/w ≤ 14.3w; R > 15,585w > 1000h; λ ≥ 80R. No circle: each depends only on earlier ones and on N, λ. *Smallest case* m = 3, k = 5: all hold. *Largest* m = √N/30000: only m ≤ N/λ ≤ w/80 is used, and it holds.
10. **Theorem 11′.** It uses W§§3–7, §§1, 3 (without batches), 4 and 6, and not Lemma S, Lemma T2, batches or zones. Height ≤ 18.1kw. The two shortest arcs have ≤ 2.2h each. N ≥ 33,000kw² against (20,000k+20.4k+1)w². Room 16mD ≤ 7kw needs k ≥ 4, and k ≥ 5. Right.

## 3. Words to add to `spread_B.md` (nothing else)

* **(a) §3, batches,** after "they come from different positions there": *"for every strand standing at a needed position ends in that row (or enters v, and its continuations count as begun); so it is needed once only."* The page claims this without the reason. The translations are chosen row by row, from the first to the last.
* **(b) §3, 18h.** The two arcs are measured *before* the two plain stages, so the new arc has at most 16h edges plus those of the two stages and of the row itself. These belong to the "2h afterwards": the joined strands grow by at most 3, and the fan alone has used w−1 of the h stages. So 18h is right; "when it was made" should read *"when it was chosen"*.
* **(c) §5, zones.** The same reason as in (a) for "they are 4g different positions".

## 4. Own check

[`check_long_stretches_fresh/`](check_long_stretches_fresh/), about four minutes: `sh notes/proofs/check_long_stretches_fresh/run.sh`; [output](check_long_stretches_fresh/run.out).
* [`rows.py`](check_long_stretches_fresh/rows.py), w = 9, 27, 81, 243: the digit identity for every δ; every row 5.1 (430) and 5.2 (225) of the allowed sizes, 5.3, 5.4; translations in 2, 3, 4, 7 stages; Lemma S step by step on 275 permutations (most stages for w = 243: 646, bound 1000).
* [`tree.py`](check_long_stretches_fresh/tree.py): **whole trees the way of §§2–6** (Lemma 3, batches of up to 4 rows, rows 5.3, shares, zones with up to 9 exchange rows). 28 trees, 3 to 8 leaves, w = 81 and 243, N from 2.3 to 22 million: all 28 right in [`final.cpp`](check_long_stretches_fresh/final.cpp), which sees only the edges and the wanted tree. No length was corrected. A damaged tree is refused.
* *Narrower than the page:* the shares are 9 to 118 and R is about 27 to 135 heights of the upper part, not 1000h; rows 5.3 take the line whose longest arc is shortest; exchange rows are placed by trial.

**Prior work.** I know of nothing to add. Zhang and Younso were not opened, and nothing is taken from them.

## 5. Own lead: short stretches of one edge are free at most nodes

The stretches of one edge that hang at a branch node need no strand at all.

> **Lemma (written by this reader, read by nobody else).** *In row 5.1 the node v at q can get any number c ≥ 0 of further leaves, without limit.* Its edges: q → i for 0 ≤ i < c; the old edges p → P(p) become p → c+P(p); q → c+w+i for 0 ≤ i < b.

*Proof.* The sums are q, …, q+c−1, then q+c, …, 3q+c, then 3q+c+1, …, 3q+c+b: each once. The next row has w+b+c numbers; its positions 0, …, b+c−1 are leaves, the first c of them at v; position p ≥ b+c goes to P(p−b−c), sums q+b+c, …, 3q+b+c. This is the second stage of 5.1 with b+c in place of b, so the row after it is in balance. All strands stand where they would stand without the c leaves. ∎ (The same works for a centre v in 5.1′.)

**What it would give.** Let T′ be T without some of its pendant leaves, N′ the edges of T′. Call the nodes that lost leaves special too, even if they have only two neighbours in T′ (such a node is a row 5.1 with a = b = 0). *If all stretches of T′ between special nodes are at least 30000·√N′ long, T′ has at least 3 leaves, and every node that lost leaves has an **even** number of neighbours in T′, then T has an α-labelling,* however many leaves were removed: they may outnumber T′. The even degree keeps the node out of the pairs of row 5.2 (their nodes have odd degree). An odd node is also fine whenever Lemma 3 does not put it in a pair. The constants seem to hold: with n such or branch nodes, Σ(d−1) = L−2+n ≤ m, below the 2L used in §3; and s is chosen for N′.

*Checked:* 675 rows, and 15 whole trees (up to 1,215 leaves at one node, 13 of them with leaves added), all right ([`lead_patch.py`](check_long_stretches_fresh/lead_patch.py)). The added leaves were at branch nodes of T′, odd ones not in a pair included; nodes with two neighbours in T′ and a centre v with added leaves were not built.
*What stops it:* two nodes in a row 5.2. Counting the sums shows that c₁ and c₂ large leaves at positions r₁, r₂ need c₁(r₁−q)+c₂(r₂−q) to stay bounded, so in one row only a node at q can have arbitrarily many. A second route for pairs, or for a node of T′ with one neighbour (a broom's end), is the next question.
