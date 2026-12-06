#!/usr/bin/env python3
"""Rebuild a fat deal from a SHAPE (order of items on the two lines) for any width parameter.

shape: {"L":..., "ks":[k_1..k_G, 1, .., 1], "lines": {"N": [(type, g, j, partner)...], "P": [...]}}
type 0 = plain window, 1 = shared slot (left item, partner = [g', j'] is the right item).
For a new width shift D, fat groups get k_g + D (thin legs stay 1); starts are prefix sums.
Usage: shape.py SHAPEFILE Dmin Dmax [step]   -> checks every expanded deal from the definition.
"""
import sys, json
from fractions import Fraction as F
from apdeal import expand, check


def build(shape, D):
    L = shape["L"]
    ks = [k + D if k > 1 else 1 for k in shape["ks"]]
    G = len(ks)
    cen = {}
    step = {}
    for line in "NP":
        pos = 1
        for t, g, j, partner in shape["lines"][line]:
            k = ks[g]
            if t == 0:
                cen[line, g, j] = F(2 * pos + k - 1, 2); step[line, g, j] = 1
                pos += k
            else:
                g2, j2 = partner
                k2 = ks[g2]
                if not (k == k2 or k == k2 + 1):
                    raise ValueError("bad share")
                cen[line, g, j] = F(pos + (k - 1)); step[line, g, j] = 2
                cen[line, g2, j2] = F(pos + 1 + (k2 - 1)); step[line, g2, j2] = 2
                pos += k + k2
    groups = []
    for g in range(G):
        groups.append((ks[g], [(cen["N", g, j], step["N", g, j], cen["P", g, j], step["P", g, j]) for j in range(1, L + 1)]))
    return groups


def test(shape, D):
    try:
        legs = expand(build(shape, D))
    except Exception as e:
        return "exc: %s" % e
    return check(legs)


if __name__ == "__main__":
    shape = json.load(open(sys.argv[1]))
    a, b = int(sys.argv[2]), int(sys.argv[3])
    st = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    good, bad = [], []
    for D in range(a, b + 1, st):
        r = test(shape, D)
        (good if r is None else bad).append((D, r))
    print("valid for D =", [d for d, _ in good][:50], "...", len(good), "valid;", len(bad), "invalid")
    print("first invalid:", bad[:5])
