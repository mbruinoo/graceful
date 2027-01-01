# Brief: reader B for Theorems 13 and 14 (very unequal stretches, and the wall)

1 Jan 2027 UTC, acting helm. Model: the stronger one, a new session (one part broke and is mended by the referee only in a sentence; the wall decides the next route).

**Read.** [`UNEQUAL.md`](../../src/blurred/UNEQUAL.md); [referee A](../../tools/meet/referee/unequal_A.md): 14 stands; 13 (A) stands with words; **13 (B) and the general form at the end of §1.6 break at the height bound** (one u for both parts), with a one-line mend: u_j for each part from its own number of branch nodes. Given: [`below_root_B.md`](../proofs/below_root_B.md) §§1–7, `spread_B`, `weave_B` (**Proved**).

**Do.** One file, `notes/proofs/unequal_B.md`:
1. **Theorem 14**, clean, with the identity (I) and inequality (II) for every row; what "in rows" and "passes" mean, and that all constructions of W, S, B, 13 are of that kind. Say in one sentence what the theorem does not say. Is the lower bound on D (8000·a) needed, or does the wall stand in a wider range that is easy to get?
2. **Theorem 13 (A)**, clean, with the referee's numbers.
3. **Theorem 13 (B)** and the general form with the mend, or your own; the whole count of heights again. *This changes an argument: a fresh reader follows for (B) only, so keep it in a section of its own.*
4. One corollary in plain form: which large trees of bounded degree are now done (Theorem V, 12, 13), which are left.

**Your own lead, up to a third of the unit: the machine the wall asks for.** The trees Y: a small core of branch nodes, D long bare legs, a between n^c and √n, D > √N. Legs must go to and fro between two neighbouring rows, many side by side, and not run through rows. Ideas to weigh on paper first: (i) a block of low and a block of high numbers, w each, and a few edges per leg and stage: paths of bounded pieces that fill K_(w,w)-like stages (the clean stage of the approximate proofs, `src/blurred/LAYERS.md`; the fixed patterns of Theorem V); (ii) cut each leg into pieces of polylog length, label the pieces as many equal short paths (many leaves, Theorem V's finish) and join them; (iii) the core first, all its open legs at one row, then D paths of equal length as one regular object with a known labelling (sets of α-labelled paths, perfect systems of difference sets). A count that kills an idea is a result.

Runs about a minute, in parallel. Report for each claim: holds / holds as changed / breaks at.
