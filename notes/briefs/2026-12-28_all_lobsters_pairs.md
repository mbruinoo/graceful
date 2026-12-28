# Brief: all lobsters, by removing equal things in pairs (28 Dec 2026)

**Target.** Bermond's conjecture (every lobster is graceful, 1979; open), Option A widened from at most 3 edges per node to
any number. The author asked on 28 Dec for a larger finding than the short note. Also scores on the small-piece list: the
pieces are two leaves, or two equal branches, at one node. **Model: Sonnet**, a scan and counterexample hunt with a known
toolkit; a proof unit follows only if a rule survives.

**Idea.** A lobster is a word along its spine; the letter at a spine node is the list of its branches, a branch being a node
with j leaves (or a bare leaf). Letters are infinitely many for two reasons only: many branches at a spine node, many
leaves on a branch. Two candidate rules:
* **R1.** Two equal branches added at a spine node: every request the smaller lobster meets, the larger meets.
* **R2.** Two leaves added to a branch node (or to a spine node: R1 with bare branches): the same.
A request = an α-labelling with the first spine node on place p and the last on place q, places counted from the bottom or top
of the side as in README §43.1 and §43.4. If both rules hold from some small letter on, every lobster comes down to words
over a FINITE alphabet, and the inductions of §43 (blocks off the ends, finite closure) can be tried on that.

**Missing step.** Whether R1 and R2 hold for requests, from which letter on, with which exceptions; and a hand reason
(a local change of the labelling). **Hits** (our notes): clone lemma, README §28 and `src/f2/WRITEUP.md` §1, **Proved**
(a clean set of leaves can be doubled; check whether it keeps α, the places p and q, and a pair of leaves with equal
branches); README §40 (Theorem on lobsters with enough leaves; finite table without the leaf condition did not close: 62 of
64, 120 of 128); §41 (balance rule); `src/lobster/DEG4.md` (at most 4 edges: 201 exceptions to 25 nodes, parity family,
closure open past 5,000,000 states, places forced mod 2 or 3 for some words: requests can FAIL, so allow for them);
`src/lobster/leafy.py`; row 339 (the public degree-4 claim, **Observation**, all rights reserved: copy nothing). **Outside** (LITERATURE.md; one search
today, nothing found on this reduction): Hrnčiar and Haviar's transfers move leaves in pairs; Mishra and Panigrahi's lobster papers
(even numbers of branches of each kind, several unopened) are the nearest and may contain part of R1: search them for 20 minutes
first; Ghosh 2013; Zhao 1989 (diameter 4).

**Measure** (coarse first; write the expected result before reading each one).
1. Requests met, by complete search: one spine node with all small letters, then words of 2 and 3 letters, branches of 0 to 4 leaves,
   up to 6 branches, to about 16 nodes. For each letter L and each pair rule: does L plus the pair meet every request L
   meets (same p, q from the same end)? List failures; do they stop from some letter on? Do graceful-only requests behave better than α?
2. If a rule Fails for ever: try the nearest weaker one (four at a time; only when the letter already has such a pair; a shift
   of p or q; graceful instead of α for one piece). A rule that needs a pair already there is still enough for a finite alphabet.
3. If a rule survives: look for the local move by hand, on the picture; test it on random lobsters of 50 to 200 nodes with
   letters up to 30 edges.
4. Only then: write the finite alphabet and count its letters. Is a closure thinkable (DEG4's with ten letters and one more did not close)?

**Ends the attempt if:** both rules, and their weaker forms, fail for letters of every size tried (give the families), or the reduced alphabet
is so large that no closure is thinkable (say how large). **Success:** a rule with 0 failures from some letter on, and a move or a proof
sketch for it.

**Deliver.** `src/lobster/PAIRS.md`, result first, with a Words table, status words exact, one or two pictures (script in `src/figs/`), code
in `src/lobster/pairs/` with one command; tables in the scratch store. A fifth is yours. About 3 hours, one Sonnet session, no
helpers, short runs on 4 cores. Report ONCE to the deputy (session id in the launch message), under 200 words. Branch
`claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; never print the scratch token.
