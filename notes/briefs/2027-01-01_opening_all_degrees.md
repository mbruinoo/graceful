# Brief: an opening that works whatever the degrees are

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 1. Model: the stronger one; same writer as [gap in degrees](../no_gap_in_degrees.md) if alive. **One thread, one question** (its §4 item 2).

**Question.** The longest lengths have to be placed first (the opening). Folz has two routes: hubs feed the far places, or long branching paths do, clear of all hubs. In between there are trees with hubs too few to feed and too many to avoid. **Find an opening for every tree with fixed shares of leaves and of non-leaves, with all constants chosen in one direction** (no circle from cutoff to supplies to error and back).

**First test, and the early stop:** hubs whose neighbours are nearly all leaves, at every scale of degree (an equal share of the leaves in each of J scales). If that tree has no opening by your rule, stop and say what it lacks.

**Use what we have:** README §49 starts without stars and without forks ([`fronts_B`](../proofs/fronts_B_31dec.md), [`vanishing_B`](../proofs/vanishing_B.md), [`few_leaves_B`](../proofs/few_leaves_B.md): any number of leaves at few nodes), Theorem 8 (how long the opening must be), the limit in the forks theorem (sum of 1/(t + 1)). These are ours, by hand, with numbers; they may replace Folz's routes outright. Folz's text: read only, nothing copied.

**Success:** a lemma with proof, constants in one direction. Then say in one paragraph what it does to the size (how many exponentials), and nothing more: no work on uses 1, 3, 4. **Report** `notes/opening_all_degrees.md`, result first, one small real tree drawn with its opening coloured, beside the linear diagram.
