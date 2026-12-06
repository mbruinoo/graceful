<!-- Helper hand-back, saved verbatim by the coordinator. -->

I did not find a q = 1 family for stem length A = 4. I did find an explicit core with two leaves per hub (q = 2) for every odd J ≥ 5, which gives S(J,4,M) for every M ≥ 2. Its formulas are below, with a written argument for each hypothesis. Status: argument written, not refereed; computer-checked for every odd J ≤ 5001 (hypotheses) and odd J ≤ 1001, M = 2..20 (trees).

Combined with the stored q = 1 cores (J = 3..22, 24, 26), S(J,4,M) has a growth placement with the centre at 0 for **every odd J ≥ 3 and every M ≥ 2**. This includes J = 23 and 25, where the q = 1 search had timed out. Even J ≥ 28 stays open for every M. M = 1 is still known only at J ≤ 26 (except 23, 25).

All files are in /home/user/graceful/src/attack2/explore/a4family/. Nothing else was edited, nothing was committed, and no binaries or logs are left.

**1. The q = 2 family (J odd, k = (J−1)/2)**

Both core leaves are on the hub's side, so s = 2J, T = 2J, B = 4J, K = 4J.

For stem j = 0..J−1:
- path: u1 = J−1−j, b2 = 2j+1, u3 = 2J−1−j, b4 = J+1+2j
- offset: δ = 3J−j
- co-lengths: u1 = J−1−j, u1+b2 = J+j, b2+u3 = 2J+j, u3+b4 = 3J+j

The co-lengths fill four complete layers, the first in reverse order.

Each hub gets one odd leaf (odd coordinate 2J+1+2t, odd length) and one even leaf (even coordinate, even length):

- **J ≡ 1 (mod 4):**
  - Odd leaf: t = 2j for j ≤ k, length J+2j; t = 2j−J for j > k, length 2j−J. These are all odd lengths 1..2J−1, all pointing up.
  - Even leaf: 2·F1(k+1+j), where F1 is Family 1 of Theorem 20.8 (hub set [k+1, 3k+1]), used as it stands.
- **J ≡ 3 (mod 4)** (hooked):
  - Odd leaves: j < k: t = 2j+1 (lengths J+2..2J−1); j = k: none; j = k+1: t = 0 and t = 2 (lengths −1 and 3); j ≥ k+2: t = 2(j−k) (lengths 5..J).
  - Even leaves: twice a new "reverse-hooked" pairing R on [1, 2J]. Hubs are [k+1, 3k+1]; hub 2k+1 = J gets two leaves and hub J+1 gets none. Let s = (k−1)/2.

    | block | hubs h | leaf R(h) | lengths |
    |---|---|---|---|
    | A | k+1 .. k+s+1 | 2k+1−h | odd 1..k |
    | B | k+s+2 | 3k+s+3 | J |
    | C | k+s+3 .. 2k | 2k+2−h | even k+3..2k−2 |
    | D | 2k+1 | 1 and 3k+2 | 2k and k+1 |
    | E | 2k+3 .. 2k+s+2 | 6k+5−h | odd k+2..2k−1 |
    | G | 2k+s+3 .. 3k+1 | 6k+4−h | even 2..k−1 |

    The leaves are exactly [1, k] ∪ [3k+2, 4k+2], and the lengths are 1..J once each. It also works at J = 7.

**Argument for each hypothesis of Lemma 22.1:**
- **T:** u1 runs over [0, J−1] and u3 over [J, 2J−1].
- **K:** the four co-length layers above are [0, 4J−1].
- **P:** δ runs over [2J+1, 3J] = [s+1, s+J]. The slots b4+δ = 4J+1+j run over [B+1, B+J].
- **O:** u3 − u1 = J > 0 and b4 − b2 = J > 0. There are no opposite leaves.
- **B:**
  - b2 gives the odd numbers in [1, 2J−1], and the odd leaves give the odd numbers in [2J+1, 4J−1].
  - b4 gives the even numbers in [J+1, 3J−1].
  - The even leaves are 2·([1,k] ∪ [3k+2, 4k+2]), i.e. the even numbers in [2, J−1] ∪ [3J+1, 4J].
  - Together that is [1, 4J].
- **S:** odd lengths are 1..2J−1 once each. For J ≡ 3, hub J+1 carries the −1 and the 3, and its even part has no leaf. Even lengths are 2·(1..J).

