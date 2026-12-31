# Referee A2 on "almost every tree is graceful": sections 3, 4 and 5

[Brief](../../../notes/briefs/2026-12-31_almost_all_referees_A.md) · [page](../../../src/blurred/ALMOST_ALL.md) · 31 Dec 2026 · programs in [`work_almost_A2/`](work_almost_A2/)

## Verdict: sections 3, 4 and 5 **stand after repairs**. No gap found.

Seven repairs, written out below. R1 is the one that matters: as printed, one error term would destroy the stopping-time argument; the correct term follows in two lines from the page's own tests. None needs a new idea. This takes §1, Lemma 1 and Lemma 2 (L1)–(L4) as given (they are A1's), and the three Proved pages as stated.

## Repairs

**R1 (§3, Laws; needed).** The page says a given hook edge takes a free length ℓ with probability ι(ℓ)H(ℓ)/h ± O(**eP/n**). With that error the relative drift of ι(ℓ) is P·e·k\*/n; summed over the hooks this puts a power of n into the exponent: e ≤ δ₀·exp(K₁·P·ε), useless. It also contradicts the next display, where K₁ is a constant. *Correct:* the neighbour is on x with probability (c(x)ι(x)/m)(1±O(e)); the hook then takes e with α(x,e)ι(e)ι(ℓ)/(hook test at x), and that test is 1±e. Summing over |x−e| = ℓ gives (ι(ℓ)/h)·(test "at ℓ, for hooks")·(1±O(e)) = ι(ℓ)H(ℓ)/h ± O(e/h), because that test has *absolute* error e and ι(ℓ) ≤ 2/κ₀. As h is a constant share of n, no P occurs. For a hook place: ι(e)/h·(1±O(e)), purely relative. So K₁ depends on ε, η, κ₀ only, and the display holds. (Same line for inner edges: ± O(e/m), as printed.) *Bookkeeping, but the proof fails without it.*

**R2 (§3, follower tests; needed).** At the end a number cannot carry a slot *and* be free: V(x)ι(x) = 0 always, although it starts at ρc(x) > 0. Likewise V(x)² is not balanced to first order. The base's drift computation needs different elements in a term. So: *leave out every term in which a slot value equals a number value, or an element occurs twice.* For S0 and (S2′)–(S4′) each such coincidence is one linear equation in the parameters, never an identity (checked by hand for the switch and for lists of 40; also by program), so it costs O(1) of n, or O(n) of n², terms. In (S1) it is automatic, since J(x→x) does not exist. *Bookkeeping.*

**R3 (§3, H_ℓ(g)).** With a factor ι(|x−g|) the test must run over *ordered* pairs (x the upper node), halved; otherwise it is not symmetric and is not the law of an edge below a touching node. Its start value is again I(ℓ), since |x−g| < 3N/4+1 is free. The base's excluded lengths ℓ = g, M−g are indeed no exception here: the start is not random, and "number y" and "length y" are different elements. *Bookkeeping.*

**R4 (§3, after the last piece).** "A constant share of n choices, of either parity" for the other spares is not one of the listed tests. Add for every x and each parity: (1/n)Σ_y 1[parity]·ι(y)ι(|x−y|) over 0 < |x−y| ≤ N/2. It starts at a constant and has weight 1/n, so it is followed like the others. The spares number O(n^(1−c₂/2)) and spoil O(1) choices each. *Bookkeeping.*

**R5 (§4, (S4′), ranges).** The sentence "a₂, y₁ are middle numbers moved by at most N/8", so outside the front's cells, is false for y₁ = a₁−t: a₁ can be N/8, and t = N/8 gives y₁ = 0. (The program finds such cases at once.) *Repair:* for t > 0 take t ≤ N/16; then y₁ ≥ N/16 > 31U, because 31U ≤ 10.4εn. A constant share of t remains for *every* pair in the ranges, which is what "switchable" needs. *Bookkeeping.*

**R6 (§4, (S3′), ranges).** "All chosen numbers in the middle" is false for f′ = u′±q and f = p±u: with u′ near an end and q small they can lie in the front, and at the other end p+u can reach it. *Repair:* take q (a length) in [N/16, N/8]; in the other cases leave out the at most 31U values that hit the front, out of about N/8. *Bookkeeping.*

**R7 (Theorem 3, constants).** From [switches_B](../../../notes/proofs/switches_B_31dec.md), Lemma 2 gives C·P⁵ for slots, numbers and short lengths. The step to long lengths costs (2P/n)·3·(PnQ + 2n·CP⁵Q), so P⁶ in all, and Lemma 1 there ends with max|f| = O(P^(−2)). The page's P⁷ and P⁹ are weaker and also suffice. (S0) is a hypothesis for the short lengths, and is used so in step 3. *Bookkeeping.*

## What was tried, point by point

**Section 3 against the base.**

