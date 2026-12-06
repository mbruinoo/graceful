# explore1.py -- feasibility of structured ansaetze for the q = 2 core, A = 3.
import sys
from model import q2_model, solve


def layered(m, S, J):
    for v in S:
        m.Add(v["u1"] + v["b2"] <= 2 * J - 1)
        m.Add(v["uh"] + v["b2"] >= 2 * J)


def g1(m, S, J):
    layered(m, S, J)
    for i, v in enumerate(S):
        m.Add(v["b2"] == 2 * i + 1)
        m.Add(v["bf"] == 2 * i + 2)


def g2(m, S, J):  # bottom pairs (b, b+1), not forced layered
    for i, v in enumerate(S):
        m.Add(v["b2"] == 2 * i + 1)
        m.Add(v["bf"] == 2 * i + 2)


A = {"layered": layered, "g1": g1, "g2": g2}
if __name__ == "__main__":
    name = sys.argv[1]
    t = float(sys.argv[2])
    for J in map(int, sys.argv[3:]):
        m, S = q2_model(J, A[name])
        st, sol = solve(m, S, t)
        print(name, J, st, sol, flush=True)
