# tight.py LO HI SAMPLE : the table of excluded demands of WIDE.md against a plain search.
# Rule (table): a demand (v on place t, wishes c0, c1 at the first and last spine node) is excluded iff the places of ALL nodes with two neighbours are known mod 2 - from t, from the wishes, and, if t = 0, from the forced run of a tight shape - and their sum has the wrong parity.
# Search: a demand is excluded iff no way to place the edges with sums 0..5 (v on t, wishes kept) leaves the parity right.  Compared for every word of the tight shapes and SAMPLE random words per size, t = 0, 1, 2.
import sys, random
def info(w):
    L=len(w); lv=[i for i in range(L) if w[i]=="1"]; ad=[[] for _ in range(L+len(lv))]
    for i in range(L-1): ad[i].append(i+1); ad[i+1].append(i)
    for k,i in enumerate(lv): ad[i].append(L+k); ad[L+k].append(i)
    side=[i%2 for i in range(L)]+[1-i%2 for i in lv]; f=[side.count(0),side.count(1)]; n=len(ad)
    need=((n-1)*(n-2)//2-f[0]*(f[0]-1)//2-f[1]*(f[1]-1)//2)&1
    return L,lv,ad,side,f,need
def forced(w,i,leaf,c0):                       # v at step i (left end), place 0: {node: place} of the forced run, None if no tight shape / not forced
    L=len(w); z=[k for k in range(1,L-1) if w[k]=="0"]; r=len(z); b=2 if (i==1 and leaf) else 1
    if i>1 or r>2 or z!=list(range(b,b+r)): return None
    if i==0:
        if not leaf and (r==0 or w[0]=="1"): return None
        return {**({0:0} if leaf else {}), **dict(zip(z,(1,1) if leaf else (0,1)))}
    if leaf: return dict(zip(z,(1,1))) if (r==1 and c0!=3) or (r==2 and c0 in (0,1)) else None
    return {2:0} if r==2 and c0!=2 else None
def table(w,v,t,c0,c1,I):
    L,lv,ad,side,f,need=I; i=v if v<L else lv[v-L]; leaf=v>=L; kn={v:t}
    if c0<4: kn[0]=c0&1
    if c1<4: kn[L-1]=c1&1
    if t==0:
        a=forced(w,i,leaf,c0); 
        if a is None:
            a=forced(w[::-1],L-1-i,leaf,c1); a=None if a is None else {L-1-k:p for k,p in a.items()}
        if a: kn.update({k:p for k,p in a.items() if k!=v})
    two=[x for x in range(L) if len(ad[x])==2]
    return all(x in kn for x in two) and sum(kn[x] for x in two)%2!=need
def search(w,v,t,c0,c1,I):
    L,lv,ad,side,f,need=I; pos={v:t}; at=[{},{}]; at[side[v]][t]=v
    def fits(x,p):
        if p>=f[side[x]] or p in at[side[x]]: return False
        for e,c in ((0,c0),(L-1,c1)):
            if x==e and c<4 and ((p&1)!=(c&1) or (p<5 if c<2 else p>=f[side[x]]-5)): return False
        return True
    def sums(): return [pos[x]+pos[y] for x in pos for y in ad[x] if side[x]==0 and y in pos]
    def rec(s):
        S=sums()
        if len(set(S))<len(S): return False
        while s in S: s+=1
        if s>5:
            q=0
            for x in range(L):
                if len(ad[x])==2:
                    if x in pos: q+=pos[x]
                    elif x==0 and c0<4: q+=c0&1
                    elif x==L-1 and c1<4: q+=c1&1
                    else: return True
            return q%2==need
        for x in range(len(ad)):
            if side[x]: continue
            for y in ad[x]:
                if x in pos and y in pos: continue
                for p in ([pos[x]] if x in pos else [s-pos[y]] if y in pos else range(s+1)):
                    q=s-p
                    if p<0 or q<0 or (y in pos and pos[y]!=q): continue
                    new=[(z,r) for z,r in ((x,p),(y,q)) if z not in pos]
                    if any(not fits(z,r) for z,r in new): continue
                    for z,r in new: pos[z]=r; at[side[z]][r]=z
                    ok=rec(s+1)
                    for z,r in new: del pos[z]; del at[side[z]][r]
                    if ok: return True
        return False
    return not rec(0)
def ok(w):
    if "000" in w: return False
    for e in (0,1):
        d=m=0
        for i in range(1,len(w)-1):
            if w[i]=="0": d=max(0,d+(1 if i%2!=e else -1)); m=max(m,d)
        if m<=1: return True
    return False
if __name__=="__main__":
    LO,HI,SA=map(int,sys.argv[1:4]); R=random.Random(1); cnt=ex=bad=0
    for n in range(LO,HI+1):
        W=set()
        for a in ("1","0","01","11","00"):
            for r in ("","0","00"):
                for b in "01":
                    k=n-sum(1+(c=="1") for c in a+r+b)
                    if k%2==0: W.add(a+r+"1"*(k//2)+b)
        W={w for w in W if ok(w)}; m=len(W)+SA
        while len(W)<m:
            w="".join(R.choice("0111111") for _ in range(n))
            s=0; q=""
            for c in w:
                if s+1+(c=="1")>n: c="0"
                q+=c; s+=1+(c=="1")
                if s==n: break
            if ok(q): W.add(q)
        for w in sorted(W):
            I=info(w); L=I[0]
            for v in range(len(I[2])):
                i=v if v<L else I[1][v-L]
                for t in (0,1,2):
                    for c0 in (range(4) if i>0 else (4,)):
                        for c1 in (range(4) if i<L-1 else (4,)):
                            a=table(w,v,t,c0,c1,I); cnt+=1; ex+=a
                            if a!=search(w,v,t,c0,c1,I):
                                bad+=1
                                if bad<9: print("DIFFER",w,v,t,c0,c1,"table",a)
    print(f"{LO} to {HI} nodes: demands {cnt}, excluded {ex}, table and search differ {bad}")
