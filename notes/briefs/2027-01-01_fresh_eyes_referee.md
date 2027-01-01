# Brief: referee A for the three theorems of fresh eyes

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 3. Model: Sonnet (first pass: attack by program and by reading line by line; nothing here is long).

**Text:** [`fresh_eyes.md`](../fresh_eyes.md) §§1 to 4: Theorem A (stretch), Lemma 1 (two edges in one graceful tree), Theorem B (a fixed number rule that adds few nodes is a shift or a mirror), Theorem C (what a shift can take in). Own programs, written from the statements; open theirs only at the end. The helm's own check of Theorem A: 1,500 random cases, all right.

**Attack**
* A: k odd, recipes, the case x = v, h = 0, v's own block; the count of nodes; is "More leaves on v are free" used rightly?
* Lemma 1: every case of the seven, with the smallest sizes; the exceptional list complete? Your own exhaustive list to m = 9 or 10.
* B: step 2 (the links between exceptional pairs; "at least 4 old pairs in two classes" gives three links or a loop of four: check all ways of splitting 4 or more), step 3 (count of y with three values present; the bound when j = s + 1; does it need m ≥ 2s + 6, and where), step 4 (is D ≤ 1 really forced for s = 0?), step 5. All φ for small m by program.
* C: (2) both ways, the mirror case, s < m; (3).
* **Scope:** the theorem is about rules that work for *every* graceful tree on m nodes, with one map for all nodes. Say in one plain sentence what it does not exclude, so that nobody reads more into it.

**Prior work, an hour at most:** the stretch against Koh, Rogers, Tan 1979 and 1980, Burzio and Ferrarese 1998 ([our notes](../papers_read_5.md)), and *A substitution theorem for graceful trees and its applications* (University of Cyprus repository, handle 7/54500: try to open it); generalised Delta constructions. Is Theorem A, or its leaf form (two extra leaves for each child), a special case of one of them?

**Report** `tools/meet/referee/fresh_eyes_A.md`: one line per theorem first (holds / gap / fails), then the rest.
