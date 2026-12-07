# The toolkit as a grid (first draft, 7 Dec)

Every result so far is one cell of the same small grid. A cell is named by four choices:

* **direction**: `+` add, `−` remove, `=` same size, `×` many at once
* **where**: `0` (the vertex labelled 0), `u` (another chosen vertex), `*` (anywhere)
* **piece**: `1` leaf, `2`, `3`, `4`, `5`, `L` (path of that many edges), `mix`, `Y` (not a path)
* **under it**: `·` nothing (bare centre), `T` any graceful tree with m edges
* **picture** (the view the result was found in): `brackets` (labels on a line, one bracket per length, which
  brackets pass over a cell), `window` (pair each label with a displacement inside a window of labels),
  `bands` (labels in rows of k columns, legs zigzag between rows), `cells` (which labels are still free; leaves
  fill them), `pairs` (bare lists of number pairs), `search` (no picture: the computer found it)

| cell | rule (how many, exactly when) | status | where | picture |
|---|---|---|---|---|
| `+ 0 2 T` | k ≥ 2m+1 | Proved | README §15, Thm 15.1 | window |
| `+ 0 3 T` | odd k ≥ 2m+1 (some even k) | Proved | Thm 15.2 | window |
| `+ 0 2,3 T` | every split of 2m+1; one 2 with even b ≥ 2m | Proved | Thms M, A1 | window |
| `+ 0 4 T`, `+ 0 5 T` | k = 2m+2, 2m+3 | Proved | Thm LB | bands |
| `+ 0 1,2 T` | iff 2a+b ≥ 2m+1 (b odd) / 2m+2 (b even) | Proved; odd case in Lean | Thm F | cells |
| `+ 0 1,3 T` | iff a+b ≥ 2m+1, b odd | Proved | Cor BP3 | bands |
| `+ 0 1,4 T` | a+b ≥ 2m+1 suffices, b odd ≤ 2m+1 | Proved | Cor BP4 | bands |
| `+ 0 L T` | k = 2m+2 for L = 11, 15, 17, 19–28, 30–40; L = 6: k = 2m+3 | awaiting referees | explore/unify (FR, FR6) | bands |
| `+ 0 punctured window T` | every m ≥ 3 | Proved | Thm PW | window |
| `+ u 2 T` | parity cut: any k; clean cut: k ≥ 2t+1 exactly | Proved | Thms P, C | brackets |
| `+ u 1,2 T` | every tree 8..12 vertices, small failure table | Observation | explore/leaffill | search |
| `+ * 1 ·` one at a time | builds every tree ≤ 11 vertices; fails at 12 | Observation / Fails | explore/moves | search |
| `+ * 1,2 ·` one at a time | every tree ≤ 18; one miss at 19; spiders from 21 | Observation / Fails | explore/moves | search |
| `+ * 1,2,3 ·` one at a time | every 3-legged spider 21..36 | Observation | moves/scale_3.out | search |
| `− * 1` | leaf comes off iff brackets over it = the longer ones | Proved | Lemma LR | brackets |
| `± * 1,2` up and down | closes 37 of 58 spider holes (21..30); dumbbell with a scaffold | Observation | moves/updown.out | search |
| `− 0 bundle` | bundles are rigid, only one leaf comes off | Fails | moves/shrink.py | search |
| `= * bracket` slide | islands of the slide graph | Observation | README §8 | brackets |
| `=` then `− * 1` | jump rule: defect-1 leaf, offending bracket re-placed on a red-blue pair | Proved (sufficient) | README §15, moves/JUMP.md | brackets |
| `− * 1` repeated | unique core, order does not matter | Proved | Diamond lemma | brackets |
| `+ * 1,2` with `=` | builds the dumbbell and every spider hole tested to 28 vertices | Observation | moves/treeud_jump.out | search |
| `× 0 1` scaling | multiply labels by k, fill with leaves at 0 (from fresh-eyes 1) | not yet used | blind/REPORT_v1.md | pairs |

**Empty cells (nothing tried yet):** `+ u 3`, `+ u mix`; `− u` anything; `− 0 L` for one whole leg with a
repair; `+ 0 Y` and `+ u Y` (helper running); `×` at a vertex other than 0; `×` combined with `−`;
gluing two graceful trees (`T + T`) crossed with any row above.

Reading: the filled cells crowd into the row `+ 0`. The conjecture needs `* ` (anywhere) with a bounded piece
set, and the only anywhere-rows are Observations. The cheapest unexplored cells next to a proved one are
`+ u 3` and `− u 1,2` with an exact rule.

**By picture.** `window` and `bands` produced every exact threshold in the row `+ 0`; `brackets` produced the
only exact rules away from 0 (cuts, leaf removal); every anywhere-row is still `search`. So the missing
ingredient reads as: a picture for the anywhere-rows. Candidates being tried: build history as a word, the
staircase board, the circle.
