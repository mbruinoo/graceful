# A cut always exists: proof by hand for the wider class

**Lemma 2 (for all n ≥ 104).** *Let w be a word of class U ([WIDE.md](WIDE.md)) with n ≥ 104 nodes. For every node v there is a cut, or a cut of the mirror image, that meets U1 to U5, with |R_x − R_y| ≤ 8 and at least 31 nodes in each piece.*

**Status.** Written 24 Dec 2026; referee A has re-derived every case by hand and found one slip, now corrected (interim report, [draft](../../tools/meet/referee/wide_A.md)); no second reader yet. It replaces the window check of WIDE.md §3 from 104 nodes on; for 65 to 103 nodes the program `small.cpp` with `cuts.cpp` remains. The choice made in the text is also a program, [`handcut.cpp`](handcut.cpp), which takes the cut the text names and tests U1 to U5 from their wording (§6).

**Idea.** Cut nearest the balance point. The balance rule (U1, U2) always holds there; what can go wrong (U3, U4, U5) goes wrong only if one piece has almost no bare node. Then that piece is known letter by letter, and one of the neighbouring cuts works.

![a cut that fails and the one that works](../../figures/catpos_lemma2.png)

## 1. Notation

Steps 1 … L. A letter 0 is a *bare* step, a letter 1 a *leafed* step. a, b = first and last letter. Steps are alternately on E and on O. s = step of v (as spine node or as its leaf). "Zero" = bare step.

**Surplus.** sur = (zeros on O) − (zeros on E), over whatever stretch is named. X = surplus of steps 1 … s − 1, Y = surplus of steps s + 1 … L. What the class gives:
* **(S)** in a stretch of 2 … L − 1 the surplus is ≤ 1. In particular *two zeros on O have a zero on E between them.* A stretch with one end letter of w: ≤ 2.
* **(Z)** no three zeros in a row, end letters included.

**Imbalance.** g(c) = R_x − R_y for the cut c | c + 1. From c − 1 to c it grows by 2, except that it stays if step c is a zero *not* on side R. Such steps are never adjacent, so g is constant on at most two cuts in a row.

**Kinds of cuts.** *Left cut*: v is right of it, c ≤ s − 2, U1 is g ≤ 0. *Right cut* (left cut of the mirror image): c ≥ s + 1, U1 is g ≥ 0. Counting nodes: a piece has (nodes on O) − (nodes on E) = its surplus. So the **miss** Q_y − P_x of U2 is

| | v on E | v on O |
|---|---|---|
| left cut, c on E | −g + sur(y) | −g + sur(x) |
| left cut, c on O | −g − sur(x) | −g − sur(y) |
| right cut, c on O | g + sur(x) | g + sur(y) |
| right cut, c on E | g − sur(y) | g − sur(x) |

(x = left piece, y = right piece, always.) U2: miss ≤ 5, or miss = 6 with both pieces free and v's piece not tight.

**What can kill a left cut c with U1 and U2** (read off from U3, U4, U5):
* **K1** (x too bare of zeros; U3, or x tight at z): a = 1 and x = 1 1 … 1 0^r with r = 1 or 2, step c included. So step c is a zero.
* **K2** (U4): step c + 1 is a zero, y has no other zero before b except perhaps v itself, and (b = 1 or v is bare).
* **K3** (y tight at u): s = c + 2, and the zeros of steps c + 2 … L − 1 are exactly: v the leaf, steps s + 1 (and s + 2); or v bare, steps s and s + 1.
* **K4** (y tight at its far end): v near the end of w, all zeros of y before b in one run beside v there; and step c + 1 is a zero, or x is not free and g ≥ −1.

A right cut has the mirrored kills K1′ … K4′. Notice: *K1 needs step c bare, K2 needs step c + 1 bare.*

**(F) The surplus at a tight far end.** If y is tight at its far end, the zeros of the run, v and b together have surplus ≤ 0 if v is on E, and ≥ 0 if v is on O. (v on E, shapes of WIDE.md read from the right. A: L is on O and leafed, the run is L − 1 on E, then L − 2 on O: 0, −1, 0. B: L on E bare, L − 1 on O bare, no more by (Z): 0. C: L on E; the run L − 2 on E, L − 3 on O: −1 or 0, and b adds 0 or −1. D: L − 1 on E, L − 2 on O, b = 1 by (Z): 0. For v on O exchange the signs.)

