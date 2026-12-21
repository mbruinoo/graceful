"""tree helpers for anyroot.py and killroot.py"""
def adjt(t):
    A = {}; st = []; k = 0
    for ch in t:
        if ch == "(":
            A[k] = []
            if st: A[k].append(st[-1]); A[st[-1]].append(k)
            st.append(k); k += 1
        else: st.pop()
    return A
def enc(A, r, p=-1): return "(" + "".join(sorted(enc(A, y, r) for y in A[r] if y != p)) + ")"
def adjs(t):
    A = {}
    for e in t.split(): a, b = map(int, e.split("-")); A.setdefault(a, []).append(b); A.setdefault(b, []).append(a)
    return A
