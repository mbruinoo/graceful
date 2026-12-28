# Brief: close the degree-4 lobster theorem with reset stretches (28 Dec 2026)

**Target.** Option A at 4 edges per node: turn the **Conjecture** of `src/lobster/DEG4.md` into a finite argument: every
lobster with at most 4 edges per node has an α-labelling, except the parity family and the 201 listed trees. It would
answer Brinkmann, Crevals, Mélot, Rylands and Steffen 2012, Question 6.2, for these lobsters, and give α where the
public claim (sparklesviii23, Dec 2026) has graceful. It was parked on 27 Dec (a larger family, not a smaller piece);
unparked on 28 Dec because the author wants a larger finding, and because the method below, if it works at 4, is
the same at every fixed largest degree. **Model: Sonnet** first: it is a measurement on a table we have, then a finite
closure; Opus only if the closure needs an argument.

**Hits** (read first): `DEG4.md` §5 (why the closure did not close: 5,000,000 states; about 1,450 promises, that is, endings
that must still be finishable), §6 (places forced mod p, and where they are free: all of places 0 to 5 for 95.6% of words
at 17 nodes), §7 (the table: 3.8 million rows, scratch store `deg4/alpha_rows_27dec.txt.xz`; do not rebuild it);
README §43.1, §43.4 (at 3 edges per node a statement on chosen places closed it); `tools/meet/referee/degree4_claim_check.md`
(both joins keep the gap with every arc above it). Outside: nothing of this kind recorded in LITERATURE.md. Copy nothing from the public repository.

**The idea.** Do not carry states from one end to the other. Find short stretches that forget.
* A stretch m of the spine is a **reset** if for every p and every q in 0 to 5 (or another fixed window W) there is a block for m
  from place p to place q. Then u m has every place of W as soon as u has at least one place in W: what u was no longer matters.
* An ending z is **closed** if for every p in W the stretch z can be finished from place p. (`d9e` alone is not; a
  reset letter or two in front of it may be: test m z.)
* Then: a word x m z with m a reset and z such that m z is closed needs only that x has SOME place in W, and x is shorter: induction.
  Nothing is remembered. What is left is a finite check: every word of L letters contains a reset, except words of listed kinds.
* **The listed kinds** are at least those of §6, where places are forced mod p for ever: words in `0 3 9`; `e4e4…`; `d7d7…`; words in `b d`;
  words with `e`/`0` in turn with `a`/`c`. They are not finite in number, so each kind needs its own resets: every (p, q) that its
  congruence allows. Then: how a word of one kind passes into another letter. Long bare stretches (`eeee…`) may be another kind.

**Do, in this order** (write the expected result before reading each one).
1. Coarse: for all stretches of 1 to 5 letters, the share of pairs (p, q) in 0..5 squared that have a row. How many stretches are resets?
   Try other windows ({0,1,2}, {0,3}, 1 to 4). A pair missing from the table is not impossible: search directly for the near misses.
2. L: the least length at which every word outside the kinds contains a reset. **The decisive number.** List the words that avoid resets at L = 6, 8, 10: do
   they fall into finitely many kinds, all explained by §6 or by bare stretches?
3. For each kind: resets within it, by congruence.
4. Endings: every word splits as x m z with m z closed, z short; the beginnings: every x of few letters has a place in W, or is on a finite list.
5. If all close: write the statement and the proof as a short induction, machine parts named, and the finite exceptions matched
   to the 201 trees and the parity family; build 2,000 random and 500 periodic trees to 2,000 nodes FROM THE PROOF (its
   own cuts), each tested from the definition. Then draft the referee A brief.
6. A fifth is yours. Suggested: the same count of resets with 5 edges per node, coarse, to see whether the method scales.

**Ends the attempt if:** the words that avoid resets do not fall into finitely many kinds as L grows, or a kind has no resets of
its own (name it, with the smallest case). **Success:** L found, all kinds covered, the induction written.

**Deliver.** `src/lobster/RESETS4.md`, result first, Words table, one or two pictures of one reset (script in `src/figs/`), code in
`src/lobster/deg4/resets/` with one command; new rows in the scratch store under `deg4/`. Never write Proved. One Sonnet session, about
4 hours, no helpers, short runs on 4 cores. Report ONCE to the deputy (session id in the launch message), under 200 words. If step 2 fails early, stop
and report then. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; never print the scratch token.
