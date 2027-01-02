# Brief: one giant pile, v two or more edges away: make it finite

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for the nodes that are not leaves, every large tree. Model: the stronger one, the writer of [`zero_one_pile_rest.md`](../zero_one_pile_rest.md) if alive. Up to four hours. **Queued: starts when the next of the two running units ends.**

**Where it stands.** [`zero_one_pile_rest.md`](../zero_one_pile_rest.md): no exception anywhere; bare ways of every length tried are done; ways with branches have no uniform argument. [Theorem OP](../proofs/theoremOP_B.md), with 2⁺: done if there are enough helpers.

**Two ideas from the helm (each checked on numbers only for its smallest case; try to break them first).**

1. **Few open heads at each node.** Four heads a, a+1, a+3, a+2 with one leaf each close, for every a and with one free number: z, a−z, 1+z, a+2−z (each is paid by the next one; it works since a+(a+3) = (a+1)+(a+2)). The kids of one low node stand on consecutive numbers, in an order we choose. So at most three heads of content 1 stay open at each low node.
   For contents P and 2 look for the same: m consecutive heads that close for every remainder mod 12 (the closing program can say which m). Then every node of the way has a *bounded* list of contents, and no "three at v" is assumed.
2. **A long way frees itself.** Only v low: v = −1, its kids on N−1, …, N−k (lengths N, …, N−k+1), the way goes on through N−k+1 to the number **1** (length N−k). Now all tops are paid, and the way stands on 1, with the debt "length 1". From there to p it needs no more ends: its nodes get round numbers as on a path of Theorem OP §2, where each connection of 7 nodes pays one debt. So the branches on that part hang at round numbers and close by pairs, halves and Lemmas 2 to 4; the debt 1, and the singles of the few open heads at v, are paid by connections. (Smallest example: way v, N−k+1, 1, 2, p.)
   The one bad node is the one on 1: its m other kids can stand on c, c−1, …, c−m+1, lengths c−1, …, c−m: one number c and one length c−m stay, one more single. Their heads are consecutive again.
   *Hoped for:* every way longer than a constant L₀, at linear size, with no helper.

**Then** what is left is 2 ≤ L ≤ L₀ with bounded contents: a finite list. Make L₀ small (shorter connections; paths 1, 2, p and 1, 2, 4, p; the zones of your §3), and treat the list with openings. Do not enumerate millions of words: find the reduction that makes the list short, for example moving single kids from one node of the way to another end (free shift).

**Closing tables:** rebuild in the repository, with a second program, those that the argument uses.

**Ends the attempt:** idea 2 breaks without a mend (say where), or an exception.

**Report** `notes/zero_one_pile_long_way.md`: result first, picture, Words table, what is left exactly. Stop only processes you started, by process id.