| base | here | result |
|---|---|---|
| §3 S, pieces | u, v and all their inner neighbours added, then common ancestors | ≤ 2 edges to S per piece, to different nodes; no piece at u, v. A hook is a leaf of what is left, so never in S and always the lower node |
| 6.1(a),(c),(d) | weights ≤ P/n by (L3) | word for word |
| 6.1(b) | new item: hook with place *and* length | right: its neighbour has ≤ 2 possible numbers (4 for a single edge with both ends), so P²/n². If the neighbour is in S: τP/n, and there are only |S|n^(c₁) such pieces |
| 6.2 | π = cι/m, W symmetric, F_x = 1±e | word for word; uses c ≥ κ₀ |
| 6.3 | inner edges | R3; for hooks R1 |
| 6.4 | separate clocks μ, σ, σ′ | the drops of A, B, 1−σ are exactly the rates, whatever the order of hooks and inner nodes in the tree |
| 6.5 | Σk\*/(h(1−σ)) ≤ ln(1/β)+o(1) for each kind | exponent −γ+K₂c₂+2K₁c₂, right |
| 6.6, Lemma 4 | not needed | right: start error is O(\|S\|P/n) only |

*Order of constants:* δ → ε, η, κ₀ → K₁, K₂ (K₂ also counts the 90 factors) → c₂ → c ≤ 10^(−6), c < c₂/50 → c₁ < c/100 → n₀. Not circular, after R1. *Which star goes where:* every star place has 12 leaf numbers, all stars are alike, so any star may take any place; the set of numbers and lengths of the front does not depend on it. *Front in the tree:* its condition "no other edge among these nodes" holds.

**Spares and parity.** Open places: at least n^(1−c₂/2−c₁)·const choices against O(n^(1−c₂+c₁)) spoiled. |A| = |Y| = |𝔻| is exact: nodes without a number = free numbers, and each such node has one edge without a length; the extra waiting leaves of the other spares keep this. The parity display is right with the full degree, slots counted with multiplicity. The last q has degree 2, so weight 3: its parity decides; its own waiting leaf is included. The later changes are O(n^(−c₂/2+90c₁)) in each test, below P^(−10) = n^(−10c).

**Theorem 3.** Every use of (S0)–(S4) in switches_B §§3–5 was compared. F and Y\* have no long length; the private lengths of a switch, e in (S3′), and p, q may be long, and nothing needs otherwise. (F-a) covers long even elements, (S3′) long odd ones. (S4′) is needed for lists of one and two of both parities (Lemma 2) and is stated so. A trivial k fixes the same constant for long and short lengths, so the kernel does not grow. The counts of (F-c) are upper bounds and stay. (S3′) for long u: p at the end of u′, q between: lengths ≤ N/2, f and f′ even; right in all four cases, and for two long ones (both ends of p, q at one side) as well. That argument needs (L4) for F₁ and F₂ both, at both ends.

**Several leaves at one number.** V counts leaves, switches_B counts values; dividing by n^(90c₁) ≤ P^(0.9) is right. Weights depend on values only.

**Section 5.** The count, the pair count (overlapping copies need n ≤ 2k; joined copies n = 2k), Chebyshev and all five properties: right. e^(−13)/12! = 4.72·10^(−15); 1/e−1/3 = 0.0345. The leaves used by the front (at most 12.5εn+11), those of the spares and those at u, v (at most 2n^(c₁)) leave more than m_L.

## By program (own; controls, not part of the proof)

* [`finish_counts.py`](work_almost_A2/finish_counts.py): real front, K = 2 (N = 4001) and K = 3 (N = 14000), J > 0 only where (L4) says so. Least shares: (S2′) 0.24 for an even slot or number, 0.0021 for an even length (the longest ones); (S3′) 2.8·10^(−5) and 3.9·10^(−5) of n² over 465 pairs of extreme and random odd elements (worst: two longest lengths); t in (S4′) 0.109. Positive and of the same size at both N. It also found the error in R5.
* [`gap.py`](work_almost_A2/gap.py): third-smallest eigenvalue behind Lemma 2 with long lengths present: 0.052, 0.054, 0.054 at N = 301, 601, 901 with U/N fixed. With U fixed and N growing it falls (0.052, 0.006, 0.001 at 301, 501, 701), as it should: the constants depend on ε. In sparse random samples it is small and irregular (0.0003 to 0.009); that says nothing for or against.
* [`hooks_toy.py`](work_almost_A2/hooks_toy.py): the bookkeeping of §3 on a homogeneous toy (an edge's "length" is x+y mod N; **not** the real law), N = 100,003, hook places down to 5% and 1%, also with all hooks in the second half: every sum of (S1) within 5% of its ideal value, means within 0.05%, open hook places within 1.2%.
* [`trees.py`](work_almost_A2/trees.py): single and pair counts of §5 exact for all labelled trees on 7 and 8 nodes, three shapes; random trees on 400,000 nodes agree; parity display and equal sizes in 3000 of 3000 random cases.

**Not done.** No run with the real front *and* the real law (brief, point 5). The quoted theorems (Ehard–Glock–Joos, Montgomery) were not re-proved.

**For reader B.** Write R1 and R2 into the statement of the tests themselves; list the follower tests in full, R4's included; replace the prose on ranges in (S3′), (S4′) by a table with the front left out.
