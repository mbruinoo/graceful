# Brief: referee A for sorting and Theorem 10 (31 Dec 2026)
**Page:** [`SORTING.md`](../../src/blurred/SORTING.md) on top of [`WEAVE.md`](../../src/blurred/WEAVE.md) (its clean proof is being written; take Theorem 8 as after [A2](../../tools/meet/referee/weave_A2.md)). **Claim:** degrees at most Δ, all stretches ≥ C·L², n ≥ C·L⁵: α-labelling. **Model:** Sonnet, programs first; the stronger one only if you report a place you cannot decide.
**Do:**
1. Lemma 12 by hand, line by line (the plan is the helm's, so be hard on it): Hall layers with an odd number of digits; collecting odd blocks when the two digits of t's block and digit i change from layer to layer; leftovers moved through odd layers; every number of stages from 20k²+2 on. The "8 steps" with your own program; try to give the bounded number by hand (any bound is good enough).
2. Lemma 13 by hand and by program for all j < k ≤ 7: sums, degrees, balance after it, no cycle.
3. §3, the four questions of §5. Then **program it**: exact planning, no correction at the end, own code or grown out of [`build8.py`](../../tools/meet/referee/work_weave_A2/build8.py) (say which), own final check of whole trees; 3, 4 and 5 leaves, seams p = 0 / 1, λ_S/R near 3/4 and 5/4.
4. The count of strands for H: is w ≥ 40m² with n ≥ C·L⁵ enough *in every row*, also in the rows of Lemma 13 and inside the upper parts?
**Report:** `tools/meet/referee/sorting_A.md`: stands / with these words / breaks here.
