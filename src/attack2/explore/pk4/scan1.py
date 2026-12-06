from lowscan import *
import itertools
res = []
for al in range(-4, 5):
    for be in range(-4, 8):
        for e1 in range(-3, 4):
            for e2 in range(-3, 4):
                r46 = lower_design(46, al, e1, e2, be)
                if not r46: continue
                if not lower_design(70, al, e1, e2, be): continue
                for idx in range(len(r46)):
                    st = []
                    for k in (46, 58, 70):
                        r = lower_design(k, al, e1, e2, be)
                        if idx >= len(r): st.append('-'); continue
                        st.append(remainder_solve(k, r[idx][0], 8)[0])
                    print(al, be, e1, e2, idx, r46[idx][0][-2:], st, flush=True)
