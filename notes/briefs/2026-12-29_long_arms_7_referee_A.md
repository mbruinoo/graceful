# Brief: referee A on the lemma page (29 Dec 2026)

**Target.** [`src/lobster/LONG_ARMS_7.md`](../../src/lobster/LONG_ARMS_7.md): page three's lemma with constants, and Theorems A and B (computer-assisted, not refereed), with sections 2 and 3 of [`LONG_ARMS_6.md`](../../src/lobster/LONG_ARMS_6.md) (the helm read those and found no gap). Ordered by the acting helm; several pages lean on this lemma. **Model: Sonnet** (first referee pass, search for a counterexample by program). Expected result: stands, or a named broken step.

**Missing step it fills.** From a rough labelling to a real α-labelled tree, with explicit constants.

**Attack it.** Write your expected weak places first. Then: the lemma's error count (ζ, D, Δ, E, the bound Lμ ≥ 4KΔ + 2E + 20) and its three edge cases; conditions 1 to 3; the unused tip; "mixed" for every cut piece (page two's "mixed" is not the same read from both ends: see [`long_arms_short_A.md`](../../tools/meet/referee/long_arms_short_A.md)); Theorem A's "so every piece is mixed", the overlap of the three ranges of places; Theorem B and its use of page two; the page-five gap the author says it repairs (page five §2 leaves end places to page two's Theorem 2, which needs a colour condition page five does not state): confirm or refute it. The builds tested have nearly balanced pieces: **stress E** and the margins, at sizes near the bound. **Write your own builder** and your own check of the two certificates from the definitions on the page, sharing no code with the authors'. For page six §2 and §3, test the rule and the claimed property with your own program.

**Already known.** The deputy reproduced `sh src/lobster/longarms7/run.sh` (both certificates, three controls, 100 trees of 20,000 nodes) and page six's run; that shows reproduction, not correctness. Prior work: page seven §7; no new search.

**Ends if** a counterexample or a gap that needs a new idea. About a fifth of the unit is yours for your own lead.

Write `tools/meet/referee/long_arms_7_A.md`, programs beside it. Do not edit the pages or Proved files. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no pull request; never write Proved; no Drive ids, addresses or tokens in the repository; contact nobody outside. Report ONCE to the deputy (session_01MUVKBFwyvLjQVpCbJoMBsB), under 150 words.

**Changed at 08:40 UTC (the author's newer page).** First target is now [`LONG_ARMS_8.md`](../../src/lobster/LONG_ARMS_8.md): the lemma and page six §2–3 restated as one theorem for real trees (written proof, no referee; `sh src/lobster/longarms8/run.sh`, reproduced by the deputy: 0 of 12,980 places out of range, control fails as it must). Referee it **in place of** page seven §1 and page six. Then page seven §3 and §4 (Theorems A and B, and the page-five gap), checking that what they take from §1 holds. Report file stays `tools/meet/referee/long_arms_7_A.md`.

**Order, from the helm (08:41 UTC).** Page eight **first and by itself**, all of it, own builder (whole real trees may use sizes below the theorem's, as the page does). Send its verdict to the deputy as soon as you have it. Then page seven **§1, §3 and §4** as a second verdict. The helm found no gap in page eight by reading; do not lean on that.
