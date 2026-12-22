# Expected results, written before the runs

(E = expected, G = got; filled in afterwards.)

1. E: the exceptions to the plain step are mostly paths (largest degree 2) and trees with two unequal stars (the F shape). If v of degree 2 is set aside, the exceptions stop before 14 nodes.
2. E: every exception is repaired by going back at most 2 moves, or by one clean set of at most 4 leaves.
3. E: largest class of PD lines closed under stepping back ("chain-PD") started from stars alone misses a few per cent of the pairs; started from the exceptions as extra bases it misses none to 14.
4. E: with a clean set in place of singles and pairs ("clean-PD") the hypothesis itself dies early (10 or 11 nodes).
5. E: "every PD line of T - y extends to a PD line of T" fails almost everywhere, whichever y is picked.
6. (coherent system: one PD line chosen per pair (T, v), each chosen line stepping back to a chosen line) E: exists to 11 nodes with only the forced bases, starts to need extra bases at 12 or 13.
7. (re-hang move: a branch hanging on w with its top on slot w/2, or two branches of w with tops on c + c' = w, is moved to v; same size, v's degree goes up, ends at the star) E: with re-hangs alone about half of the pairs are reached; together with leaf steps the coherent system needs no base but the 9-node one, and the reach of a mean line goes above 3.
8. (smoothing move: a node of degree 2 other than v is taken out and its two neighbours joined; alone, or with a second node that is a leaf or of degree 2) E: with it the class started from stars misses nothing, paths included, to 14, and the coherent system needs no base to 12.
9. (greedy systems: one line per tree, picked by a feature F among the lines that step back to a chosen line; misses counted) E: random misses about 5 % at every size with all moves; "most ports" and "has a throat" cut that by half; true reach one size ahead gets it under 1 %; nothing makes the misses fall to 0.
10. (k random lines per tree instead of one) E: misses fall roughly like 5 % ^ k: k = 2 about 0.5 %, k = 4 only thin trees.
11. E: with paths given and all moves, the class (all lines kept) misses nothing at 14 and 15; 8 random lines per tree start to miss a few at 14, all with largest degree 3.
12. (slides at one size: one bracket put elsewhere at the same length, or two branches re-hung with their two lengths kept, such that the sum of distances to v falls and v keeps the largest degree) E: chances per tree now grow with size; slides alone, from the star, reach everything to 12 or so.
13. (after seeing 12) E: chances per tree with x, y grow about linearly with size; a random one-line-per-tree system misses nothing from 11 nodes on.
14. (PD dropped: only "graceful, v of largest degree on slot 0"; one random line per tree, spread from the star by flips and exchanges with the sum of distances to v rising) E: misses fall with size, 1 % at 12, 0.1 % at 15, none by 18.
15. (K = 10 random lines) E: no miss at 17 and 18. (v any node, mode a) E: misses exactly the rooted trees whose root cannot carry 0.
16. (cycle lemma: pi(c) = length of c's bracket towards v; undoing any set of cycles of pi leaves a graceful line with v on 0) How long must cycles be? E: involutions (cycles of length 1, 2) serve most pairs but not paths; length 3 or 4 is enough for all pairs to 13.
17. (C4: for v of largest degree some graceful line with v on 0 has all cycles of pi of length at most 4) E: holds at 14 and 15; if it fails it will be at 16 or beyond on a cubic tree or a path. Fewer than 10 pairs per size need a 4.
18. (C4 on larger trees) E: all pairs at 16 and 17; at 20 to 24 nodes nearly all found, long paths and combs are the slow ones; no refutation.
19. (number of lines with cycles <= C along paths and brooms) E: rises, peaks, then dies for every fixed C; so a constant C cannot be the final statement on thin trees.
20. (C5 on 40 to 60 nodes and on trees undecided for PD) E: most found; none exhausted; many-class spiders the slowest.

# Got

1 half right: 5 of the 16 exceptions are paths, 8 have two unequal stars; they do not stop. 2 wrong: for some trees no leaf set works. 3 wrong: new bases keep coming. 4 not run as stated (clean sets were tested as moves only).
5 confirmed: about a third of the lines of T - y extend. 6 right (1 base to 11, 5 at 12, 12 at 13). 7 half right: 0 bases to 11 with leaf steps, but re-hangs alone reach few pairs. 8 wrong: paths are missed at 10 to 12, six trees at 14.
9 wrong: ports and throats help less than a half, true reach .8 %. 10 right. 11 wrong: 2 pairs at 14, 1 at 15. 12 right for slides; 13 wrong: chances flat, 2 % missed. 14 half right: share falls to .05 %, not to 0.
15 wrong: 3 missed at 17 with K = 10, 2 at 18 with K = 5. 16 right. 17 right (17 pairs need a 4 at 15). 18 wrong on one point: the path at 22 refutes 4. 19 wrong: the counts for 5 (paths) and 4 (brooms) grow. 20 half right: 40 nodes yes, 50 no.
