<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Referee O: a4family/REPORT.md §1 (the q = 2 core for A = 4, every odd J ≥ 5)

**Verdict: no gap found** in any hypothesis of Lemma 22.1, in either sub-case, for general odd J ≥ 5. So by Lemma 22.1, S(J,4,M) has a growth placement with the centre at 0 for every odd J ≥ 5 and every M ≥ 2. I checked this by hand for general J (argument below) and with my own code, written only from the REPORT text and the README. I did not read any helper .py file.

The core is a single core for J = 5 and J = 7 as well; neither needs special data. J = 3 is outside the claim and does fail the formulas: in table R at J = 3, block B and block D both land on hub 3. The report's combined statement "every odd J ≥ 3" covers J = 3 only through the stored q = 1 core.

### Per-hypothesis verdicts (both sub-cases)

| Hyp | J ≡ 1 (mod 4) | J ≡ 3 (mod 4) |
|---|---|---|
| T | no gap | no gap |
| K | no gap | no gap |
| P | no gap | no gap |
| O | no gap | no gap |
| B | no gap | no gap (hooked stems k and k+1 included) |
| S | no gap | no gap (the −1 and 3 on one hub are consistent) |

### The general-J argument, written out to check by hand

Notation: J is odd and k = (J−1)/2. Stem j runs over 0..J−1, with u1 = J−1−j, b2 = 2j+1, u3 = 2J−1−j, b4 = J+1+2j and δ = 3J−j. Both core leaves sit on the hub's side, which is the bottom. So T = 2J, B = 4J, s = 2J and K = 6J − 2J = 4J.

**(T)** u1 fills [0, J−1] and u3 fills [J, 2J−1].

**(K)** The co-lengths are u1 = J−1−j, u1+b2 = J+j, b2+u3 = 2J+j and u3+b4 = 3J+j. These are four disjoint layers that together make [0, 4J−1].

**(P)** δ fills [2J+1, 3J] = [s+1, s+J]. The slots b4+δ = 4J+1+j fill [B+1, B+J].

**(O)** c3 − c1 = J and c4 − c2 = J. There are no opposite leaves.

**Key identity.** b4 = 2(k+1+j). So stem j's "even part" is hub h = k+1+j in a pairing on [1, 2J], with h running over [k+1, 3k+1]. An even leaf 2x has length 2|h − x|.

**Odd leaves.** Each odd leaf sits at 2J+1+2t, and its signed length (leaf − hub) is J − 2j + 2t.
- **J ≡ 1.**
  - For j ≤ k, t = 2j, which gives t = 0, 2, …, 2k and lengths J+2j, i.e. J..2J−1.
  - For j > k, t = 2j−J, which gives t = 1, 3, …, 2k−1 and lengths 2j−J, i.e. 1..J−2.
  - So t covers [0, J−1] once, and the lengths are all odd numbers 1..2J−1, all positive.
- **J ≡ 3.**
  - For j < k, t = 2j+1, which gives t = 1, …, 2k−1 and lengths J+2+2j, i.e. J+2..2J−1.
  - Stem j = k has no odd leaf.
  - Stem j = k+1 has hub 2J+2 and gets t = 0 and t = 2. Its leaves are 2J+1 and 2J+5, with signed lengths −1 and +3.
  - For j ≥ k+2, t = 2(j−k), which gives t = 4, …, 2k and lengths 2j−2k+1, i.e. 5..J.
  - So t covers [0, 2k] once, and the absolute lengths are all odd numbers 1..2J−1.

**(B)**
- b2 gives the odd numbers in [1, 2J−1]. The odd leaves give the odd numbers in [2J+1, 4J−1].
- b4 gives the even numbers in [J+1, 3J−1].
- The even leaves are 2·([1, k] ∪ [3k+2, 4k+2]). That is the even numbers in [2, J−1] ∪ [3J+1, 4J].
- Since J and 3J are odd, these sets together make exactly [1, 4J].
- Leaf counts per stem: for J ≡ 1, every stem has 1 odd + 1 even leaf. For J ≡ 3, stem k has 0 odd + 2 even (R-hub 2k+1 = J), stem k+1 has 2 odd + 0 even (R-hub 2k+2 = J+1, which has no R-leaf), and every other stem has 1 + 1. So every hub has exactly q = 2 core leaves.

**(S)** The odd lengths are 1..2J−1 once (shown above). The even lengths are 2·(pairing lengths) = 2·{1..J} once. Together that is [1, 2J] = [1, s].

**Family 1 at J = 4s+1** (k = 2s). I recoded it from the README table and checked it for general J: hubs [k+1, 3k+1], leaves [1, k] ∪ [3k+2, 4k+2], lengths 1..J. At J = 5 it reproduces the README's explicit data (3→2, 4→9, 5→1, 6→8, 7→10).

