# Brief: second program for Lemma O, on real trees

1 Jan 2027 UTC, acting helm. Model: Sonnet (programming from a written recipe). Beside [referee A](2027-01-01_opening_referee.md); do not read its report.

**Do.** From the text of [`opening_all_degrees.md`](../opening_all_degrees.md) only, not from `src/no_gap/opening_check.py`, write a program that takes an actual tree, makes the choices of §§3 to 7 (route, feeders, forced sites, fragments, the path of 5, branching paths), places the nodes, and checks items 1 to 4 of Lemma O from the definition on the tree's own edges, **including that no unwanted edge joins two placed nodes**. The proof's constants are out of reach: take small ones as parameters and say which; a failure only counts against the lemma if it is not a matter of size. Trees of 10⁴ to 10⁶ nodes built to hurt: hubs with leaves only at every scale; hubs joined to each other, in a path, through shared neighbours (many forced sites); feeders whose neighbours share components; non-leaves mostly next to hubs; long legs; random trees with hubs put in.

Scripts about a minute each. Keep no large files. **Report** `notes/opening_second_program.md`: a table of families by route, pass or the first thing that breaks, and every place where the text did not say what to do.
