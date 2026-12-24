# T1, T2, T3: the parity troubles of Statement A

24 Dec 2026. Follow-up to [SUM.md](SUM.md) §3, whose Lemma left parity aside.

**Correction, same day.** [Referee A](../../tools/meet/referee/sum_A.md) settled the same cases in parallel, by the same key cut, and found that this page's list is incomplete. T2 blocks every *odd* place of the last node in Case 2, and there is a fourth case, **T4**: a run 0 0 at the cut in Case 2 (1^11 0 0 1^29 0, p = 1, q = 30). Both are cured by moving the cut 1 to 3 steps to the right, past the bare nodes. Read §1 and the Case 2 paragraph below with that in mind; the referee's §4 is the fuller version.

**Result.** None of the three is fatal. T1, T2 and T3 can each be avoided by moving the cut one or two steps, with one exception: where T1 and T2 meet, in the family **F**: `1^(q-1) 0 1^b`, b even, first node on 1, last node on q. One cut into Statement A never reaches F; two extra statements about words with at most one bare spine node do. So parity costs Statement A nothing beyond its base.

| Claim | Status |
|---|---|
| T1, T2, T3 close, for n ≥ 83, given the Lemma and the base of A | argued here, **not refereed**: keep as **Conjecture** until it is |
| Words with at most one bare spine node: every demand of A not excluded by parity is met, 96 ≤ n ≤ 300; F is met, 83 ≤ n ≤ 300 | **Observation** (one program; complete searches to 18 nodes, then cuts; **no part of A assumed**) |
| One cut into A loses only F: 78 of 754,966 (at most one bare inner node, n = 83–170), 18 of 2,098,111 (at most two, n = 83–101), 3 of 817,890 (random words 1…1 0 …, n = 83–130) | **Observation**; all 99 losses read and in F |
| "Leave F out of A and one cut suffices" | **Fails**: new losses, e.g. 1^3 0 1^38, n = 83, p = 1, q = 38 |
| Statement A itself | still **Conjecture**: its base, 24 to 82 nodes, is not checked |

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| word, 1, 0 | the spine read from one end; 1 = a node with a leaf, 0 = a bare node. Never 000 | 1 1 0 1 has 7 nodes |
| 1^k (comb) | k spine nodes in a row, each with a leaf | 1^3 = 111, 6 nodes |
| step | position along the spine, counted from 1 | the bare node of 1^3 0 1 is at step 4 |
| place | position of a node counted from the outer end of its own side, from 0; *depth* counts from the inner end | on a side of 5, place 1 is depth 3 |
| p, q | places of the first and the last spine node; F, G are their sides | p = 1, q = 20 |
| λ(n) | 7⌊n/24⌋ − 3, the lowest q that A asks for. λ(a+b) ≥ λ(a) + λ(b) + 3 | λ(83) = 18 |
| x \| y, z, u, d | cut into x (outside) and y; z = last node of x, u = first of y; u is on place d and z on depth d | 1^12 \| 1^5 0 1^22 |
| Gₓ, c | Gₓ = number of nodes of x on side G; the last node is asked for on c = q − Gₓ in y | q = 20, Gₓ = 18: c = 2 |
| known | every node with exactly two neighbours has its place fixed by the demand, so parity decides | a comb: only the two ends |
| D | (A−1)(B−1) + the places of the two-neighbour nodes, mod 2. Must be 0; D adds over a cut | 1^4, p = 0, q = 1: 1 + 1 = 0 |
| forced | a bare node beside a bare end: if that end is on its extreme place, it is on the other side's extreme place | 0 0 1…, p = 0 |

## 1. What they are

The Lemma cuts after a step k on side G with c ∈ {0,1} and offers two consecutive values of d. If only one piece is known and its cut node has a leaf, D changes by 1 between them, so one is right. If both are known and nothing is forced in a piece that is not forced in the whole word, D(x) + D(y) = D(w) = 0 and one d suits both. Three cases remain in Case 1 (a fourth in Case 2, see the correction).

**T1.** x = 1^(k−1) 0 with p = 1. The cut is just after the first bare node. In x that node has one neighbour, so the only two-neighbour node of x is its first, on the odd place 1. D(x) = 1 for every d.

**T2.** y = 0 1^j with c = 1. The mirror image: the cut is just before the last bare node, and the only two-neighbour node of y is its last, on 1. D(y) = 1 for every d.

**T3.** y = 1^j 0 0 with c = 0, and x known. The last node of y is on its extreme place, which forces the bare node beside it; in the whole word it is on q and forces nothing. x and y can then want opposite parities of d. The word is 1^r 0 0, 0 1^r 0 0 or 0 0 1^r 0 0.

## 2. Moving the cut

Room for d at a cut: from λ(|y|) to P − 1 − λ(|x|), P = nodes of x on the side of z. As q ≥ λ(|x|) + λ(|y|) + 3, two consecutive values fit whenever P ≥ q − 1.

