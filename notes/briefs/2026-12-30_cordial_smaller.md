# Brief: how early do the exceptions stop? (30 Dec 2026)

**Model:** the first writer of BOUND.md and CONSTANT.md if alive, else Sonnet. Three hours. **Serves:** README 46.0 proves it from about k³ ln k edges; the conjecture there says |A| + 2 nodes. The gap is the open part, and k close to n is where the graceful conjecture lives.
**Prior-work hits:** as in the paper brief; Hovey's leaf lemma (mk to mk + ⌊k/2⌋ + 1 nodes) and its reduction to finitely many cases (Driscoll 2019) are the known tools below any size.

1. **All trees, no condition:** lower k³ ln k. Where is the loss: the 2kC term of K, the number of rounds, or "inner nodes at most n/k"? A mixed scheme (inner nodes on few values, not only 0, with the big bunches filling) looks able to give k² ln k. Is k ln k possible?
2. **Scan first, coarse:** for k = 16, 32, 64, 101 and n = 2k, 3k, 5k, 10k, 20k, the families that ought to be worst (bunches of all different sizes; many bunches of k − 1 leaves; brooms), sums and differences: does a simple search always finish? Write the expected result before the run.
3. **Ends the attempt:** a proof of a smaller power of k, or a clear reason why this method stops, with the family that shows it.
Output: `src/alltrees/SMALLER.md`. Helm's guess: k² ln k comes out, k ln k does not.
