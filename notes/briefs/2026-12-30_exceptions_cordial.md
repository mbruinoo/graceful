# Brief: which trees are the exceptions? (30 Dec 2026)

**Model:** Sonnet (programs and a table). One session, 90 minutes, mostly machine time.
**Serves:** README 46.0 says that for each abelian group A only finitely many trees are not A-cordial. Which ones? For Z₂×Z₂: exactly the paths of 4 and 5 nodes (Erickson and others 2022).

1. **Coarse first.** For A = Z₂³, Z₄×Z₂, Z₃×Z₃, then Z₂⁴, Z₄×Z₄, Z₂²×Z₄, Z₈×Z₂, Z₆×Z₂: every tree with n from 2 up to as far as an hour allows (at least |A| + 4), exact decision, the list of failures by n. Use `src/gentrees.py` or the built-in generator; a tree is decided by search with counts, twice checked where it fails (two separate programs, the second only on failures).
2. Known obstruction at n = |A|: Σ(deg − 1)·x can be forced (Jamison and Kinnersley; Cichacz, Krupińska and Woźniak 2025). Which failures does a sum argument of this kind explain (write the condition for general n: flat counts, degrees mod the exponent), and which not?
3. **Expected by the helm:** all failures have n = |A| or |A| + 1 nodes, and every one is explained by the degrees modulo the exponent. The first failure outside that is the interesting thing: draw it.
4. A fifth of the time for your own lead. If a clean statement appears ("every tree with at least |A| + 2 nodes ..."), throw random big trees at it (n = 2|A|, 3|A|, |A| to 64).

Output: `src/alltrees/EXCEPTIONS.md` with the table (group, n, trees, failures, first failure drawn), bounds stated exactly, status word Observation. No large files in the repository.
