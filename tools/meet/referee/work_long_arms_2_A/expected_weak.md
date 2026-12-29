# Expected weak places (written before opening any program, 29 Dec 2026)

Hand arithmetic on the block orders first; what I expect to fail:
1. Order II, U = u + start: if X begins 0 0, then U begins 0 0 0, which is outside class D (no three bare spine
   nodes), so Statement D does not label U. "Mixed also with a 0 in front" does not say this.
2. Theorem 3, class M: "a stretch" and "a stretch R" carry no size or mixedness condition.
3. "Long arm ... about 60 nodes or more": long is not a length condition. An arm with one irregular letter in a run
   of 1s is mixed and of any length but cannot be cut.
4. Two-meeting corollary: the middle stretch must itself be mixed and of at least 32 nodes.
5. Cut equations: g-u, x-b, u-t levels 1, 2, 3 (order II) and 1, 2, 3 (order I) look right by hand: the Stacking Lemma
   gives p + (other side between) = d + (same side between); u on place 4 of w+1 nodes is depth w-4; t on place
   (w-4) + (o(X)-w) = o(X)-4. Pair (u depth w-4, x depth 1): min 1, same colour (even letters), w >= 6 so different.
   Order I: x on depth 0 skips Y, a on place r(Y). Theorem 2: far end q <= N-6 is depth >= 5, pair from the top with 4.
6. Theorem 3 recursion: X' keeps its children whole, so each top stretch is cut once; no hidden repeated cutting.
