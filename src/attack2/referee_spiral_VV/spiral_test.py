"""Referee VV: exhaustive test of the Spiral Lemma (REPORT.md §2) for every m <= MMAX.

For every X subset of {0..m} with 0 in X:
  * zigzag x_0, x_N, x_1, x_{N-1}, ...; Lo = lower ceil((N+1)/2) elements, Hi = rest;
  * if no hole lies strictly between max Lo and min Hi (the hypothesis), compute the
    facing label f(h) of every hole as defined in the report and check
        multiset(step lengths) + multiset(|f(h) - h|)  ==  {1..m}   (each once);
  * if the hypothesis fails (core holes exist), check the generalised form
        steps + non-core shadows + {1..g} == {1..m},  g = (min Hi - max Lo - 1),
    and record that the report's definition leaves core holes without a facing label.
N = 0 (X = {0}, Hi empty) is handled separately: every hole is 'above everything'.
"""
import sys


def check(m, X):
    X = sorted(X)
    N = len(X) - 1
    holes = [h for h in range(m + 1) if h not in set(X)]
    if N == 0:
        shadows = [h for h in holes]   # f = 0
        return sorted(shadows) == list(range(1, m + 1)), True
    nlo = (N + 2) // 2   # ceil((N+1)/2)
    Lo, Hi = X[:nlo], X[nlo:]
    # zigzag
    path = []
    i, j = 0, N
    while i <= j:
        path.append(X[i]); i += 1
        if i <= j:
            path.append(X[j]); j -= 1
    steps = [abs(path[t + 1] - path[t]) for t in range(len(path) - 1)]
    assert all(steps[t] > steps[t + 1] for t in range(len(steps) - 1))
    # zigzag alternates Lo, Hi
    assert set(path[0::2]) == set(Lo) and set(path[1::2]) == set(Hi)
    hiDesc = sorted(Hi, reverse=True)
    core = [h for h in holes if max(Lo) < h < min(Hi)]
    sh = []
    for h in holes:
        if h < max(Lo):
            jj = sum(1 for x in Lo if x < h)
            f = hiDesc[jj - 1]           # j-th largest of Hi (1-based); jj >= 1 since 0 in Lo
            sh.append(abs(f - h))
        elif h > min(Hi):
            jj = sum(1 for x in Hi if x > h)
            f = X[jj]
            sh.append(abs(f - h))
    hyp = not core
    g = min(Hi) - max(Lo) - 1
    if hyp:
        ok = sorted(steps + sh) == list(range(1, m + 1))
    else:
        ok = sorted(steps + sh + list(range(1, g + 1))) == list(range(1, m + 1))
    return ok, hyp


def main():
    MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    tot = hypc = bad = 0
    for m in range(0, MMAX + 1):
        for mask in range(1 << m):
            X = [0] + [v for v in range(1, m + 1) if mask >> (v - 1) & 1]
            ok, hyp = check(m, X)
            tot += 1; hypc += hyp
            if not ok:
                bad += 1
                if bad < 10:
                    print("FAIL", m, X, hyp)
    print(f"m<= {MMAX}: {tot} sets X, {hypc} satisfy the hypothesis, failures: {bad}")


if __name__ == '__main__':
    main()
