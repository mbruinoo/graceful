# Referee A on `src/gracious/CONSTANT.md` (bounded degree, n >= C(Δ)·k) — 30 Dec 2026

**Verdict: stands.** I found no gap in §0–§6. The repairs below are wording only. Model: Sonnet, first referee pass.

## Read only (argument checked by hand)
CONSTANT.md; `notes/proofs/step_B_30dec.md` (§1 convention); `BOUND.md` §2 and §9, which §0 and §6 rely on. `check_constant.py` was not opened or run, so the claims of CONSTANT §7 are unchecked. Prior work was not checked.

| point attacked | outcome |
|---|---|
| Convention | Signed top − bottom, as in step B §1; used consistently. |
| §2–§3 repeated pieces | At most N(Δ, s) rooted shapes; fewer than 2k per shape are left over, so \|W\| <= f + n/(s+1) + 2ksN <= 2εn once n >= 4ksN/ε. s, N, ε depend on Δ only, so C does not depend on k. |
| Lemma A | Right for both parities. |
| §2, §4 sum condition | gcd(g, values on E) = gcd(k, all c_a), which is 1 in case B (merged −8, leaf −1 or −3) and irrelevant in case A (constant 0). The twin argument gives a uniform z_a on F. When k < 2f no value is forbidden at all, which is consistent. |
| §4 loads | Overshoot in one greedy step (h = 0, or equal lengths at one node) stays inside λ + f(Δ+3). |
| §5 | Holds. μ <= n/(10⁴k) + const uses Δ >= 2 (Δ = 1 is trivial). |
| Lemma B | Holds, including p' inside an over-full pattern and two pairs gaining the same pattern. |
| §6 case B | a_y >= 8, b_l >= 16 suffice: at most 2 units go to J, 8 to moves, 4 to the reserved doubles (even k, tops 2v coincide in pairs). Parity of t1 matches the sum condition; exactly one move count works for even k. After the last swap both leftover classes have size and sum 0 mod k. |
| Small k, small factors | No parity or sum obstruction beyond condition (C), which is met. |

## Run (my own programs, `work_constant/`)
- `refA.py`, `main.py main` (`main.out`): §0–§6 on whole trees, recounted from the definition. **100 of 100 succeed**, no retries: paths, caterpillars (1 and 3 leaves per spine node), complete binary, random max degree 4, subdivided binary (even and odd legs), 8-leg spider, combs with long teeth, even-leg teeth; k = 2, 3, 4, 6, 8, 9, 12, 16, 24, 25; 40,000 to 100,000 nodes; both cases.
- `lemmas.py` (`lemmas.out`): Lemma A for all k <= 1500; §6 case B on skewed wanted counts not from trees, k = 2..20, 24, 25, 30, 32: 90 of 90.
- Controls (`ctl.out`, `lemmas.out`): all copies numbered alike fails every time; no last swap fails in case B on trees and 56 of 66 abstract runs (case A does not use it); random values on F fail when they miss the sum (they can hit it by chance, with odds about g/k).

**What the runs do not show.** s is 5 to 8, not about 10⁶Δ³; §4 takes the least-loaded value rather than any value below λ. A run with the text's λ also passes, but at these sizes λ forbids nothing much, so it tests little. The size C is never reached; the bounds that need it (§3, §5) rest on the hand check.

## Small repairs
1. "the order of k is now right": no lower bound n >= ck is known (the conjecture would give every size). Say "linear in k".
2. §6 case B leans on BOUND §9 steps 4–8, a section marked superseded. A clean version should write them out, with b_l = M_l − 2s0, and the check that 16 doubles-units suffice.
3. §4: say once that for a merged node "number it puts on T" means both z and z + h, and that loads count only nodes of W.
