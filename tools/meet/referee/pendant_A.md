# Referee A: Theorems P and P2 of `src/blurred/PENDANT.md` (31 Dec 2026)

**Verdict: stands.** No break found in Lemmas 1-3 or §4. `weave_B.md` and `spread_B.md` were taken as given. I ran none of the page's programs. A few words are worth changing (below); none changes a theorem.

## By hand
* **Lemma 2.** Both tables are right: the P-images, the six sums out and in, the ends in the next row, the beginnings, and the two uses of E = 3O+1 and w = 2E+2O+1. The positions 2O, O, 0, 2E+O, E+2O have top digits 02, 01, 00, 21, 12 and q±δ have 11. The strands used are d-1 = a+1.
  The first stage alone does not use a block of consecutive sums (w = 27: it has 44 and lacks 37). Only the two stages together do, which is what the page says and all that is needed.
* **Lemma 1** right, centres included (v, and a leaf z).
* **Lemma 3** right: (α), (β) and the last step. A leaf centre has no condition on its side, so both exchanges are free. In P2 each branch node is an even row or an odd row with a = 1.
* **§4.** Item 2: m = L+n-1 and Σ(d-1) = m-1; q-(m-1) ≥ 0.47w; batches, rows (5n ≤ w/16) and line-of-three argument keep their room. 1.02w per stage is used in S§3 only to count edges in arcs, and lost-leaf edges are in no arc. Item 4: caps gain at most 4 edges, the z₂ strand has 2; S§4 has room. Item 5: every row has 0 mod w edges beyond b, lost leaves and the 2s. Item 6 and 720 = 9·80 right. Item 7: degrees of z₂ and its lost leaves add to 2c+1.
* **S§§4-6:** I found no step that needs places or numbers to run on without the leaf blocks. The counts are of strands and edges with N′, and the last line counts the nodes of T.

## By own program (`work_pendant/`)
* `lem.py`: odd rows k = 3, 5, 7, every odd a ≤ 3^(k-2), c in {1,2,3,7,w,5w}: 828 rows. Even rows k = 3, 5, several a, b, c (c = 0 included): 320 rows. Every sum once over the two stages, every position once, strands pass or stop as said. All right.
* `lemma3.py`: 200,000 random shapes and colourings, final statement only: all right; (α) 4,024, (β) 26,763, last step 23,138.
* `build.py`, `trees.py`: whole trees, w = 243, own builder (routing by 3-cycles, rows 5.3, shares, exchange rows, turned-over second part), own final check (numbers 0..N, lengths 1..N, low/high, isomorphic to the wanted tree). **3 of 3 right:**

| tree | N | what it has |
|---|---|---|
| T1 | 9,235,186 | odd row at a node with 5 neighbours, 3 own leaves, 800 lost; broom 600; a node with 2 neighbours, 7 lost |
| T2 (P2) | 10,579,210 | two brooms (one the centre); branch nodes with 500 and 1 lost (even row and odd row) |
| T3 | 9,605,413 | three leaves; a node with 2 neighbours, 1,000 lost; an end that lost exactly one leaf |

  Narrower than the page: R about 37,000-43,000 stages, far below 1000h; exchange rows placed by trial; the P2 hand-out written directly. These runs do not reach a pair, or cases (α), (β), inside a whole tree.

## Words to change
1. §0, "at any inner nodes": each node that lost a leaf ends a stretch, so two such nodes must be at least 90,000·√N′ apart. Say so there. (The example is right.) For Unit 2: "after taking away all leaves, only long stretches" is a different condition; a leaf at a node in the middle of a stretch splits it.
2. Theorem P2: repeat the hypothesis on the stretches.

## Not checked
§5 (the impossibility proof and the observation), the prior-work lines, the picture, §6.
