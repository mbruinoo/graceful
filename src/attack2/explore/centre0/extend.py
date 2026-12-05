# extend.py: periodic band insertion (same rule as c0ext.cpp). Usage as module: extend(J, sol, T, times)
# sol = list of (mid, hub, [leaves]); returns the solution for M + times.
def extend(J, sol, T, times):
    sol = [(a, b, list(l)) for a, b, l in sol]
    for _ in range(times):
        owner = {}
        for k, (a, b, l) in enumerate(sol):
            for x in l:
                if T <= x < T + J: owner[x - T] = k
        assert sorted(owner) == list(range(J)) and sorted(owner.values()) == list(range(J)), "band not a deal"
        sh = lambda x: x + J if x >= T else x
        sol = [(sh(a), sh(b), [sh(x) for x in l]) for a, b, l in sol]
        for i in range(J): sol[owner[i]][2].append(T + i)
    return sol
def check(J, sol):
    M = len(sol[0][2]); m = J * (M + 2)
    labs = [0]; lens = []
    for a, b, l in sol:
        if len(l) != M: return False
        labs += [a, b] + l
        if not (abs(a - b) < a): return False
        for x in l:
            if not (abs(x - b) < abs(a - b)): return False
        lens += [a, abs(a - b)] + [abs(x - b) for x in l]
    return sorted(labs) == list(range(m + 1)) and sorted(lens) == list(range(1, m + 1))
def show(J, sol):
    M = len(sol[0][2]); m = J*(M+2)
    out = []
    for a, b, l in sol:
        ls = sorted(l)
        out.append(f"(m-{m-a}, {b}; " + " ".join(str(x) if x < 3*J else f"m-{m-x}" if x > m - 3*J else str(x) for x in ls) + "; lens " + " ".join(str(x-b) for x in ls) + ")")
    return "\n  ".join(out)
if __name__ == "__main__":
    import sys, ast
    J = int(sys.argv[1]); T = int(sys.argv[2]); sol = ast.literal_eval(sys.argv[3]); times = int(sys.argv[4])
    s = extend(J, sol, T, times); print("valid", check(J, s)); print("  " + show(J, s))
