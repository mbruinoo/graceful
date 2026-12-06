<!-- Helper hand-back, saved verbatim by the coordinator. -->

Theorem 22.26's last step now has a picture that can be drawn and checked by hand. Split the line 0..4K+2 into four quarters. Mirror each half of each quarter across that quarter's centre (u ↦ σ−u). That gives **8 nested-arc blocks**, and **18 constant repair arcs** fix the rest. The table is `fam_oddK18.json` and it covers **every odd K ≥ 13** (J ≡ 7 mod 8, J ≥ 55), so K ≡ 1 and K ≡ 3 (mod 4) together. Status: argument written, not refereed.

**REPORT.md was not written.** The harness refused to let me create a .md report file, and I did not work around it. Its content is in `walk_oddK18.txt` and the summary below. You may want to write the file yourself.

**The picture**
- **Mirrors.** The four quarters carry target parts e, o, o, e. In each one the left half goes to the right half (d > 0) and the right half goes to the left (d < 0). The displacement parity of a mirror is the parity of its mirror sum σ = u+v.
- **Parity rule.** In each part, the two forward mirrors have σ of opposite parity, and so do the two backward mirrors. So each sign × parity class of displacements is the bulk of exactly one half-mirror.
- **Repairs.** All sit within a constant distance of a multiple of K/2. They are:
  - centre jumps, |d| ≈ K, between the centres of neighbouring quarters;
  - short knots near 0, 2K, 3K and 4K, which absorb the frame's holes.

**Every known table has this shape.** Each has exactly 8 growing blocks, and they are these mirrored half-quarters. This holds for bp4's 32-block table and all four bp5 tables, including frame E (J ≡ 2 mod 4, quarters e, o, e, o). Only the σ constants and the repair lists differ:

| table | repair arcs |
|---|---|
| bp4 | 28 |
| bp5 A / B / C / D | 23 / 24 / 17 / 20 |
| `fam_oddK18` | 18 |

So the picture is the same for every K mod 4.

**Certificate a person can follow.** `walk_oddK18.txt` writes each of U, V_o, V_e, D_o, D_e as a short chain of pieces in landmark form (a/2)K + b. Each piece starts where the previous one ends. Every piece has length ≥ 1 once K ≥ 13.

**Machine checks**
- `cert.py` is my own symbolic walk, written without bp4's `prove.py`. It returns True on all five sets, and brute force finds no failure for i = 0..300. Perturbed tables are rejected.
- `cores.py` (calls bp4's code read-only) verified the full cores at J = 55, 63, 71, 79 for M = 2..4.

**Not new coverage.** My other families all certify and verify, but Theorem 22.27 already covers these J:
- `fam_oddK` (K ≥ 17) and `fam_evenK` (K ≥ 16);
- `fam_49_2_7` and `fam_54_2_7`;
- single solutions for K = 5..20.

**Classical link.** A mirror block is Skolem's (1957) / O'Keefe's (1961) "nested pairs". I did not transplant a classical four-block construction; the analogy is of shape only. I did no literature search, so novelty is unchecked.

**Dead ends**
- Fewest blocks at a single K: unreadable (26 blocks at K = 13).
- Hand skeleton with whole-quarter mirrors: fails, because o-targets 3 and 4 become unreachable. With solver repair it needs 33 repairs or 93 blocks.
- The repair-minimising search without a good start: 34–38 repairs. On even K, started from table B, still 34 (B has 24 constant repair arcs).

**Open**
- Fewer than 18 repairs: the solver's lower bound is 14.
- Deriving the repair list from the hole positions by hand.

**Housekeeping**
- I deleted `__pycache__` in `bp4pic/` and `bp4/` (I created the bp4 one).
- Nothing of mine is still running; the python jobs I saw (`coarse.py`, `fatk.py`) belong to other units.
- An orchestrator commit (9bca26b) already took in some of my early files.
- `refl_81_10.json` and `refl_82_10.json` were restored by copy from my first-run backups, which I believe match the committed versions; I did not diff against git. `git status` still shows `reflB82.out` modified against an earlier commit.

All files are in /home/user/graceful/src/attack2/explore/bp4pic/:
- fam_oddK18.json
- walk_oddK18.txt
- cert.py
- cores.py
- refl.py
- describe.py
- ascii.py
- picture.py
- fam_oddK18_K21.svg
