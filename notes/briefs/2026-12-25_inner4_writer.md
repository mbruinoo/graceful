# Brief: write the large-n proof of Conjecture H from A′-26 and N (second writer)

**Target served.** Option A, caterpillar line, Conjecture H as worded ("there is an N").
**State.** `src/catpos/INNER3.md` is an outline; referee A (`tools/meet/referee/inner3_A.md`, row 268) found three
false lines and lists eight missing ones; the conclusion survived 2 million adversarial pairs to 3,000 nodes.
A′-26: stands under referee A, reader B running; cite it as a hypothesis. N: Proved.

**Your job.** Write `src/catpos/INNER4.md`: a complete argument for n ≥ n₀ with n₀ explicit, every inequality
with its bounded terms, no estimated constant. Use the referee's report as the work list, in its order of weight:
1. A new §3 (short X). The L0 condition is a + b + threshold ≤ 1; L1 with M's last step on place 0 or 1 reached
   all 168 test pairs. Find the case split and PROVE the room is positive: an interval search over the limit
   curves with rigorous error bounds counts as a proof if the program is short and stated; a hill climb does not.
2. Bounded terms carried through, giving K and n₀. A large n₀ is fine; a false one is not.
3. Parity (§4) rebuilt on the stricter block lemma, which closes (referee's program).
4. Handover at |X| = t; layout X, B, Y for x_R near t (closed for |t − x_R| ≤ 5, not 6 to 16); v within 18 nodes
   of an end; X too small to answer M; t = 0, 1 in nearly all-leafed surroundings.
5. A program that follows YOUR text literally (conditions as printed, no extra modes) on the referee's families
   at 300 to 3,000 nodes and at sizes just above n₀ if feasible; fix `kappa.py` / `wall.cpp` or replace them, and
   read `direct.cpp`, `hand.cpp`, `edge.cpp` for the same kind of slip.
Words the theorem covers may exclude Theorem U / U2 words (Proved) where that shortens the argument; say so.

**Ends the attempt if:** a region of the limit curves where no layout of a bounded set has positive room (give the
curve), or a finite lemma that does not close and has no substitute. Then say what slope would be needed.
**Search done.** `INNER2.md`, `THREE.md`, `INNER3.md`, `inner_A.md`, `inner3_A.md`, `SLOPE.md`, rows 255 to 268.
No novelty claim. **Own lead.** A fifth (lowering n₀; slope 0.24 or 0.22 if it buys room: both Tail Lemmas close).
**Size.** One usage window, at most 3 subagents; at the limit stop and report where the text stands. Scratch store
allowed (tree names and counters only, nothing personal). No sum masks or packed words above 64. One picture for
the author if a new layout appears (plain vocabulary).
