# Referee A on EXACT_SPLIT.md (31 Dec 2026)

**Verdict: stands, small repairs.** Theorem B, Theorem A and the lower bounds hold as far as I could attack them. No step fails for large cut trees.

## First gap: no steps (section 3, first paragraph)
"If N ≤ log₂ n put all of T′ into U below; every claim then holds with no pieces." With no pieces there are **no steps**: the filling lemma has nothing to fill, the leaves at U get "one lone box over all steps", which is empty, and S_i is undefined. Time would not run. (The same hole referee C found in below_half.)
*Mend, one line:* when S = 0 skip the filling; time is [0, n′] and the leaves at U are spread evenly over it, half to each side (rate 1). Slots and tags then agree as in the lone stretch, and the rest of the count is unchanged with |U| = N. Say it for S = 0 in general, not only for N ≤ log₂ n (I did not find S = 0 with N > log₂ n, and did not prove it impossible).

## Smaller
- Theorem A, "Setting": the s core edges inside an end must have lengths exactly 1..s (the cross edges then fill s+L+1..n−1). "s core edges stay inside one end" does not say it.
- When C = 0, ω = 0 and the coordinate "leaves/ω" must be read as 0.

## Section 8, point 1 (matches crossing step i): holds
The number of straddling matches is |min(A,m) − min(B,m)| ≤ |A − B|, with A, B the low-hub and high-hub leaves before i and m the number of matches. After whole pieces |A − B| ≤ 6ω by the signs; inside a piece the two partial counts differ by at most that piece's leaves, ≤ ω. So ≤ 7ω. This holds for any tree shape in any parents-first walk. The unmatched rest is ≤ 6ω, so the identity (1 − c_U/n′)S_i = (i−1) + b_i ± Kω follows (K = 14 is enough). The bound on Δ also checks: m̄ ≥ 1 and ω ≤ 2C/E with k ≤ N.

## Section 8, point 2 (rounds of the cut): holds
- Parts cut in one round are disjoint, so there are at most (leaves present)/ω = E leaf cuts per round, also when C < E.
- A part cut in an earlier round is a separate component and is examined again on its own. After round 1 no component has more than X nodes, so node cuts total ≤ N/X.
- A repeated round means C fell below half; C starts below n and stays ≥ 1, so there are at most log₂ n + 1 rounds.
- On stopping, ω = C_before/E ≤ 2C_now/E, or C = 0. Every new component hangs by its top node at U.

## The rest, read by hand
Both stretches (slot laws, shifted by |U| like the tags); exactness of the rates; the counting lemma's split (piece edges in G, at most X open; leaf and contact edges compared by count; child-in-U edges given up); contact slots on both halves, x ≤ n/2 and x ≥ n/2; point 3 (the real length moves by at most 2δ). Theorem A's proof and both lower-bound arguments of section 1 and section 5 are right.

## Programs (`work_split/`, written from the text; nothing large saved)
`run.py` (with `attack.py`): cut, Grinberg–Sevastyanov order and Bárány–Grinberg signs as algorithms, step-order matching, own Newton filling, simple rounding (not Beck–Fiala), numbering checked one-to-one. 280 cases per mode, N ≤ 300, 21 with S = 0.

| largest seen (in units of ω unless said) | normal | match reversed | no signs | no order |
|---|---|---|---|---|
| crossing matches (bound 7) | 1.26 | 2.75 | 1.10 | 1.32 |
| identity deviation | 1.27 | 2.22 | 4.28 | 1.52 |
| piece start off, in Δ·n′/k | 1.34 | 2.75 | 4.24 | 4.37 |
| low minus high contacts | 5 | 5 | 299 | 5 |
| error / (√(N log₂ n) + log₂² n) | 0.18 | 0.57 | 1.32 | 1.46 |

The controls move as they should, apart from crossing matches, which at these sizes stays small in all modes.
`hunt.py`: 212,021 random cuts, at most 5 rounds, |U| at most 0.49 of the stated bound, no bound broken; hill climbs on leaf counts reach 1.04ω crossing, 1.48ω leaf difference, 1.07ω identity deviation.
`thmA.py`: Theorem A's split built in fractions, exact in all 600 cases meeting the condition; section 5's bound never above an LP optimum (250 random draws, positive in 207 of those run); path cores 30 and 60 give lower bound 15.24/28.18, LP 15.84/30.30, twice average 16/31; stars on number 0 give 18 and 38.

**Not checked:** the constants; the rounding lemma was read, not run; the tables of section 4 were compared with their output file, not rerun; `two_ends.py` not rerun; the core-120 row not recomputed; section 6 (leads) and novelty not assessed.
