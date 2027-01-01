# Fresh reader: §6 of notes/proofs/path_mean_B.md (strands of 4 places)

1 January 2027 UTC. Only §6 was read as referee (§1–§3 as its input). The other theorems on that page were not re-checked.

**Verdict: §6 holds.** All 13 rows are right by hand, the cases are exhaustive and exclusive, and no plus is used too often. My own program, written before I opened reader B's, agrees. One sentence needs a convention added; nothing else needs repair.

**Smallest repair.** For a strand of R with 3 places and R in the middle, "f R g or g R f ... (or all this read from the other end)" does not say which end is read first, and the new pluses "R v f", "R v e" put R at an end. Add one clause: *read a 3-place strand of R in a fixed direction (say by increasing numbers)*; then f R g and g R f give the same plus, the "two starts". Reading it from f also works (each plus then has one start). Machine: both conventions pass.

## Every row, by hand

Setting: strand of P read u P v e; u–f–e with f the far end of the strand of R; C the branch holding u, f, e.

| row | fine (each pair newly beside) | plus | not reached: the joined far ends | weight | result |
|---|---|---|---|---|---|
| E3.1 | s–e assumed; v–f different branches | P: u; R: v | e–f | s now beside P | right |
| E3.2 | s–f were beside; u, e both joined to f | P: v; R: u | f–e | s beside P | right |
| E4.1 | s–e, v–t assumed; t–f were beside | u; v | e–f | s beside P | right |
| E4.2 | s–e assumed; u–t: t is in v's branch; t–f beside | v; u | e–f | s beside P | right |
| E4.3 | s–f both joined to e; u–t, t–e assumed | v; u | f–e | s beside P | right |
| E4.4 | s–f both to e; v–t: t in C; t–e else cycle t e f u | u; v | f–e | s beside P | right |
| E4.5 | v–t: t in C; u–s else cycle u f e s; s–f both to e | v; u | e–f | no Q-node beside, w = 2 | right |
| I3.1 | u–e both to f; e–g else cycle; v–f branches | u; v | both places at ends | 2 | right |
| I3.2 | u–g, g–f else cycle u f e g; v–e branches | u; v | both at ends | 2 | right |
| I4.1 | as I3.1; f–t assumed | u; v | both at ends | 2 | right |
| I4.2 | u–e and e–t: each pair has the common neighbour f; v–g: g in C; g–f both joined to u | u; v | both at ends | 2 | right |
| I4.3 | as I3.2; e–t assumed | u; v | both at ends | 2 | right |
| I4.4 | v–f: f in C; u–g as I3.2; g–t both to e | v; u | only P could have been full; e–t | 2 | right |

* **Exhaustive.** R at an end: s joined to e or not; then v–t (if not), or t–e, t–u, neither (if so); t–e and t–u together would be a cycle. R inside: g joined to u or to e, not both; then t–f, or t–e.
* **"Never reached" is the right test.** The step is its own inverse, and the only pair newly beside after applying it to an arrangement is that arrangement's two far ends. So a plus whose (side of P without a bundle node, side of R with one) have joined far ends has no fine preimage. When both P and R are inside a strand either could have been full, but no row gives such a plus.
* **Weight in the E rows.** The only node of S is s, and in E3.1–E4.4 it is beside P, so the three cases of §3 apply.

## No plus is used too often, by hand

* Rows give back their letters: an E row has one start, an I row two (f and g exchanged), each losing ½w ≤ 1, against weight 2. Right.
* Which strand held the full place: for b = 3 the strand of 4; for b = 4 the one where P is now inside; for I4.1–3 (both at ends) the bundle node of that strand lies in one branch with f, e, g, and two such branches would need 8 of the 6 nodes. Right (I4.1–3 cannot collide with the other rows, whose P is inside).
* Forced edges of each pattern and all the pairs listed: checked, each gives a path α to β or a cycle. Groups with the bundle node at the end of P's strand (E3.x, E4.1–4.4) and on its inner side (E4.5, I4.4) cannot give the same arrangement, since e and a are not bundle nodes. Right.

## Program

[`path_sec6_check/`](path_sec6_check), `run.sh` (under two minutes).

* `table.cpp`: strands of 4+3 and 4+4, every typed forest on the named nodes (147 and 510, the same counts as reader B's, plus 57 and 168 again with Q one edge), every arrangement. The step of §3 on every minus (fine, plus, weight, times reached); on every losing one the table's row: fine, plus, weight, not reached, total load at most the plus's weight. **No failure**; all 13 rows occur. Damaging any one row makes it fail.
* Also plus ≥ minus in weight for every typed forest, least ratio 4/3, 10/7, 3/2 for (3,3), (4,3), (4,4), as §9 says. (5,4) and (5,5) were not checked.
* `shifts.py`: Theorem B counted directly on every shift of every tree for (n, d) = (7,2), (8,2), (10,3), (11,3): no shift raises the chance of missing d (4,686 shifts).

**Hand or machine.** §6 is a complete argument by hand; the machine results are a second check and nothing rests on them.

After writing the above program I opened reader B's `check_path_mean_B/check.py` (the part for §6). It reads the 3-place strand in the natural direction, which is the convention proposed above.