**T1, c = 1.** Cut one step later. x = 1^(k−1) 0 ∗ has the bare node inside, so x is not known. P = k = q − 1, and c is 0 or 1. T2 there would need 0 0 0; T3 needs x known. (If |y| falls below 24, use the Lemma's Case 2 instead: y has 58 or 59 nodes, x is a shorter comb, u is on 1, and y holds the bare node inside.)

**T1, c = 0.** Now q = k. Cut one step earlier: x = 1^(q−1), P = q − 1, c = 1. Only T2 can go wrong, and then the word is 1^(q−1) 0 1^b: this is F.

**T2.** Cut two steps later. x ends in 0 1 with the bare node inside, so x is not known; z is on side G, P = Gₓ = q, c = 0; y is a comb, and picks d. (If |y| was 25, y becomes 1^11 with its last node on 0; the table has it for every d ≥ 4 of the right parity.)

**T3.** Cut one step earlier, c = 1. The bare node beside the end is no longer forced, so y is not known and x picks d. For 1^r and 0 0 1^r, P = q − 1. For 0 1^r starting on side G, P is only q − 2; C2 below gives back the missing place.

**Case 2 of the Lemma** (|y| = 58 or 59, d ∈ {0,1}). The same moves work: for n ≥ 95 several sizes of y from 58 to 71 are allowed, and at sizes 58 to 71 the bound λ = 11 does not change. T3 does not arise: a forced extreme place in y is extreme in w too.

## 3. The family F

Three helper claims, all with the parity right, for the words

* **C1**, comb: first node on 0, 1 or 2, last on any q ≥ λ(n) − 1.
* **C2**, 0 1^i: first on 0 or 1, last on any q ≥ λ(n) − 1.
* **C3**, 1^b 0 1: first on 2, last on λ(n) or λ(n) + 1.

**Base** ([`onebare.cpp`](onebare.cpp)): the last misses are at n = 94 (C1), 71 (C2), 47 (C3); above those, none to 300. F: none from 83 to 300.

**C1 and C2, n > 300.** If q ≥ λ(n) + 13, peel: for a comb, x = 1^12 with first on p and z on depth p, leaving the same demand with q − 12 and n − 24; for 0 1^i, x = 0 1 with z on its only place, leaving a comb with first on 0. If q is smaller, cut where Gₓ = q. Then y is a comb with last node on 0; d may run from λ(|y|) − 1 to P − λ(|x|), P ≥ q − 1. As q ≥ λ(|x|) + λ(|y|) + 2, that is at least two values. Take the one that suits x; the whole word is known, so it suits y.

**C3, n > 300.** Cut where Gₓ = q (q < b). x is a comb with first on 2. y = 1^(b−q) 0 1 with last on 0 and its bare node inside: a demand of A on a smaller word, not known. At least two values of d; take the one that suits x.

**F, n > 300.** 
* *q ≥ λ(n) + 5.* Peel 1^12 with ends on place 1 and depth 1. What is left is F again, with q − 12 and n − 24, and q − 12 ≥ λ(n − 24).
* *q ≤ λ(n) + 4.* **Cut two steps before the bare node.** x = 1^(q−2) with first on 1; y = 1 0 1^b with last on 2, whose bare node is inside, so parity asks nothing of y. x asks for d odd. By C1, d may go up to q − 2 − λ(|x|); y read backwards is C3 for d = λ(|y|) and λ(|y|) + 1. Both values fit, since q ≥ λ(|x|) + λ(|y|) + 3. One of them is odd.

The last cut is the whole point: A allows c = 0 and c = 1 only, and both are blocked in F. c = 2 is not.

[`sum_family.py`](sum_family.py) replays the counting of this section for n to 4000: 0 of 2,119,306 demands not covered. It checks inequalities, not labellings.

## 4. Not checked

* The base of A (24 to 82 nodes), as before. §2 and C3 use A on smaller words.
* No referee has read this page. The tables come from one program; a second, separate one is needed.
* Case 2 above is the shortest part of the argument and the first place to attack. The runs of [`parity.cpp`](parity.cpp) found no loss there, for words with at most two bare inner nodes and for random words.

## Commands

```sh
cd src/catpos && mkdir -p out
g++ -O3 -march=native -std=c++17 -fopenmp -o out/onebare onebare.cpp && out/onebare 18 300      # 17 s: tables of the class, C1-C3, F
out/onebare 18 190 3 60 96                                                                      # A with p in {0,1,2}: one cut loses 0 of 377,714
g++ -O3 -march=native -std=c++17 -fopenmp -o out/parity parity.cpp && out/parity Z 83 170 1     # one cut into A; also: Z 83 101 2, T 83 130 150
NOF=1 out/parity Z 83 200 1                                                                     # A with F left out: fails
g++ -O3 -march=native -std=c++17 -fopenmp -o out/parity_rec parity_rec.cpp && out/parity_rec 82 170 1   # losses carried forward: 186 of 754,966
python3 sum_family.py
```

The tables are rebuilt in 17 s, so they are not in the scratch store.
