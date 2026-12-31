# Referee A: NO_STARS.md, sections 1 and 2 (31 Dec 2026)

**Verdict. Theorem 1 stands. Theorem 2 stands.** No gap found in either proof. The repairs below are to the wording around them.

Own programs: [`t1.py`](work_no_stars/t1.py), [`t2.py`](work_no_stars/t2.py).

## Theorem 1: stands

Line by line.
* **Places.** Table and places agree. φ₀ sends different s ≥ 12 to disjoint sets; the image of [12, ∞) is all numbers ≥ 36 except 37. So it splits off E and can be iterated.
  After K steps what is left is {3^K s + 2r : s ≥ 12}. Because 3^K is odd, block s−1 spills the odd offsets into block s for s ≥ 13, so exactly the odd offsets in [12·3^K, 13·3^K) are left unused by the leftover, as stated. Edge and node counts agree (12.5·3^K − ½ edges, 14·3^K − 1 nodes).
* **First digits.** "x is used at level k with digit t iff ⌊x/3^k⌋ = t" holds in both directions: the level uses the whole interval [tq, tq+q), and within one level the digits on one side are distinct (low 4, 15, 17..27, 30; high 7..20). Two levels k < k+m give t' = ⌊t/3^m⌋. All quotient chains are right; none returns to the list. Start nodes, all quotients included, miss both lists.
* **Sides apart at the smallest N.** max low + max high ≤ 52·3^(K−1) − 2 < 60·3^(K−1) for K ≥ 1; for K = 0 it is 16 < 20.
* **Program.** Built from the table and checked from the definition (nodes, numbers, lengths, exact place set, node count) for K = 0..10 at N = 20·3^K, and at larger N: all pass. Controls fail as they should (leaf digit 30 → 28; edge low 15 → 16; edge high 20 → 19; first star shifted by one).
* **Slack (optional).** N ≥ 20·3^K can be lowered to N ≥ 52·3^(K−1) − 1 (K ≥ 1), or 17 (K = 0); one less fails (K = 0, 1, 4, 6). The 12-fold "leaves" need not be leaves of the tree: distinct neighbours with no further edge among the parts is all the proof uses. "No other edge between the parts" cannot simply be dropped (an extra edge's length is not controlled).

## Theorem 2: stands

* t(x) + t(y) ≤ z: all three cases right. Concavity gives φ(a)+φ(b) ≤ 2φ((a+b)/2), monotonicity then ≤ 2φ(z/2); z/2 ≤ N/2 is in the domain. For z = 2j+1 ≤ N−1, j+1 ≤ N/2. Both sums (N odd and even) are right; difference −φ(⌊N/2⌋) both times.
* **Program.** The min(t, X) cases generate all allowed φ (both sides are linear in φ), so checking every X checks every φ. All graceful labellings of trees with 2 to 10 nodes (N = 1..9), and 3,000 random graphs with one edge of each length up to N = 120: no violation; equality occurs.
* **Controls.** φ = t² (convex) is violated from N = 4; concave but not monotone φ (decreasing, or up then down) is violated from N = 5. So concavity and monotonicity are both needed.
* **Can be dropped:** "linear between whole numbers". Only values at whole numbers appear on either side, and the piecewise linear interpolation of a concave non-decreasing φ is again one.
* **Can be weakened:** "tree". The proof uses only: N edges with lengths 1..N, numbers 0..N each on one node. Any such graceful graph will do. (φ(0) = 0 is a normalisation; without it the right side is −φ(⌊N/2⌋) − φ(0).)
* **Equality for φ(t) = t** holds exactly when every edge has one end ≤ N/2 and the other ≥ N/2 (checked on all the above).

## Small repairs (wording, not the theorems)

1. **§0 item 2 overstates Theorem 2.** "Nodes with many neighbours must sit nearer the two ends than leaves do, at every distance" is not what is proved, and is false as read. N = 6, edges 0–6, 0–5, 1–5, 1–4, 2–4, 3–4 (graceful): the only node with 3 or more neighbours is 4, at distance 2; the leaves 2, 3, 6 are at distances 2, 3, 0, average 5/3. Such cases occur for N = 6..9. Say instead: "for every X, the sum of (degree − 2)·min(distance from the nearer end, X) is at most −X: on balance, high degree sits near the ends."
2. **§0 item 1** should name the whole supply: the two neighbouring nodes (5 and 6 further leaves suffice), the 12-leaf stars, **and (3^K−1)/2 single edges**, with no other edges among them. "Exactly the longest lengths" also uses those few shorter lengths (the theorem says so). The same conditions apply to "closes the exact part of statement A".
3. **"Why two neighbours"** is right for a star standing on its own (centre at 0, leaves on the D highest numbers, no other edge at the centre). If the centre has one more edge, it can take place D to a neighbour that has further edges, and the argument no longer applies as written. The remark is not used.
4. §2 "What it says" is labelled as a reason, not a proof; I did not treat it as a claim.

Sections 3 to 7 were not refereed.

## Prior work (a short web search, read as summaries; no paper opened beyond one abstract page)

* **Theorem 2.** The case φ(t) = t is the usual bound |x − y| ≤ |x − N/2| + |y − N/2| summed over edges (total length at most Σ deg·distance from the middle); I regard it as folklore from memory, and found no page stating it for graceful trees. The general concave form, or the min(t, X) form, was not found. Searched: degree and end-label necessary conditions for graceful trees; bandsize and gracesize; maximum linear arrangement bounds ([abstract of 2312.04487](https://arxiv.org/abs/2312.04487): no such bound on that page). Erdős–Hell–Winkler on bandsize remains unopened (as `LITERATURE.md` records). Rosa's parity condition is a different statement (mod 2).
* **Theorem 1.** No tripling construction of stars covering the longest lengths was found. Nearest named area: perfect systems of difference sets (Bermond, Kotzig, Turgeon), which were not opened; that is where a reader of the literature should look. Skolem/Langford: nothing seen, as in [our note](../../../notes/lit_two_stars_31dec.md).
