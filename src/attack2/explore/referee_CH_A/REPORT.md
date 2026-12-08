<!-- Helper hand-back, saved verbatim by the coordinator. -->

**Verdict: no gap.** I found no gap in Theorem CH (`/home/user/graceful/src/attack2/explore/transfer2/PROOF.txt`). The band lemma it rests on (`/home/user/graceful/src/attack2/explore/arms/PROOF.txt` §1 (a)–(e)) is used correctly and its hypotheses are met. Every step checked out line by line, and my own independent script found 0 failures in about 9,000 random instances. This is one referee's report. Under CLAUDE.md the theorem becomes Proved only when a second independent referee also finds no gap.

**Statement checked.** Take labels 0..n with c = 0 and centre degree d = 2p+1. The centre's neighbours are s_t = n − t/2 for even t and (t+1)/2 for odd t, with s_0..s_{k−1} the arm vertices and 1 ≤ k ≤ d. The pool starts as P_0 = W = [p+1, n−p−1]. At each step t, the vertex s_t keeps a set K_t ⊆ P_t, and what it passes on, P_{t+1} = P_t \ K_t, is symmetric about (s_t + s_{t+1})/2. The last arm keeps everything, so P_k = ∅. Claim: removing the arm leaves in increasing K(z) = |r_z − (n − τ_z)/2| (ties in any order) leaves a graceful placement after every removal, once labels are compacted, and ends at the star with c at 0 and leaves 1..d.

**Line-by-line findings**

- **Lemma Z(b):** |s_{t−1} − s_t| = n − t holds for even t ≥ 2, for odd t, and for t = 0 with s_{−1} = 0. At t = 0 it needs W symmetric about n/2, which is true because (p+1) + (n−p−1) = n.
- **Lemma Z(a):** correct. It uses the fact that P_t ⊆ W lies strictly between the two blocks, so lengths measured from s_t are distinct. The reflection maps P_{t+1} onto itself and preserves the length set.
- **Lemma S:** correct. y′ = 2Z_t − 1 − y lies in R_{t+1} ⊆ R_t, and reflecting about Z_t gives y + 1. It only needs t ≥ 0; the stated restriction t+1 ≤ k−1 is harmless.
- **Lemma R:** correct, including b = a+1. Every application of S stays within the steps 0..k−1 where it is valid. It holds across arms and across types, which is how §3 and §4b use it.
- **Position formulas and (P):** T-leaf w = n − τ/2 − r, B-leaf v = (τ+1)/2 + r, and v − w = (r_v − Z_μ) + (r_w − Z_μ) with 2Z_μ = n − μ. All verified.
- **§3 (i) and (ii):** correct. The strict inequalities τ′ − τ > (τ′ − τ)/2 hold because τ′ > τ.
- **Band lemma (e) orientation:** I re-derived it from (a) and (c). For a B-leaf v and a T-leaf w, w must go first exactly when P(v|w) fails, which is when [w < v] and [r_w < r_v] agree, i.e. (w − v)(r_w − r_v) > 0. This matches the text.
- **Pivot algebra (4a):** −(a+b)(b−a) = a² − b². There is no tie because a + b = v − w ≠ 0 and a ≠ b.
- **Step 4b:** μ − α = (β−α+1)/2 and β − μ = (β−α−1)/2. The factorisation gives (A − B − (β−α)/2)(A + B − 1/2). The sign argument in both cases (r_e < r_l, and r_e > r_l via Lemma R) is correct.
- **Ties in K:** r − Z_τ lies in ℤ + (n−τ)/2, so leaves of different τ parity can never share a value of K. Ties do occur within one type: in the paper's example, leaves 3 and 7 are both 2, both T.
- **Band-lemma hypotheses:** bottom block 1..p, top block n−p..n (q = p+1), arm-leaf lengths exactly p+1..n−p−1, and every arm leaf joined to its arm vertex. All met; arm vertices with K_t = ∅ simply act as centre leaves. §5 needs only (b)–(e); criterion (f) is not used.

**Corrections needed:** none of substance. One optional wording fix: the hypothesis of Lemma S can be weakened to t ≥ 0. §6 (the gaps G1–G3 about which labellings the theorem covers) is about scope, not correctness, and should stay as written.

**Independent test** (my own chain construction from §0; does not use `chain.py` or `tlib.py`):
- **Construction:** points whose mirror image is not in the pool are kept as forced. The other mirror pairs are kept by one of four strategies: none (forced only), all, half, or a random probability. The final arm takes everything.
- **Checks per instance:** the chain is graceful; no K tie across types; for B–T pairs (up to 60 sampled leaves per instance, n ≤ 200), "must go first" computed from the definition of brackets passing over equals [K smaller]; removal in K order, testing gracefulness (lengths exactly 1..m) after each deletion and compaction; the end state is the star.
- **Sizes and runs:** 20–300 vertices. `check.py` seeds 1–5 gave 200 + 4×1500 instances, and `extremes.py` gave 3000. All had 0 failures.
- **Extreme cases covered:** 870 instances with an empty kept set before the last step (size-0 arms), 638 with everything kept by the first arm, 1303 with k = 1, 665 with p = 0, and 302 with an empty band.
- **The check can fail:** removing in decreasing K, or in random order, failed in 200 of 200 instances.
- **Paper's example:** the n = 10 example is graceful, and its K values (5:0, 6:1, 4:3/2, 3:2, 7:2, 8:5/2, 2:3) match the text.

Files are in `/home/user/graceful/src/attack2/explore/referee_CH_A/` (not committed):
- `/home/user/graceful/src/attack2/explore/referee_CH_A/check.py`
- `/home/user/graceful/src/attack2/explore/referee_CH_A/teeth.py`
- `/home/user/graceful/src/attack2/explore/referee_CH_A/extremes.py`