**Table R at J ≡ 3** (k = 2s+1). Within each block, the hub goes up by one as the leaf goes down by one.

| Block | Hubs | Leaves | Lengths |
|---|---|---|---|
| A | [k+1, k+s+1] (s+1 hubs) | [s+1, k] | 2h−2k−1: odd 1..k |
| B | k+s+2 | 3k+s+3 = 4k+2−s | J |
| C | [k+s+3, 2k] (s−1 hubs) | [2, s] | 2h−2k−2: even k+3..2k−2 ((k−3)/2 = s−1 values) |
| D | 2k+1 | 1 and 3k+2 | 2k and k+1 (k+1 is even) |
| E | [2k+3, 2k+s+2] (s hubs) | [4k+3−s, 4k+2] | 6k+5−2h: odd k+2..2k−1 (s values) |
| G | [2k+s+3, 3k+1] (s hubs) | [3k+3, 4k+1−s] | 6k+4−2h: even 2..k−1 (s values) |

- **Hubs:** the ranges are consecutive and disjoint. Their union is [k+1, 3k+1] ∖ {2k+2}, with 2k distinct hubs and 2k+1 leaves.
- **Leaves:** {1} ∪ [2, s] ∪ [s+1, k] = [1, k]. Also 3k+2 ∪ [3k+3, 4k+1−s] ∪ {4k+2−s} ∪ [4k+3−s, 4k+2] = [3k+2, 4k+2].
- **Lengths:**
  - odd: 1..k (A), k+2..2k−1 (E), 2k+1 (B);
  - even: 2..k−1 (G), k+1 (D), k+3..2k−2 (C), 2k (D).
  - That is each of 1..J once.
- **Small cases:**
  - J = 7 (s = 1): C is empty (hub range [7, 6]). The data are 4→3, 5→2, 6→13, 7→{1, 11}, 9→14, 10→12, with lengths 1, 3, 7, 6, 4, 5, 2.
  - J = 11 (s = 2): C is a single hub, 10→2, length 8.
  - J = 3 (s = 0): B and D collide on hub 3, so the table fails there. Not claimed.

### Wording fixes for the report

1. "Each hub gets one odd leaf … and one even leaf" is true only for J ≡ 1. It should say that for J ≡ 3, stem k gets two even leaves and no odd one, and stem k+1 gets two odd leaves and no even one.
2. State the stem ↔ R-hub map for J ≡ 3 too: the even leaf of stem j is 2·R(k+1+j), where k+1+j = b4/2. At present this is written only for Family 1.
3. "hub J+1 carries the −1 and the 3" is ambiguous, because coordinate J+1 is b4 of stem 0. Better: "stem k+1 (hub coordinate 2J+2, R-hub J+1, which has no R-leaf) carries odd leaves 2J+1 and 2J+5, signed lengths −1 and +3." Also say that "lengths" in the odd-leaf rule are signed (leaf − hub), and that "all pointing up" holds only for J ≡ 1.
4. For R, "Hubs are [k+1, 3k+1]" should read "hubs [k+1, 3k+1] ∖ {2k+2} carry leaves (2k+1 has two)". The table also needs Theorem 20.8's empty-block convention, because C is empty at J = 7. Block letters skip F (A–E, G); this is cosmetic.
5. Say that the J ≡ 3 rule needs J ≥ 7, since the table fails at J = 3.

### Machine checks (own code)

All of these come from `python3 -B run.py 4001 301 12` (about 35 s), with 0 failures:
- **Hypotheses (T, B, S, K, P, O):** every odd J in [5, 4001], 1999 values. The same run also checked the pairing structure of Family 1 and R (hub set, D's two leaves, leaf set, lengths) and the report's stated signed odd-leaf formulas, stem by stem.
- **Tree definition:** labels 0..m once, lengths 1..m once, shape S(J,4,M) rebuilt from the edge list alone, and lengths strictly decreasing away from label 0. Checked for every odd J in [5, 301] with M = 2..12, plus M = 50 and 100 for J ≤ 61: 1697 placements.
- **Negative controls:**
  - 3000 single-coordinate corruptions: all caught by both the hypothesis checker and the tree checker.
  - 3000 leaf swaps between stems: the hypotheses never survived, and there was never a case where the hypotheses held but the tree check failed.

### Files

All in /home/user/graceful/src/attack2/referee_stems_O/; nothing else was edited and nothing was committed.
- `/home/user/graceful/src/attack2/referee_stems_O/core_q2.py` — Family 1, table R, the odd-leaf rule, the core generator
- `/home/user/graceful/src/attack2/referee_stems_O/lemma.py` — hypothesis checker, Lemma 22.1 construction, direct tree check
- `/home/user/graceful/src/attack2/referee_stems_O/run.py` — driver and negative controls
