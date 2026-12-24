# Handover, caterpillar unit (24 Dec 2026)

**Settled:** [`WRITEUP.md`](WRITEUP.md) (Proved), [`THEOREM.md`](THEOREM.md) (class S, referee A passed, reader B running), [`TAIL.md`](TAIL.md) (bare tails, not refereed).
**Running:** `out/cover 20 61 5 4000 1 > out/cover.txt` (second base program for THEOREM.md, unseeded; hours).

**Now: one class that contains S.** Class U(β): at most 1 leaf per spine node; inside the word (first and last letter free) at most 2 bare nodes in a row; for one of the two sides, E: in every stretch the bare nodes on the other side O outnumber those on E by at most β. β = 0 is S.
* Scan ([`onecut.cpp`](onecut.cpp)): with M bare nodes on the wrong side a usable cut exists for every demand in random words of 80 to 130 nodes, margin j = 5 up to M = 6, j = 6 at M = 9. So M hardly matters; the lead β should be the parameter.
* Demands at β = 1, 26 to 30 nodes, 100 sampled words: all found except where v is on place 0 near a bare end and the first nodes are forced. So "excluded" must be computed from the cause (try the sums 0 … 5), not from a list of shapes.
* Words: growth 1.371 per node at β = 1 (5.8e5 at 40, 1.4e7 at 50, 3.2e8 at 60 nodes), 1.426 at β = 2.
* Plan: `unify.cpp` (tables to 26 nodes, one join with marginals above, search for the rest, exceptions list), then usable cuts by rule for the sizes above, then the window check for all sizes as in `tools/meet/referee/work_sameside_A/lemma2.cpp`.
