# Referee A: src/largetrees/FEWLEAVES.md (30 Dec 2026)

**Verdict: stands with small repairs.** No gap found in the lemma of §2 or in the six-leg consequence. The repairs are wording and two unstated checks.

## The lemma, line by line

- Places and stacking: the offsets, the five boundaries (p, p+q, c+q, b+c, a+b+c) and the five tree edges between blocks agree. The centre gets the largest place of its colour.
- All five sum equations re-derived: W gets g(a)-1, x, E_b gets β′-1-α, y, y-Q. All agree.
- Path facts: the end-sum identity re-derived by hand. Allowed end places recomputed by search for n <= 30: exactly one place is missing when n = 4s+1, s >= 1, none otherwise (for n > 18 "missing" means not found; the exception itself is Kotzig's and Cattell's).
- Choice 1: ranges as stated. Choice 2: y = Q+1, x = β′-α+1, E_b shrinks to 4s-1 nodes, E_c has 3 or 4 nodes with place 1. All allowed.
- Inequalities from a < b, b+6 <= c <= 2a-5: β′ >= α+1, γ <= a-2, γ >= β+3, α+β+6 <= c <= 2γ, Q >= 1. All correct.
- The smallest a in the range is 12.

## Repairs

1. Choice 2 does not say why E_b's place is still in range (needs Q <= α, that is γ >= β+2; true), nor why A_b's is (same inequality as choice 1; true). Add both, and p >= 2 (needs γ >= 3; true).
2. "All six legs may be as short as 12 nodes" is muddled. With Panpa and others the three free legs can be 1 node, and the three chosen ones need at least 12, 13, 19 (48 nodes in all). Without that paper both triples need this (89 nodes at least).
3. "Inside-out rule" is used but not defined in the file: in each colour replace place s by (number in that colour) - 1 - s; sums go s -> n-2-s.
4. Cite [arXiv:2607.12597](https://arxiv.org/abs/2607.12597), Proposition 3.8 (six arms follow if every five-arm spider has a graceful labelling with the centre on 0).

## Own programs (work_fewleaves/; the writer's programs were not read or run)

- `ref.cpp lemma 50`: all 10,660 triples in range with a <= 50 labelled and checked from the definition (distinct labels, distinct differences, the two sides, centre on 0). 306 use choice 2. In the 124 of these with E_b <= 18 nodes, exhaustive search confirms that choice 1 has no E_b labelling.
- `ref.cpp six 2000 45`: 2,000 glued two-triple spiders, up to 389 nodes, all graceful. Control: the same with two labels swapped, all 2,000 rejected.
- `ref.cpp H 14`: S(12,13,19) glued to each of the 560 three-leg spiders with legs <= 14 (each given a centre-0 graceful labelling by search), all graceful.
- `ref.cpp outside` (a <= 30): the rule fails on 55 of 231 triples with c = 2a-3 and 110 of 210 with b = a. It does not fail at c = b+5, b+4 or 2a-4, so the constants are slack; these are not failing controls.
- `extra.py`: (2,2,2), (3,3,3), (3,4,4), (4,4,4), (4,4,5), (4,4,6) have no α-labelling with centre 0; (5,5,5), (6,6,6) do.
- `freecut.cpp 140`: the Observation of §5 reproduced (392,084 triples, no failure, with odd cuts allowed; with even cuts only, 2,211 fail). "Other cut points" should say odd ones are needed.

## Cited results

- **Huang, Kotzig, Rosa, gluing.** Original not opened. Statement seen in [arXiv:2605.14295](https://arxiv.org/html/2605.14295) Lemma 1 (through the fetch tool's extract): α-labelling with u on 0 or on the index, graceful H with v on 0. Hypotheses met. The "Lemma 2.1" number not verified.
- **Panpa, Imnang, Wasuanankul, Theorem 3.2.** Not opened: onlinelibrary.wiley.com does not resolve here (would need adding to the session's allowed domains). Relied on our earlier full reading (notes/papers_read_3.md) and a search snippet. The route in that note checks by hand for general legs: Rosa (centre on 0 in an α-labelled path of the two shorter legs), Cattell (end label of the longest leg), one block step. a = b = c rests on the symmetrical-tree result; a = b = 2 on their Lemma 3.6, whose figure our note could not verify, but [arXiv:2605.14295](https://arxiv.org/abs/2605.14295) Theorem 4 covers it.

## Already known?

Quick search only (snippets and extracts). No six-leg result of this form found. arXiv:2607.12597 calls six arms the first case not covered and has only the conditional statement above. The three-leg lemma (α with centre 0) was not found either; the 1982 original is unread, so that is not settled.
