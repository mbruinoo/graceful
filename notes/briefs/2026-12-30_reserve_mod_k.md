# Brief: the reserve scan, finish asked modulo k (30 Dec 2026; captain's idea, ordered by the acting helm; one Sonnet session)

Target ([`target.md`](../target.md)): all trees. The reserve scan ([`reserve_scan_27dec.md`](../reserve_scan_27dec.md), `src/reserve/`, ledger row 350) found that the reserve of leaves needed to finish a graceful labelling grows like a power of the number of nodes.
Now ask the same finish **only modulo k**: node numbers and edge lengths right as remainders mod k (the k-gracious counts; [`STEP.md`](../../src/gracious/STEP.md), now Proved for large trees with fewer than k leaves at every node).
Sonnet: a measurement along a known route.

* Missing step this serves: whether a finish with few remainder classes needs a much smaller reserve, so that a two-stage labelling (classes first, exact numbers later) could work.
* k from about the cube root of m up to m (m = edges), on the sizes of row 350 (random trees 60 to 1000 nodes, combs, spiders). Leaves as reserve first, then bare paths.
* Question: **where does the reserve needed start to grow** with m, as a function of k? Write the expected result before reading the actual one. Coarse first, then dense.
* End the attempt: when the growth point is visible for at least three values of k, or after about two hours of wall clock, whichever comes first. A negative (no gain for any k below m) is a result.
* Before running: twenty minutes searching our notes (`LITERATURE.md`, `notes/`, the ledger) for the idea under other names.
* A fifth of the unit is for your own lead.

Write `notes/reserve_mod_k_30dec.md` and code under `src/reserve_mod_k/`. Status words as in CLAUDE.md (Observation at most). Edit nothing else. At most 4 threads, no single wait over 3 minutes. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; contact nobody; create no sessions.
Report ONCE to the deputy session with send_message, under 100 words.
