# Brief: reader B for the weave (31 Dec 2026)
**Target:** larger finding ([target](../target.md)). Theorem 8: for every L there is K_L so that every tree with at most L leaves whose stretches all have at least K_L edges has an α-labelling (so it is graceful).
**You are fresh.** Model: the stronger one (the deciding read). **Start only when the writer's edit after both referees is in.**
**Read:** [`WEAVE.md`](../../src/blurred/WEAVE.md); the fan, Lemma 6 in [`PATHLIKE.md`](../../src/blurred/PATHLIKE.md), with [its report](../../tools/meet/referee/path_finish_A.md); [A1](../../tools/meet/referee/weave_A1.md); [A2](../../tools/meet/referee/weave_A2.md).
**Do:**
1. Attack first what no second person has read: A2's mend (distances 3K+2B, order L → m → w → K → upper parts → B → K_L), the join near ½R for ρ from ¾R to 5R/4, "the pieces of E and E′ are not joined at b", the turned-over row 3.4.
2. Write **one self-contained page** `notes/proofs/weave_B.md`. Prove Theorem 8 only, with Theorem 7 as a remark if it falls out; if Theorem 7's simpler case helps the reader, put it first as a warm-up. No outside theorem is used: keep it so. The proof of the fan goes in. Constants in one ordered list. A small worked example with its picture (one exists: [weave.png](../../figures/weave.png)); check the picture's labelling by program.
3. Machine first, then by hand: 3.4 is a table with 9 entries a side, write the sums out; Lemma 3 all cases by hand; alternating group from 3-cycles by hand. We want **no** computation left that the proof rests on.
4. Own final check on some trees from any of the three builders: does what your page says agree with what they do?
5. **Words** table; list of every change you made.
**Prior work, one line where it belongs:** Kotzig 1973, Theorem 6 (one edge long enough) and Remark 13 (p. 287: the conjecture that only finitely many trees homeomorphic to a given tree have no α-valuation; ours is the case of all stretches long); his Fig. 15 is a relative of two rows of the fan. Spiders with long equal legs: Bahls, Lake, Wertheim 2010.
**Ends the attempt:** an exchange row that cannot be placed for some admissible lengths. **After you:** if you change the argument, a fresh reader. A fifth for your own lead; ours would be: how does K_L grow with L?
