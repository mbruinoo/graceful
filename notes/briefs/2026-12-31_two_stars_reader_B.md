# Brief: reader B on the exact theorem with two big stars (31 Dec 2026)
**Model:** the stronger one, fresh session: referee A found five repairs in a probabilistic argument, and this page decides the status. **Serves:** the target, error 0 for a wide class.
**Read:** [`TWO_STARS.md`](../../src/blurred/TWO_STARS.md), then [referee A](../../tools/meet/referee/two_stars_A.md) (repairs R1 to R5 and the small remarks). **Prior work:** as in [A's brief](2026-12-31_two_stars_referee_A.md); credit in one line each where used.
**Write** `notes/proofs/two_stars_B_31dec.md`: one self-contained proof, all repairs built in, nothing to be looked up elsewhere. In particular:
* fix the order of constants at the start (growth constant K1, power constant K2, then c, then n0), and keep them apart throughout;
* the full list of tests, each with its use, its elements, its ideal value (a mean at the start where a special node is involved);
* step by step: first the growth bound for the tests that feed back, then the repair tests as a consequence;
* the stopping-time argument written out (what is assumed at each step, which event has which probability, what Azuma is applied to);
* the consequence (leaves hung on two nodes) as a corollary, stated so that a non-specialist sees how small the share of leaves may be.
**Then your own check,** section by section: what you recomputed, what you only followed. Machine first, then by hand: say if any step rests on a program (none should).
**The fifth of your time that is yours:** can the degree bound n^(1/5) be raised cheaply, or property 2 weakened? Only if it costs no new idea.
**Ends:** the page with "check passed", or the first step that cannot be repaired. A fresh reader follows, since the argument in section 5 changes.
