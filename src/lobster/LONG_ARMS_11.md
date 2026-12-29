# Nearly equal branches: allowed when one of the two has no hole of its own

**Found.** When the two branches of a junction are nearly equal, [page ten](LONG_ARMS_10.md)'s four orders leave one
new hole, near the middle of the junction, a few parent stretches wide. A later junction whose branches differ enough
fills it. So nearly equal branches can meet at a junction too, provided one of them has no hole of its own (lengths
more than a quarter apart are not covered here).

**Status: Observation** (exact sets on random trees to height 7, with controls; a second program on a sample). The
covering argument of page ten §2 should extend; it is not written out here.

![a nearly equal junction has one hole, and the next junction fills it](../../figures/long_arms11_near.png)

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, branch, junction, parent stretch, W, S, B, hole | as on [page ten](LONG_ARMS_10.md) | |
| kind E | an end stretch (one small hole at its middle, none when it is set free) | a single path with hair |
| kind F | a junction with S ≥ 400 W and **50 W ≤ B − S ≤ S/4**, branches of any kind | 500 and 600 nodes, W = 1 |
| kind N | a junction with **B − S < 50 W**, one branch of kind F and the other of kind F or E | a junction next to an end stretch 1 node longer than it |

## Statement observed

Take a tree every junction of which is of kind F or N, parent stretches at most W and at least 4 times shorter going
up, end stretches at least 400 W. Then at every junction page ten's set Pos holds every place except: within 5W of the
two ends; and, for kind N only, within 11W of the middle.

If proved, page ten §2 and page eight §3 would give an [α-labelling](../../GLOSSARY.md#alpha-labelling) for these trees
(with page eight's conditions 4 and 5).

**What it does not allow.** Two nearly equal branches that both have a hole in the middle: two end stretches, or two
junctions of kind N, or one of each. Their holes fall on the same places. Lengths with B − S > S/4 are also left out.

## Checks

* `python3 check2.py` in [`longarms10/`](longarms10/check2.py): every junction of 1,580 random trees, heights 2 to 7:
  no exception. Controls with exactly equal branches (two end stretches; a junction of kind F with one of kind N): holes
  outside the statement in 40 of 40 trees each.
* [`real2.py`](longarms10/real2.py): page six's program, which follows the free points exactly, builds 960 of 960 asked
  positions on 48 such trees of heights 2 to 4.

## The parent stretch cut, when the parent stretches are small

One more coarse look ([`cut.py`](longarms10/cut.py)), two end stretches of length exactly 1. With the free points
followed exactly, at w = 0.04 and 0.1 one rule already builds .91 and .77 of all root positions, and the middle is
**not** a hole; what is missed lies near the ends and near the quarters (the two middles of the end stretches). The cut
adds little there (.94 and .84). So exactly equal branches are limited by these quarter places, which at the next level
become eighths.
