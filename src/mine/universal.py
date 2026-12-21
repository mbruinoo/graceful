#!/usr/bin/env python3
"""universal.py [NMAX] : the trees that kill most rules in this notebook, one per line "NAME <tab> dots <tab> edges", smallest first.
Families (each name can be continued to any size):
  S(a,b,..)   spider, legs of a, b, .. edges                     Hub2(k)    k legs of 2 edges = S(2,..,2)
  Star3(a,b,c..)  a middle dot joined to hubs carrying a, b, c leaves
  X(L)        two dots of degree 3 joined by a path of L edges, each with two legs of 2 edges (X(5) = 14 dots, X(6) = 15 dots)
  Y(k,2)      middle dot with a leg of 3 edges and hubs of k and 2 leaves (FINDINGS row 61)
  Sep(k)      smallest tree of pathwidth k (Sep3 = 22 dots, Sep4 = 67 dots): kills every fixed bound on the number of waiting dots
  Tri2(a,b,c) a middle dot joined to hubs carrying a, b, c legs of 2 edges
plus single trees named by where they first killed something."""
import sys
class T:
    def __init__(s): s.E = []; s.n = 1
    def leg(s, v, L):
        for _ in range(L): s.E.append((v, s.n)); v = s.n; s.n += 1
        return v
def spider(*L): t = T(); [t.leg(0, x) for x in L]; return t
def star3(*L):
    t = T()
    for a in L: h = t.leg(0, 1); [t.leg(h, 1) for _ in range(a)]
    return t
def X(L):
    t = T(); h = t.leg(0, L); [t.leg(v, 2) for v in (0, 0, h, h)]; return t
def Y(k, j): t = star3(k, j); t.leg(0, 3); return t
def tri2(*L):
    t = T()
    for a in L: h = t.leg(0, 1); [t.leg(h, 2) for _ in range(a)]
    return t
def raw(s): t = T(); t.E = [tuple(map(int, e.split("-"))) for e in s.split()]; t.n = len(t.E) + 1; return t
def sep(k):     # smallest tree of pathwidth k: three copies of sep(k-1) at a new dot; 7, 22, 67, 202 dots
    t = T()
    if k == 1: t.leg(0, 1); return t
    for _ in range(3): c = sep(k - 1); o = t.n; t.E += [(a + o, b + o) for a, b in c.E] + [(0, o)]; t.n += c.n
    return t
U = [("S(2,2,2)", spider(2,2,2)), ("Hub2(4)", spider(2,2,2,2)), ("Hub2(5)", spider(*[2]*5)), ("Hub2(6)", spider(*[2]*6)), ("Hub2(7)", spider(*[2]*7)), ("Hub2(8)", spider(*[2]*8)),
     ("S(2,3,3)", spider(2,3,3)), ("S(3,3,3)", spider(3,3,3)), ("S(4,4,4)", spider(4,4,4)), ("S(5,5,5)", spider(5,5,5)), ("S(2,2,8)", spider(2,2,8)), ("S(4,4,6)", spider(4,4,6)), ("S(3,3,3,3)", spider(3,3,3,3)), ("S(4,4,4,4)", spider(4,4,4,4)), ("S(3,10,11)", spider(3,10,11)), ("S(3,4,5,6,10)", spider(3,4,5,6,10)), ("S(5,9,11,24)", spider(5,9,11,24)),
     ("Star3(2,2,1)", star3(2,2,1)), ("Star3(2,2,2)", star3(2,2,2)), ("Star3(3,3,2)", star3(3,3,2)), ("Star3(3,3,3)", star3(3,3,3)), ("Star3(4,4,3)", star3(4,4,3)), ("Star3(5,5,4)", star3(5,5,4)), ("Star3(3,3,3,3)", star3(3,3,3,3)), ("Star3(2,2,2,2)", star3(2,2,2,2)),
     ("S(4,12,12)", spider(4,12,12)), ("S(3,13,13)", spider(3,13,13)), ("S(4,9,19)", spider(4,9,19)), ("S(5,14,14)", spider(5,14,14)), ("S(6,14,14)", spider(6,14,14)), ("S(13,18,22)", spider(13,18,22)),
     ("Sep3", sep(3)), ("Sep4", sep(4)), ("X(4)", X(4)), ("X(5)", X(5)), ("X(6)", X(6)), ("X(7)", X(7)), ("X(8)", X(8)), ("Y(5,2)", Y(5,2)), ("Y(6,2)", Y(6,2)), ("Y(7,2)", Y(7,2)), ("Tri2(2,2,1)", tri2(2,2,1)), ("Tri2(2,2,2)", tri2(2,2,2)), ("Tri2(3,3)", tri2(3,3)), ("Tri2(3,3,3)", tri2(3,3,3)),
     ("anchor13", raw("1-0 1-2 0-6 2-3 3-4 4-5 6-7 7-8 7-11 8-9 8-10 11-12")), ("BIG17", raw("1-0 1-2 0-10 2-3 3-4 3-7 4-5 4-6 7-8 7-9 10-11 11-12 12-13 12-15 13-14 15-16")), ("Qshort12", raw("1-0 1-2 0-8 2-3 2-6 3-4 3-5 6-7 8-9 9-10 10-11")), ("mixed14", raw("1-0 1-2 0-4 0-7 0-10 2-3 4-5 5-6 7-8 8-9 10-11 10-12 10-13"))]
if __name__ == "__main__":
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 999
    for k, t in sorted(U, key=lambda z: z[1].n):
        if t.n <= m: print("%s\t%d\t%s" % (k, t.n, " ".join("%d-%d" % e for e in t.E)))
