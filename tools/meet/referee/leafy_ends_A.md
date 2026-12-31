# Referee A: Theorem P⁺ (pendant_B §8) and Theorem Q (PENDANT.md §7), 31 Dec 2026

**Verdicts.** **P⁺: stands, with the words below.** **Theorem Q: breaks at §7.5, item 4** (which stretch is cut). Lemmas 4, 5, the corollary, 6, 7 and 8 stand (Lemma 8 with words).

Taken as given: pendant_B §§0–7; WS Lemmas 9, 10, 10′. I ran none of the pages' programs. My programs are in `work_leafy_ends/` (the whole-tree builder is pendant referee A's, copied, with piece rows added).

## Claim 1: Theorem P⁺ — stands

* **Lemma C.** Both tables are bijections, have each sum once and fix q. Blocks checked for k = 2 … 11 (`lemC.py`). The block argument is right: block sums are (block of q) + 0 … M−1. k = 1 has no such stage.
* **Lemma D.** Places, numbers and balance right by hand and in 400 random simulations, c_j from 0 to 3w+1. It also works from the fan's last row (end piece as centre or as z₂).
* **Counts.** h = 13w+2H, U ≤ 1.02wh+w², R ≥ 1000h, λ ≥ 80R, height and caps hold up to H = λ/8,640,000 (`counts.py`, 200,000 samples, and by hand).
* **Whole trees** (w = 243, about 9.5·10⁶ edges, own final check, one altered wanted tree refused each time): **3 of 3 right.** `P_a`, `P_b`: an inner piece of 11 edges in both orientations and an end piece of 5 edges at z₂. `P2`: pieces at both brooms and one inside.

Words to add:
1. **Which end goes where.** An inner piece may be laid either way round, but then the strand from u₀ (up and round its arc) must go to the stretch at u₀ and the strand below u_H to the stretch at u_H. With H odd the ends are on different sides, so swapping the two breaks parity.
2. **End piece.** u₀ is the end node, stands at the fan's free place q and has no edge or strand upward; Lemma D's "strand of u₀" means only its place. One strand, from u_H.
3. §5's "second part has at most w² edges" is false with an end piece (it has (H+1)w more; e.g. w = 243, H = 2,000). The bound actually used, U ≤ 1.02wh+w², still holds: first part ≤ 1.02w(10.9w+H), second ≤ w²/2+(H+3)w.

## Claim 2: Theorem Q

### Where it breaks: §7.5, items 2 and 4
The proof cuts the stretch at a **leaf** z₂ ("one of them") and then quotes W§§8–9. Those use that the cut stretch H is the **longest** one: W§6 cuts the longest, and W§8, "Strands of H", uses λ_H ≥ N/m to show that H keeps at least w/m−6m+5 strands. Theorem Q assumes only that every stretch is ≥ K_m. If the cut stretch is much shorter than 6mN/w, the other stretches ask for almost all w strands (λ/R each, about w(N−λ_H)/N together) and the count fails.

* **Smallest shape:** two branch nodes with three neighbours each (5 stretches), the four legs of K_m edges, the middle stretch far longer than w·K_m. No leaf z₂ is at a long stretch.
* For spiders, or whenever some leaf stretch is the longest, it is enough to say "z₂ is the end of that stretch".
* Theorem P⁺ and P are not affected (there every stretch is ≥ 80R).

**A mend that looks right, not checked and not applied:** cut the longest stretch as in W§6 and give **each** part its own fan and window, turning the second over (WS §5 does this). Each part has Σe = −1, so Lemmas 6–8 apply to a part with a branch node. A part with no branch node is one leaf plus possibly inner nodes that lost leaves; Lemma 6 as written fails there (it would put the leaf in row 0), so that case needs its own line (leaf at the fan's q). The count mod w and the side of the second part then need restating.

### The rest
* **Lemma 4** stands (by hand).
* **Lemma 5** stands: recursion and bracket by hand; law checked on 3,847 random (D, r) lists with rows of w at both ends.
* **Corollary** stands. It also holds with the branch node having any number of edges up (0 to 3): with k up, count it in X_i with weight 1−k and the same recursion results. So d is unchanged. It assumes that "x takes any number of lost leaves" means x at its split point; Lemma 4 shows that this suffices, not that it is forced. Say it.
* **Lemmas 6, 7** stand: by hand, and 20,000 random (excess, side) lists for Lemma 6, 11,483 of them through every condition of Lemma 7 (`l567.py`).
* **Lemma 8** stands, using more than the statements of WS give. Exactly what is used:
  * Lemma 9 with **free directions for all marks not in the given edges**: in its proof, not in its statement.
  * Lemma 10′ with (i) a list of **protected marks** (the paths upward), (ii) its **general position** condition, which its statement only points to in the proof. Ranges a ∈ [q, 3q+w/18), b ∈ [5w/9, 13w/9) and distinct marks are as stated, and hold here.
  * Words: "at least five of each kind" is not enough. Each T_i, U_{i+1} must be at least D_i−w in number, plus a T_i for an end. The number stays bounded, so this is harmless.
  * Words: in stage i only row i is renamed; row i+1 keeps its places. (With both renamed the sums would not start at q.)
  * The protected path marks may equal the mark 1…1 of (q, w−1), with the same directions +1. The page says this; the list given to 10′ must allow it.
* **Own program for Lemma 8** (`lem8.py`, w = 3⁹⁵): T and U with the exact sums and shares in [0.40, 0.44], all new sums in [5w/9, 13w/9), totals of missing and surplus sums equal, marks distinct, degrees, paths, no shared arc, no downward walk into a U or special node. **40 of 40** drawn cases right (2 in a first run, 38 in a second). With +1 on all unused marks, the 12 cases I looked at all failed. **Not in it:** the exchanges of 10′, and Lemma 6's own (large) rows; I used rows below 31.
* **§7.5 otherwise:** number of edges mod w right (ΣD_i is fixed by shape and sides, a row 5.3 adds 2); side of z₂ right.

## Not checked
No whole tree for Theorem Q (the proof's width cannot be written out; I did not build a small-width window). The page's §§5, 7.6, pictures and prior work.
