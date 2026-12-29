# Brief: referee A on ENDS11, both spine ends on chosen places for spines of d, g, i, j (29 Dec 2026)

Attack [`src/cubic3/ENDS11.md`](../../src/cubic3/ENDS11.md). Claim: every word in d, g, i, j with at least 22 nodes, every
D pair (p, q) as stated there, has an α-labelling with the first spine node on p and the last on q; no parity exclusions.
One writer, unrefereed. Read [`lobster_deg3_27dec.md`](../proofs/lobster_deg3_27dec.md) §§3-5 and README §43.4, §43.7 first.

**Where to push.** (1) The walk's pruning rule: a sequence dropped because an earlier one has contained sets and as many
nodes; is the induction it rests on sound, including "cannot yet be finished" sequences and the 22-node threshold?
(2) The cut: the colour count g, the side of the last spine node (π), places existing, y having at least 22 nodes and
(d, q - g) a D pair; "for q over 60 the conditions no longer depend on q". (3) The base: n from 22 to 43, which pairs,
and whether q up to 9 is covered for all n. (4) The claim "no parity exclusions" and the pairs with p above 4 after
reversal: is the statement exactly what is proved? (5) Your own program, not the writer's code: build labellings for
random and worst-looking words and pairs and test from the definition; try to find a D pair with no labelling at
22 to 30 nodes by exhaustive or long search. Include controls that must fail.
The writer's `sh src/cubic3/ends11/run.sh` takes about 2 hours on 4 cores: run it, or the parts you rely on, and say which.

**Model: Sonnet** (first referee pass, looking for a counterexample by program). About a fifth is your own lead.
Report verdict (stands / stands with a small repair / fails, with the smallest case) in
`tools/meet/referee/ends11_A.md`; report ONCE to the deputy, under 120 words. Branch `claude/youthful-keller-1aenwz`
only; pull before push; nothing to main; no PR; change no one else's files.
