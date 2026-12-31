# Referee A1: the weave, Theorem 7 (WEAVE.md §§1–6), 31 Dec 2026

**Verdict: stands with these words.** No step of the construction failed. The gaps are places where the text does
not say what to do, plus one garbled sentence.

## Words to put in

1. **§5, "The right number of edges".** The sentence with `c+(w+2)s′+…` cannot be read: `c`, `s′` and the dots are
   not defined. What is needed: the fan has 2q(q+1) edges and so has the mirrored fan (the second count is nowhere
   stated); the centre and the plain stages add multiples of w; a row 3.1 adds w, or 2w+b if b > 0; a row 3.2 adds
   w; a row 3.3 adds 2w+2. So N ≡ 2·2q(q+1) + Σb + 2s (mod w), which fixes s.
2. **§3.4, "position in the block of the other row".** Say which block. If the block in the exchange row has high
   digits m, the block above has high digits P^(−1)(m) and the block below P(m) (as outside the block). Any other
   choice breaks the places.
3. **§4–§6, whose leaf is whose.** The leaves that Lemma 3 "gives" to a branch node are only a count by side; they
   need not be its neighbours in the tree. Say so.
4. **§6, "belong to a stretch already".** This is a choice: the d strands of a branch node's piece are given to its
   d stretches, one each, in any way, after the upper part is made. The strand of z₂'s neighbour-stretch end goes to S_m.
5. Minor. §3.1: "For j = k−1 also" is not needed (j ≤ a/2−1 ≤ k−2). §4 takes L ≥ 3; say that a path (L = 2) is
   classical. §2: that the mirrored fan's caps pair q−i with q+i is asserted; one line: it is the pairing of §2's
   induction in the row 2q of the unchanged fan.

## §9's list, by hand and by program

1. **§2.** By hand: the lists join y and 2h−1−y of row 2h−1 to h±(i+1) of row 2h, and the next h joins these to
   i+1 and 2h′−1−(i+1). So in row 2q−1 the pairs are y, w−2−y. The new last stage uses each y once, each x ≠ q
   once, and the sums q, …, 3q−1. Program: pairs in row 2q−1 and row 2q for q up to 364; places for q up to 1093.
2. **§3.1 with a, b > 0:** right (also run end to end with (a, b) = (2, 1)). **§3.2:** by hand, the places r_i±3^j,
   j ≥ 2, differ from each other (in the low digits, between r₁ and r₂) and from the values 1, 2 (in digit j); each
   pair of edges moved to r_i exchanges the two sums in digit j. Program: every pair of odd degrees 3, …, 2k−1 for
   k = 3, …, 8: sums q, …, 3q once each, degrees right, leaves without edges downwards.
3. **Lemma 3:** right. By hand all cases. Program: all lists of branch degrees with L ≤ 8, all colourings of branch
   nodes and leaves, all z₁, z₂, all distributions and all choices in the two exchange steps: the steps always end
   with only same-side, own-side-only odd nodes (22,024 end states).
4. **§5, side of z₂:** right. N ≡ number of high nodes of odd degree (mod 2), for the given tree and the built one.
5. **§6:** right. Moving r_i by e changes λ₁+…+λ_i by 2e and no other partial sum; at most 8 strands leave S_i,
   c_i ≥ 18, so at least 10 remain, at least 4 arcs. In every run below, the second pass gave the exact lengths.

## Own builder

[`work_weave_A1/`](work_weave_A1/): `build.py` (from the text only; writer's programs not read or run), `tests.py`,
`small.py` (items 1–3 above). Own final check, which does not use the construction: numbers 0, …, N once; lengths
1, …, N once; α; a tree; stretches between nodes of degree ≠ 2 equal to the given tree with exact lengths.

* **58 trees came out right,** 0.4 to 12 million edges: 3 to 7 leaves; one or two branch nodes of degrees 3 to 7;
  both kinds of centre; 3.1 with b only, a only and both; 3.2 with degrees (3,3) and (5,3); 3.3 with s = 3, 79, 80;
  3.4 in every tree. w = 81 (most) and w = 27.
* **Both w are below the constants of the text** (k ≥ L+2 asks for w ≥ 243). Not run at the text's constants.
* My K is smaller than Lemma 2's in the upper part (only the few positions concerned are routed by 3-cycles).
* Stops that are my builder's finite size, not the text's: a few trees were too short for my placing of the
  exchange rows (four passed when made longer; one tree with s = 80 and five leaves was not finished).
* A practical note: the "bounded" error in §6 is large (the upper part has about s·K stages). My builder chose the
  C_i with N/w in place of R. The theorem is not affected.

**Not looked at:** §8 (prior work), §10 (A2's part), the writer's programs and their counts.
