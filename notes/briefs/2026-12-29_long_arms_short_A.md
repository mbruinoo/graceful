# Brief: referee A on the short start (29 Dec 2026)

**Target.** [`src/lobster/LONG_ARMS_SHORT.md`](../../src/lobster/LONG_ARMS_SHORT.md), Theorems 1′, 2′, 3′ (an argument, computer-assisted, not refereed). Ordered by the acting helm: a fresh session referees it. **Model: Sonnet** (first referee pass, search for a counterexample by program). Expected result: stands, or a named broken step.

**Missing step it fills.** Three long lobster arms without the "long arm" condition of [`LONG_ARMS_2.md`](../../src/lobster/LONG_ARMS_2.md).

**Attack it.** Write down your expected weak places first. Then: the joins of the start to the rest; the colour and place bookkeeping at u and x; arms beginning `0 0`; arms with a start of 2 to 4 letters and short rests; the boundary sizes (26, 29, o(X) ≤ r(Y) + 3, the conditions on t and d); Theorem 3′'s induction, K_Y, and nested heights. Check the 608-row table with your own program from the definition, and build whole trees with your own builder at the boundaries, not at random sizes only. Also test the statements themselves by search on the smallest trees they cover.

**Already known.** Reproduced by the deputy with the authors' own command (`sh src/lobster/longarms_short/run.sh`: 608 and 210 rows right, 1,624 trees right); that shows reproduction, not correctness. Prior work: [`notes/literature_long_arms_29dec.md`](../literature_long_arms_29dec.md) (nothing seen contains pages one and two); read it, no new search needed.

**Ends if** a counterexample or a gap that needs a new idea. About a fifth of the unit is yours for your own lead.

Write `tools/meet/referee/long_arms_short_A.md`, programs beside it. Do not edit the page or Proved files. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no pull request; never write Proved; no Drive ids, addresses or tokens in the repository; contact nobody outside. Report ONCE to the deputy (session_01MUVKBFwyvLjQVpCbJoMBsB), under 150 words.

**Added by the helm (07:02 UTC).** You referee both pages: `LONG_ARMS_SHORT.md` first, then [`LONG_ARMS_4_ENDS.md`](../../src/lobster/LONG_ARMS_4_ENDS.md) (argument, not refereed; `sh src/lobster/longarms4ends/run.sh`, which the deputy reproduced: 1,840 trees right). They share the start of an arm: **does the short start remove the 160 nodes and the `0 0` condition in ENDS?** If so, state one combined theorem in your report. Report file `tools/meet/referee/long_arms_short_A.md` covers both.
