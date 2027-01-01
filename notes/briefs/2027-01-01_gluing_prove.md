# Brief: the gluing inequality, first proved cases

1 Jan 2027 UTC, acting helm. Serves the target directly: [`notes/gluing.md`](../gluing.md) is one inequality that implies the conjecture. Model: the stronger one (no known route; the session that found "hanging one more leg never lowers Z"). One long attempt, up to three hours.

Write Z(T) for the number of graceful labellings with 0 on the root. **Missing step:** any infinite case of Z(T∨S) ≥ 1 for *every* T with Z(T) ≥ 1, beyond S = one edge.

1. *Smallest S.* S a leg of 2 nodes (fails only at the exceptions) or of 3 nodes (never fails to 11 nodes; at least doubles). Or S any fixed small tree, or a leg as long as you like depending on T: a proof that some leg length always works, for every T, would already be new to us.
2. *What does a pair (labelling of T, labelling of S) turn into?* For tiny S and all T to 9 nodes, look at the labellings of T∨S nearest to T's (fewest changed numbers or arcs). Is there a rule with few cases? Our "no local matching" failures were for other moves; here the slack is large.
3. *A weaker sufficient form.* The induction only needs "at least 1". Look for a property P(T) weaker than the product but still passed on, for instance with the root's number free in a small set, or with a few numbers left out.
4. The zero factor: T = D(a,b) or planted D(a,b), glued to S. `one_leaf.md` has the case S = one leaf; a small family is open there.
5. A fifth for your own lead.

**Prior work (ours):** README §15 (leaf peel, divisor rule), §12–13 (deals), `one_leaf.md`, `one_number_fixed.md`, the payback and guests pages (what an α-part hands back). Theirs: Huang, Kotzig and Rosa 1982 (gluing when one part is α); Chung and Hwang 1981, rotatable graceful graphs (gluing at roots, unread); Van Bussel 2002/2004.

**Ends the attempt:** no S beyond one edge, and no rule in 2. Report what the nearest labellings look like all the same.

**Report** `notes/gluing_cases.md`: result first, picture, Words table, statuses, guess against result.
