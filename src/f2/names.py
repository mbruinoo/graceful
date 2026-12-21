#!/usr/bin/env python3
"""names.py KIND j a b0 b1 [L]: 'name tree' rows. KIND star: v - stem of L edges - c with stars a, b. hook: c has star a and a dot d with one leaf and star b."""
import sys
def tree(kind, j, a, b, L=1):
    A = "(" + "()"*a + ")"; B = "(" + "()"*b + ")"
    if kind == "hook": B = "(()" + B + ")"
    t = "(" + A + B + ")"
    for _ in range(L-1): t = "(" + t + ")"
    return "(" + "()"*j + t + ")"
if __name__ == "__main__":
    k, j, a, b0, b1 = sys.argv[1], *map(int, sys.argv[2:6]); L = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    for b in range(b0, b1+1): print("%s%s(%d;%d,%d)L%d" % (k[0].upper(), "", j, a, b, L), tree(k, j, a, b, L))
