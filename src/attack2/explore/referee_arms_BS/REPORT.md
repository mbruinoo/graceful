<!-- Helper hand-back, saved verbatim by the coordinator. -->

Verdict: one gap, major for the stated theorem. Everything else checks, but "c at 0" is not derived for even k.**

**Gap 1 (major): "buildable placement with c at 0" is not derived for even k (k ≥ 2).**
- Section 3 builds even k by grafting the caterpillar c–u onto the odd core F(1,s,k−1). u gets s leaves.
- The only available insertions put u's leaves at the bottom end (gap 0). That shifts c from label 0 to label s. Top insertions would attach to c, not u.
- README Theorem G only says "buildable" for the grafted tree. "z stays at 0" is promised only for the twin step, and the caterpillar step uses end insertions at both ends.
- My implementation of the graft (`graft.py`) gives a graceful, buildable placement of the right shape F(beta,s,k). But c ends at label s ≥ 1 in all 72 even-k cases checked (beta ≤ 3, s ≤ 4, k ≤ 12), not at 0.
- The statement may still be true. An exhaustive search found a buildable placement with c at 0 for all 13 small even-k cases I ran: (beta,s,k) = (1,1,2), (2,1,2), (1,2,2), (3,1,2), (2,2,2), (1,3,2), (1,1,4), (1,4,2), (3,2,2), (2,3,2), (2,1,4), (4,1,2), (1,5,2). The search is exhaustive over graceful labellings with c = 0 and tests buildability by removal. It stops at the first buildable placement found. So it is evidence, not a proof.
- Larger even cases (1,2,4), (1,1,6), (2,2,4), (1,3,4) were still running when I stopped. The job may still be running in the background and writes to `/tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/tasks/bdu2hq2uo.output`. It stops itself at 30 min.
- What PROOF.txt does establish for even k is buildability, without "c at 0".
- Fix: state the even-k case as "buildable" only, or find a construction that keeps c at 0. If a downstream use needs c at the end, that use is not covered for even k.

**Everything else I checked, with no gap found (minor remarks only)**
- **Section 1 (peeling criterion), every sub-claim derived.**
  - (a), (b), (c): the band-leaf removability criterion follows from Lemma IC. I treated each pair type separately.
  - (d): invariance under removal holds.
  - (e): for a B-leaf and a T-leaf, exactly one of P(v|w) and P(w|v) holds. The B,B and T,T pairs are symmetric.
  - (f): the I(v) formula is correct. The chain order is valid: when v_a is removed, exactly I(v_a) is gone among the T-leaves, and each T-leaf removed has P(t|B) for every B still present.
  - The star endpoint is nested, so buildable by Lemma IC (iii).
- **Section 2, labelling.** It is graceful for all s, p and k = 2p+1, including k = 1 (p = 0, no B-leaves), k = 3 and s = 1.
  - The T and B length formulas, the J_h parity partition and the c-edge lengths all re-derive correctly by hand.
- **Section 2, chain condition.** The A, L, e, c, D algebra and the nested-intervals criterion |c1−c2| ≤ |D1−D2| are correct. All four sign cases of e are covered, using that e1 and e2 have equal parity so |e1−e2| ≥ 2.
  - Numerically, I(v) = (min(A,L), max(A,L)] with 0 ≤ c ≤ w holds for s ≤ 7, p ≤ 24.
- **Section 3, odd k.** Adding beta−1 leaves by top insertions keeps c at 0 and is graceful. c has a removable leaf (the label-m leaf), so Theorem G applies.
- **Section 3, Theorem G hypotheses.** The core is buildable by Section 1, and m ≥ 3 ≥ 2.
- **Minor remarks:**
  - "Lemma LR" is named without a pointer, though it is just Lemma IC applied.
  - The PROOF.txt header says "Replay: recipe.py / verify.py"; my checks do not rely on them.
  - The remark that beta = 0 is not covered is correct.

**Own checks** (from definitions only, no code reused from `arms/`; files in `src/attack2/explore/referee_arms_BS/`):
- `check.py`: builds the Section 2 labelling and verifies:
  - gracefulness, connectivity and the F(1,s,k) shape;
  - (i), (ii) and the chain of the I(v) sets, computed by definition;
  - a full peel in the proof's order, with every removal validated by the Lemma IC definition, ending at the nested star at 0.
  - It passed for s ≤ 6 with k ≤ 61, s ≤ 12 with k ≤ 13, and s ≤ 3 with k ≤ 121.
- `formula.py`: checks the closed form for I(v), A, L and c.
- `graft.py`: Section 3 recipe for beta ≤ 3, s ≤ 4, k ≤ 12. All results are graceful with the right shape, but c is at 0 only for odd k.
- `even0.py`: the exhaustive search for even k described above.
