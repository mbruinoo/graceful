**No gap found** in Theorem B (Part 2 and the "δ is single" sentence included), in Theorem C (3), or in "What B and C together say".

Fresh reader, 1 Jan 2027 UTC, [brief](../../../notes/briefs/2027-01-01_fixed_rules_fresh_reader.md), on
[`fixed_rules_B.md`](../../../notes/proofs/fixed_rules_B.md). Read by hand first. Lemma 1 and Theorems C (1), (2) and A
were not the subject (the "together" section's use of (1) and (2) was checked).

* **Single distances.** No exceptional pair has three links and the links have no loop, so two classes at one new distance
  means 1 + 1 or 1 + 2 old pairs; the 1 + 2 case is only {0, 1}, {L−1, L} around {1, L−1}. Right as stated.
* **Six left-over sizes.** They are all of 3s+3 ≤ m ≤ 2s+5. Staircases (s = 0), the four differences and the witness
  pairs (s = 1, 2) and both turned-round cases check out. Each "replace φ by its mirror" keeps the hypothesis.
* **C (3).** Each new edge has one end above m−1, and the sum of the new lengths forces every other end onto v.
* **Together.** φ(0) = 0 leaves only the identity (a mirror cannot fix 0 here). The two-node path is 0 – 2 – 1 in (2)'s
  numbering with v = 1, and goes back with x → x+1.

**Own program** ([`check.py`](work_fixed_rules_fresh/check.py), does not use Lemma 1): all rules for (s, m) = (0, 3),
(0, 4), (0, 5), (1, 6), (1, 7), (2, 9) by exhaustive backtracking against all graceful trees: exactly the 2(s+1) shifts
and mirrors pass. Witness pairs, and the link description for m = 6 … 10, as written. C (3) on all graceful trees with
N ≤ 10, nothing assumed about the new edges: holds.

**Wording repair made** (no argument changed), one: in the paragraph before Part 1, "only {0, 1}, {L−1, L} and {1, L−1} do
this" could be read as three separate cases; it now says "the only such case is {0, 1} and {L−1, L}, both linked to
{1, L−1}". The page's line saying the two arguments have had no second reader is left for the helm.
