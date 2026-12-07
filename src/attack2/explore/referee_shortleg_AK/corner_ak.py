import sys
sys.dont_write_bytecode=True
# independent re-derivation: ranks relative to H (rank H -> index 0). roles: V (valley), E even tip, O odd tip, h high
def ladder(E,O):  # coins 4^H 3^E 1^O 0^...
    return ['V']*8 + ['E']*E + ['O']*O + ['h']*14   # index 8 == rank H+1
def variants():
    out=[]
    for E,O in [(3,0),(2,1),(1,2)]:
        base=ladder(E,O)
        cands=[]
        if O==0: cands.append(('ladder',base[:]))
        else:
            a=base[:]; a[7],a[8]=a[8],a[7]   # coins (4,3)->(3,4) at ranks H,H+1: rank H becomes tip E, rank H+1 valley
            # tip role of the 3-coin label: it sits at rank H now
            a[7]='E'; a[8]='V'
            cands.append(('alpha',a))
            b=base[:]; i=8+E+O-1  # last odd tip rank H+E+O ; (1,0)->(0,1): swap with next
            b[i],b[i+1]=b[i+1],b[i]
            cands.append(('beta',b))
        for nm,c in cands:
            ev=[i for i,x in enumerate(c) if x=='E']
            for s in ev:
                d=c[:]; d[s]='S'
                out.append(((E,O,nm,s-7),d))   # s-7 = rank offset from H
    return out
def longest(roles):
    R=lambda r: roles[r+7] if 0<=r+7<len(roles) else ('V' if r+7<0 else 'h')
    best=[1]
    def rec(L,tails,used):
        best[0]=max(best[0],L-1)
        if L>25: return
        if len(tails)<2:
            for t in range(-20,30):
                if t in used: continue
                if R(t)=='E' and R(t+L)=='h' and (t+L) not in used:
                    rec(L+1,tails+[(t+L,-1)],used|{t,t+L})
                if R(t)=='O' and R(t-L)=='V' and (t-L) not in used:
                    rec(L+1,tails+[(t-L,+1)],used|{t,t-L})
        for i,(e,d) in enumerate(tails):
            u=e+d*L
            if u in used: continue
            if R(u)!=('h' if d==1 else 'V'): continue
            rec(L+1,tails[:i]+[(u,-d)]+tails[i+1:],used|{u})
    rec(2,[],set())
    return best[0]
for key,c in variants():
    print(key,''.join(c[5:15]),'longest run 2..%d'%longest(c))
