# Referee A on page fifteen, lopsided junctions inside a balanced tree (29 Dec 2026)

**Verdict: stands** ([`LONG_ARMS_15.md`](../../../src/lobster/LONG_ARMS_15.md) §§1-3). No counterexample. Two wording
slips, neither touches the statement or an inequality. §4 was not looked at.

**By hand.** §2.1: ranges, directions of both moves and depths (at least M − v) right, three pieces included; the union is
[M, s − M − v − σ]. §2.2: all four rows, their t and q ranges and overlaps follow from the hypotheses. §2.3: the new row's
five boundaries each get one edge; (a)-(d) and halfway hold at any v/w ≥ 8; the other two rows right. §2.4: the four
holes cover what the rows miss, 16 v in all. §2.5: page eight's recursion and the top node use only (a)-(d), the margin,
β and c ≤ β + w/2 of a branch; 16 v < b₂ = 509 W; m(N) < w/5. §3: 3 + 1 + 3 pieces and 4 junction and parent blocks
= 11 ≤ 12; two cuts per stretch as in page twelve; only page eight's kinds of end places.

**Slips.** (1) §2.2 says P has one edge across the gap above R_B; a three-piece P has two (§2.3 does treat the second).
(2) §2.3, "S first": "w in the place of v" read with M = 1.4 w gives [1.4 w, S − 1.4 w]; the stated [1.2 w, S − 1.2 w]
comes from page eight's and twelve's ranges with margin m(N) + w ≤ 1.2 w. Say the latter.

**Own programs** ([`long_arms_15_A/`](long_arms_15_A/), from the text; each free point is solved from its boundary, then
halfway, margins and (a)-(d) are checked, in exact fractions). `run.sh` of the page also reproduces its table.

| run | result |
|---|---|
| extreme sizes: v/w = 8 to 10⁶, S = 6400 v to 10⁹ v, Y from 4S + 12 v to 10⁶ S, X − Y at both ends | 199,199 of 199,199 places outside the holes built (`extreme.py`) |
| controls: X − Y = S/2; X − Y = 2Y | 2,269 and 2,743 of 9,060 places missed |
| whole trees: N = (S, (X, Y)) **under a balanced junction** (N, G), each of the three rows of N, N first or second | 6 trees of 309,628 nodes, exact α-labelling tested from the definition (`whole.py`) |
| controls: colour counts ignored; one free end's place moved by one | both wrong, as required |

**Limits.** The whole trees keep v = 8 w = 64 w_J but not conditions 1 and 4 (S = 8 v, smallest parent stretch 25, margin
15); words satisfy condition 5 with e = 1. Pieces are labelled by reader B's `check_long_arms_8_B/oracle.cpp`, which only
proposes. No whole tree at the theorem's sizes. Statement D not rerun.

**Own lead** (`lead.py`, measured only). The lower condition X − Y ≥ 2S + 6v can be **S + 5v**: 29,500 of 29,500 places
built there, none missed; at X − Y ≥ S places are missed. By the rows' arithmetic they need S + w + 3.8 v.
