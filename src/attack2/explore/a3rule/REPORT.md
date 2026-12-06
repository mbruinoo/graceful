<!-- Helper hand-back, saved verbatim by the coordinator. -->

**No formula found.** I did not get an explicit A = 3 core for any infinite class of J. I worked only on route (1), the a3family "version A". Route (2), two-sided or q = 2 skeletons, was not attempted in the time box.

**Where things stand.** For J = 8k with k even, a3family/design.py already makes everything explicit except one piece: the hubs (three blocks), every hub→leaf pair (including the two hooks 14.5k−2 → 7.5k−6 and 15.5k → 9.5k−2), and therefore the forced left-end set P(k). The single open piece is:

> Find a Skolem sequence of order 8k on [0, 16k−1] whose left-end set is exactly
> P(k) = [0,4k−1] ∪ [6k,7.5k−7] ∪ [7.5k−5,8k−2] ∪ {8.5k−4, 9k−3, 10k−1} ∪ [12k,14k−2],
> so the right ends are
> R(k) = [4k,6k−1] ∪ {7.5k−6} ∪ [8k−1,12k−1] \ {8.5k−4, 9k−3, 10k−1} ∪ [14k−1,16k−1].

A closed form for this sequence alone would finish the A = 3 rule for J ≡ 0 (mod 16), using the reduction in a3family/REPORT.md §1–3 (argument written, not refereed). This is the cleaner target than version B, which has two open pieces: the Skolem completion and the 2k−2 H2 pairings.

**Partial structure found, by CP-SAT at k = 8 (block sizes written as formulas in k)**
- **Compatible with a completion (feasible at k = 8):**
  - α = (14k−2−i, 14k−1+i) for i < 2k−1. Odd differences 1..4k−3; rights [14k−1, 16k−3]. Feasible on its own at k = 8, 10, 12.
  - B1 = (8k−2−i, 10k+i) for i < k/2+4. All of the piece [7.5k−5, 8k−2] goes to the bottom of [10k, 12k−1], with even differences 2k+2..3k+8.
  - α + B1 together is feasible at k = 8, 10, 12.
  - Also feasible alone at k = 8: (62,65,4), (62,70,8) and (62,80,8), i.e. blocks out of [55,62].
- **What the remainder looks like after α + B1:** the rights 16k−2 and 16k−1 must take left ends from {8.5k−4, 9k−3, 10k−1}. The left ends [0, 4k−1] and [6k, 7.5k−7] then have to cover [4k, 6k−1], 7.5k−6, [8k−1, 10k−2] minus holes, and the top of [10k, 12k−1].
- **Still fragmented:** with a run-maximising objective (45 s), the leftover breaks into about 16–17 runs at k = 8 and k = 12, and the runs do not line up between the two values of k. So the remainder has not stabilised.

**Dead ends (all CP-SAT results at the k stated)**
- **Natural blocks that admit no completion (INFEASIBLE at k = 8):**
  - (4k−1−i, 4k+i), odd 1..4k−1, i.e. [0, 4k−1] reflected straight into [4k, 6k−1];
  - (4k−1, 9k−2+…) and (4k−1, 8.5k−3+…) from the top of [0, 4k−1];
  - every block from the top of [6k, 7.5k−7] into [8.5k−3, …], [9k−2, …] or [10k, …];
  - (8k−2, 14k−1, 8), i.e. [7.5k−5, 8k−2] into [14k−1, 16k−1].
- **α together with β = (4k−1−j, 4k+1+j), even 2..4k−2:** INFEASIBLE at k = 6, 8, 10, with or without also fixing 10k−1 → 16k−1 and 9k−3 → 16k−2.
- **B2 = (8k−2−i, 9k−2+i) with α:** INFEASIBLE at k = 8 but feasible at k = 10 and 12, so it is not uniform in k.
- **Unconstrained run-maximising search on the whole Skolem piece:** 16 runs at k = 6 and 21 runs at k = 8, with no visible pattern.

**Verification tooling (checked ranges are Observations)**
- **treecheck.py:** my own checker, written from the tree definition and sharing no code with the searches. It checks the shape S(J,3,M), that labels 0..m and lengths 1..m each appear once, that the centre is 0, and that lengths strictly decrease along every path away from 0. It builds the Lemma 22.1 labelling for q = 1 and q = 2 directly from (p_d, h_d, f_d).
- **What it passed:** I ran it and coord_core.ok on the stored a3family cores (certs_Py.jsonl), J = 32, 64, …, 224:
  - treecheck: q = 1 with M = 1..7, and q = 2 with M = 2..7;
  - coord_core.ok: q = 1 with M = 1, 2, 5, and q = 2 with M = 2, 3, 6.
  - All passed.
- **Not reached:** with no formula, the requested check up to J ≥ 2000 was not run.

**Suggested next step.** Fix α + B1. Make the run objective consistent across k by rewarding agreement with the previous k's runs, rescaled, rather than the raw run count. Alternatively, choose the hooks in design.py differently so that [0, 4k−1] can reflect cleanly; that reflection is infeasible with the current hooks.

All files are in /home/user/graceful/src/attack2/explore/a3rule/. Nothing was committed and nothing outside this folder was edited.
- sk_struct.py: Skolem-with-prescribed-left-ends model plus run objective.
- fixtry.py, blockscan.py, combo.py, combo2.py: the experiments above.
- treecheck.py: independent checker.
- verify_certs.py: runs both checkers on the stored cores.
- skA_k6.json, skA_k8.json: Skolem completions of P(k) at k = 6 and 8, with no clean structure.
