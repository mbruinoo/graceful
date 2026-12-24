# The 64-sum mask in all programs (24 Dec 2026)

**Clean: no recorded result is affected, A′ included.** A tree with n nodes has n − 1 edge sums; "all sums" written as `(1ull << (n-1)) - 1` is right to 64 nodes, 0 at 65, and wraps from 66 on. Below: every program with that pattern, and the largest size it *searched*. What the fault does in reader B's `wide.h`, a forced example, the patched copy and the reruns are in [`mask65/`](../../notes/proofs/check_wide/mask65/README.md). Read from the code and logs; only `wide.h` was rerun.

| program (bites from 65 nodes) | largest size searched | reached? | a false "met" possible? |
|---|---|---|---|
| `check_wide/wide.h` (Theorem U) | 56, runs to 64 | no | no |
| `check_sameside/search.h` (same side) | 58, runs to 61 | no | no |
| – used by `basesettle.cpp` (A′) | 49 | no | no, and tested again |
| – used by `exact.cpp`, `axisbase.cpp`, `axisbuild.cpp` (sum work before A′) | 28, 28, pieces to 62 | no | no |
| – used by `half.cpp` | 36 | no | no |
| – used by `unify.cpp`, `mid.cpp` (Theorem U) | 64 | no | no, and tested again |
| – used by `mid.cpp` (surplus 2, Conjecture) | 65 | **yes**: one pair falsely open, since settled with the mask corrected | no |
| `check_aprime/ap.h`, `Srch` (A′) | about 107 (13 leftover demands of `fam`, `settle`) | **yes** | inside the search from 66 on; `verify` (sets, no masks) then tests every labelling, and 0 were left open |
| `check_aprime/tail_second.cpp` (A′) | 32 | no | yes at 65, but `verify` follows; arrays end at 40 |
| `inner_truth.cpp` (V′, small sizes) | 24 | no | no recorded claim beyond 24 |
| referee A `work_wide_A/core.h`, `core64.h` | 64 | no | no, and tested again |
| referee A `work_catpos_A/base.cpp` (evenly leafed) | 33 | no | no, and tested again |

*In `ap.h` above 64 nodes* sums s and s − 64 share a bit. That can lose labellings (it would show as an open demand: none recorded) or pass a repeated sum (`verify` stops the program: never recorded).

**The long A′ runs carry no such mask.** They handle sizes, not labellings, or use wider sets:
`basemerge.cpp` (97 to 900): sizes, and tables of at most 25 nodes. `recipe.py` (to 600): Python integers. `onebare.cpp` (to 300): searches to 18 nodes, then `bitset<160>` for places, at most 150 per side. `check_aprime/walk.cpp` (to 107): 128-bit sets of places, short beginnings as words. `region*.cpp`: 128-bit sets; recorded command at 90 nodes. `inner_top.cpp`, `inner_pieces.cpp` (to 160): `bitset<128>`, sides at most 107; searches only in pieces of at most 12 nodes.

**No sum mask at all:** referee A's `sum_A` and `base_A` (vectors), same-side `check.cpp` own search, `cover.cpp`, `base.cpp`.

**A relative:** the *word* kept in 64 bits, wrong above 64 letters. Same-side `sweep.cpp` at 96 to 98 nodes (the theorem uses it to 95), and referee A's `pre.cpp` from 97 nodes on (Theorem U needs only 97, where two other programs keep words as strings).
