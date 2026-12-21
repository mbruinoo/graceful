import sys
def P(t):
    p=[]; st=[]
    for ch in t:
        if ch=='(': p.append(st[-1] if st else -1); st.append(len(p)-1)
        else: st.pop()
    return p
for l in sys.stdin:
    t=l.split()[0]; p=P(t); k=[p.count(x) for x in range(len(p))]
    if not any(k[x]==1 for x in range(1,len(p))): print(l.strip()[:150])
