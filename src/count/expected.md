# Expected, written before each run (src/count)

Notation: (T', v, p); L = lines with v on 0; I_p = number of (line, node of the orbit of p, gap) that take a leaf; R_p = lines with I > 0.

1. Smallest share R_p/L keeps falling (.05 at 13, about .04 at 14). Smallest count I_p, v of largest degree, does NOT grow: v with many
   leaves has few lines at all (star: 1). Without leaves on v it grows by a factor 2 or more per node.
2. Adding a leaf on v never lowers I_p (argued: the new bracket 0-(N+1) is longest and lies over every gap, so sorted gaps and what they
   reach stay). Adding a leaf on p never lowers I_p (sibling lemma). Adding a leaf at another node q: I expect a few violations, under 1 %,
   mostly at bushy trees with few lines.
3. No small exact transfer matrix; the lines of T in which y does not come off alone are not seen by T'.
4. Zero cases: only v of degree 1, 2, 3 (as for PD4). For v of degree 4 or more every p has a ready line.

Later, before the runs:
5. Families with one big hub (deg v = 4): a zero will turn up at some hub size, since counts sit at 1 and 2.
6. Hanging (()) or longer bare paths on q: fewer drops than for a single leaf, still some.
7. Some leaf instead of every leaf (W3): zeros at degree 3 too, only rarer.
8. Hub trees at 20 to 40 nodes: some NO at deg v = 4.
