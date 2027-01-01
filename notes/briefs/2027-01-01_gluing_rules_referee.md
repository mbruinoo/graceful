# Brief: referee A on the two gluing rules

1 Jan 2027 UTC, acting helm. Serves README §60. Model: Sonnet (short arguments; about an hour). Page: [`gluing_cases.md`](../gluing_cases.md), items 1 (pushing), 2 (exchange, enough leaves), 3 (one limb), 4 (fixed S), 7 (parity). Helm followed 1 and 2 by hand: right.

1. By hand, edges included (k = 0; S one edge; numbers meeting; different pairs giving different labellings when S and T look alike; "as many leaves remain as T had"; ms − max(m, s)). By own program, written first: build and verify labellings by each rule for all small pairs.
2. *What is new?* Half an hour: Huang–Kotzig–Rosa 1982 Lemma 2.1 and its later forms (Barrientos; Koh, Rogers and Tan, interlaced trees); README §7, §15, Theorem 13; "payback" in `star_cutting_board.md`. State for each rule the nearest known one.
3. *Coarse look for the next step.* Suppose S has an edge or two that do not join low to high. Pushing then keeps those lengths, so T must leave them out and use them raised by m instead. For all T to 9 nodes: how often does T have such a labelling for one given length, and for two? A table, no theory.

**Report** `tools/meet/referee/gluing_rules_A.md`, verdict first.
