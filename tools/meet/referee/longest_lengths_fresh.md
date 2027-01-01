# Fresh reader: the rewritten steps of statement A (`notes/proofs/longest_lengths_B.md`)

1 January 2027 UTC. Brief: `notes/briefs/2027-01-01_longest_lengths_fresh.md`. An AI reader.

**Verdict: no gap found in steps 3, 6, 7, 8 or in the size n₀. Statement A survived as written.** Steps 1, 2, 4, 5 were taken as used, per the brief (the constructions of step 2 were re-checked in passing). No repair is needed. One sentence could be fuller (step 6 (ii), below). Dankelmann's paper could not be opened.

## By step

| step | finding | by |
|---|---|---|
| 3 | L_I(P) ≤ J^k·2^(2c−1)·n·(n−k−1)! ≤ C₁n(n−k−1)!, as c ≤ k ≤ J and each factor of (n−r)!/(n−k−1)! exceeds n/2 (n > 4J−2). For d ≥ k, d^k ≤ (k^k/k!)·d(d−1)…(d−k+1). e^k·C₁ + (k−1)^k ≤ (4eJ)^J + J^J ≤ (12J)^J. | hand; machine: the inequality for C₂ at every k for J < 30, at k = 2 and J for J to 399 |
| 6 (i) | Right. The node of largest degree in the image takes one of q+1 roles; each further node has at most d(z) choices. | hand; machine |
| 6 (ii) | Right. A stretch is a component of T minus the branch nodes; each has its own edge to a branch node, so there are at most X₁. Bare images lie in [2(n−b−qX₁), 2n], b the number of branch nodes. Lower side: N(K,T)−N(K,P) ≥ −2b−2qX₁ ≥ −(2/3+2q)X_q. Upper side: ≤ 2q + (q+1)X_q ≤ (8/3)q·X_q. Both are within 4qX_q. K not a path: N(K,P) = 0 and N(K,T) ≤ (q+1)X_q. X_q ≤ M^x·X_k in both ranges of q. **Wording:** the sentence giving "at most 4qX_q" states the bare count and leaves the (q+1)X_q images through a branch node to the sentence before; half a line would join them. | hand; machine: all 435 trees of 2 to 11 nodes, all 13 trees K with 1 to 5 edges, k = 2 to 6, intermediate bounds included. The largest difference was 0.09 of the bound |
| 6 (iii) | Right: Σd^q ≤ M^x·Σd^k ≤ M^x·C₂n, and 2n is below the same bound. | hand |
| 7 | Right. Disjointness expands over graphs G and factors over the components of G. A tuple is a one-to-one map of the glued graph K, including maps meeting in several nodes (all identified at once; coinciding edges merge, so K has at most e_β edges). G connected forces the images' union to be connected, hence a subtree. The coefficient of K is a sum over connected G inside the graph of which pieces meet, so it does not depend on T, and the absolute values total at most Bell(r_β)·2^(\|β\|(\|β\|−1)/2). The bounds on W_β follow from 6 (ii), (iii) with q ≤ e_β. | hand; machine: all 47 trees of 2 to 8 nodes, forests P2+P2, P2+P3, P3+P3, P2+P4, P2+S3, P3+S3, P2+P2+P2, P2+P2+P3 (Pm a path of m nodes, S3 the star with 3 edges): the glued-tree combination equals W_β by definition, and the sum over set partitions equals the count with disjoint images; λ_β and the edge bound hold |
| 8, excess | Σx_β ≤ max(Σe_β − k, 0) = s, however many blocks exceed k. | hand; machine for k ≤ 8, s ≤ 7 |
| 8, error terms | Changing one factor at a time: X_k·M^s·n^(c′−1), times (2/n)^(s+c−1), is X_k·(M/n)^s·n^(c′−c). It is at most X_k·M/n both for s ≥ 1 (M < n) and for s = 0, c′ < c (M ≥ 1). A block whose trees K have more than k edges can occur only with s ≥ 1, and its factor M^(x_β) is inside M^s. | hand |
| 8, what is left | s = 0, c′ = c: all blocks single, W = N(H), one pair per D_i, sign +, each piece at most k edges, positive weight. Each difference is ≥ 0. The star, and for k ≥ 4 the broom, are connected with weight 1. Σ(d−1)(d−2) ≥ (2/9)X₂; Σd(d−1)(d−2) ≥ (2/9)X₃; for k ≥ 4 a branch node adds at least 2d^k/k^k. So c₀ = 2·m^(−m) holds. | hand; machine: these bounds on the trees above and 300 random trees of 12 to 24 nodes |
| A₀ and logarithm | Forests ≤ 2^(J(J+1)/2); partitions ≤ J^J; ∏λ ≤ (2J)^(2J)·2^(J²/2); Σ4e_β ≤ 8J; ∏(e_β+1) ≤ 2^(2J); 2^(s+c−1) ≤ 2^(2J); C₂^(c′−1) ≤ C₂^J. M ≤ (C₂n)^(1/2), so the difference is positive once n > (A₀C₂^(1/2)/c₀)². The logarithm: the terms beyond J²(1+log 12J), divided by J², are below 9.1 (largest at J = 2, about 8.95), and 13 − log 12 > 9.4. Strict, so n ≥ (2^14·J)^(2J²) suffices. It also covers steps 1 and 4. | hand; machine for J = 2 to 399 |

Not tested by program: the inequality of step 8 as a whole (its sizes are out of reach).

## Dankelmann, doi 10.1016/j.dam.2011.02.010

**Not opened.** Neither the paper nor its abstract was read in its own words. Crossref and OpenAlex returned records without an abstract; Semantic Scholar says the publisher withholds it. The publisher's hosts, core.ac.uk and the University of Johannesburg's repository page are outside this session's network settings. OpenAlex marks the article free to read at the publisher ("bronze"), so a person with a browser can probably open it.

What was seen, second-hand only: a search tool's paraphrase of the abstract and Semantic Scholar's machine summary, both saying that sharp upper and lower bounds on the number of pairs at distance exactly k are given in terms of order alone, and of order with radius or diameter. Neither states a formula, so **whether it contains "at least n − q pairs at distance q" is not known**. The subject is exactly that of step 5, so it stays the likeliest place for it. A search summary also reported that a paper on counting paths in perfect trees (arXiv 1711.08555, not opened) cites Dankelmann for such bounds.

## Programs

[`longest_fresh_check/run.sh`](longest_fresh_check/run.sh): python3 only, one thread, a few seconds. `step7.py` (partition formula), `step6.py` (step 6 and the lower bounds of step 8), `size.py` (constants), `common.py`. **All pass.** Written and run before reader B's check was opened. Reader B's `check_longest_lengths_B/run.sh` was then run and passes.
