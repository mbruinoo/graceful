# (c), arbitrary graceful lines that are not open, one leg empty: longest run of single leaves v, x1, x2, ... (T2, v on slot 0)
import sys
def paths(m):  # graceful lines of the path on m nodes that starts on slot 0
    def go(p,used):
        if len(p)==m: yield p; return
        for q in range(m):
            d=abs(q-p[-1])
            if q not in p and d not in used: yield from go(p+[q],used|{d})
    yield from go([0],frozenset())
def ok(E): return len({abs(a-b) for a,b in E})==len(E)
def opn(E,leaf,m): return max(min(e) for e in E)<min(max(e) for e in E) and any(abs(a-b)==1 and (a in leaf or b in leaf) for a,b in E)
best=0
for m in range(3,int(sys.argv[1])+1):
    b=0
    for p in paths(m):
        E=list(zip(p,p[1:]))
        if opn(E,{p[-1]},m): continue
        st=[(E,0,m,[])]
        while st:
            E1,t,n,h=st.pop()
            if len(h)>b: b=len(h); w=(p,h)
            for g in range(1,n+1):
                s=lambda x:x+(x>=g); F=[(s(a),s(c)) for a,c in E1]+[(s(t),g)]
                if ok(F): st.append((F,g,n+1,h+[g]))
    print(m,'longest run from the empty leg',b,w if b else '')
