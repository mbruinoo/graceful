# c4chk.py C: re-checks FOUND lines from the definition: distinct slots 0..n-1, root on 0, lengths 1..n-1, all cycles of pi <= C, root of largest degree; also undoes every single cycle and checks that the rest is a graceful tree with root on 0
import sys
C=int(sys.argv[1]);ok=bad=0;L=[]
for l in sys.stdin:
    if not l.startswith('FOUND'): continue
    _,t,rest=l.split(' ',2);s=list(map(int,rest.split('|')[1].split()));P=[];st=[]
    for c in t:
        if c=='(':P.append(st[-1] if st else -1);st.append(len(P)-1)
        else:st.pop()
    n=len(P);deg=[0]*n
    for i in range(1,n):deg[i]+=1;deg[P[i]]+=1
    par={s[i]:s[P[i]] for i in range(1,n)};pi={c:abs(c-par[c]) for c in par}
    g=sorted(s)==list(range(n)) and s[0]==0 and sorted(pi.values())==list(range(1,n)) and max(deg)==deg[0]
    seen=set();cy=[]
    for c in pi:
        if c in seen: continue
        z=[]
        while c not in seen: seen.add(c);z.append(c);c=pi[c]
        cy.append(z)
    g=g and max(map(len,cy))<=C
    for z in cy:
        q=dict(par)
        for c in z:q[c]=0
        g=g and sorted(abs(c-q[c]) for c in q)==list(range(1,n))
        for c in q:
            k=0
            while c and k<=n:c=q[c];k+=1
            g=g and c==0
    ok+=g;bad+=not g;L.append(max(map(len,cy)))
print('checked',ok,'bad',bad,'longest cycle counts',{k:L.count(k) for k in sorted(set(L))})
