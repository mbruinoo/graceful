# Referee A on long arms, Theorem 4 (29 Dec 2026)

**Verdict: stands with repairs** (wording; made in [`LONG_ARMS_4.md`](../../../src/lobster/LONG_ARMS_4.md)). No gap in the
induction of §1 and §2 and no counterexample. One side claim (the corollary of §3) is **struck**. No status word is changed.

## Repairs
1. **The opening claimed more than the theorem.** "Each junction has a stretch bigger than one of its other branches" is
   not enough: the margin is 22, and a stretch chosen from both ends needs the sum (+44). Example not covered: two
   junctions, four equal arms of a nodes, middle stretch between a + 22 and 2a + 44. Rich and 75 were also missing.
   "What is left" now names the shared case too.
2. **The claim's hypothesis was too weak as written.** "R mixed, at least 26 nodes" does not give case (a), which needs
   nodes(R) ≥ nodes(B(u)) + 18. The R that the induction actually passes (whole stretch or lower piece) has it.
3. **Second half of the claim** (R removed) is proved only for case (b), and only case (b) junctions are asked for it:
   Y is a junction v without a lower piece exactly when v did not choose S. Now said.
4. **Root.** "Free end" must mean an end of the spine. Run on the tree without hairs, the Helly argument gives that:
   a leaf of the common part that is not a spine end would be a junction losing two neighbours.
5. **Y nothing:** the last node of A is then free; not said before.
6. **§4:** `point.cpp` searches for U and takes the first m with room; it does not read `utable.txt`.
7. **§3 corollary struck.** Theorem 1 of page two does give the first half of the claim (take G = R), but not "u on a
   place ≤ 4 with R removed", which the parent needs when it chooses R; and the root argument needs every junction to
   have a B(u). "Two long arms whose colour counts pass Theorem 2" was also muddled (Theorem 1 has no colour condition).
   *A form that looks right, not checked by me or anyone:* exempt u has two free long arms; the root is a spine end
   outside those arms and outside every other B(w); and the neighbour w either does not choose R, or R has
   nodes(B(w)) + 97 nodes, so it can be cut and its lower piece (18 letters or more) serves as u's parent.

## By hand (the brief's points)
* **Root.** B(u) ∪ B(v) = T forces the chain nodes(B(v)) > nodes(s(u)) > nodes(B(u)) > nodes(s(v)) > nodes(B(v)). So an
  end outside all B's exists, each B(u) is a child, and s(u) is the parent or the other child. One junction is included.
* **Rich gives mixed.** Not true of short pieces (3 3 3 3 3 3 3, 28 nodes), but no such piece occurs: free and whole stretches have at
  least 75 nodes, lower pieces at least 94, upper pieces at least 97, A at least 89. So 19 letters or more, and the
  middle window has 8 or more, in both reading directions.
* **Starts.** `utable.txt` has all 20 starts, `0 0` included (U is labelled by itself, so three bare nodes in U do not
  matter); `utest.py` passes. d ≤ 3, p ≤ 4, δ as stated. The 210 prefixes of page one's referee are not used here.
* **Cut.** A letter has at most 4 nodes, so the upper piece can be taken with at most B_up + 25 nodes, leaving at least
  B_low + 19. Only the two ends of the stretch chose it, so there is one cut per stretch and no other block to skip.
* **Case (b).** R–u, u–b, x–a, A–Y each get exactly the sum of one of the four boundaries (x–a is the one that skips B).
  Room in A is page one's count with S = the upper piece. Every request to D has one place within 4 of an end and the
  other at least 5 from it, on sides far larger than 10, also with smaller place 0; so both places exist and differ.
* **Order.** Claim(v, lower piece) and claim(v without S) are asked only of junctions below u. Turning a branch inside
  out is used only on separate blocks, or on the whole tree at the end. Both are allowed.

## Programs ([`work_long_arms_4_A/`](work_long_arms_4_A/))
`build.py` was written from the text before `point.cpp` was opened. It reads `utable.txt`, takes m by the rule, labels
long pieces with reader B's `lib.h`, and tests each whole tree from the definition (labels, differences, α), its root's
depth, and that it is the intended tree (rooted canonical form). Lengths are at or near the lower limits.

| run (`python3 build.py seed trees cap [comb]`) | trees | junctions | nodes | result |
|---|---|---|---|---|
| seeds 11, 12, 13, `400 6000` | 1,200 | 1 to 10 | 248 to 5,963 | all right |
| seed 14, `60 60000` | 60 | 1 to 10 | 248 to 28,855 | all right |
| seeds 21 to 24, `60 40000 comb` (a row of junctions) | 240 | 6 to 30 | 1,276 to 9,352 | all right |

All of case (a), case (b), cut stretches, free S, junction Y, m = 1 and m = 2 occur many times. Random shapes with 13 or
more junctions were mostly over the size cap (sizes compound), so large counts come from the rows of junctions.
The writer's `run.sh` passes and reproduces the table of §4 (240 trees).

Not checked: Statement D itself; §5 beyond one reading of its sum (it is right as a remark); prior work (none searched).
