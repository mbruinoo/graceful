<!-- Helper hand-back, saved verbatim by the coordinator. -->

Verdict: one gap. Theorem A, exactly as written in PROOF.txt, overclaims for even k.** The construction there does give a buildable placement for every β ≥ 1, s ≥ 1, k ≥ 1. But when k is even, c ends up at label s, not at label 0. For odd k (any β) I found no gap. The even-k gap can be closed with a recipe of the same kind (below), and the existing chain argument covers it with w = p.

**The gap (severity: the statement is wrong for even k; the buildability part is fine).**
- §3 grafts the extra arm u onto the odd core using Theorem G's end insertions. Theorem G says nothing about where c ends up.
- To give u its leaves while u sits on the top label, each leaf must go in at gap 0, the bottom end, which shifts every label up by one. After s of them, c sits at label s. Inserting at an interior gap doesn't help either: by Lemma IC it would need the brackets crossing that gap to be an upper interval with u as receiver, which the construction doesn't arrange.
- My replay confirms it: in all 716 even-k cases (β ≤ 5, s ≤ 7, k ≤ 40, plus large cases), c is at label s. arms/recipe.py `general()` does the same (`lab[v] += s`).
- verify.py never checks where c is, so the 1446-case replay could not catch this.
- The claim itself looks true. I searched every graceful labelling with c at 0 for F(1,1,2), F(2,1,2), F(1,2,2), F(3,1,2), F(2,2,2), F(1,3,2), F(1,1,4), F(1,4,2), F(2,1,4) and F(1,2,4), and each has a buildable one (`evenk.out`). The even-k band solutions in arms/bandsearch.out also pass my checker with c at 0.

**Repair (I checked it by hand and by computer).** For k = 2p, put:
- c at 0;
- B_1..B_p at 1..p;
- the centre leaf at m−p, the lowest label of the top block;
- T_τ at m−p+τ for τ = 1..p;
- m = (s+1)k + 1, q = p+1;
- the band p+1..p+sk as s copies of the word `T_p … T_1 B_p … B_1`.

Then:
- T-leaves have λ = (s−j)k + 2 − 2t (t = 1..p), which are all the even values of J_{s−1−j}.
- B-leaves have λ = (j−1)k + 2t − 1 (t = p+1..2p), which are all the odd values of J_j. So the labelling is graceful.
- Conditions (i) and (ii) hold.
- A = (j+1)p and L = (s−1−j)p + c with 0 ≤ c ≤ p. The centre/half-length argument of §2(iii) goes through word for word with w = p.
- For β > 1, add the extra centre leaves by top insertions, each joined to the vertex at 0. That keeps c at 0, and Lemma IC (i) is all it needs; Theorem G isn't required.

My own search over every word and every slot for the centre leaf (k = 2, 4, 6, all s ≤ 4) found this to be the only band layout of that form that works (`evenword.out`). It passes graceful, F-shape, buildable and c = 0 for all 700 cases with β ≤ 5, s ≤ 7, even k ≤ 40, and for (1,2,200), (3,5,100), (1,9,100), (2,1,500). For β = 1, k ≤ 16 it also passes the band criterion (i), (ii) and chain (`evenfix.out`).

Alternatively, weaken the statement for even k to "buildable placement, with c at label s". The odd-k core and the β > 1 grafting are fine as they stand.

**Checked step by step, no gap found:**
- **Band lemma (a)–(f):**
  - (a) and (b) need p < v ≤ m−q; that holds.
  - (c) is exactly Lemma LR.
  - (d): positions keep their order, only brackets longer than r_v shrink, and the result is again a band placement. Arms left without leaves become block leaves, and the end state is a nested star.
  - (e): all three pair types are correct, and for a B–T pair exactly one direction holds.
  - (f): the interval formula (min(A,L), max(A,L)] uses only (ii) and is right. The removal order in (iii) is valid. The chain is also necessary for removing all band leaves, though the proof doesn't need that.
- **§2 labelling:**
  - Lengths: I re-derived λ for both leaf types.
  - J_h parity: both ends of J_h share a parity because k is odd.
  - Gracefulness: c-edges are 1..p and p+sk+1..m.
- **§2 (i), (ii) and the chain:** A = (j+1)w; L = (s−1−j)w + c with c ∈ [0,w]; e = 2j+2−s, so A − L = ew − c. Real intervals are nested iff |c1−c2| ≤ |D1−D2|, and every case analysed (same j; different j with e1 ≡ e2 mod 2, both signs alike or mixed, e1+e2 = 0, ≥ 2 or ≤ −2) holds. Nested real intervals give nested integer sets.
- **Edge cases:**
  - k = 1 (p = 0): there are no B-leaves, so the chain holds trivially.
  - s = 1: fine.
  - k = 2: core k0 = 1.
- **Theorem G hypotheses:** the core is buildable, m ≥ 3, and z = c sits at 0. The grafted caterpillar gives exactly F(β,s,k).

Cosmetic only: w, c and v are each used for two different things in §1–2. In (d), "the final placement" means the given one.

**Computation (my own code, written from the definitions; no reuse of verify.py or recipe.py):**
- `sweep.py` → `sweep.out`: the PROOF.txt recipe and §3 graft. Buildability is checked by greedy peeling with Lemma LR, using a fast test that I cross-checked against the direct definition and, on 29 small cases, against an exhaustive search over all removal orders (no reliance on the diamond lemma there).
  - 1429 cases (β ≤ 5, s ≤ 7, k ≤ 40) plus 7 large ones up to m ≈ 1090: all graceful, all F(β,s,k), all buildable, 0 bad.
  - c is not at 0 in exactly the even-k cases, where it is at label s.
- `bandbreak.py` → `bandbreak.out`: 40,000 random graceful band placements (two seeds), each testing (c), (e) and the interval formula directly.
  - In all 20,795 cases with (i), (ii) and chain, the placement was really buildable, and the proof's explicit removal order passed Lemma LR at every step.
  - No counterexample to criterion (f).
  - Controls show the hypotheses are needed: (i) failing with chain holding gave 940 cases, none buildable; (i) and (ii) holding with the chain failing gave 83, none buildable.

Nothing was edited in arms/ and nothing was committed.

Files are in /home/user/graceful/src/attack2/explore/referee_arms_BR/:
- core.py
- sweep.py, sweep.out
- bandbreak.py, bandbreak.out
- evenk.py, evenk.out
- evenword.py, evenword.out
- evenfix.py, evenfix.out
