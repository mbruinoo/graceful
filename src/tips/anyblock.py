# anyblock.py : block(a,b,t) for t = 0..9 from the hand rule (t = 0, 1), the tables (t >= 2), and swaps (three nested pairs -> two legs of 3) for an even number of legs of 3.
import json,os; from hang import block as hand
P=[json.loads(l) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'table.jsonl'))]
SM={(r[0],r[1]):r[2] for r in map(json.loads,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'small.txt'))) if isinstance(r[2],list)}
def twos(K,t):
    s=2*K+2*t+1; nest=lambda i:(i,s-i) if i%2==0 else (s-i,i)
    if t<2: return [nest(i) for i in range(t+1,t+K+1)]
    if (t,K) in SM: return [tuple(p) for p in SM[t,K]]
    for r in P:
        T=r['T']; n=(K-r['K'])//T
        if r['t']==t and n>=0 and (K-r['K'])%T==0:
            s0=s-2*T*n; z={}
            for (a,b),k in zip(r['windows'],r['zones']):
                for i in range(a,b+1): z[i]=k; z[s0-i]=T-k
            win=[(a+2*k*n,b+2*k*n) for (a,b),k in zip(r['windows'],r['zones'])]
            return [nest(i) for i in range(t+1,t+K+1) if not any(a<=i<=b for a,b in win)]+[(x+2*z[x]*n,y+2*z[y]*n) for x,y in r['legs']]
def block(a,b,t):
    if t<2:
        B=hand(a,b,t)
        if B or b%2: return B
    if b%2: return None
    K=a+3*b//2; B=twos(K,t)
    if B is None: return None
    s=2*K+2*t+1; S=set(B); new=[]
    for d in range(t+1,s//3):
        if len(new)==b: break
        if d%4!=s%4: continue
        three=[(s-d,d),((s-d)//2,(s+d)//2),((s+3*d)//2,(s-3*d)//2)]
        if len(set(three))==3 and all(p in S for p in three):
            S-=set(three); new+=[(s-d,d,(s+d)//2),((s+3*d)//2,(s-3*d)//2,(s-d)//2)]
    return list(S)+new if len(new)==b else None