Checks:
- Hypotheses for every odd J ≤ 5001 by two separate checkers: my `check.hyp` and the older `stems3/verify_core.py`.
- The tree definition checked directly (labels 0..m once, lengths 1..m once, shape S(J,4,M), lengths strictly decreasing away from label 0) for every odd J ≤ 1001 and M = 2..20, with 0 failures.
- The tree checker also passed all 22 stored q = 1 cores at M = 1..7 and caught the corrupted copies I fed it.
- Files: `family_q2.py`, `check.py`, `verify_family.py`. Rerun with `python3 -B verify_family.py 5001 1001 20` (about 75 s).

**2. Where q = 1 stands**

These are partial and mostly computer findings, kept to guide a further attempt.

- **Identities** for q = 1 with every leaf on the hub's side: Σb2 = J², Σb4 = 2J², and the upward leaf lengths sum to exactly J. So nearly every leaf hangs below its hub.
- **Two impossibility arguments**, written by hand and short:
  - No core has every leaf on top (s = 0). P forces Σb4 = 2J², but J distinct values in [1, 2J] sum to at most (3J²+J)/2. In general s ≥ (J−1)/2.
  - Hubs always lie in [J+1, 3J−1], since b4 = slot − δ. So any leaf in [1, J] hangs from a hub in [J+1, 2J] with a distinct length ≤ J. Summing, at most (2J+1)/3 such leaves exist, which forces |B2 ∩ [1, J]| ≥ (J−1)/3. As a consequence, the q = 2 bottom "b2 = all odd numbers below 2J" is impossible for q = 1 when J ≥ 4: the even leaves 2, 4, … would need even lengths summing to J²/2, but at most J(J+2)/4 is available. This is exactly why the q = 2 construction does not carry over.
- **Layered q = 1 is impossible** (solver). With co-lengths in four layers, the problem reduces exactly to a choice of two hub-like sets, B2 = J + D1 and H = 2J + D2 (D1, D2 sets of distinct displacements of permutations), plus a leaf pairing. CP-SAT found it infeasible for J = 6 and 8..13. Dropping the leaf condition S makes it feasible, so S is the obstruction. Allowing some leaves on top: infeasible for J ≤ 11 except J = 7.
- **What q = 1 solutions look like** (solver optima, Observation for the J listed only):
  - u1 = [0, J−1] is infeasible for J = 8..16. But one value can be swapped out and one larger value in, and that is feasible.
  - Requiring u1 = i, u3 = J+i on as many stems as possible gives exactly J−2 such stems for J = 9, 10, 11, 13, 14, 16. The two exceptions always swap: (a, c) and (J+a, J+c).
  - Requiring (u1, b2, u3) = (i, 2J−1−2i, J+i) gives exactly J−4 regular stems for J = 12..15.
  - The fewest co-lengths outside their layer is 6 at J = 8, 9, 10, 12 (best found; the proven lower bounds are 3–4).
  - So a "layered plus a few hooks" q = 1 family looks plausible, but I did not find the hooks' rule or an explicit leaf and hub rule for the regular stems.

**3. Dead ends (kept)**

- **Simple pattern guesses** (CP-SAT, J up to 16–20): u3 = u1+J; u3 = u1+1; b4 = 2·b2; b4 = b2+J. All infeasible, mostly instantly.
- **Hub set fixed to J+1, J+3, …, 3J−1:** infeasible for J = 5..9 and timed out for J = 10..14.
- **The fourth co-length forced into its top layer:** infeasible for J = 6 and 8..10, with timeouts above.
- **Two groups of stems, each layered in its own blocks:** all 70 block orders are infeasible at J = 12, for group sizes 6/6, 8/4, 9/3 and 10/2.
- **Doubling a core** (two cores interleaved by parity): impossible by parity, because the first co-length equals u1.
- **Even J with q = 2** stays open:
  - The layered framework still works, and P is automatic there with δ = J+1+u3.
  - But for even J the hub set must contain both parities, so the leaf problem does not split into two pairings.
  - The set choice b2 = odd numbers below 2J, H = 2J + (even numbers −(J−2)..J−4, plus {1, J−3}) gives solvable leaf pairings for J = 8..16 (not J = 6). The solutions are irregular, and the one block pattern I took from J = 12 is infeasible at J = 16, 20 and 24.
- **Literature:** none was searched for this family. Family 1 is reused from Theorem 20.8; the table R is new here.

**Next step:** write R and the J ≡ 3 odd-leaf rule into the README's Theorem 20.8 style for a referee. For even J, find a closed rule for the two-parity hub set; the regularity-maximising scripts `q2even4.py` and `q2even6.py` are where to start.