**Room.** Each step has at most one node on R and R has at least (n − 1)/3 > 34 nodes, so there are at least 17 steps on both sides of the balance point. All steps named below are within 9 steps of it, so none is an end letter; steps near the far end are far from them.

**Balance point.** c₀ = last cut with g(c₀) ≤ 0; σ₀ = −g(c₀) ∈ {0, 1}. Mirroring if necessary, **s ≥ c₀ + 1**. (If s ≤ c₀, mirror. Let c₀′ be the first cut with g ≥ 0. The mirrored v is then beyond the mirrored balance point unless c₀′ < s ≤ c₀; then g(c₀′) = g(c₀) = 0 and step s = c₀ is a zero not on R, which cannot carry v or v's leaf.)

e = last E-step ≤ c₀, σ = −g(e). So σ = σ₀ if e = c₀.

## 2. v on E, and (s ≥ c₀ + 2 or v is a spine node)

*Here s ≥ e + 2.* (If s = c₀ + 1 is an E-step, e = c₀ − 1.) If e = c₀ − 1, step c₀ is on O: σ = σ₀ if it is a zero, σ = σ₀ + 2 if it is leafed. **Left cut at e:** m = σ + sur(y) ≤ 3 + 2: U1, U2 hold. Write Y_e = sur(y) at e, m = σ + Y_e. The next left cuts, with [i] = 1 if step i is a zero:

* e − 2: miss m + 4 − [e − 1] − [e].
* e − 1: miss σ + 2 − sur(1 … e − 1).
* e + 1 (if e + 1 ≤ c₀ and s ≥ e + 3): miss −g(e + 1) − sur(1 … e + 1).

If the cut at e is not killed, done. If it is:

**K1, r = 1** (x = 1 … 1 0).
* *Cut e − 1:* miss σ + 2 ≤ 5; x is all 1s, so K1 does not apply; u = step e is a zero on E. It is usable if y (beyond e) is not tight at its far end and has a zero other than v and b, or has b = 0 with v not bare. Otherwise the zeros of w before b are step e and (nothing, v, or a run beside v at the far end).
* *Then cut e − 2 if m ≤ 2:* miss m + 3 ≤ 5, z and u leafed, y free by step e and not tight (e is far from the end; s ≥ c + 4).
* *Then m ≥ 3.* If only v is a zero or none is, and also at a tight far end (F), Y_e ≤ 1; so σ ≥ 2, e = c₀ − 1 and step e + 1 is leafed.
  - *s ≥ c₀ + 2 = e + 3:* cut e + 1: −g = σ − 2 ≤ 1, sur(x) = −1, miss ≤ 2. x is free by step e. Step e + 2 is leafed, as the only zeros after e are at v or far away. No K3 (a zero beside v would be a further zero).
  - *s = e + 2 = c₀ + 1:* right cut s + 1: g = 4 − σ₀ ≤ 4 as s + 1 is leafed; sur(x) ≤ −1; miss ≤ 3. Step s + 2 is leafed (no K1′), x is free by e (no K2′), step s − 1 is leafed (no K3′).

**K1, r = 2** (x = 1 … 1 0 0, zeros e − 1, e; so step e + 1 is leafed). Its surplus is 0.
* *m ≤ 3: cut e − 2:* miss m + 2 ≤ 5; z leafed, all 1s; y free by step e, not tight.
* *m ≥ 4:* then σ ≥ 2, e = c₀ − 1.
  - *s = e + 2:* right cut s + 1: g = 2 − σ₀ + 2(1 − [s + 1]), sur(x) = −[v] + [s + 1]; miss ≤ 4. No K2′ (x has zeros), no K3′ (s − 1 leafed). K1′ would mean b = 1, step s + 2 a zero, perhaps s + 3, then 1s: Y_e = −[v] + [s + 1] − 1 + [s + 3]. As m = 2 + σ₀ + Y_e ≥ 4, Y_e ≥ 1, so s + 1, s + 2, s + 3 are zeros: against (Z).
  - *s ≥ e + 3:* cut e + 1: −g = σ − 2 ≤ 1, sur(x) = 0, x free, z leafed. K1 does not apply. K2 or K4 with step e + 2 a zero (on E): then Y_e = −1 + (v, b or the far run) ≤ 0, so m ≤ 3, no. K4 with e + 2 leafed: x is free, no. K3: s = e + 3 on O, so v is the leaf; zeros s + 1 (on E), perhaps s + 2, perhaps e + 2. m ≥ 4 needs Y_e ≥ 1, so σ = 3, s + 2 a zero, b a zero on O, e + 2 leafed. **Right cut e + 5** = s + 2: g(e + 1) = −1, so g(e + 5) = 5; sur(x) = 0; miss 5. Step s + 3 is leafed; x is free; s = c − 2, so no K3′.

**K2, K3 (with s ≥ c₀ + 2), or K4 with step e + 1 a zero; not K1.** *Then σ ≤ 1 and Y_e ≤ 1, so m ≤ 2.* K2, K4: step e + 1 is a zero not on R, so σ = σ₀. Y_e = 1 + rest; the rest is ≤ 0 by (F), or it is v (≤ 0) and b, where b = 0 only if v is bare (−1). K3: v is on E and s = e + 2 is an E-step, so v is bare, zeros s, s + 1, step e + 1 leafed by (Z), c₀ = e, and Y_e = 0 + (b) ≤ 1.
In all three, y keeps a zero other than v (e + 1 or s + 1) for every cut c < e, far from the far end; so no K2, K3, K4 there.
* *Cut e − 2:* miss ≤ 6 − [e − 1] − [e]. Usable unless K1, or miss = 6 and x not free.
* *Otherwise cut e − 1.* Then the zeros of steps 2 … e − 3 are at most e − 3 (K1 with r = 2). So sur(1 … e − 1) ≥ −2 (a and e − 2 at worst), miss ≤ 5. Usable unless K1.
* *Otherwise cut e − 3.* K1 at e − 1: a = 1, x = 1 … 1 0^r ending at e − 1. If r = 1, step e − 2 is leafed and x at e − 2 is all 1s: no K1 there and miss ≤ 5, so cut e − 2 was usable. So r = 2, zeros e − 2, e − 1, and e leafed by (Z). −g(e − 3) = σ + 2 + 0 + 2 ≤ 5, sur(x) = 0, all 1s.

**K3 with s = c₀ + 1 = e + 2.** Again v is bare, zeros s, s + 1, all other steps after e and before b leafed; σ₀ = −g(s − 1).
* *Right cut s + 1:* g = 2 − σ₀, sur(x) = sur(1 … e) ≤ 2, miss ≤ 4. Step s + 2 is leafed, s − 1 is leafed. Usable unless K2′: no zero in 2 … e.
* *Then right cut s + 2:* g = 4 − σ₀, −sur(y) ≤ 1, miss ≤ 5; steps s + 2 and s + 3 leafed, s = c − 2.

**K4 with step e + 1 leafed; not K1.** x is not free and σ ≤ 1; so e = c₀ and Y_e ≤ 0 by (F), m ≤ 1. *Cut e − 2:* miss ≤ 5, −g ≥ 2, z and u leafed, no zero in x. Usable.

## 3. v on E, s = c₀ + 1, v the leaf at an O-step

So step s is leafed, s ± 1, s ± 3 are on E, s ± 2, s ± 4 on O; g(s − 1) = −σ₀, g(s) = 2 − σ₀. The four nearest cuts:

| cut | miss |
|---|---|
| A: left at s − 3 | σ₀ + 4 − [s − 2] − [s − 1] + Y |
| B: left at s − 2 | σ₀ + 2 − [s − 1] − X |
| B′: right at s + 1 | 4 − σ₀ − [s + 1] − Y |
| A′: right at s + 2 | 6 − σ₀ − [s + 1] − [s + 2] + X |

K3 can hit only B, K3′ only B′. No K4.

**(i) B and B′ both have miss ≤ 5.** If one is not killed, done. Otherwise a pair of kills (B, B′):
* *K1, K1′:* a = b = 1; zeros s − 2 (and s − 3); s + 2 (and s + 3); perhaps s − 1, s + 1; no others. X = 1 − [s − 3] − [s − 1], Y = 1 − [s + 3] − [s + 1]. If s − 3 is leafed: **A**, miss ≤ 5, all 1s, y free. If s − 3 is a zero and s + 3 is not: X ≤ 0, **A′**, miss ≤ 5, the same mirrored. If both are zeros, s ± 1 are leafed and **left cut s − 4** has −g = σ₀ + 4, sur(x) = 0, miss ≤ 5, all 1s.
* *K1, K3′:* zeros of 1 … s − 1 are s − 2, s − 1. **A**: miss σ₀ + 2 + Y ≤ 5, x all 1s, y free.
* *K3, K1′:* zeros s + 1, s + 2 after s, b = 1, Y = 0. If X ≤ 1 + σ₀: **A′**, miss 4 − σ₀ + X ≤ 5, y all 1s. Otherwise X = 2, σ₀ = 0: **A**, miss ≤ 4; X = 2 needs a = 0, so no K1; y is free.
* *K2, K3′:* step s − 1 is a zero, no zero in y otherwise, b = 1, Y = 0, zeros of x: s − 1, perhaps s − 2. **A**: miss ≤ 4, z leafed, y free.
* *K3, K2′:* the mirror image: a = 1, X = 0; **A′**: miss 5 − σ₀ − [s + 2] ≤ 5.
* *K3, K3′:* zeros s − 1 (s − 2), s + 1 (s + 2) and perhaps a, b. Y ≤ −1 + [s + 2] + 1 ≤ 1. **A**: miss ≤ σ₀ + 3 + 1 ≤ 5, z leafed, y free.
* *K1, K2′*; *K2, K1′*; *K2, K2′* contradict each other: K2 says that no step after s and before b is a zero, and that s − 1 is one; K1′ and K2′ each need a zero after s, and K2′ none before; K1 needs one before s.

**(ii) B has miss ≥ 6:** X + [s − 1] ≤ σ₀ − 4 ≤ −3. **A′** has miss ≤ 3. x has a zero other than a (a gives at most −1): no K2′. If K1′: b = 1, zeros s + 3 (and s + 4), perhaps s + 1, s + 2. Then **B′**: Y ≥ −1 − [s + 1], miss ≤ 5; no K2′, and no K3′ (its x has X ≥ −2). If K1′ again: zeros s + 2, s + 3, then 1s. Then **right cut s + 4**: g = 8 − σ₀, sur(x) = X + 1 − 1, miss ≤ 4, step s + 5 leafed, x free.

**(iii) B has miss ≤ 5, B′ has miss ≥ 6:** Y + [s + 1] ≤ −2 − σ₀. **A** has miss ≤ 2. y has a zero other than b: no K2. If K1: a = 1, zeros s − 3 (and s − 4), perhaps s − 2, s − 1; X = −1 + [s − 4] + [s − 2] − [s − 1]. Then **B**: miss = σ₀ + 3 − [s − 4] − [s − 2] ≤ 4; no K2; no K3, as that gives Y + [s + 1] ≥ −1. If K1 again: zeros s − 3, s − 2 only. Then **left cut s − 5**: −g = σ₀ + 6, sur(y) = Y + 0 ≤ −2 − σ₀, miss ≤ 4, all 1s, y free.

## 4. v on O, and s ≥ c₀ + 2

Now g stays at zeros on E. σ ≤ 3 as in §2 (if e = c₀ − 1, σ = σ₀ + 2). **Left cut at e:** m = σ + sur(x) ≤ 5. Also: e − 2 has miss m + 4 − [e] − [e − 1]; e − 1 has miss σ + 2 − [e] − Y_e.

* **K1.** a = 1, zeros e (and e − 1), sur(x) = −1 + [e − 1]. *Cut e − 2:* miss σ + 2 ≤ 5, all 1s, y free by step e, not tight.
* **K2, or K4 with step e + 1 a zero; not K1.** Step e + 1 is on O. In K2, v is not bare, as two zeros on O would have no zero between them (S); so b = 1 and Y_e = 1. In K4 Y_e ≥ 1 by (F). *Cut e − 1:* miss ≤ σ + 1 ≤ 4; y is free by step e + 1; s ≥ c + 3, so no K3. K1 there: step e − 1 is a zero on O; step e is leafed (else it is K1 at e, or three zeros); then e − 1 and e + 1 contradict (S). Usable.
* **K3; not K1.** s = e + 2 is on E, so v is the leaf; zeros s + 1 = e + 3 (and e + 4). Step e + 1 is leafed by (S). So c₀ = e, σ ≤ 1, Y_e = 1 − [e + 4] + (b) ≥ −1. *Cut e − 1:* miss ≤ 4, y free, s = c + 3. K1 there: e − 1 a zero, e leafed as before; e − 1 and e + 3 contradict (S). Usable.
* **K4 with step e + 1 leafed; not K1.** x is not free, σ ≤ 1, Y_e ≥ 0. *If step e is leafed: cut e − 1:* miss ≤ 3, −g = σ + 2, z and u leafed. *If step e is a zero:* a = 0 (else K1); sur(x) ≤ 0, m ≤ 1. *Cut e − 2:* miss ≤ 4, z and u leafed, y free by step e and not tight.

## 5. v on O, s = c₀ + 1

**5a. v the leaf at an E-step.** s is leafed; s ± 1, s ± 3 on O, s ± 2 on E. **Left cut s − 2:** −g = σ₀ + 2, miss σ₀ + 2 + sur(1 … s − 2) ≤ 5. Other cuts:

| cut | miss |
|---|---|
| left s − 4 | σ₀ + 6 − [s − 2] − [s − 3] + sur(1 … s − 2) |
| left s − 3 | σ₀ + 4 − [s − 2] − [s − 1] − Y |
| right s + 1 | 4 − σ₀ − [s + 1] + Y |
| right s + 2 | 6 − σ₀ − [s + 2] − [s + 1] − X |

* **K1:** a = 1, zeros s − 2 (and s − 3). *Left cut s − 4:* miss σ₀ + 4 ≤ 5, all 1s, y free.
* **K2:** s − 1 a zero, none after s, b = 1, Y = 0. *Right cut s + 1:* miss ≤ 4, y all 1s. Usable unless K3′: the zeros of 2 … s − 1 are s − 1 (and s − 2). *Then left cut s − 3:* miss ≤ 4, z leafed, y free.
* **K3:** zeros after s and before b: s + 1 (and s + 2); s − 1 is leafed by (S), so no K3′. Y = 1 − [s + 2] + (b). *Right cut s + 1:* miss ≤ 5. Usable unless K1′ or K2′.
  - *K1′:* s + 2 is a zero, b = 1, Y = 0. If X ≥ −1 − σ₀: *right cut s + 2:* miss 4 − σ₀ − X ≤ 5; s + 3 leafed; x free by s + 1; s = c − 2. If X ≤ −2 − σ₀: *left cut s − 3:* miss ≤ 5, y free, and no K1 (that would give X ≥ 0: zeros s − 3 and one of s − 2, s − 4 at most).
  - *K2′:* a = 1, no zero in 2 … s − 1, X = 0. *Left cut s − 3:* miss σ₀ + 4 − Y, x all 1s, y free; usable if σ₀ − Y ≤ 1. Otherwise σ₀ = 1 and Y = −1, so s + 2 is a zero: *right cut s + 2:* miss 3, s + 3 leafed, x free by s + 1.

**5b. v the spine node at an O-step.** s ± 1, s ± 3 on E, s ± 2 on O. V = 1 if v is bare, otherwise 0. The four nearest cuts:

| cut | miss |
|---|---|
| A: left at s − 3 | σ₀ + 4 − [s − 1] − [s − 2] + X |
| B: left at s − 2 | σ₀ + 2 − [s − 1] − V − Y |
| B′: right at s + 1 | 4 − σ₀ − [s + 1] − V − X |
| A′: right at s + 2 | 6 − σ₀ − [s + 1] − [s + 2] + Y |

K3 hits only B and means: V = 1 and s + 1 is the only other zero after s and before b. K3′ mirrored.

**(i) B and B′ both have miss ≤ 5,** both killed:
* *K1, K1′:* zeros s − 2 (s − 3), s + 2 (s + 3), perhaps s ± 1, v; a = b = 1. If s − 3 is leafed: **A**: X = 1 − [s − 1], miss σ₀ + 4 − 2[s − 1] ≤ 5, all 1s, y free. If s − 3 is a zero, s − 1 is leafed by (Z), so s + 1 is a zero by (S) (s − 2 and s + 2 are on O), and s + 3 is leafed by (Z): **A′**: Y = 1 − 1 = 0, miss 4 − σ₀, y all 1s, x free.
* *K2, K3′:* zeros s − 1, v, and perhaps a, b. X = −1 + (a) ≤ 0. **A**: miss ≤ σ₀ + 3, z leafed, y free by s − 1. *K3, K2′:* mirrored: Y ≤ 0, **A′**: miss ≤ 5.
* The other pairs contradict each other: K1 needs s − 2 bare, K3′ needs s − 1 and v bare and s − 2 leafed; K2 needs no zero after v, K1′, K2′ and K3 need one; K3 with K3′ is against (Z); the rest mirrored.

**(ii) B has miss ≥ 6:** Y ≤ σ₀ − 4 − [s − 1] − V ≤ −3. **A′** has miss ≤ 3; no K1′ (that gives Y ≥ −2). If K2′: s + 2 is a zero, no zero in 2 … s + 1 but perhaps v; by (S) and s + 1 leafed, V = 0, so a = 1 and X = 0. **B′**: miss 4 − σ₀, s + 1 leafed, no K1′ (Y ≤ −3), no K3′ (V = 0). Usable.

**(iii) B has miss ≤ 5, B′ has miss ≥ 6:** X ≤ −2 − σ₀ − [s + 1] − V. **A** has miss ≤ 3. 
* *K1:* a = 1, zeros s − 3 (and s − 4), perhaps s − 2, s − 1. X = −1 + [s − 4] + [s − 2] − [s − 1] ≤ −2 forces: s − 1 a zero, s − 4 and s − 2 leafed, X = −2, σ₀ = 0. **Left cut s − 5:** its miss is that of A plus 4 − [s − 3] − [s − 4], so 1 + 3 = 4; all 1s, y free.
* *K2:* s − 2 is a zero, s − 1 leafed, no zero after but perhaps v; by (S) V = 0, so b = 1, Y = 0. **B**: miss σ₀ + 2 ≤ 3; step s − 1 leafed; no K1 (that gives X ≥ 0); no K3 (V = 0). Usable.

**Sizes.** In every case |g| ≤ 8 for the cut used. Let a piece p have at most 30 nodes and let q be the other. A piece has at most one end letter of w, so (nodes on O) ≤ (nodes on E) + 2 in it. At most every other step is a zero on E, so (nodes on E) ≤ 2 · (nodes on O) + 1. *v on E:* p has at most 20 nodes on E, q at most 28, so q has at most 58 nodes and n ≤ 88. *v on O:* p has at most 16 nodes on O, q at most 24, so at most 49 on E, and n ≤ 30 + 73 = 103. So for n ≥ 104 both pieces have at least 31 nodes, and at least 10 on each side. ∎

## 6. The text as a program

[`handcut.cpp`](handcut.cpp): `choose` follows §§2 to 5 branch by branch and names one cut; `check` tests U1 to U5 on the letters. It was written before this page, from the same case list.

| words | pairs (word, node) | named cut not usable |
|---|---|---|
| all of class U with 18 to 25 letters: 3,566,650 | 145,381,759 | **0** ([log](tables/handcut_18_25.txt)) |
| random, 40 to 70 letters: 3,100,000 | 355,387,793 | **0** ([log](tables/handcut_random.txt)) |

Control: with the plain first cut taken everywhere and no kills looked at, 40,949 of the 1,184,240 pairs at 18 letters fail. Two branches of the first version (in K2 and K3 of §4) never occurred and turned out to be impossible by (S); they are gone. The proof does not need this check; `check` is mine too, so it does not replace a reader.

## 7. Surplus 2, with the same margin

**Lemma 2 for β = 2 (n ≥ 104).** *The statement of Lemma 2 holds for all words with no three zeros in a row whose sides can be named so that every stretch of 2 … L − 1 has surplus at most 2.* The margin stays 5 (6 when both pieces are free and v's piece is not tight). **Status:** written 24 Dec 2026, no reader yet.

What changes in §1: (S) becomes "surplus ≤ 2 inside, ≤ 3 with one end letter". So the first cut may have a miss of 3 + 3 = 6. (Z), (F), the kills and the tables stay. Only the places that used (S) with the value 1 have to be looked at again. Everything not named here is unchanged, as it rests on (Z), on (F), or on words that are known letter by letter.

**§2 (v on E), cut at e with m = 6.** Then σ = 3, Y_e = 3: b is a zero on O, e = c₀ − 1, step e + 1 leafed, and y has two zeros on O, so it is free and not tight. If x is free the cut is usable (or killed, see below). If x is not free:
* *s ≥ e + 3: left cut e + 1:* −g = 1, sur(x) ≥ −2, miss ≤ 3; z leafed; y free; K3 would leave y with surplus ≤ 1.
* *s = e + 2* (σ₀ = 1): *right cut s + 1:* g = 1 if s + 1 is a zero, otherwise 3; sur(x) ≤ 2, or ≤ 1 if s + 1 is leafed; miss ≤ 4. No K1′ as b = 0, no K3′ as s − 1 is leafed. K2′ needs s + 1 a zero; *then right cut s + 2:* g = 3, sur(y) ≥ 0 there, miss ≤ 3; x free by s + 1; no K1′.

*K1, r = 2, m ≥ 4.* New: σ ≤ 1 (then Y_e = 3, σ = 1). *Left cut e − 3:* −g = σ + 2 + 0 + 2 = 5, sur(x) = 0, all 1s, y free. With σ ≥ 2 the old text holds.
*K3, s = c₀ + 1:* right cut s + 1 has miss 2 − σ₀ + sur(1 … e) ≤ 5.
*K2, K3, K4 otherwise:* Y_e ≤ 1 was derived without (S). Unchanged.

**§3 (v the leaf at an O-step).** Only the pair *K1, K3′* used Y ≤ 2. If σ₀ + 2 + Y = 6: *left cut s − 4:* −g = σ₀ + 4 (s − 2 is a zero on O, s − 3 leafed), sur(x) = 0, miss 5, all 1s, y free by s − 1.

**§4 (v on O).** *m = 6, no kill:* σ = 3, sur(1 … e) = 3, x free. If y is free and not tight, usable. *Otherwise left cut e + 1* (= c₀): −g = 1; the zeros after e + 1 are at most v, b or the far run, so sur(y) ≥ −1 by (F), miss ≤ 2; x free; step e + 2 leafed.
*K2, or K4 with step e + 1 a zero; not K1.* v may now be bare; still Y_e ≥ 1 (rest: b = 1 and v leafed gives 0; v bare gives 1 + (b) ≥ 0). Cut e − 1 as before, miss ≤ 4. **If K1 kills it:** e − 1 is a zero, e leafed, x at e − 2 is 1 … 1 or 1 … 1 0.
* σ ≥ 2 (e + 1 = c₀): *left cut e + 1:* −g = σ − 2 ≤ 1, sur(y) = Y_e − 1 ≥ 0, x free by e − 1, step e + 2 leafed, no K3 (no zero left beside v).
* σ ≤ 1, step e − 2 leafed: *left cut e − 2:* −g = σ + 4, sur(x) = 0, miss ≤ 5, all 1s, y free by e + 1.
* σ ≤ 1, step e − 2 a zero: *left cut e − 3:* −g = σ + 4, sur(y) = Y_e ≥ 1, miss ≤ 4, all 1s.

*K3; not K1.* s = e + 2, zeros s + 1 = e + 3 (and e + 4), perhaps now also e + 1. Y_e = [e + 1] + 1 − [e + 4] + (b) ≥ −1, σ ≤ 1; cut e − 1 has miss ≤ 4. **If K1 kills it** (e leafed): step e − 2 leafed: *left cut e − 2:* −g = σ + 4, miss ≤ 5, all 1s. Step e − 2 a zero: *left cut e − 3:* miss σ + 4 − Y_e ≤ 5 unless σ = 1, Y_e = −1. Then e + 1 is leafed, e + 4 and b are zeros on E: *right cut e + 3* = s + 1: g = 5, sur(y) = −2, miss 3; x free by e − 1; b = 0, so no K1′; s − 1 leafed, no K3′.
*K4 with step e + 1 leafed:* if e is a zero and a = 0, sur(1 … e) = 0. Unchanged.

**§5a (v the leaf at an E-step).** *Left cut s − 2 with miss 6:* σ₀ = 1, sur(1 … s − 2) = 3, x free. If there is a zero between s − 1 and b (s − 1 excluded), usable unless K3. *Otherwise right cut s + 2:* miss 5 − X with X ≥ 3; steps s + 2, s + 3 leafed; x free.
*K1, K2:* unchanged (Y = 0 and x is known).
*K3:* now s − 1 may be a zero. K1′ and K2′ as before (in K1′ the last remark becomes: K1 at s − 3 gives X = 1 − [s − 4] − [s − 2] + [s − 1] ≥ 0 by (Z)). **New: K3′,** the zeros of x are s − 1 (and s − 2): *left cut s − 3:* miss σ₀ + 3 − [s − 2] − Y ≤ 5 as Y ≥ −1; z leafed, x without zeros; y free by s − 1.

**§5b (v the spine node at an O-step).** *(i) K1, K1′ with s − 3 a zero:* s − 1 is leafed. If s + 1 is a zero, as before. **New: s + 1 leafed.** *Left cut s − 4:* −g = σ₀ + 4 (s − 3 is a zero on E), sur(y) = Y = 1 − [s + 3] ≥ 0 (v is leafed, or adds 1 more), miss ≤ 5, all 1s, y free by s − 2.
*(ii) K2′:* v may be bare; then right cut s + 1 has miss 3 − σ₀ − X ≤ 4 (X = (a) ≥ −1); s − 1 is leafed, so no K3′.
*(iii) K2:* v may be bare; then left cut s − 2 has miss σ₀ + 1 − Y ≤ 3 (Y = (b) ≥ −1); s + 1 is leafed, so no K3.

**Sizes.** Again |g| ≤ 8. In a piece (nodes on O) ≤ (nodes on E) + 3. *v on E:* p has at most 20 nodes on E, q at most 28 on E and 31 on O, n ≤ 89. *v on O:* p has at most 16 on O, q at most 24 on O and 49 on E, n ≤ 103. ∎

| words of surplus ≤ 2 | pairs | named cut not usable |
|---|---|---|
| all, 19 to 21 letters: 702,547 | 31,400,936 | **0** ([log](tables/handcut2_19_21.txt)) |
| all, 22 and 23 letters: 1,919,737 | 91,076,716 | **0** ([log](tables/handcut2_22_23.txt)) |
| random, 40 to 60 letters: 840,000 | 97,660,775 | **0** ([log](tables/handcut2_random.txt)) |

Run `BETA=2 out/handcut 19 21`. The branches that are new here carry a "+" in the logs; each of them occurs. Before they were put in, the old choice failed on 485 of 17,208,292 pairs at 21 letters.

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| zero, bare step; leafed step | spine node without / with a leaf | 1 0 1: the middle step is bare |
| surplus | bare spine nodes on side O minus those on side E, in a stretch | |
| miss | Q_y − P_x: how far the two pieces are from fitting; 5 is allowed | |
| imbalance g | nodes of v's side in the left piece minus those in the right piece | |
| kill | a reason (K1 to K4) why a cut near the balance point cannot be used | |
