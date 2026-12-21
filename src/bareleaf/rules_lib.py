# rules_lib.py: reads a marked bracket string; returns parents and the marked dot
def parse(t):
    P = [-1]; mark = None; st = [];
    for ch in t:
        if ch in '([': P.append(st[-1]) if st else None; st.append(len(P) - 1); mark = st[-1] if ch == '[' else mark
        else: st.pop()
    return P, mark
