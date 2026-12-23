"""Picture for src/layout/WRITEUP.md and the glossary: figures/layout_equal_stars.png. 5 stars of 3 leaves at one node, laid by the rule of src/layout/stars.py. Usage (repo root): python3 src/figs/layout_figs.py"""
import sys; sys.path[:0] = ["src/figs", "src/layout"]
from gloss_lib import *
from stars import star, good
n, E, cuts = star(5, 3); assert good(n, E); r = n - 4; f = {x: x for x in range(n)}
fg, ax = fig(1, 16, 7.5); a = ax[0] if hasattr(ax, "__len__") else ax
cut = [e for e in E if r in e and abs(e[0] - e[1]) in cuts and min(e) > 1]; C = [min(e) if max(e) == r else max(e) for e in cut]
line(a, f, E, {r: ROOT, **{c: BLUE for c in C}}, {e: BLUE for e in cut}, "Five stars of 3 leaves at one node r, laid by rule",
     "Two stars and r lie outermost. The centres of the other three stand high, low, high.\nTheir edges to r get the lengths 4, 12, 8: exactly the lengths the stars leave free.", names={r: "r"})
fg.savefig("figures/layout_equal_stars.png", dpi=130, bbox_inches="tight", facecolor="white"); print(cut, cuts)
